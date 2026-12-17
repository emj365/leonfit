#!/usr/bin/env bash
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
cd "$root"

work_dir=$(mktemp -d "$root/.dist-build.XXXXXX")
container_id=
cleanup() {
  if [[ -n "$container_id" ]]; then
    docker rm -f "$container_id" >/dev/null 2>&1 || true
  fi
  rm -rf "$work_dir"
}
trap cleanup EXIT

docker build -f Dockerfile.dist -t leonfit-build .
container_id=$(docker create leonfit-build)
mkdir "$work_dir/dist"
docker cp "$container_id:/usr/src/jekyllrb/dist/." "$work_dir/dist/"
test -s "$work_dir/dist/index.html"
test -s "$work_dir/dist/404.html"
printf '/ /index.html 200\n' > "$work_dir/dist/_redirects"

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
