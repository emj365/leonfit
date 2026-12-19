#!/usr/bin/env python3
"""Copy the built site and adapt root URLs for a GitHub Pages project site."""
import argparse
from pathlib import Path
import re
import shutil

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--dist', type=Path, default=Path('dist'))
parser.add_argument('--output', type=Path, required=True)
parser.add_argument('--base-path', default='/leonfit/')
args = parser.parse_args()
base = '/' + args.base_path.strip('/') + '/'
if not (args.dist / 'index.html').is_file():
    parser.error('Build dist before preparing GitHub Pages')
if args.output.exists():
    parser.error('Output must be a new directory')
shutil.copytree(args.dist, args.output)
# Match quoted and unquoted HTML attributes, including the minified build output.
attribute = re.compile(r'''(\b(?:href|src|action|poster)\s*=\s*["']?)/(?!/)''', re.I)
css_url = re.compile(r'''(url\(\s*["']?)/(?!/)''', re.I)
for path in args.output.rglob('*'):
    if path.suffix.lower() in ('.html', '.css'):
        content = path.read_text()
        if path.suffix.lower() == '.html':
            content = attribute.sub(lambda match: match[1] + base, content)
        content = css_url.sub(lambda match: match[1] + base, content)
        path.write_text(content)
# Do not bind the production domain or ship Cloudflare-only routing rules.
for name in ('CNAME', '_redirects', '_headers'):
    (args.output / name).unlink(missing_ok=True)
(args.output / '.nojekyll').touch()
print('Prepared GitHub Pages site at', args.output)
