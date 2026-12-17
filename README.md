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

The live site is a Cloudflare Worker serving static files from `dist`. Its Git
repository is `emj365/leonfit`, and its production branch is
`codex/cloudflare-dist`. A push to that branch triggers Cloudflare to deploy the
committed files; Cloudflare does not build the site from source.

To update the site, start Docker Desktop and build the current sources:

```bash
./scripts/build-dist.sh
```

The script replaces `dist` only after the build and basic checks succeed. Review
the result and `git status`, then commit the changed source files **and** the
generated `dist` files on `codex/cloudflare-dist`. Push that branch and check the
Cloudflare build/deployment status before assuming the update is live:

```bash
git status
git add -A
git commit -m "Update website"
git push origin codex/cloudflare-dist
```

`git add -A` stages all changes in the repository, so review `git status` first.

#### Cloudflare configuration

In **Workers & Pages → leonfit → Settings → Builds**, the production settings are:

| Setting | Value |
| --- | --- |
| Git repository | `emj365/leonfit` |
| Production branch | `codex/cloudflare-dist` |
| Build command | Empty |
| Deploy command | `npx wrangler deploy` |
| Root directory | `/` |
| Build variable | `SKIP_DEPENDENCY_INSTALL=1` |

Builds must be enabled. The variable skips automatic installation of the legacy
project's dependencies. [wrangler.jsonc](wrangler.jsonc) selects `dist` as the
static asset directory and defines the routes for the apex and `www` domains.
The video files remain on the existing CDN; their HTTPS access also depends on
the Cloudflare DNS/proxy configuration for the video hostname.

#### Build environment

`Dockerfile.dist` builds independently of `new_leonfit:latest`, using the
legacy Ruby, Node, Grunt, and Bower toolchain. It does not run the original
Dockerfile's obsolete Debian package installation. The build uses x86-64 and
may need emulation on Apple Silicon. An initial build downloads dependencies.
Ruby dependencies are locked in `Gemfile.lock`; npm and Bower dependency
versions are not fully locked, so future upstream changes can affect builds.

The original local image is backed up as `new_leonfit-backup.tar` (excluded from
Git). Store a copy elsewhere for safekeeping. Restore it with:

```bash
docker load -i new_leonfit-backup.tar
```

The original `Dockerfile` and GitHub Actions workflow are retained, but the
current production deployment does not rely on them.

## Converting Videos

```bash
for f in 000*.MTS; HandBrakeCLI -i $f -o $f.mp4 -Z 'Legacy/iPhone & iPod touch';
```
