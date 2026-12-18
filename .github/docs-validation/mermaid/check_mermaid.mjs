// Parses every ```mermaid block in the docs with the Mermaid parser.
// Run from the repository root:  node .github/docs-validation/mermaid/check_mermaid.mjs
// Needs `npm install --no-package-lock` in this folder first (mermaid and jsdom, pinned in package.json).
import fs from 'node:fs';
import path from 'node:path';
import { JSDOM } from 'jsdom';

const dom = new JSDOM('<!doctype html><body></body>');
globalThis.window = dom.window;
globalThis.document = dom.window.document;
try { Object.defineProperty(globalThis, 'navigator', { value: dom.window.navigator, configurable: true }); } catch { /* read-only on some Node versions */ }
globalThis.DOMParser = dom.window.DOMParser;
globalThis.Element = dom.window.Element;
const { default: mermaid } = await import('mermaid');

const root = path.resolve(process.argv[2] || '.');
const dirs = ['reference', 'docs', 'custom_pages'];
const files = [];
const walk = (d) => {
  if (!fs.existsSync(d)) return;
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    const p = path.join(d, e.name);
    if (e.isDirectory()) walk(p);
    else if (e.name.endsWith('.md')) files.push(p);
  }
};
dirs.forEach((d) => walk(path.join(root, d)));

let count = 0;
let failures = 0;
for (const file of files.sort()) {
  const text = fs.readFileSync(file, 'utf8').replace(/\r\n/g, '\n');
  const re = /^```mermaid[^\n]*\n([\s\S]*?)^```/gm;
  let m;
  while ((m = re.exec(text))) {
    count += 1;
    const line = text.slice(0, m.index).split('\n').length;
    const where = `${path.relative(root, file)}:${line}`;
    try {
      await mermaid.parse(m[1]);
    } catch (e) {
      failures += 1;
      console.log(`ERROR ${where}: Mermaid diagram doesn't parse: ${String(e.message || e).split('\n').slice(0, 4).join(' ')}`);
    }
  }
}
console.log(`\n${count} Mermaid diagrams parsed: ${failures} error(s)`);
process.exit(failures ? 1 : 0);
