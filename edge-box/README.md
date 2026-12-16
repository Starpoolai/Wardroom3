# OC edge box (Dec 15, 2026)

A runnable local package, not bought hardware. Any computer with Node is
the edge box; the phone is the edge device in your pocket.

```sh
node edge-box/build-package.mjs          # dist/ + SHA256SUMS
node edge-box/verify.mjs edge-box/dist   # every SHA256 must match
node edge-box/serve.mjs                  # http://localhost:8765
```

Localhost (or HTTPS) is what lets the PWA service worker cache the page,
pipelines, edge-run and recorded factory state for no-internet use.
`file://` runs the page without the service worker.

What runs offline: tiny distilled trees, planet skill chips, offline RAG
(cited chunks), in-page peer mesh, filter/tracking/mini planets/Tiny
Brains from recorded state, bounded catch-up. The browser brain is an
opt-in seam only — no heavy model bundled or downloaded; fallback trees
answer. No secrets or client private data in the package, Orbitals never
dollars, 0 sales, human rehearsal and owner gates stand.
