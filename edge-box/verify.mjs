// Verify an edge-box / sneakernet package against SHA256SUMS.
// Usage: node edge-box/verify.mjs [dir]   Exit 1 on any mismatch.
import { readFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { join } from 'node:path';
const dir = process.argv[2] || '.';
const lines = (await readFile(join(dir, 'SHA256SUMS'), 'utf8')).trim().split('\n');
let bad = 0;
for (const line of lines) {
  const [want, file] = line.split(/  +/);
  let got = null;
  try { got = createHash('sha256').update(await readFile(join(dir, file))).digest('hex'); } catch {}
  if (got !== want) { bad++; console.log('MISMATCH', file); }
}
console.log(bad ? `verify FAILED: ${bad} of ${lines.length}` : `verify OK: ${lines.length} files, every SHA256 matches`);
process.exit(bad ? 1 : 0);
