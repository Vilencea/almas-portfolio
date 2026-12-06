"""Render ordinary UTF-8 pages. Run from any directory with Python 3."""
import json
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parents[1]
FILES = {'ru': 'index.html', 'kk': 'kk.html', 'en': 'en.html', 'ja': 'ja.html'}
LABELS = {'kk': ('ҚАЗ', 'Қазақша'), 'ru': ('РУС', 'Русский'), 'en': ('EN', 'English'), 'ja': ('日本語', '日本語')}
SECTIONS = ('education', 'project', 'interests')
content = json.loads((ROOT / 'src/content.json').read_text(encoding='utf-8'))
template = Template((ROOT / 'src/page.html').read_text(encoding='utf-8'))
for lang, data in content.items():
    page = {key: escape(value) for key, value in data.items() if isinstance(value, str)}
    page['lang'] = lang
    page['navlinks'] = ' '.join(f'<a href="#{section}">{escape(title)}</a>' for section, title in zip(SECTIONS, data['nav'], strict=True))
    page['alternates'] = '\n  '.join(f'<link rel="alternate" hreflang="{key}" href="{name}">' for key, name in FILES.items())
    language_links = []
    for key, (short, full) in LABELS.items():
        current = ' aria-current="page"' if key == lang else ''
        language_links.append(f'<a lang="{key}" hreflang="{key}" href="{FILES[key]}" aria-label="{full}"{current}>{short}</a>')
    page['languages'] = ' '.join(language_links)
    page['projectItemsHtml'] = ''.join(f'<div><dt>{escape(title)}</dt><dd>{escape(body)}</dd></div>' for title, body in data['projectItems'])
    page['educationDetails'] = ''.join(f'<p>{escape(item)}</p>' for item in data.get('educationDetails', []))
    page['contribution'] = ''.join(f'<p>{escape(item)}</p>' for item in data.get('contribution', []))
    page['futureSection'] = f'<section id="future" class="wrap ruled"><h2>{page["next"]}</h2><p class="opening">{page["future"]}</p></section>' if page['future'] else ''
    contact = data.get('publicContact')
    page['contactBlock'] = f'<h2>{page["contact"]}</h2><p><a href="{escape(contact["url"])}">{escape(contact["label"])}</a></p>' if contact else ''
    (ROOT / 'site' / FILES[lang]).write_text(template.substitute(page), encoding='utf-8')
