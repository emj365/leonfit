#!/usr/bin/env python3
"""Refresh video covers from the existing CDN (requires ffmpeg; not run by CI)."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parent.parent
output = root / 'app/img/video-posters'
output.mkdir(parents=True, exist_ok=True)
names = re.findall(r'^  - (.+\.mp4)$', (root / 'app/videos.md').read_text(), re.M)
def generate(name):
    target = output / (name + '.jpg')
    if target.is_file():
        return
    temporary = target.with_suffix('.tmp.jpg')
    try:
        subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error',
                        '-rw_timeout', '15000000', '-ss', '1', '-i',
                        'https://static.shanghai-personaltraining.com/' + name,
                        '-frames:v', '1', '-vf', 'scale=640:-2', '-q:v', '4', str(temporary)],
                       check=True, timeout=90)
        temporary.replace(target)
        print('Created', target.name, flush=True)
    finally:
        temporary.unlink(missing_ok=True)
with ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(generate, names))
