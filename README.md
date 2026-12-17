# Leonfit in Jekyllrb

## Docker

https://hub.docker.com/r/emj365/leonfit

### Docker Sync

https://github.com/EugenMayer/docker-sync/

### Run

```bash
docker-sync start
docker-compose up serve
```

### Build for Cloudflare

With Docker running and the original `new_leonfit:latest` image available locally,
build the current sources in its existing environment and export the complete site:

```bash
./scripts/build-dist.sh
git add -A dist
git commit -m "Update built website"
git push
```

The script replaces `dist` only after the build and basic checks succeed. Commit
source changes along with the generated files. In Cloudflare Workers Builds,
select the branch you push, leave the build command empty, and use
`npx wrangler deploy` as the deploy command. `wrangler.jsonc` points to `dist`.
Set the Cloudflare build environment variable `SKIP_DEPENDENCY_INSTALL=1` so it
does not try to install this legacy project's dependencies.
The original Dockerfile cannot currently build from scratch because its Debian
Stretch package sources are no longer available. The export therefore depends
on the locally preserved image; keep a backup of it. Its installed dependencies
are reused, so changes to Gemfile, package.json, or bower.json require a separate
update to the build environment.

## Converting Videos

```bash
for f in 000*.MTS; HandBrakeCLI -i $f -o $f.mp4 -Z 'Legacy/iPhone & iPod touch';
```
