"""Offline research library builder. Run from repository root."""
import argparse
import json
import re
from datetime import date
from pathlib import Path

import yaml

SCHEMA = Path('schema')
VOC = json.loads((SCHEMA / 'vocabulary.json').read_text())
MIGRATION = json.loads((SCHEMA / 'migration.json').read_text())
MAP = MIGRATION['anchors']
COMPARE = {'payments-commerce': 'billing', 'agent-frameworks': 'agent-frameworks'}
INDEX = '[All topics](../README.md) · [Method](../methodology.md)'
MARK = r'<!-- view -->.*?<!-- end -->'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def valid_id(value):
    return re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*', value)


def validate(d):
    key = d['id']
    require(valid_id(key) and d['name'] and d['summary'], key)
    for field in ('categories', 'types'):
        require(d[field] and set(d[field]) <= set(VOC[field]), key + ': ' + field)
    require(d['self_hostable'] in VOC['self_hostable'], key)
    if d['last_reviewed'] is not None:
        require(date.fromisoformat(d['last_reviewed']).isoformat() == d['last_reviewed'], key)
    for field in ('licenses', 'sources'):
        require(d[field] or d.get('gap'), key + ': missing ' + field)
    for item in d['licenses']:
        require(item['scope'] and 'identifier' in item and item['verification'], key)
    for field in ('sources', 'use_cases'):
        ids = [item['id'] for item in d[field]]
        require(len(set(ids)) == len(ids) and all(map(valid_id, ids)), key + ': duplicate or bad ID')
    refs = set()
    for source in d['sources']:
        url = source.get('url')
        require(isinstance(url, str) and url.strip(),
                f"{key}: source {source['id']} requires a nonblank URL")
        refs.add(source['id'])
    require(d['use_cases'], key)
    for u in d['use_cases']:
        for field in ('research_status', 'braindrive_status'):
            require(u[field] in VOC[field], key + ': ' + field)
        require(u['reason'] and 'reconsider_when' in u, key)
        require(set(u['evidence']) <= refs, key + ': bad reference')
        if u['research_status'] not in ('unknown', 'identified') or u['braindrive_status'] == 'in-use':
            require(u['evidence'], key + ': evidence required')
        if u['research_status'] in ('validated', 'production-proven', 'prototyped'):
            require(u.get('report') in u['evidence'] and u['report'] != 'legacy'
                    and u.get('outcome'), key + ': missing execution evidence')
            if u['research_status'] != 'prototyped':
                require(u.get('criteria') and u['outcome'] == 'passed', key + ': missing proof')
            if u['research_status'] == 'production-proven':
                require(u.get('deployment'), key + ': missing deployment')


def view(path, content):
    original = path.read_text()
    require(len(re.findall(MARK, original, re.S)) == 1, str(path))
    return re.sub(MARK, lambda _: '<!-- view -->\n' + content + '\n<!-- end -->', original, flags=re.S)


def comparison(cat):
    if cat in COMPARE:
        return f'[Compare options](../comparisons/{COMPARE[cat]}.md)'
    return ''


def table(records, prefix=''):
    lines = ['| Technology | Type | Use case | Research | BrainDrive | Reviewed |',
             '|---|---|---|---|---|---|']
    for d in records:
        for u in d['use_cases']:
            cells = [f"[{d['name']}]({prefix}{d['path']})", ', '.join(d['types']), u['id'],
                     u['research_status'], u['braindrive_status'], d['last_reviewed'] or 'Unknown']
            lines.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join(lines)


