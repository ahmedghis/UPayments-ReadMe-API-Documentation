#!/usr/bin/env python3
"""Automated checks for the UPayments ReadMe documentation.

Python 3.9+ standard library only. Run from the repository root:

    python3 .github/docs-validation/validate_docs.py

Exit code 1 when any error is found. Warnings are printed but don't fail the run.
Configuration (allow-lists, outdated patterns, secret patterns): config.json next to this file.
"""
import argparse
import glob
import json
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
METHODS = ("get", "post", "put", "patch", "delete")

errors, warnings = [], []
KNOWN_GAPS = []


def report(level, check, where, message):
    item = {"check": check, "where": where, "message": message}
    for gap in KNOWN_GAPS:
        if gap["check"] == check and re.search(gap["match"], where + " " + message):
            item["message"] += f" (known gap: {gap['reason']})"
            level = "warning"
            break
    target = errors if level == "error" else warnings
    if item not in target:
        target.append(item)


# --------------------------------------------------------------------------- helpers
def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def split_frontmatter(text):
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n?", text, re.S)
    if not m:
        return None, text, 0
    return m.group(1), text[m.end():], text[: m.end()].count("\n")


def fm_value(fm, key):
    m = re.search(r"^[ \t]*%s:[ \t]*(.*)$" % re.escape(key), fm, re.M)
    if not m:
        return None
    value = m.group(1).strip()
    if value in (">-", "|", ">", "|-"):
        lines = []
        for line in fm[m.end():].split("\n")[1:]:
            if line.startswith("  "):
                lines.append(line.strip())
            else:
                break
        value = " ".join(lines)
    return value.strip("'\"")


def code_blocks(body):
    """Yield (label, code, line) for fenced code blocks."""
    for m in re.finditer(r"^```([^\n]*)\n(.*?)^```", body, re.S | re.M):
        yield m.group(1).strip(), m.group(2), body[: m.start()].count("\n") + 1


def prose_lines(body):
    """Yield (line_no, text) outside fenced code, with inline code and URLs blanked."""
    in_code = False
    for i, line in enumerate(body.split("\n"), 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        yield i, re.sub(r"`[^`\n]*`|\]\([^)]*\)|https?://\S+|<[^>]+>", " ", line)


def slugify_heading(text):
    text = re.sub(r"<[^>]+>|[*`]|&#x?[0-9a-f]+;", "", text, flags=re.I).strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"\s+", "-", text)


def anchors(body):
    found = set()
    in_code = False
    for line in body.split("\n"):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        m = re.match(r"^\s*#{1,6}\s+(.*?)\s*$", line)
        if m and not in_code:
            found.add(slugify_heading(m.group(1)))
    return found


def norm_path(path):
    return re.sub(r"\{[^}]+\}", "{}", path.rstrip("/"))


# --------------------------------------------------------------------------- minimal JSON Schema
def resolve(spec, schema):
    while isinstance(schema, dict) and "$ref" in schema:
        node = spec
        for part in schema["$ref"].lstrip("#/").split("/"):
            node = node[part]
        schema = node
    return schema


def type_ok(value, t):
    types = t if isinstance(t, list) else [t]
    for tt in types:
        if tt == "null" and value is None:
            return True
        if tt == "string" and isinstance(value, str):
            return True
        if tt == "boolean" and isinstance(value, bool):
            return True
        if tt == "integer" and isinstance(value, int) and not isinstance(value, bool):
            return True
        if tt == "number" and isinstance(value, (int, float)) and not isinstance(value, bool):
            return True
        if tt == "object" and isinstance(value, dict):
            return True
        if tt == "array" and isinstance(value, list):
            return True
    return False


def validate(spec, schema, value, path="$"):
    """Validate the subset of JSON Schema used in upayments-api.json. Returns a list of messages."""
    schema = resolve(spec, schema)
    if not isinstance(schema, dict):
        return []
    out = []
    for sub in schema.get("allOf", []):
        out += validate(spec, sub, value, path)
    if "oneOf" in schema and not any(not validate(spec, s, value, path) for s in schema["oneOf"]):
        out.append(f"{path}: does not match any allowed shape")
    if "type" in schema and not type_ok(value, schema["type"]):
        return out + [f"{path}: expected {schema['type']}, got {type(value).__name__}"]
    if "enum" in schema and value not in schema["enum"]:
        out.append(f"{path}: {value!r} not one of {schema['enum']}")
    if "const" in schema and value != schema["const"]:
        out.append(f"{path}: must be {schema['const']!r}")
    if isinstance(value, str) and "maxLength" in schema and len(value) > schema["maxLength"]:
        out.append(f"{path}: longer than {schema['maxLength']} characters")
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            out.append(f"{path}: below minimum {schema['minimum']}")
        if "maximum" in schema and value > schema["maximum"]:
            out.append(f"{path}: above maximum {schema['maximum']}")
    if isinstance(value, dict):
        props = schema.get("properties", {})
        for req in schema.get("required", []):
            if req not in value:
                out.append(f"{path}: missing required field '{req}'")
        for key, sub in value.items():
            if key in props:
                out += validate(spec, props[key], sub, f"{path}.{key}")
            elif props and schema.get("additionalProperties", True) is not True:
                out.append(f"{path}: unknown field '{key}'")
    if isinstance(value, list) and "items" in schema:
        for i, item in enumerate(value):
            out += validate(spec, schema["items"], item, f"{path}[{i}]")
    return out


