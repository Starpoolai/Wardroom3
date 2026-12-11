/**
 * Wardroom3 Relay Worker — Phase 3.6, the RELAY socket.
 *
 * WHAT IT IS
 * A tiny Cloudflare Worker (free tier: 100,000 requests/day) that fetches any
 * public page ON DEMAND and hands it to the Orbital Command page. The page is a
 * static site — the browser blocks it from reading arbitrary pages (CORS) — so
 * the Worker does the fetching on the page's behalf.
 *
 * HOW THE PAGE USES IT
 * The page POSTs { "url": "<public URL>" } and gets back JSON:
 *   { "ok": true, "title": "...", "extract": "...", "text": "...", "contentType": "..." }
 * For Wikipedia REST URLs it passes the title/extract through; for anything else
 * it returns the page text (first 8,000 chars). On failure:
 *   { "ok": false, "error": "..." }
 * A GET returns a small status page. If this Worker is not deployed, Relay
 * systems in the sim fall back to Direct / Robot — nothing breaks.
 *
 * DEPLOY (the user does this with his own Cloudflare account — Ace never deploys):
 *   Option A — Dashboard (easiest):
 *     1. Sign in at https://dash.cloudflare.com → Workers & Pages → Create → Worker.
 *     2. Name it `wardroom3-relay`.
 *     3. Delete the starter code, paste this whole file, Save and Deploy.
 *     4. Copy the Worker URL — it looks like
 *        https://wardroom3-relay.<your-subdomain>.workers.dev
 *     5. In Orbital Command, open any planet's WEB SCRAPER section and tap
 *        SET RELAY URL, then paste the Worker URL. Relay systems go live.
 *   Option B — Wrangler (terminal):
 *     1. `npm install -g wrangler && wrangler login`
 *     2. `wrangler init wardroom3-relay` (choose "Hello World" Worker), replace
 *        the generated src/index.js with this file, then `wrangler deploy`.
 *
 * SAFETY
 * - Only http/https URLs are fetched. Localhost and private-network addresses
 *   (10.x, 172.16–31.x, 192.168.x, 127.x) are refused, so the Worker cannot be
 *   used to probe private networks.
 * - Responses are capped (8,000 chars of text) so one big page cannot flood the sim.
 * - CORS is locked to the Wardroom3 GitHub Pages origin below. Change
 *   ALLOWED_ORIGIN if the site ever moves; do not open it to "*" — an open relay
 *   gets abused by strangers and burns the free-tier quota.
 * - No key, no secret, no credential lives in this file or in the page. The
 *   Worker URL itself is public configuration, not a secret.
 */

// Lock CORS to the live Wardroom3 site. Change this only if the site moves.
const ALLOWED_ORIGIN = 'https://starpoolai.github.io';
const MAX_TEXT = 8000;

function corsHeaders() {
  return {
    'Access-Control-Allow-Origin': ALLOWED_ORIGIN,
    'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type',
  };
}

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { ...corsHeaders(), 'Content-Type': 'application/json' },
  });
}

function isPublicUrl(u) {
  if (u.protocol !== 'http:' && u.protocol !== 'https:') return false;
  const host = u.hostname.toLowerCase();
  if (host === 'localhost' || host.endsWith('.localhost')) return false;
  // Private / link-local ranges.
  if (/^(10|127)\./.test(host)) return false;
  if (/^192\.168\./.test(host)) return false;
  if (/^172\.(1[6-9]|2[0-9]|3[0-1])\./.test(host)) return false;
  if (/^169\.254\./.test(host)) return false;
  if (host === '[::1]') return false;
  return true;
}

async function handleFetch(url) {
  let u;
  try {
    u = new URL(url);
  } catch {
    return json({ ok: false, error: 'not a URL' }, 400);
  }
  if (!isPublicUrl(u)) {
    return json({ ok: false, error: 'URL refused (not a public http/https address)' }, 400);
  }
  let r;
  try {
    r = await fetch(u.toString(), {
      headers: { 'User-Agent': 'Wardroom3-Relay/1.0 (Orbital Command web ingest)' },
    });
  } catch (e) {
    return json({ ok: false, error: 'fetch failed: ' + (e && e.message ? e.message : 'unknown') }, 502);
  }
  if (!r.ok) {
    return json({ ok: false, error: 'upstream HTTP ' + r.status }, 502);
  }
  const contentType = r.headers.get('content-type') || '';
  if (contentType.includes('application/json')) {
    const d = await r.json().catch(() => null);
    if (!d) return json({ ok: false, error: 'bad JSON upstream' }, 502);
    return json({
      ok: true,
      title: d.title || null,
      extract: d.extract || null,
      text: d.extract ? String(d.extract).slice(0, MAX_TEXT) : '',
      contentType,
    });
  }
  const text = await r.text();
  const clean = text.replace(/<script[\s\S]*?<\/script>/gi, ' ').replace(/<style[\s\S]*?<\/style>/gi, ' ');
  return json({ ok: true, title: null, extract: null, text: clean.slice(0, MAX_TEXT), contentType });
}

addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method === 'OPTIONS') {
    event.respondWith(new Response(null, { status: 204, headers: corsHeaders() }));
    return;
  }
  if (req.method === 'GET') {
    event.respondWith(json({
      ok: true,
      service: 'wardroom3-relay',
      socket: 'relay',
      usage: 'POST { "url": "<public URL>" }',
    }));
    return;
  }
  if (req.method !== 'POST') {
    event.respondWith(json({ ok: false, error: 'use POST { "url": ... }' }, 405));
    return;
  }
  event.respondWith(
    req.json()
      .then((body) => {
        if (!body || typeof body.url !== 'string' || !body.url) {
          return json({ ok: false, error: 'POST { "url": "<public URL>" }' }, 400);
        }
        return handleFetch(body.url);
      })
      .catch(() => json({ ok: false, error: 'bad JSON body' }, 400))
  );
});
