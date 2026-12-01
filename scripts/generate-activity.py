"""Build profile statistics from public GitHub API data; no private activity claims."""
import json
from profile_typography import outline_svg
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

USER = 'sertanozcnn'
OUT = Path('dist')
OUT.mkdir(exist_ok=True)

def get(path):
    request = Request('https://api.github.com/' + path, headers={'User-Agent': 'sertanozcnn-profile', 'Accept': 'application/vnd.github+json'})
    with urlopen(request, timeout=30) as response:
        return json.load(response)

user = get('users/' + USER)
repos = []
page = 1
while True:
    batch = get(f'users/{USER}/repos?type=owner&per_page=100&page={page}')
    repos.extend(batch)
    if len(batch) < 100:
        break
    page += 1
values = [(user['public_repos'], 'PUBLIC REPOS'), (user['followers'], 'FOLLOWERS'), (sum(r['stargazers_count'] for r in repos if not r['fork']), 'REPO STARS')]
date = datetime.now(timezone.utc).strftime('%d %b %Y · UTC')
for mobile in (False, True):
    width, height = (480, 310) if mobile else (960, 180)
    body = ''
    for i, (value, label) in enumerate(values):
        x, y = (30, 85 + i * 76) if mobile else (42 + i * 310, 84)
        body += f'<text x="{x}" y="{y}" fill="#f4f0e9" font-size="42" font-weight="600">{value}</text>'
        body += f'<text x="{x+110 if mobile else x}" y="{y-8 if mobile else y+35}" fill="#b7bfcd" font-size="12" letter-spacing="1.5">{label}</text>'
    body += f'<text x="30" y="{height-17}" fill="#b7bfcd" font-size="11">PUBLIC GITHUB DATA · {date}</text>'
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title"><title id="title">Public GitHub statistics for Sertan Özcan, updated {date}</title><rect width="{width}" height="{height}" rx="24" fill="#1b202a"/><g font-family="Segoe UI,Arial,sans-serif">{body}</g></svg>'
    (OUT / ('activity-mobile.svg' if mobile else 'activity.svg')).write_text(outline_svg(svg))
print('Generated public GitHub statistics.')