def unknown_fields(spec, schema, value, path="$"):
    """Fields in an example that the schema doesn't define (catches misspelled parameter names)."""
    schema = resolve(spec, schema)
    if not isinstance(schema, dict):
        return []
    for sub in schema.get("allOf", []):
        sub = resolve(spec, sub)
        if "properties" in sub:
            schema = {**sub, **{k: v for k, v in schema.items() if k != "allOf"}}
    out = []
    props = schema.get("properties")
    if isinstance(value, dict) and props:
        for key, sub in value.items():
            if key not in props:
                out.append(f"{path}.{key}")
            else:
                out += unknown_fields(spec, props[key], sub, f"{path}.{key}")
    if isinstance(value, list) and "items" in schema:
        for item in value[:1]:
            out += unknown_fields(spec, schema["items"], item, f"{path}[]")
    return out


def example_values(spec, content):
    values = []
    if "example" in content:
        values.append(("example", content["example"]))
    for name, ex in (content.get("examples") or {}).items():
        ex = resolve(spec, ex)
        if "value" in ex:
            v = ex["value"]
            if isinstance(v, str):
                try:
                    v = json.loads(v)
                except ValueError:
                    continue
            values.append((name, v))
    return values


# --------------------------------------------------------------------------- checks
def check_openapi(spec, cfg, pages):
    ops = {}
    seen_paths = {}
    for path, item in spec.get("paths", {}).items():
        for method, op in item.items():
            if method not in METHODS:
                continue
            where = f"openapi {method.upper()} {path}"
            op_id = op.get("operationId")
            if not op_id:
                report("error", "openapi", where, "operation has no operationId")
                continue
            if op_id in ops:
                report("error", "duplicate-endpoint", where, f"duplicate operationId '{op_id}'")
            ops[op_id] = (method, path, op)
            key = (method, norm_path(path))
            if key in seen_paths:
                report("error", "duplicate-endpoint", where, f"same method and path as {seen_paths[key]}")
            seen_paths[key] = where
            if op.get("x-internal"):
                continue
            if not op.get("summary") or not op.get("description"):
                report("error", "endpoint-sections", where, "missing summary or description")
            responses = op.get("responses", {})
            ok = [c for c in responses if c.startswith("2")]
            if not ok:
                report("error", "response-examples", where, "no 2xx response")
            for code in ok:
                content = responses[code].get("content", {}).get("application/json", {})
                if not example_values(spec, content):
                    report("error", "response-examples", where, f"{code} response has no example")
            if not any(c.startswith("4") for c in responses):
                report("error", "error-docs", where, "no 4xx error response documented")
            for code, resp in responses.items():
                content = resp.get("content", {}).get("application/json", {})
                schema = content.get("schema")
                if not schema:
                    continue
                for name, value in example_values(spec, content):
                    for msg in validate(spec, schema, value)[:3]:
                        report("error", "json-examples", where, f"{code} example '{name}' doesn't match its schema: {msg}")
            body = op.get("requestBody", {}).get("content", {}).get("application/json", {})
            if body.get("schema"):
                for name, value in example_values(spec, body):
                    for msg in validate(spec, body["schema"], value)[:3]:
                        report("error", "json-examples", where, f"request example '{name}' doesn't match its schema: {msg}")
    # every public operation is documented on a page
    documented = {p["operationId"] for p in pages.values() if p["operationId"]}
    guide = cfg.get("operations_documented_on_guide_pages", {})
    slugs = {p["slug"] for p in pages.values()}
    for op_id, (method, path, op) in ops.items():
        if op.get("x-internal") or op_id in documented:
            continue
        if op_id in guide and guide[op_id] in slugs:
            continue
        report("error", "endpoint-sections", f"openapi {method.upper()} {path}", f"operation '{op_id}' has no documentation page")
    return ops


