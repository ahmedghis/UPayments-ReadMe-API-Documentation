#!/usr/bin/env python3
"""Checks the code examples in the documentation.

1. Syntax: every JavaScript, Python, PHP, Ruby, Go and Bash block is parsed with its own toolchain.
2. Webhook signature: the six verify functions on "Validating Incoming Webhook Signatures" are run
   against the test vector on that page. Each must return true for the vector and false when one
   character of the body changes. The expected signature in the table is also recomputed.
3. Request signing: the test vectors on "HMAC Authentication" are recomputed, and the six signing
   functions on that page are run against them.

Python 3.9+ standard library only. Toolchains that aren't installed are skipped with a warning,
unless --require-all is passed (CI does this). Run from the repository root:

    python3 .github/docs-validation/code_examples.py [--require-all]
"""
import argparse
import base64
import glob
import hashlib
import hmac
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SIGNATURE_PAGE = "validating-incoming-webhook-signatures.md"
WEBHOOK_PAGE = os.path.join("webhook", "index.md")

errors, warnings = [], []


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def find_page(repo, suffix):
    for path in glob.glob(os.path.join(repo, "reference", "**", "*.md"), recursive=True):
        if path.endswith(os.sep + suffix):
            return path
    raise SystemExit(f"page not found: {suffix}")


def blocks(text):
    for m in re.finditer(r"^```([^\n]*)\n(.*?)^```", text, re.S | re.M):
        yield m.group(1).strip(), m.group(2), text[: m.start()].count("\n") + 1


def run(cmd, cwd, timeout=120):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    return p.returncode, (p.stdout if p.returncode == 0 else p.stdout + p.stderr).strip()


def have(tool, require_all):
    if shutil.which(tool):
        return True
    (errors if require_all else warnings).append(f"{tool} is not installed, so those examples were not checked")
    return False


# --------------------------------------------------------------------------- syntax
SYNTAX = {
    "javascript": ("node", lambda f: ["node", "--check", f], ".js"),
    "node": ("node", lambda f: ["node", "--check", f], ".js"),
    "php": ("php", lambda f: ["php", "-l", f], ".php"),
    "ruby": ("ruby", lambda f: ["ruby", "-c", f], ".rb"),
    "go": ("gofmt", lambda f: ["gofmt", "-e", f], ".go"),
    "bash": ("bash", lambda f: ["bash", "-n", f], ".sh"),
}


def check_syntax(repo, cfg, require_all, tmp):
    skip_labels = [s.lower() for s in cfg.get("slow_or_partial_code_labels", [])]
    checked = 0
    for path in sorted(glob.glob(os.path.join(repo, "**", "*.md"), recursive=True)):
        if "/.github/" in path or "node_modules" in path:
            continue
        rel = os.path.relpath(path, repo)
        for label, code, line in blocks(read(path)):
            lang = label.split(" ")[0].lower()
            where = f"{rel}:{line}"
            if any(s in label.lower() for s in skip_labels):
                continue
            if lang == "python":
                try:
                    compile(code, where, "exec")
                except SyntaxError as exc:
                    errors.append(f"{where}: Python example doesn't parse: {exc.msg} (line {exc.lineno})")
                checked += 1
                continue
            if lang not in SYNTAX:
                continue
            tool, cmd, ext = SYNTAX[lang]
            if not have(tool, require_all):
                continue
            if lang == "php" and not code.lstrip().startswith("<?php"):
                code = "<?php\n" + code
            if lang in ("javascript", "node") and re.search(r"^\s*(import|export)\s", code, re.M):
                ext = ".mjs"
            if lang == "go" and not code.lstrip().startswith("package"):
                code = "package example\n\nfunc _() {\n" + code + "\n}\n"
            f = os.path.join(tmp, f"block{checked}{ext}")
            with open(f, "w", encoding="utf-8") as fh:
                fh.write(code)
            rc, out = run(cmd(f), tmp)
            if rc != 0:
                errors.append(f"{where}: {lang} example doesn't parse: {out.replace(f, 'example')[:300]}")
            checked += 1
    return checked


