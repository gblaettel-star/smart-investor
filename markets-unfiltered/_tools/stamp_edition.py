"""Run once before publishing each Markets Unfiltered update. Uses UTC."""
from pathlib import Path
from datetime import datetime, timezone
import re
path=Path(__file__).resolve().parents[1]/'index.html'
page=path.read_text(encoding='utf-8')
n=int(re.search(r'<meta name="guide-edition" content="(\d+)">',page)[1])
now=datetime.now(timezone.utc)
stamp=now.strftime('%d %B %Y · %H:%M UTC').lstrip('0')
iso=now.strftime('%Y-%m-%dT%H:%MZ')
def replace(pattern, value, count):
    global page
    page,hits=re.subn(pattern,lambda m:value,page)
    if hits!=count:
        raise ValueError(f'Check {pattern} before publishing, found {hits} instead of {count}')
replace(f'<meta name="guide-edition" content="{n}">',f'<meta name="guide-edition" content="{n+1}">',1)
replace(rf'Edition {n}\b',f'Edition {n+1}',4)
replace(r'<time class="revised" datetime="[^"]+">[^<]*</time>',f'<time class="revised" datetime="{iso}">{stamp}</time>',4)
path.write_text(page,encoding='utf-8')
print(f'Edition {n+1} · {stamp}')