SCHEMA_TYPES = {"string", "number", "integer", "boolean", "object", "array", "null"}


def check_schema_structure(spec):
    """Things the ReadMe validator lets through: unknown types, dangling $refs, required fields that don't exist."""
    def walk(node, where, in_schema):
        if isinstance(node, list):
            for i, x in enumerate(node):
                walk(x, f"{where}[{i}]", in_schema)
            return
        if not isinstance(node, dict):
            return
        if "$ref" in node and isinstance(node["$ref"], str):
            try:
                resolve(spec, {"$ref": node["$ref"]})
            except (KeyError, TypeError):
                report("error", "openapi", where, f"$ref {node['$ref']} does not resolve")
        if in_schema:
            types = node.get("type")
            for t in (types if isinstance(types, list) else [types] if types else []):
                if t not in SCHEMA_TYPES:
                    report("error", "openapi", where, f"unknown schema type '{t}'")
            props = node.get("properties")
            if isinstance(props, dict) and isinstance(node.get("required"), list):
                for r in node["required"]:
                    if r not in props:
                        report("error", "openapi", where, f"required field '{r}' is not defined in properties")
        for key, val in node.items():
            if key in ("example", "examples", "x-readme"):
                continue
            if key == "properties" and in_schema and isinstance(val, dict):
                for name, sub in val.items():
                    walk(sub, f"{where}.{name}", True)
                continue
            child_schema = in_schema or key in ("schema", "schemas")
            if key == "schemas" and isinstance(val, dict):
                for name, sub in val.items():
                    walk(sub, f"{where}.schemas.{name}", True)
                continue
            walk(val, f"{where}.{key}", child_schema)

    walk(spec.get("paths", {}), "openapi paths", False)
    walk(spec.get("components", {}), "openapi components", False)


def check_parameter_names(spec, cfg):
    allowed = {frozenset(p) for p in cfg.get("parameter_name_pairs_allowed", [])}
    names = defaultdict(set)

    def walk(schema, depth=0):
        schema = resolve(spec, schema)
        if not isinstance(schema, dict) or depth > 8:
            return
        for sub in schema.get("allOf", []) + schema.get("oneOf", []):
            walk(sub, depth + 1)
        for key, sub in schema.get("properties", {}).items():
            names[re.sub(r"[_\-]", "", key.lower())].add(key)
            walk(sub, depth + 1)
        if "items" in schema:
            walk(schema["items"], depth + 1)

    for item in spec.get("paths", {}).values():
        for method, op in item.items():
            if method not in METHODS:
                continue
            for prm in op.get("parameters", []):
                prm = resolve(spec, prm)
                names[re.sub(r"[_\-]", "", prm["name"].lower())].add(prm["name"])
            walk(op.get("requestBody", {}).get("content", {}).get("application/json", {}).get("schema", {}))
    for variants in names.values():
        if len(variants) > 1 and frozenset(variants) not in allowed:
            report("warning", "parameter-names", "openapi", f"same parameter spelled differently: {sorted(variants)}")


def load_pages(repo, cfg):
    pages = {}
    for d in cfg["content_dirs"]:
        for path in sorted(glob.glob(os.path.join(repo, d, "**", "*.md"), recursive=True)):
            rel = os.path.relpath(path, repo)
            text = read(path)
            fm, body, offset = split_frontmatter(text)
            slug = os.path.basename(os.path.dirname(path)) if os.path.basename(path) == "index.md" else os.path.basename(path)[:-3]
            pages[rel] = {
                "slug": slug, "fm": fm, "body": body, "offset": offset, "text": text, "dir": d,
                "operationId": fm_value(fm, "operationId") if fm else None,
            }
    return pages