# --------------------------------------------------------------------------- webhook signature
HARNESS = {
    "javascript": ("node", "verify.js", "{code}\nconst v = require('./vector.json');\n"
                   "console.log(verifyWebhookSignature(v.secret, v.url, v.ts, v.sig, v.body), "
                   "verifyWebhookSignature(v.secret, v.url, v.ts, v.sig, v.body + 'x'));\n",
                   [["node", "verify.js"]]),
    "php": ("php", "verify.php", "{code}\n$v = json_decode(file_get_contents('vector.json'), true);\n"
            "echo json_encode(verifyWebhookSignature($v['secret'], $v['url'], $v['ts'], $v['sig'], $v['body'])), ' ',"
            " json_encode(verifyWebhookSignature($v['secret'], $v['url'], $v['ts'], $v['sig'], $v['body'] . 'x'));\n",
            [["php", "verify.php"]]),
    "python": ("python3", "verify.py", "{code}\nimport json\nv = json.load(open('vector.json'))\n"
               "print(str(verify_webhook_signature(v['secret'], v['url'], v['ts'], v['sig'], v['body'])).lower(),"
               " str(verify_webhook_signature(v['secret'], v['url'], v['ts'], v['sig'], v['body'] + 'x')).lower())\n",
               [["python3", "-I", "verify.py"]]),
    "ruby": ("ruby", "verify.rb", "{code}\nrequire 'json'\nv = JSON.parse(File.read('vector.json'))\n"
             "puts [verify_webhook_signature(v['secret'], v['url'], v['ts'], v['sig'], v['body']),"
             " verify_webhook_signature(v['secret'], v['url'], v['ts'], v['sig'], v['body'] + 'x')].join(' ')\n",
             [["ruby", "verify.rb"]]),
    "java": ("javac", "WebhookSignature.java", "{code}\n", [["javac", "WebhookSignature.java", "Main.java"], ["java", "Main"]]),
    "go": ("go", "webhook.go", "{code}\n", [["go", "run", "."]]),
}

JAVA_MAIN = """import java.nio.file.*;
public class Main {
    static String get(String json, String key) throws Exception {
        java.util.regex.Matcher m = java.util.regex.Pattern.compile("\\"" + key + "\\": \\"((?:[^\\"\\\\\\\\]|\\\\\\\\.)*)\\"").matcher(json);
        if (!m.find()) throw new Exception(key);
        return m.group(1).replace("\\\\\\"", "\\"").replace("\\\\\\\\", "\\\\");
    }
    public static void main(String[] a) throws Exception {
        String j = new String(Files.readAllBytes(Paths.get("vector.json")), "UTF-8");
        String s = get(j, "secret"), u = get(j, "url"), t = get(j, "ts"), g = get(j, "sig"), b = get(j, "body");
        System.out.println(WebhookSignature.verify(s, u, t, g, b) + " " + WebhookSignature.verify(s, u, t, g, b + "x"));
    }
}
"""

GO_MAIN = """package main

import (
	"encoding/json"
	"fmt"
	"os"
)

func main() {
	raw, _ := os.ReadFile("vector.json")
	var v map[string]string
	if err := json.Unmarshal(raw, &v); err != nil {
		panic(err)
	}
	fmt.Println(VerifyWebhookSignature(v["secret"], v["url"], v["ts"], v["sig"], v["body"]),
		VerifyWebhookSignature(v["secret"], v["url"], v["ts"], v["sig"], v["body"]+"x"))
}
"""


def table_value(text, label):
    m = re.search(r"^\|\s*" + label + r"\s*\|\s*`([^`]+)`", text, re.M | re.I)
    if not m:
        raise SystemExit(f"test vector row not found: {label}")
    return m.group(1)


