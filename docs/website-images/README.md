# Website images

The art of the TrekUI website and its screenshot gallery, moved here from the separate
`TrekUI-Website-Images` folder (December 2026).

- `devices/<device>-api<N>/`: emulator screenshots from the instrumented scenarios, as WebP (what the site
  shows) with a PNG beside each one.
- `store/`: store and promotional art.
- `index.json`: the gallery index the site reads.

The same files are hosted at `https://mindattic.com/gungreeneyes/trekui/gfx/`, which `site/build.mjs` links
to by default. CI checkouts skip this folder (it is about 650 MB); see the `sparse-checkout` lines in
`.github/workflows/`.