def check_pages(repo, cfg, pages, spec, ops):
    site = cfg["site"]
    by_slug = defaultdict(list)
    for rel, p in pages.items():
        by_slug[p["slug"]].append(rel)
    for slug, rels in by_slug.items():
        if len(rels) > 1:
            report("error", "navigation", ", ".join(rels), f"duplicate page slug '{slug}'")
    page_anchors = {p["slug"]: anchors(p["body"]) for p in pages.values()}
    paths = {(m.upper(), norm_path(p)) for m, p, _ in ops.values()}
    path_set = {np for _, np in paths}
    first_segments = {p.strip("/").split("/")[0] for _, p in paths}
    request_schema = {}
    for op_id, (m, p, op) in ops.items():
        s = op.get("requestBody", {}).get("content", {}).get("application/json", {}).get("schema")
        if s:
            request_schema[op_id] = s
    guide = {v: k for k, v in cfg.get("operations_documented_on_guide_pages", {}).items()}
    allowed_urls = cfg.get("allowed_endpoint_like_urls", [])

    for rel, p in pages.items():
        fm, body, off = p["fm"], p["body"], p["offset"]
        if fm is None:
            report("error", "frontmatter", rel, "no frontmatter")
            continue
        if not p["operationId"] and fm_value(fm, "title") in (None, ""):
            report("error", "frontmatter", rel, "page has no title")
        if p["dir"] == "reference" and not p["operationId"] and not fm_value(fm, "excerpt"):
            report("warning", "frontmatter", rel, "page has no excerpt (summary for search and llms.txt)")
        if p["operationId"]:
            if p["operationId"] not in ops:
                report("error", "endpoint-sections", rel, f"operationId '{p['operationId']}' is not in the API file")
            if not re.search(r"^#+\s*Required Headers", body, re.M):
                report("error", "endpoint-sections", rel, "API page has no 'Required Headers' section")

        # links
        for i, line in enumerate(body.split("\n"), 1):
            ln = f"{rel}:{i + off}"
            line = line.replace("\\_", "_")
            for m in re.finditer(re.escape(site) + r"([a-z0-9-]+)(#[\w-]+)?", line):
                slug, anchor = m.group(1), m.group(2)
                if slug not in by_slug:
                    report("error", "links", ln, f"link to missing page /reference/{slug}")
                elif anchor and anchor[1:] not in page_anchors[slug]:
                    report("error", "links", ln, f"anchor {anchor} not found on /reference/{slug}")
            for m in re.finditer(r"\]\((#[\w-]+)\)", line):
                if m.group(1)[1:] not in page_anchors[p["slug"]]:
                    report("error", "links", ln, f"in-page anchor {m.group(1)} not found")
            for m in re.finditer(r"\[[^\]]*\]\(\s*\)|href=\"\"", line):
                report("error", "links", ln, "empty link")
            for m in re.finditer(r"(?<!!)\[[^\]]+\]\(((?!https?://|#|mailto:|tel:)[^)\s]+)\)", line):
                report("error", "links", ln, f"relative link '{m.group(1)}' (use the full {site} URL)")
            # endpoint URLs
            for m in re.finditer(r"https?://(sandboxapi|uapi)\.upayments\.com(/[^\s\"'`)<>\]\\]*)?", line):
                url = m.group(0)
                if any(url.startswith(a) for a in allowed_urls):
                    continue
                rest = m.group(2) or ""
                if rest in ("", "/", "/api/v1", "/api/v1/"):
                    continue
                if not rest.startswith("/api/v1/"):
                    report("error", "outdated-references", ln, f"UPayments URL without /api/v1: {url}")
                    continue
                path = "/" + rest[len("/api/v1/"):].split("?")[0].rstrip(".,;:")
                np_ = norm_path(re.sub(r"/[0-9a-f]{20,}\w*", "/{}", path))
                if np_ not in path_set and not any(np_.startswith(x.split("{")[0]) for x in path_set if "{" in x):
                    report("error", "endpoint-urls", ln, f"{url} is not an endpoint in the API file")
        for i, text in prose_lines(body):
            for m in re.finditer(r"\b(GET|POST|PUT|PATCH|DELETE)\s+`?(/api/v1)?(/[a-z0-9\-/{}_]+)", line_text(body, i)):
                path = m.group(3)
                if path.strip("/").split("/")[0] not in first_segments:
                    continue  # the merchant's own endpoint (e.g. POST /checkout)
                if (m.group(1), norm_path(path)) not in paths:
                    report("error", "endpoint-urls", f"{rel}:{i + off}", f"`{m.group(1)} {path}` is not in the API file")

        # code blocks
        for label, code, line in code_blocks(body):
            ln = f"{rel}:{line + off}"
            lang = label.split(" ")[0].lower() if label else ""
            if not label:
                report("warning", "code-examples", ln, "code block without a language label")
            if lang == "json":
                if "fragment" in label.lower():
                    continue
                try:
                    value = json.loads(code)
                except ValueError as exc:
                    report("error", "json-examples", ln, f"JSON example doesn't parse: {exc}")
                    continue
                op_id = p["operationId"] or guide.get(p["slug"])
                for rule in cfg.get("example_label_operations", []):
                    if rule["page"] == p["slug"] and re.search(rule["label"], label, re.I):
                        op_id = rule["operationId"]
                        break
                low = label.lower()
                if op_id in request_schema and isinstance(value, dict) and "response" not in low and "webhook" not in low \
                        and not ({"status", "message"} <= set(value)):
                    for f in unknown_fields(spec, request_schema[op_id], value)[:5]:
                        report("error", "parameter-names", ln, f"request example field {f} is not a parameter of {op_id}")
                    for msg in validate(spec, request_schema[op_id], value)[:3]:
                        report("error", "json-examples", ln, f"request example doesn't match {op_id}: {msg}")

        # images
        for m in re.finditer(r"!\[\]\(|<Image (?![^>]*\balt=)", body):
            report("warning", "images", f"{rel}:{body[:m.start()].count(chr(10)) + 1 + off}", "image without alt text")

        # outdated references and secrets
        for rule in cfg.get("outdated_patterns", []):
            if any(rel.endswith(a) for a in rule.get("allow_in", [])):
                continue
            source = prose_lines(body) if rule.get("prose_only") else enumerate(body.split("\n"), 1)
            for i, text in source:
                if re.search(rule["pattern"], text):
                    report("error", "outdated-references", f"{rel}:{i + off}", rule["message"])
    for rel, p in pages.items():
        check_secrets(rel, p["text"], cfg)