def check_webhook_signature(repo, require_all, tmp):
    page = find_page(repo, SIGNATURE_PAGE)
    text = read(page)
    rel = os.path.relpath(page, repo)
    vector = {
        "secret": table_value(text, r"Secret Key \(HMAC\)"),
        "url": table_value(text, r"`notificationUrl`"),
        "ts": table_value(text, r"`X-Timestamp`"),
        "sig": table_value(text, r"Expected `X-Signature`"),
    }
    webhook = read(find_page(repo, WEBHOOK_PAGE))
    body = [code for label, code, _ in blocks(webhook) if label.lower().startswith("text raw webhook body")]
    if len(body) != 1:
        errors.append("webhook page: expected exactly one 'Raw webhook body' example")
        return 0
    vector["body"] = body[0].rstrip("\n")

    payload = vector["ts"] + "POST" + vector["url"] + vector["body"]
    expected = base64.b64encode(hmac.new(vector["secret"].encode(), payload.encode(), hashlib.sha256).digest()).decode()
    if expected != vector["sig"]:
        errors.append(f"{rel}: expected X-Signature in the test vector is wrong; the vector computes to {expected}")

    found = {}
    for label, code, line in blocks(text):
        lang = label.split(" ")[0].lower()
        if lang in HARNESS and lang not in found:
            found[lang] = (code, line)
    for lang in HARNESS:
        if lang not in found:
            errors.append(f"{rel}: no {lang} verify example found")
    ran = 0
    for lang, (code, line) in found.items():
        tool, filename, template, cmds = HARNESS[lang]
        if not have(tool, require_all):
            continue
        d = tempfile.mkdtemp(dir=tmp, prefix=lang)
        with open(os.path.join(d, "vector.json"), "w", encoding="utf-8") as fh:
            json.dump(vector, fh, indent=1)
        src = code
        if lang == "php":
            src = code.replace("<?php", "", 1)
            template = "<?php\n" + template
        if lang == "go":
            src = re.sub(r"^package \w+", "package main", code, flags=re.M)
            with open(os.path.join(d, "main.go"), "w") as fh:
                fh.write(GO_MAIN)
            with open(os.path.join(d, "go.mod"), "w") as fh:
                fh.write("module example\n\ngo 1.20\n")
        if lang == "java":
            with open(os.path.join(d, "Main.java"), "w") as fh:
                fh.write(JAVA_MAIN)
        with open(os.path.join(d, filename), "w", encoding="utf-8") as fh:
            fh.write(template.replace("{code}", src))
        out = ""
        for cmd in cmds:
            rc, out = run(cmd, d, timeout=300)
            if rc != 0:
                break
        ran += 1
        if rc != 0:
            errors.append(f"{rel}:{line}: {lang} verify example failed to run: {out[:300]}")
        elif out.split()[-2:] != ["true", "false"]:
            errors.append(f"{rel}:{line}: {lang} verify example returned '{out}' (expected 'true false')")
    return ran


SIGN_HARNESS = {
    "javascript": ("node", "sign.js", "{code}\nconst vs = require('./vectors.json');\n"
                   "for (const v of vs) console.log(signRequest(v.secret, v.ts, v.method, v.path, v.body) === v.sig);\n",
                   [["node", "sign.js"]]),
    "php": ("php", "sign.php", "<?php\n{code}\nforeach (json_decode(file_get_contents('vectors.json'), true) as $v)"
            " echo json_encode(signRequest($v['secret'], $v['ts'], $v['method'], $v['path'], $v['body']) === $v['sig']), \"\\n\";\n",
            [["php", "sign.php"]]),
    "python": ("python3", "sign.py", "{code}\nimport json\nfor v in json.load(open('vectors.json')):\n"
               "    print(str(sign_request(v['secret'], v['ts'], v['method'], v['path'], v['body']) == v['sig']).lower())\n",
               [["python3", "-I", "sign.py"]]),
    "ruby": ("ruby", "sign.rb", "{code}\nrequire 'json'\nJSON.parse(File.read('vectors.json')).each do |v|\n"
             "  puts sign_request(v['secret'], v['ts'], v['method'], v['path'], v['body']) == v['sig']\nend\n",
             [["ruby", "sign.rb"]]),
    "java": ("javac", "RequestSignature.java", "{code}\n", [["javac", "RequestSignature.java", "Main.java"], ["java", "Main"]]),
    "go": ("go", "sign.go", "{code}\n", [["go", "run", "."]]),
}

SIGN_JAVA_MAIN = """import java.nio.file.*;
public class Main {
    public static void main(String[] a) throws Exception {
        for (String line : Files.readAllLines(Paths.get("vectors.tsv"))) {
            String[] f = line.split("\\t", -1);
            System.out.println(RequestSignature.sign(f[0], f[1], f[2], f[3], f[4]).equals(f[5]));
        }
    }
}
"""

SIGN_GO_MAIN = """package main

import (
	"encoding/json"
	"fmt"
	"os"
)

func main() {
	raw, _ := os.ReadFile("vectors.json")
	var vs []map[string]string
	if err := json.Unmarshal(raw, &vs); err != nil {
		panic(err)
	}
	for _, v := range vs {
		fmt.Println(SignRequest(v["secret"], v["ts"], v["method"], v["path"], v["body"]) == v["sig"])
	}
}
"""


