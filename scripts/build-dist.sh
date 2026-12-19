#!/usr/bin/env bash
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
cd "$root"

work_dir=$(mktemp -d "$root/.dist-build.XXXXXX")
cleanup() {
  rm -rf "$work_dir"
}
trap cleanup EXIT

docker build -f Dockerfile.dist --target dist --output "type=local,dest=$work_dir/dist" .
test -s "$work_dir/dist/index.html"
test -s "$work_dir/dist/404.html"
printf '/ /index.html 200\n' > "$work_dir/dist/_redirects"
python3 "$root/scripts/generate-miniprogram-content.py" --dist "$work_dir/dist"

if [[ -e dist ]]; then
  mv dist "$work_dir/previous-dist"
fi
if ! mv "$work_dir/dist" dist; then
  if [[ -e "$work_dir/previous-dist" ]]; then
    mv "$work_dir/previous-dist" dist
  fi
  exit 1
fi
printf 'Built site exported to %s/dist\n' "$root"
