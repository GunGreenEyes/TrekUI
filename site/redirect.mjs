// Builds the forwarding site that github.com/GunGreenEyes/TrekUI (the mirror) publishes to GitHub Pages:
// every page of gungreeneyes.github.io/TrekUI/ sends the reader to the same page on the project's home,
// mindattic.github.io/TrekUI/. privacy.html and index.html are real files (they forward without JavaScript);
// 404.html catches every other address and forwards it with its path, query and anchor.
//   node site/redirect.mjs        -> site/_out/
import { mkdirSync, writeFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const HOME = "https://mindattic.github.io/TrekUI/";
const OUT = join(dirname(fileURLToPath(import.meta.url)), "_out");

/** One forwarding page for `path` (relative to the site root). */
function page(path, script) {
  const target = HOME + path;
  return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>TrekUI has moved</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="${target}">
${script ? "" : `<meta http-equiv="refresh" content="0; url=${target}">`}
${script ? `<script>
  // Same page on the new home: strip the old /TrekUI/ prefix, keep the query and the anchor.
  var rest = location.pathname.replace(/^\/TrekUI\/?/, "");
  location.replace("${HOME}" + rest + location.search + location.hash);
</script>` : ""}
</head>
<body>
<p>TrekUI has moved to <a href="${target}">${target}</a>.</p>
</body>
</html>
`;
}

mkdirSync(OUT, { recursive: true });
writeFileSync(join(OUT, "index.html"), page("", false));
writeFileSync(join(OUT, "privacy.html"), page("privacy.html", false));
writeFileSync(join(OUT, "404.html"), page("", true));
console.log("forwarding site written to", OUT);
