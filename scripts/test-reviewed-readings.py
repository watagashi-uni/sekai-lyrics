"""Regression checks for reviewed song readings and regeneration precedence.

Run: uv run --no-project --with Janome==0.5.0 python scripts/test-reviewed-readings.py
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text())


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, separators=(',', ':')))


short = read(ROOT / 'lyrics/0131/lyrics.json')
full = read(ROOT / 'lyrics/0388/lyrics.json')
assert short['credits']['translation'] == '雪莹ちゃん'
assert full['credits']['translation'] == '2884omgpy'

# Preserve the historical line-only review independently of the live vocal timing.
history = read(ROOT / 'reports/archive/gekishou-source-review.json')
original_short = history['songs']['131']['groups']
original_full = history['songs']['388']['groups']
assert original_short[0]['start'] == 38.46
assert original_short[-1]['end'] == 156.46
assert original_full[1]['end'] == 66.06 and original_full[2]['start'] == 75.76
assert original_full[6]['end'] == 123.86 and original_full[7]['start'] == 177.66
assert len(original_short) == len(short['lines']) == 23
assert len(original_full) == len(full['wordLines']) == 30
assert not full.get('lineTimings')


def same_recording(s, f):
    for key in ('start', 'end'):
        assert round(f[key] * 1000) - round(s[key] * 1000) == 139200


for s, f in zip(original_short, original_full[7:]):
    same_recording(s, f)
for s, f in zip(short['lines'], full['wordLines'][7:]):
    assert s['text'] == f['text']
    same_recording(s, f)
    assert len(s['words']) == len(f['words']) > 0
    for a, b in zip(s['words'], f['words']):
        assert (a['from'], a['to']) == (b['from'], b['to'])
        same_recording(a, b)

assert short['lines'][0]['start'] == 38.64
assert short['lines'][-1]['end'] == 154.25
assert full['wordLines'][2]['start'] == 75.865
assert full['wordLines'][7]['start'] == 177.84
for mid, rows in [('0131', short['lines']), ('0388', full['wordLines'])]:
    bilingual = read(ROOT / 'lyrics' / mid / 'game.bilingual.json')['lines']
    assert len(bilingual) == len(rows)
    for row, displayed in zip(rows, bilingual):
        assert row['start'] == row['words'][0]['start'] == displayed['start']
        assert row['end'] == row['words'][-1]['end'] == displayed['end']
        assert row['words'] == displayed['words']
    sources = read(ROOT / 'lyrics' / mid / 'sources.json')['sources']
    retired = [s for s in sources if str(s.get('recordId')) == '1162274']
    assert retired and all(s['usage'].startswith('历史') for s in retired)

for key in ('lrc', 'translationLrc'):
    clear = re.findall(r'^\[(\d+):(\d+)\.(\d{3})\]$', full[key], flags=re.MULTILINE)
    clear_ms = [int(m) * 60000 + int(s) * 1000 + int(ms) for m, s, ms in clear]
    assert clear_ms == [65785, 123900, 293450]
    assert clear_ms == [round(full['wordLines'][j]['end'] * 1000) for j in (1, 6, 29)]

with tempfile.TemporaryDirectory(prefix='reviewed-readings-') as directory:
    fixture = Path(directory)
    (fixture / 'scripts').mkdir()
    for name in ['add-furigana.mjs', 'add-romaji.py', 'merge_common.py']:
        shutil.copy2(ROOT / 'scripts' / name, fixture / 'scripts' / name)
    # A romaji-only review must leave both stored readings intact across a minute boundary.
    sample = fixture / 'lyrics' / '0000'
    sample.mkdir(parents=True)
    ruby = [
        {'cueStart': t, 'text': '今', 'ruby': [{'from': 0, 'to': 1, 'reading': reading}]}
        for t, reading in [(114.23, 'いま'), (114.231, 'こん')]
    ]
    mountain = {'from': 0, 'to': 1, 'reading': 'やま'}
    river = {'from': 1, 'to': 2, 'reading': 'かわ'}
    write(sample / 'lyrics.json', {
        'musicId': 0, 'format': 'lrc', 'duration': 120,
        'lrc': '[01:54.230]今\n[01:54.231]今\n[01:56.204]山川\n',
        'rubyLines': ruby + [
            {'cueStart': 116.204, 'text': '山川', 'ruby': [mountain]},
            {'cueStart': 116.20400000000001, 'text': '山川', 'ruby': [river]},
        ],
    })
    write(sample / 'game.bilingual.json', {'lines': []})
    write(sample / 'readings.reviewed.json', {'lines': [{'text': '今', 'romaji': 'ima'}]})
    subprocess.run(['node', str(fixture / 'scripts/add-furigana.mjs'), '--only', '0'], check=True)
    generated = read(sample / 'lyrics.json')['rubyLines']
    assert generated[:2] == ruby
    assert len(generated) == 3 and generated[2]['ruby'] == [mountain, river]
    shutil.rmtree(sample)
    expected = {}
    for mid in ['0131', '0388']:
        folder = fixture / 'lyrics' / mid
        shutil.copytree(ROOT / 'lyrics' / mid, folder)
        expected[mid] = read(folder / 'lyrics.json')
        reviewed = read(folder / 'readings.reviewed.json')['lines']
        assert len({r['text'] for r in reviewed}) == len(reviewed)
        # Simulate a stale human import which disagrees with reviewed readings.
        human_path = folder / 'romaji.sekaipedia.json'
        human = read(human_path)
        human['lines'].extend({'text': r['text'], 'romaji': 'stale source'} for r in reviewed if r.get('romaji'))
        write(human_path, human)
        data = read(folder / 'lyrics.json')
        for line in data.get('lines', data.get('rubyLines', [])):
            line['ruby'] = [{'from': 0, 'to': 1, 'reading': 'incorrect'}]
        for line in data.get('lines', data.get('romajiLines', [])):
            line['romaji'] = 'incorrect'
        write(folder / 'lyrics.json', data)
        canonical = folder / 'game.bilingual.json'
        if canonical.exists():
            data = read(canonical)
            for line in data['lines']:
                for segment in line['segments']:
                    segment['ruby'] = [{'text': segment['text'], 'reading': 'incorrect'}]
            write(canonical, data)
    for _ in range(2):
        subprocess.run(['node', str(fixture / 'scripts/add-furigana.mjs')], check=True)
        subprocess.run([sys.executable, str(fixture / 'scripts/add-romaji.py')], check=True)
        for mid, data in expected.items():
            assert read(fixture / 'lyrics' / mid / 'lyrics.json') == data, mid
print('Reviewed readings: stale imports overridden, reruns stable, both audio timelines and gaps checked.')
