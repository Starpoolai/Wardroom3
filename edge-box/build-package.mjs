// Build a sneakernet / edge-box package with SHA256SUMS. Recorded files
// only; no secrets, no client private data, no model download.
// Usage: node edge-box/build-package.mjs [outDir]
import { copyFile, mkdir, readFile, writeFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const out = process.argv[2] || join(root, 'edge-box', 'dist');
export const FILES = ['index.html','pipelines.js','conversation.js','edge-run.js','sw.js',
  'manifest.webmanifest','icon.svg','factory/state.json','data/ace-feeder-2026-12-15.json',
  'edge-box/serve.mjs','edge-box/verify.mjs','edge-box/README.md'];
const sums = [];
for (const f of FILES) {
  await mkdir(join(out, dirname(f)), { recursive: true });
  await copyFile(join(root, f), join(out, f));
  sums.push(createHash('sha256').update(await readFile(join(out, f))).digest('hex') + '  ' + f);
}
await writeFile(join(out, 'SHA256SUMS'), sums.join('\n') + '\n');
console.log(`edge-box package: ${FILES.length} files + SHA256SUMS -> ${out}`);