def line_text(body, i):
    lines = body.split("\n")
    return lines[i - 1] if 0 < i <= len(lines) else ""


def check_secrets(where, text, cfg):
    for rule in cfg.get("secret_patterns", []):
        for m in re.finditer(rule["pattern"], text):
            if any(x in m.group(0) for x in rule.get("except", [])):
                continue
            report("error", "secrets", f"{where}:{text[:m.start()].count(chr(10)) + 1}", rule["message"])


def check_navigation(repo, cfg, pages):
    readme = read(os.path.join(repo, "_readme.yaml")) if os.path.exists(os.path.join(repo, "_readme.yaml")) else ""
    for m in re.finditer(r"directory:\s*(\S+)", readme):
        d = m.group(1)
        if d in cfg["content_dirs"] and not os.path.isdir(os.path.join(repo, d)):
            report("error", "navigation", "_readme.yaml", f"directory '{d}' does not exist")
    for order in glob.glob(os.path.join(repo, "*", "**", "_order.yaml"), recursive=True):
        rel = os.path.relpath(order, repo)
        folder = os.path.dirname(order)
        entries = [re.sub(r"^-\s*", "", l).strip().strip("'\"") for l in read(order).splitlines() if l.strip().startswith("-")]
        if len(entries) != len(set(entries)):
            report("error", "navigation", rel, "duplicate entries")
        children = set()
        for name in os.listdir(folder):
            full = os.path.join(folder, name)
            if name.endswith(".md") and name != "index.md":
                children.add(name[:-3])
            elif os.path.isdir(full) and not name.startswith("."):
                children.add(name)
        for e in entries:
            if e not in children:
                report("error", "navigation", rel, f"'{e}' is listed but no page or folder has that name")
        for c in sorted(children - set(entries)):
            report("error", "navigation", rel, f"'{c}' exists but is not listed, so its position in the sidebar is undefined")
    # folders with pages need an index.md (category page) except top-level sections
    for d in cfg["content_dirs"]:
        for folder, dirs, files in os.walk(os.path.join(repo, d)):
            depth = os.path.relpath(folder, os.path.join(repo, d)).count(os.sep)
            if folder == os.path.join(repo, d) or depth == 0:
                continue
            if any(f.endswith(".md") for f in files) and "index.md" not in files:
                report("error", "navigation", os.path.relpath(folder, repo), "folder has pages but no index.md")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--json", help="write the full report to this file")
    args = ap.parse_args()
    repo = os.path.abspath(args.repo)
    cfg = json.loads(read(os.path.join(HERE, "config.json")))
    KNOWN_GAPS.extend(cfg.get("known_gaps", []))
    spec = json.loads(read(os.path.join(repo, cfg["openapi"])))
    pages = load_pages(repo, cfg)
    ops = check_openapi(spec, cfg, pages)
    check_schema_structure(spec)
    check_parameter_names(spec, cfg)
    check_pages(repo, cfg, pages, spec, ops)
    check_navigation(repo, cfg, pages)
    check_secrets(cfg["openapi"], read(os.path.join(repo, cfg["openapi"])), cfg)

    for level, items in (("ERROR", errors), ("WARNING", warnings)):
        for it in items:
            print(f"{level} [{it['check']}] {it['where']}: {it['message']}")
    print(f"\n{len(pages)} pages, {len(ops)} operations checked: {len(errors)} error(s), {len(warnings)} warning(s)")
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump({"errors": errors, "warnings": warnings}, fh, indent=1)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
