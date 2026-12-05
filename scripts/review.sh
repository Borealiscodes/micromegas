#!/usr/bin/env bash

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

{
cat <<'HTML'
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Micromegas — Candidate Review</title>
<style>
body {
    background: #111;
    color: #ccc;
    font: 14px system-ui, sans-serif;
    margin: 24px;
}
h1 { font-weight: 400; }
.gallery {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 20px;
}
figure { margin: 0; }
img { width: 100%; display: block; }
figcaption { padding: 10px 0; }
</style>
</head>
<body>
<h1>Micromegas — Candidate Review</h1>
<div class="gallery">
HTML

while IFS= read -r -d '' image; do
    printf '<figure><a href="%s"><img src="%s" loading="lazy"></a><figcaption>%s</figcaption></figure>\n' \
        "$image" "$image" "$image"
done < <(find images/candidates -type f -name '*.png' -print0 | sort -z)

printf '</div></body></html>\n'
} > review.html

echo "Generated review.html"