def check_request_signing_code(repo, vectors, require_all, tmp):
    """Runs the request-signing functions on HMAC Authentication against the test vectors."""
    page = find_page(repo, os.path.join("hmac-authentication", "index.md"))
    rel = os.path.relpath(page, repo)
    text = read(page)
    section = text.split("## Code Implementation Examples", 1)[-1].split("\n## ", 1)[0]
    offset = text[: text.find(section)].count("\n")
    found = {}
    for label, code, line in blocks(section):
        lang = label.split(" ")[0].lower()
        if lang in SIGN_HARNESS and lang not in found:
            found[lang] = (code, line + offset)
    for lang in SIGN_HARNESS:
        if lang not in found:
            errors.append(f"{rel}: no {lang} request-signing example found")
    ran = 0
    for lang, (code, line) in found.items():
        tool, filename, template, cmds = SIGN_HARNESS[lang]
        if not have(tool, require_all):
            continue
        d = tempfile.mkdtemp(dir=tmp, prefix="sign" + lang)
        with open(os.path.join(d, "vectors.json"), "w", encoding="utf-8") as fh:
            json.dump(vectors, fh)
        src = code
        if lang == "php":
            src = code.replace("<?php", "", 1)
        if lang == "go":
            src = re.sub(r"^package \w+", "package main", code, flags=re.M)
            with open(os.path.join(d, "main.go"), "w") as fh:
                fh.write(SIGN_GO_MAIN)
            with open(os.path.join(d, "go.mod"), "w") as fh:
                fh.write("module example\n\ngo 1.20\n")
        if lang == "java":
            with open(os.path.join(d, "Main.java"), "w") as fh:
                fh.write(SIGN_JAVA_MAIN)
            with open(os.path.join(d, "vectors.tsv"), "w", encoding="utf-8") as fh:
                for v in vectors:
                    fh.write("\t".join([v["secret"], v["ts"], v["method"], v["path"], v["body"], v["sig"]]) + "\n")
        with open(os.path.join(d, filename), "w", encoding="utf-8") as fh:
            fh.write(template.replace("{code}", src))
        for cmd in cmds:
            rc, out = run(cmd, d, timeout=300)
            if rc != 0:
                break
        ran += 1
        if rc != 0:
            errors.append(f"{rel}:{line}: {lang} signing example failed to run: {out[:300]}")
        elif out.split() != ["true"] * len(vectors):
            errors.append(f"{rel}:{line}: {lang} signing example doesn't match the test vectors (got '{' '.join(out.split())}')")
    return ran


def check_request_vectors(repo):
    """Recomputes the request-signing test vectors on the HMAC Authentication page."""
    page = find_page(repo, os.path.join("hmac-authentication", "index.md"))
    rel = os.path.relpath(page, repo)
    text = read(page)
    section = text.split("### Test vectors", 1)
    if len(section) < 2:
        errors.append(f"{rel}: no 'Test vectors' section")
        return 0
    secret = re.search(r"`([^`]+)` as the Secret Key", section[1]).group(1)
    ts = re.search(r"`(\d+)` as `X-Timestamp`", section[1]).group(1)
    vectors = []
    for m in re.finditer(r"^\| `(GET|POST|PUT|PATCH|DELETE)` \| `([^`]+)` \| (?:`([^`]*)`|\(empty\)) \| `([^`]+)` \|", section[1], re.M):
        method, path, body, sig = m.group(1), m.group(2), m.group(3) or "", m.group(4)
        expected = base64.b64encode(hmac.new(secret.encode(), (ts + method + path + body).encode(), hashlib.sha256).digest()).decode()
        if expected != sig:
            errors.append(f"{rel}: request test vector for {method} {path} should be {expected}")
        vectors.append({"secret": secret, "ts": ts, "method": method, "path": path, "body": body, "sig": sig})
    if not vectors:
        errors.append(f"{rel}: no request test vectors found")
    return vectors


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--require-all", action="store_true", help="fail when a language toolchain is missing")
    args = ap.parse_args()
    repo = os.path.abspath(args.repo)
    cfg = json.loads(read(os.path.join(HERE, "config.json")))
    with tempfile.TemporaryDirectory() as tmp:
        n_syntax = check_syntax(repo, cfg, args.require_all, tmp)
        n_run = check_webhook_signature(repo, args.require_all, tmp)
        vectors = check_request_vectors(repo)
        n_sign = check_request_signing_code(repo, vectors, args.require_all, tmp) if vectors else 0
    n_vec = len(vectors)
    for e in errors:
        print("ERROR", e)
    for w in sorted(set(warnings)):
        print("WARNING", w)
    print(f"\n{n_syntax} code blocks parsed, {n_run} webhook verify examples run, {n_vec} request-signing vectors checked against {n_sign} signing examples: {len(errors)} error(s), {len(set(warnings))} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