def render():
    outputs, records = {}, {}
    for path in sorted(Path('technologies').glob('*.md')):
        if path.name == 'README.md':
            continue
        d = yaml.safe_load(path.read_text().split('---\n', 2)[1])
        validate(d)
        key = d['id']
        require(key == path.stem and key not in records, str(path))
        records[key] = d
        d['path'] = str(path)
        links = [f'[{c}](../categories/{c}.md)' for c in d['categories']]
        links += [comparison(c) for c in d['categories'] if c in COMPARE]
        lines = [' · '.join(links), d['summary'], table([d], '../')]
        for u in d['use_cases']:
            lines.append('**' + u['id'] + '** — ' + u['reason'])
            if u['reconsider_when']:
                lines.append('**Reconsideration** — ' + u['reconsider_when'])
        lines.append('Sources — ' + ' · '.join(f"[{s['id']}]({s['url']})" for s in d['sources']))
        lines.append(INDEX)
        outputs[path] = view(path, '\n\n'.join(lines))
    require(set(MAP.values()) <= records.keys(), 'Lost migration target')
    data = sorted(records.values(), key=lambda d: d['name'].lower())
    outputs[Path('generated/catalog.json')] = json.dumps(
        dict(version=1, records=data), indent=2, ensure_ascii=False, sort_keys=True)
    outputs[Path('catalog.md')] = f'# {len(data)} technologies and research groups\n\n[Browse by problem](README.md) · [Review queue](review.md) · [Status definitions](methodology.md)\n\nOne row per use case. Decisions describe the cited evidence as of its review.\n\n' + table(data)
    for cat in VOC['categories']:
        path = Path('categories', cat + '.md')
        subset = [d for d in data if cat in d['categories']]
        outputs[path] = view(path, '\n\n'.join(filter(None, [INDEX, comparison(cat),
            table(subset, '../') if subset else 'Open question. No candidates recorded yet.'])))
    legacy = []
    for heading, anchor in MIGRATION['headings'].items():
        legacy.append(heading)
        if anchor:
            d = records[MAP[anchor]]
            legacy.append(f"[Read the {d['name']} evaluation]({d['path']})")
        elif heading == '## Sources':
            legacy.append('[Original source register](migration.md)')
        else:
            legacy.append('[Browse by problem](README.md) · [Full catalog](catalog.md)')
    outputs[Path('standards-and-frameworks.md')] = '\n\n'.join(legacy)
    queue = ['# Evidence review queue', 'Start with [missing reports](migration.md). Run the dated audit for stale reviews.']
    for d in data:
        gaps = []
        if not d['last_reviewed']:
            gaps.append('review date')
        if any(x['verification'] != 'verified' for x in d['licenses']):
            gaps.append('license scope')
        for u in d['use_cases']:
            gaps += [u['id'] + ' ' + k.replace('_status', '') for k in ('research_status', 'braindrive_status') if u[k] == 'unknown']
        if gaps or d.get('gap'):
            queue.append(f"- [{d['name']}]({d['path']}) — " + ', '.join(gaps + [d.get('gap', '')]).rstrip(', '))
    outputs[Path('review.md')] = '\n'.join(queue)
    return {p: s.rstrip() + '\n' for p, s in outputs.items()}


def check_links():
    for path in Path('.').rglob('*.md'):
        for url in re.findall(r'\]\(([^)]*)\)', path.read_text()):
            require(url.strip(), f'{path}: blank link destination')
            if '://' in url or url.startswith('mailto:'):
                continue
            target, _, anchor = url.partition('#')
            dest = path.parent / target if target else path
            require(dest.exists(), f'{path}: {url}')
            if anchor:
                titles = re.findall('^#+ (.+)$', dest.read_text(), re.M)
                require(anchor in [re.sub(r'[^\w -]', '', t.lower()).replace(' ', '-') for t in titles], url)
    text = Path('standards-and-frameworks.md').read_text()
    for heading in MIGRATION['headings']:
        require(heading in text.splitlines(), heading)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['build', 'check', 'audit'])
    parser.add_argument('--as-of', type=date.fromisoformat, default=date.today())
    parser.add_argument('--days', type=int, default=180)
    args = parser.parse_args()
    out = render()
    if args.action == 'audit':
        for d in json.loads(out[Path('generated/catalog.json')])['records']:
            last = d['last_reviewed']
            if not last or (args.as_of - date.fromisoformat(last)).days >= args.days:
                print(d['id'], last or 'unknown')
        return
    for p, text in out.items():
        if args.action == 'build':
            p.write_text(text)
        else:
            require(p.read_text() == text, 'Stale output: ' + str(p))
    check_links()
    print(len(out), 'outputs checked')


if __name__ == '__main__':
    main()
