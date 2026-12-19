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
repository is `emj365/leonfit`. Push source changes to `master`: GitHub Actions
builds the site with Docker and commits only `dist` and `wrangler.jsonc` to the
delivery branch `codex/cloudflare-dist`. Cloudflare deploys that branch. Check
both GitHub Actions and Cloudflare's build status to confirm the update is live.

`dist` is generated and ignored on `master`. For a local build, start Docker
Desktop and run:

```bash
./scripts/build-dist.sh
```

The script replaces `dist` only after the build and basic checks succeed. To
publish, commit the source changes and push `master`:

```bash
git status
git add -A
git commit -m "Update website"
git push origin master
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

The original `Dockerfile` is retained for reference. The current GitHub Actions
workflow uses `Dockerfile.dist` through `scripts/build-dist.sh`.

#### GitHub Pages backup

The same Actions build uploads `dist` directly to GitHub Pages using the official
Pages artifact/deploy actions. No separate Pages delivery branch or URL rewriting
is required. The backup is https://backup.shanghai-personaltraining.com/.

In **Settings → Pages → Build and deployment**, set **Source → GitHub Actions**
and **Custom domain → backup.shanghai-personaltraining.com**. In Cloudflare DNS,
add a **DNS only** CNAME `backup` pointing to `emj365.github.io`. Once GitHub has
issued the certificate, enable **Enforce HTTPS**. The main website stays on
Cloudflare. GitHub Actions deployments ignore the build's legacy `CNAME` file;
the custom domain is managed in Pages settings. External videos keep using the
existing CDN, so this backup also depends on that video service.

## Converting Videos

```bash
for f in 000*.MTS; HandBrakeCLI -i $f -o $f.mp4 -Z 'Legacy/iPhone & iPod touch';
```

### 微信小程序

原生小程序在 [miniprogram](miniprogram/) 目录，导入微信开发者工具即可预览。网站构建会从同一份网站内容生成小程序数据，并随网站一起发布；小程序同时包含离线内容快照。首次导入、域名配置和更新随包快照的步骤见 [小程序说明](miniprogram/README.md)。
