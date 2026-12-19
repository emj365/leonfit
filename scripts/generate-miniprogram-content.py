#!/usr/bin/env python3
"""Generate native mini-program content from the same rendered site deployed to Cloudflare."""
import argparse
import json
import re
import shutil
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://www.shanghai-personaltraining.com/'
PAGES = ['index', 'gallery', 'trainer', 'contact', 'location', 'rate', 'product',
         'personal-training', 'in-home-training', 'weight-training', 'kickboxing',
         'brazilian-jiu-jitsu', 'wedding-shape-up', 'tai-chi', 'kungfu', 'kids-fitness']

class ContentParser(HTMLParser):
    def __init__(self, dist):
        super().__init__(convert_charrefs=True)
        self.dist, self.depth, self.skip = dist, 0, 0
        self.tag, self.parts, self.blocks, self.images, self.title = None, [], [], [], ''
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if not self.depth:
            if tag == 'div' and 'content' in a.get('class', '').split(): self.depth = 1
            return
        if tag == 'div': self.depth += 1
        if tag in ('style', 'script'): self.skip += 1
        if self.skip: return
        if tag == 'img':
            src = a.get('src', '').split('?', 1)[0].lstrip('/')
            if src.startswith('img/'):
                if not (self.dist / src).is_file(): raise ValueError('Missing image: ' + src)
                url = SITE + src
                self.images.append(url)
                self.blocks.append({'type': 'image', 'url': url})
        if tag in ('p', 'h2', 'h3', 'h4', 'h5', 'li', 'tr') and self.tag is None:
            self.tag, self.parts = tag, []
        elif self.tag == 'tr' and tag in ('td', 'th') and self.parts:
            self.parts.append('  |  ')
        elif tag == 'br' and self.tag:
            self.parts.append('\n')
    def handle_endtag(self, tag):
        if not self.depth: return
        if tag in ('style', 'script') and self.skip: self.skip -= 1
        elif not self.skip and self.tag == tag:
            text = re.sub(r'[ \t\r\f\v]+', ' ', ''.join(self.parts)).strip()
            text = re.sub(r'\s*\n\s*', '\n', text)
            if text:
                if tag == 'h2' and not self.title: self.title = text
                else: self.blocks.append({'type': 'heading' if tag.startswith('h') else 'bullet' if tag == 'li' else 'text', 'text': text})
            self.tag, self.parts = None, []
        if tag == 'div': self.depth -= 1
    def handle_data(self, data):
        if self.depth and not self.skip and self.tag: self.parts.append(data)

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--dist', required=True, type=Path)
    p.add_argument('--bundle', type=Path, help='also refresh the mini-program offline snapshot and packaged artwork')
    args = p.parse_args()
    pages = {}
    for slug in PAGES:
        parser = ContentParser(args.dist)
        parser.feed((args.dist / (slug + '.html')).read_text(encoding='utf-8'))
        if not parser.title: raise ValueError('Cannot find page content: ' + slug)
        pages[slug] = {'title': parser.title, 'blocks': [] if slug == 'gallery' else parser.blocks, 'images': parser.images}
    source = (ROOT / 'app/videos.md').read_text(encoding='utf-8')
    front = source.split('---', 2)[1]
    names = re.findall(r'^\s+-\s+([^\s]+\.mp4)\s*$', front, re.M | re.I)
    if not names: raise ValueError('No video files found')
    contact = (ROOT / 'app/_includes/footer.html').read_text(encoding='utf-8')
    phone = re.search(r'Moblie:\s*([^<\s]+)', contact).group(1)
    email = re.search(r'E-Mail:\s*([^<\s]+)', contact).group(1)
    wechat = re.search(r'Wechat:\s*([^<\s]+)', contact).group(1)
    address = re.search(r'Address:\s*(.*?)<br', contact, re.S).group(1)
    icp = re.search(r'沪ICP备\d+号', contact).group(0)
    data = {'version': 1, 'pages': pages, 'videos': [{'name': name, 'url': 'https://static.shanghai-personaltraining.com/' + name} for name in names],
            'contact': {'phone': phone, 'email': email, 'wechat': wechat, 'address': ' '.join(address.split()), 'icp': icp}}
    content = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    target = args.dist / 'miniprogram-data/content-v1.json'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content + '\n', encoding='utf-8')
    if args.bundle:
        args.bundle.parent.mkdir(parents=True, exist_ok=True)
        args.bundle.write_text('module.exports = ' + content + ';\n', encoding='utf-8')
        assets = args.bundle.parent.parent / 'assets'
        assets.mkdir(exist_ok=True)
        for name in ('poster.jpg', 'leon.jpg'):
            shutil.copyfile(ROOT / 'app/img' / name, assets / name)
    print('Generated mini-program content: %s pages, %s gallery photos, %s videos' % (len(pages), len(pages['gallery']['images']), len(names)))

if __name__ == '__main__': main()
