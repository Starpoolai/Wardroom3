// OC edge box: serve the recorded page on localhost. No hardware claimed,
// no network calls out, no secrets. Usage: node edge-box/serve.mjs [port]
import http from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, join, normalize, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const types = { '.html':'text/html', '.js':'text/javascript', '.json':'application/json',
  '.svg':'image/svg+xml', '.webmanifest':'application/manifest+json', '.md':'text/markdown' };
const port = Number(process.argv[2] || process.env.PORT || 8765);
const server = http.createServer(async (req, res) => {
  let path = decodeURIComponent(new URL(req.url, 'http://localhost').pathname);
  if (path === '/') path = '/index.html';
  const file = normalize(join(root, path));
  if (!file.startsWith(root) || /vault|cred|secret|token|password|\.env/i.test(file)) {
    res.writeHead(403); return res.end('refused');
  }
  try {
    const body = await readFile(file);
    res.writeHead(200, { 'content-type': types[extname(file)] || 'application/octet-stream',
      'cache-control': 'no-cache' });
    res.end(body);
  } catch { res.writeHead(404); res.end('not in recorded package'); }
});
server.listen(port, '127.0.0.1', () =>
  console.log(`OC edge box on http://localhost:${server.address().port} (localhost, service worker allowed; Ctrl-C to stop)`));
