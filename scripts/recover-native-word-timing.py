"""Project archived game-clock native timing onto the current display rows.

Run with a compact capture of the archive. The default run writes a review JSON
to the supplied path only. --write also updates the affected lyric assets.
"""
import argparse
import collections
import functools
import hashlib
import itertools
import json
import math
import re
import statistics
import unicodedata
from pathlib import Path

from merge_common import rows as playback_rows

ROOT = Path(__file__).resolve().parents[1]
LRC = re.compile(r'\[(\d+):(\d+(?:\.\d+)?)\]')
INLINE = re.compile(r'<\d+:\d+(?:\.\d+)?>')
BRACKETS = re.compile(r'\([^()（）]*\)|（[^()（）]*）|\[[^\[\]［］]*\]|［[^\[\]［］]*］|【[^【】]*】|〈[^〈〉]*〉')
LEADING_CALLOUT = re.compile(r'^(?:あ[あー]+|お[おー]+|[ao]h+)[!！,、]?\s+', re.IGNORECASE)
PROVIDERS = {
    'qqmusic': ('QQ音乐', 'qrc'),
    'kugou': ('酷狗音乐', 'krc'),
    'netease': ('网易云音乐', 'yrc'),
    'lrclib': ('LRCLIB', 'enhanced_lrc'),
}
# Prior decisions and unresolved whole-song/recording checks.
HOLD = {
    1, 44, 47, 114, 131, 214, 245, 251, 255, 256, 261, 284, 303, 307, 342,
    388, 390, 392, 420, 456, 542, 547, 552, 624, 645, 666, 737, 766, 792, 796, 802,
}
HOLD_ROWS = {268: {37}}
INCOMPATIBLE_QRC = {
    57: {'279411354': '虚拟歌手原版与当前 MORE MORE JUMP！演唱录音不同。'},
    186: {
        '404689774': '原生逐字来自现场版，缺少与当前游戏录音一致的片段证据。',
        '422537412': '原生逐字来自マジカルミライ现场版，缺少与当前游戏录音一致的片段证据。',
    },
    497: {'496733667': '初音ミク版本与当前 Vivid BAD SQUAD 演唱录音不同。'},
}


def read(path):
    return json.loads(path.read_text())


def encoded(data, compact=False):
    options = {'separators': (',', ':')} if compact else {'indent': 2}
    return json.dumps(data, ensure_ascii=False, **options) + '\n'


@functools.lru_cache(maxsize=32768)
def spelling(text, skip=()):
    """Keep the source's spelling while mapping normalized letters to UTF-16."""
    offsets = [0]
    for char in text:
        offsets.append(offsets[-1] + (2 if ord(char) > 0xffff else 1))
    letters = []
    spans = []
    for match in re.finditer(r'.[\u0300-\u036f\u3099\u309aﾞﾟ]*', text, re.DOTALL):
        left, right = match.span()
        if any(a <= left < b for a, b in skip):
            continue
        for char in unicodedata.normalize('NFKC', match[0]).casefold():
            if char.isalnum():
                letters.append(char)
                spans.append((offsets[left], offsets[right]))
    return ''.join(letters), spans


def source_key(row):
    return row['provider'], str(row['record_id'])


def usable_word(word):
    return (
        isinstance(word.get('text'), str)
        and isinstance(word.get('start'), (int, float))
        and isinstance(word.get('end'), (int, float))
        and math.isfinite(word['start']) and math.isfinite(word['end'])
        and 0 <= word['start'] <= word['end']
        and word.get('source_start_ms') is not None
        and (word.get('source_end_ms') is not None or word.get('source_end_bound_ms') is not None)
    )


def source_forms(group):
    body = ''
    spans = []
    for row in group:
        for word in row['words']:
            norm = spelling(word.get('text', ''))[0]
            if norm and usable_word(word):
                spans.append((len(body), len(body) + len(norm), row, word))
            body += norm
    return body, spans


def source_groups(rows):
    for index, row in enumerate(rows):
        group = [row]
        yield group
        for other in rows[index + 1:index + 4]:
            previous = group[-1]
            if (
                source_key(row) != source_key(other)
                or row.get('anchoredClock') != other.get('anchoredClock')
                or not -.08 <= other['start'] - previous['end'] <= 1.2
            ):
                break
            group.append(other)
            yield group[:]


def matches(text, source, source_spans, group, references):
    variants = [((), 'letters')]
    brackets = tuple(match.span() for match in BRACKETS.finditer(text))
    if brackets:
        variants.append((brackets, 'brackets'))
        variants.extend(((span,), 'brackets') for span in brackets if len(brackets) > 1)
    callout = LEADING_CALLOUT.match(text)
    if callout and len(group) == 1 and spelling(text, (callout.span(),))[0] == source:
        variants.append(((callout.span(),), 'leading_callout'))
    clipped = any(
        row.get('boundary_clipped') or row.get('clipped') or row.get('clipped_start') or row.get('clipped_end')
        for row in group
    )
    for omitted, basis in variants:
        target, offsets = spelling(text, omitted)
        if not target:
            continue
        at = source.find(target)
        while at != -1:
            yield offsets, at, len(target), 0, basis
            at = source.find(target, at + 1)
        # Keep the actual retained part at an edit. A unique consecutive source
        # fragment must agree with a prefix/suffix of the current line.
        if not clipped or not 4 <= len(source) < len(target) or len(source) * 2 < len(target):
            continue
        if not source_spans:
            continue
        row_text = spelling(''.join(row.get('text', '') for row in group))[0]
        if not (references or target in row_text or row_text == source):
            continue
        left = target.find(source)
        if left in (0, len(target) - len(source)) and target.find(source, left + 1) == -1:
            yield offsets, 0, len(source), left, 'edit'


def local_variant(text, source, group):
    if len(group) != 1 or not source:
        return None
    target, offsets = spelling(text)
    if abs(len(source) - len(target)) > 3 or source == target:
        return None
    # Allow a small spelling difference between two exact phrases only.
    first = next((i for i, (a, b) in enumerate(zip(source, target)) if a != b), min(len(source), len(target)))
    last = next((i for i, (a, b) in enumerate(zip(reversed(source), reversed(target))) if a != b),
                min(len(source), len(target)))
    if min(first, last) < 3 or first + last > min(len(source), len(target)):
        return None
    common = first + last
    if common >= .84 * max(len(source), len(target)) and max(len(source), len(target)) - common <= 3:
        return offsets, ((0, first, 0), (len(source) - last, last, len(target) - last))
    return None


def project(text, group, source, source_spans, references=(), include_variants=False):
    variants = [
        (offsets, ((left, size, right),), basis)
        for offsets, left, size, right, basis in matches(text, source, source_spans, group, references)
    ]
    if include_variants and (variant := local_variant(text, source, group)):
        variants.append((*variant, 'local_spelling_difference'))
    for offsets, blocks, basis in variants:
        selected = []
        for at, length, offset in blocks:
            for left, right, row, word in source_spans:
                # Keep full native units within the matched portion of the display.
                if left < at or right > at + length:
                    continue
                chars = offsets[left - at + offset:right - at + offset]
                if basis == 'brackets' and unit_spelling(text, chars[0][0], chars[-1][1]) != source[left:right]:
                    continue
                selected.append((chars[0][0], chars[-1][1], row, word))
        length = sum(size for _, size, _ in blocks)
        covered = sum(len(spelling(word['text'])[0]) for _, _, _, word in selected)
        if covered and covered / length >= .65 and (
            len(selected) >= 2 or covered == length and len(spelling(text)[0]) == length
        ) and all(a[1] <= b[0] for a, b in zip(selected, selected[1:])):
            coverage = covered / len(spelling(text)[0])
            if coverage >= .35:
                yield selected, basis, coverage, blocks[0][0]


def offset_at(anchors, key, at):
    """An archived mapping can predate a verified correction of the game clock."""
    points = anchors.get(key, ())
    nearby = [delta for time, delta in points if abs(time - at) <= 22]
    if len(nearby) >= 2 and max(nearby) - min(nearby) <= .09:
        return statistics.median(nearby), len(nearby)
    if len(points) >= 3:
        deltas = [delta for _, delta in points]
        if max(deltas) - min(deltas) <= .06:
            return statistics.median(deltas), len(points)
    return 0, 0


def remap_at(segments, at):
    for segment in segments:
        end = segment.get('to')
        if (segment.get('from') or 0) <= at and (end is None or at < end):
            return segment
    return {}


def shift_at(segment, time):
    if segment.get('shiftSec') is not None:
        return segment['shiftSec']
    return segment['interceptSec'] + segment['slopeSecPerSec'] * time


def existing_anchors(targets, groups):
    anchors = collections.defaultdict(list)
    for target in targets:
        if len(target.get('words', [])) < 2:
            continue
        offsets = collections.defaultdict(set)
        first = target['words'][0]['start']
        current = {(w['from'], w['to']): w for w in target['words']}
        for group, raw, spans in groups:
            if group[0]['start'] > first + 1.5 or group[-1]['end'] < first - 1.5:
                continue
            for selected, _, _, _ in project(target['text'], group, raw, spans):
                differences = [
                    (current[a, b]['start'] - word['start'], current[a, b]['end'] - word['end'])
                    for a, b, _, word in selected if (a, b) in current
                ]
                if len(differences) < max(2, len(current) * .8) or len(differences) < len(selected) * .8:
                    continue
                ds = list(itertools.chain.from_iterable(differences))
                shift = round(statistics.median(ds), 4)
                if max(ds) - min(ds) <= .024 and abs(shift) <= 1.5:
                    offsets[source_key(group[0])].add((round(selected[0][3]['start'], 3), shift))
        for key, values in offsets.items():
            if values and max(v[1] for v in values) - min(v[1] for v in values) <= .024:
                anchors[key].append(min(values))
    return anchors


def native_identity(row, word):
    return (*source_key(row), word.get('provider_row_index', row.get('provider_row_index')),
            word.get('provider_word_index'), word['source_start_ms'])


def locate(target, groups, anchors, duration, target_id=None, remap=()):
    existing = target.get('words', [])
    start, end, text = target['start'], target['end'], target['text']
    if end <= start:
        return
    for group, source, spans in groups:
        if not source or group[0]['start'] > end + 2 or group[-1]['end'] < start - 2:
            continue
        reference = target_id is not None and any(target_id in row.get('line_ids', ()) for row in group)
        key = source_key(group[0])
        for selected, basis, coverage, offset in project(text, group, source, spans, reference, include_variants=True):
            onset = selected[0][3]['start']
            shift, anchor_count = offset_at(anchors, key, onset)
            segment = remap_at(remap, onset)
            if segment:
                adjustment = shift_at(segment, onset)
                if anchor_count and abs(shift - adjustment) > .12:
                    continue
                shift = adjustment
            mapped = [
                {
                    'from': a, 'to': b,
                    'start': round(word['start'] + (shift_at(segment, word['start']) if segment else shift), 6),
                    'end': round(word['end'] + (shift_at(segment, word['end']) if segment else shift), 6),
                }
                for a, b, _, word in selected
            ]
            first, last = mapped[0]['start'], max(w['end'] for w in mapped)
            if first < 0 or last > duration or first >= end or last <= start:
                continue
            if any(a['start'] > b['start'] + .001 for a, b in zip(mapped, mapped[1:])):
                continue
            overrun = max(start - first, last - end, 0)
            allowed_overrun = .46 if basis == 'leading_callout' and segment else .25 if reference else .15
            if overrun > allowed_overrun:
                continue
            # Retain an earlier cue for backing vocals or a shared/deliberately
            # split cue, but skip a distant occurrence near the end of a long cue.
            onset_slack = .72 if basis == 'leading_callout' else .65 if basis == 'edit' else .5
            shared = any(row.get('shared_interval') for row in group)
            if first - start > onset_slack and not (reference or shared or existing):
                # Split provider rows can legitimately give a later onset to a
                # display row. Require the archived group itself at the cue.
                if abs(group[0]['start'] + shift - start) > .18 or coverage < .8:
                    continue
            if not existing and first - start > 1.6 and not (reference or shared):
                continue
            if basis == 'edit' and not reference and abs(first - start) > .35:
                continue
            if basis == 'leading_callout' and not (reference or segment or anchor_count >= 2):
                continue
            if basis == 'local_spelling_difference' and (
                abs(first - start) > (.32 if reference else .13) or coverage < .78
            ):
                continue
            # Already-timed text must agree with the recovered clock before we
            # use the same source to fill an uncovered part of the line.
            overlap = [
                (new, old) for new in mapped for old in existing
                if old['from'] < new['to'] and new['from'] < old['to']
            ]
            if existing and (not overlap or any(
                abs(new['start'] - old['start']) > .06 or abs(new['end'] - old['end']) > .06
                for new, old in overlap
            )):
                continue
            keep = [i for i, new in enumerate(mapped) if not any(new is w for w, _ in overlap)]
            if not keep:
                continue
            words = [mapped[i] for i in keep]
            chosen = [selected[i] for i in keep]
            merged = sorted(existing + words, key=lambda w: w['from'])
            if any(a['start'] > b['start'] + .001 for a, b in zip(merged, merged[1:])):
                continue
            yield {
                'words': words, 'coverage': coverage, 'basis': basis, 'reference': reference,
                'key': key, 'shift': shift, 'clockAnchors': anchor_count,
                'remap': segment,
                'rank': max(row.get('rank', 0) for _, _, row, _ in chosen),
                'distance': abs(first - start) + overrun,
                'sourceText': source,
                'sourceTextOffset': offset,
                'evidence': [
                    {
                        'archive': row['archive'],
                        'array': row['array'],
                        'row': row['archive_row'],
                        'providerRow': word.get('provider_row_index', row.get('provider_row_index')),
                        'providerWord': word.get('provider_word_index'),
                        'nativeStartMs': word['source_start_ms'],
                        'nativeEndMs': word.get('source_end_ms'),
                        **({'nativeEndBoundMs': word['source_end_bound_ms']} if word.get('source_end_ms') is None else {}),
                        **({'clock': row['clock_location']} if row.get('clock_location') else {}),
                        **({'anchoredClock': row['anchoredClock']} if 'anchoredClock' in row else {}),
                    }
                    for _, _, row, word in chosen
                ],
                'identities': [native_identity(row, word) for _, _, row, word in chosen],
            }


def best_match(options):
    unique = {}
    for option in options:
        key = tuple((w['from'], w['to'], w['start'], w['end']) for w in option['words'])
        rank = (
            option['basis'] in ('edit', 'local_spelling_difference'),
            -round(option['coverage'], 3),
            not option['reference'],
            option['rank'],
            option['distance'],
        )
        if key not in unique or rank < unique[key][0]:
            unique[key] = (rank, option)
    ordered = sorted(unique.values(), key=lambda x: x[0])
    if not ordered:
        return None, 'no_matching_native_units_in_cue'
    first = ordered[0][1]
    for _, other in ordered[1:]:
        if (
            abs(first['words'][0]['start'] - other['words'][0]['start']) > .38
            and abs(first['distance'] - other['distance']) < .28
            and first['coverage'] >= other['coverage'] >= first['coverage'] - .1
            and first['reference'] == other['reference']
        ):
            return None, 'ambiguous_occurrence'
    return first, None


def archive_rows(capture, sources, archived, provenance, excluded):
    artifacts = capture['artifacts']
    proofs = {
        (p['provider'], str(p['record_id'])): p
        for artifact in artifacts.values()
        for p in artifact.get('proofs', [])
        if p.get('provider') in PROVIDERS and p.get('record_id') is not None
    }
    entries = collections.defaultdict(dict)
    for entry in sources:
        if not any(word in entry['usage'] for word in ('时间', '轴')) or entry['usage'].startswith('历史'):
            continue
        for provider, (label, _) in PROVIDERS.items():
            if entry['provider'] == label:
                entries[provider][str(entry.get('recordId') or '')] = entry

    stage = collections.defaultdict(set)
    for row in capture['rows']:
        if any(loc[:2] == ['game.words.json', 'rows'] for loc in row['locations']):
            provider, record = row.get('provider'), row.get('record_id')
            if provider in PROVIDERS and record is not None:
                stage[provider].add(str(record))
    for row in capture['rows']:
        if row.get('provider') not in PROVIDERS or row.get('true_word_axis') is False:
            continue
        provider = row['provider']
        current = entries[provider].keys() - {''}
        word_ids = {str(w['record_id']) for w in row['words'] if w.get('record_id')}
        if len(word_ids) > 1:
            continue
        bindings = {
            b['recordId'] for filename, array, index in row['locations']
            if (b := provenance.get('assignments', {}).get(filename, {}).get(array, {}).get(str(index)))
        }
        if len(bindings) > 1:
            continue
        bound = next(iter(bindings), '')
        record = str(row.get('record_id') or next(iter(word_ids), '') or bound)
        if bound and bound != record:
            continue
        if not record:
            # Legacy stage rows omit the ID. Resolve it only if the official
            # selection, the current song and the saved mapping have one answer.
            possible = current or stage[provider] or {rid for p, rid in proofs if p == provider}
            if len(possible) != 1:
                continue
            record = next(iter(possible))
        if provider == 'qqmusic' and record in excluded:
            continue
        if provider not in entries or (current and record not in current):
            continue
        location_rank = {
            ('game.words.json', 'rows'): 0,
            ('source-game.words.json', 'rows'): 1,
            ('game.words.json', 'project_mapping_rows'): 2,
            ('source-snapshot/karaoke-words.json', 'rows'): 3,
        }

        def priority(location):
            return location_rank.get(tuple(location[:2]), 4)

        filename, array, index = min(row['locations'], key=priority)
        rank = 3 if row.get('clock_location') else priority([filename, array])
        if rank >= 3 and record not in stage[provider] and record not in current:
            continue
        words = row['words']
        if rank >= 3:
            # A partial clock projection saved as research evidence cannot
            # authenticate a clipped unit. Selected deliverables can.
            words = [
                {k: v for k, v in w.items() if k != 'source_start_ms'}
                if w.get('partial_word') or w.get('display_bound_clipped') else w
                for w in words
            ]
        if not any(usable_word(w) for w in words):
            continue
        meta = proofs.get((provider, record), {})
        native_format = PROVIDERS[provider][1]
        if row.get('clock_location') and provider == 'qqmusic':
            native_format = 'qrc'
            meta = {key: meta[key] for key in ('provider_title', 'provider_artists', 'source_url') if key in meta}
        elif meta.get('source_format') not in (None, 'lrc'):
            native_format = meta['source_format']
        entry = entries[provider].get(record, {})
        candidate = archived.get(record, {}) if provider == 'qqmusic' else {}
        raw = provenance.get('records', {}).get(record, {}) if provider == 'qqmusic' else {}
        title = meta.get('provider_title') or raw.get('title') or candidate.get('title')
        artists = meta.get('provider_artists') or raw.get('artists') or candidate.get('artists')
        yield {
            **row, 'words': words, 'record_id': record,
            'line_ids': {
                ref['line_id'] for ref in row.get('references', []) if ref.get('line_id')
            },
            'archive': filename, 'array': array, 'archive_row': index, 'rank': rank,
            'metadata': {
                'id': record, 'title': title, 'artists': artists or [],
                'url': meta.get('source_url') or raw.get('url') or entry.get('url') or candidate.get('source_url'),
                'format': native_format,
                **({'rawEvidence': f"yokohama:{raw['evidence']}", 'rawSha256': raw['sha256']} if raw else {}),
                'proof': {k: meta[k] for k in (
                    'mode', 'rate', 'offset', 'validation', 'source_record_file', 'record_sha256',
                ) if k in meta},
            },
        }


def prepare_groups(rows):
    collections_by_source = collections.defaultdict(list)
    for row in rows:
        collections_by_source[row['archive'], row['array'], source_key(row)].append(row)
    return [
        (group, *source_forms(group))
        for entries in collections_by_source.values()
        for group in source_groups(sorted(entries, key=lambda row: (row['start'], row['end'])))
    ]


def fit_qrc_clock(points):
    runs = []
    for point in sorted(points):
        source, game, _ = point
        if runs:
            previous_source, previous_game, _ = runs[-1][-1]
            gap = source - previous_source
            if 0 <= gap <= 25 and abs(game - previous_game - gap) <= .015 * gap + .020:
                runs[-1].append(point)
                continue
        runs.append([point])
    for run in runs:
        if len(run) < 12 or len({p[2] for p in run}) < 3 or run[-1][0] - run[0][0] < 4:
            continue
        source_mean = statistics.mean(p[0] for p in run)
        game_mean = statistics.mean(p[1] for p in run)
        rate = sum((s - source_mean) * (g - game_mean) for s, g, _ in run) / sum(
            (s - source_mean) ** 2 for s, _, _ in run
        )
        offset = game_mean - rate * source_mean
        residual = max(abs(rate * source + offset - game) for source, game, _ in run)
        if .984 <= rate <= 1.016 and residual <= .006:
            yield {
                'from': run[0][0], 'to': run[-1][0], 'rate': rate, 'offset': offset,
                'maxResidual': round(residual, 6), 'anchors': run,
            }


def qrc_anchor_points(targets, groups, records, remap):
    index = collections.defaultdict(lambda: collections.defaultdict(set))
    for rid, record in records.items():
        for row_index, _, words in record['rows']:
            for word_index, (text, start, end) in enumerate(words):
                if norm := spelling(text)[0]:
                    index[rid][start, end, norm].add((row_index, word_index))
    points = collections.defaultdict(set)
    for target in targets:
        existing = {(w['from'], w['to']): w for w in target.get('words', [])}
        if len(existing) < 4:
            continue
        for group, stream, spans in groups:
            provider, rid = source_key(group[0])
            if provider != 'qqmusic' or rid not in index:
                continue
            if group[0]['start'] > target['end'] + 1.4 or group[-1]['end'] < target['start'] - 1.4:
                continue
            for selected, basis, _, _ in project(target['text'], group, stream, spans):
                if basis == 'edit':
                    continue
                correction = remap_at(remap, selected[0][3]['start'])
                agreeing = []
                for left, right, row, native in selected:
                    play_unit = existing.get((left, right))
                    start, end = native.get('source_start_ms'), native.get('source_end_ms')
                    hits = index[rid].get((start, end, spelling(native['text'])[0]), ())
                    if not play_unit or len(hits) != 1:
                        continue
                    if any(
                        abs(play_unit[k] - native[k] - (shift_at(correction, native[k]) if correction else 0)) > .024
                        for k in ('start', 'end')
                    ):
                        continue
                    agreeing.append((row, native, start, end, next(iter(hits))[0]))
                if len(agreeing) < min(5, len(existing)) or len(agreeing) < len(selected) * .75:
                    continue
                for row, native, start, end, raw_row in agreeing:
                    segment = native.get('segment_index', native.get('segment', row.get('segment_index', row.get('segment'))))
                    clock = native.get('clock_index', row.get('clock_index'))
                    points[rid, segment, clock].update(((start / 1000, native['start'], raw_row),
                                                        (end / 1000, native['end'], raw_row)))
    return points


def project_qrc_clocks(targets, groups, records, remap, artifacts):
    for (rid, _, _), points in qrc_anchor_points(targets, groups, records, remap).items():
        record = records[rid]
        archive = f'qq-native-{rid}.json'
        clocks = artifacts.setdefault(archive, {
            'path': f"yokohama:{record['path']}", 'sha256': record['sha256'], 'anchoredClocks': [],
        })['anchoredClocks']
        for fit in fit_qrc_clock(points):
            clock_index = len(clocks)
            clocks.append(fit)
            for row_index, text, words in record['rows']:
                # Long ranges of exactly equal units are not sufficient granular timing evidence.
                lengths = collections.Counter(end - start for word, start, end in words if spelling(word)[0])
                length_count = sum(lengths.values())
                if length_count >= 12 and max(lengths.values()) >= .9 * length_count:
                    continue
                units = [
                    {
                        'text': word, 'start': round(fit['rate'] * start / 1000 + fit['offset'], 6),
                        'end': round(fit['rate'] * end / 1000 + fit['offset'], 6),
                        'source_start_ms': start, 'source_end_ms': end,
                        'provider_word_index': word_index, 'provider_row_index': row_index,
                    }
                    for word_index, (word, start, end) in enumerate(words)
                    if fit['from'] <= start / 1000 <= end / 1000 <= fit['to']
                ]
                if not units or not any(usable_word(w) and spelling(w['text'])[0] for w in units):
                    continue
                yield {
                    'provider': 'qqmusic', 'record_id': rid, 'archive': archive, 'array': 'rows',
                    'archive_row': row_index, 'rank': 4, 'anchoredClock': clock_index, 'line_ids': set(),
                    'text': text, 'words': units, 'start': units[0]['start'], 'end': max(u['end'] for u in units),
                    'metadata': {
                        'id': rid, 'title': record['title'], 'artists': record['artists'],
                        'url': record['source_url'], 'format': 'qrc', 'proof': {},
                        'rawEvidence': artifacts[archive]['path'], 'rawSha256': record['sha256'],
                        'nativeSourceUnitCount': record['native_unit_count'],
                    },
                }


def matching_ids(targets, bilingual):
    found = []
    for target in targets:
        matches = [
            (abs(row['start'] - target['start']), row.get('id') or row.get('line_id'))
            for row in bilingual
            if row.get('start') is not None
            and spelling(row.get('display_text') or row.get('display_japanese') or row.get('japanese', ''))[0]
            == spelling(target['text'])[0] and abs(row['start'] - target['start']) <= 1.25
        ]
        matches.sort(key=lambda pair: pair[0])
        found.append(matches[0][1] if matches and (
            len(matches) == 1 or matches[1][0] - matches[0][0] > .15
        ) else None)
    return found


def unit_spelling(text, from_, to):
    return spelling(text.encode('utf-16-le')[from_ * 2:to * 2].decode('utf-16-le'))[0]


def update_rows(targets, groups, anchors, duration, ids, music_id, remap):
    accepted = []
    rejected = []
    occupied = set()
    used_words = collections.defaultdict(list)
    parallel = collections.defaultdict(list)
    for index, row in enumerate(targets):
        for word in row.get('words', []):
            letters = unit_spelling(row['text'], word['from'], word['to'])
            used_words[letters].append((index, word['start'], word['end']))
        parallel[round(row['start'], 3), round(row['end'], 3)].append(index)
    shared = {index: items for items in parallel.values() if len(items) > 1 for index in items}
    for index, (row, row_id) in enumerate(zip(targets, ids)):
        existing = row.get('words', [])
        if existing:
            unit_spans = [(w['from'], w['to']) for w in existing]
            if all(any(a <= left < right <= b for a, b in unit_spans) for left, right in spelling(row['text'])[1]):
                continue
        if index in HOLD_ROWS.get(music_id, ()):
            rejected.append([index, 'previous_native_unit_rejected'])
            continue
        options = list(locate(row, groups, anchors, duration, row_id, remap))
        if index in shared:
            same_cue = shared[index]
            phrases = [spelling(targets[i]['text'])[0] for i in same_cue]
            source_offset = sum(map(len, phrases[:same_cue.index(index)]))
            partition = [
                option for option in options
                if option['basis'] == 'letters' and option['sourceText'] == ''.join(phrases)
                and option['sourceTextOffset'] == source_offset
            ]
            if partition or phrases.count(spelling(row['text'])[0]) > 1:
                options = partition

        def already_used(word):
            letters = unit_spelling(row['text'], word['from'], word['to'])
            return any(
                other != index and abs(start - word['start']) <= .016 and abs(end - word['end']) <= .016
                for other, start, end in used_words[letters]
            )

        available = [
            option for option in options
            if not occupied.intersection(option['identities']) and not any(map(already_used, option['words']))
        ]
        choice, reason = best_match(available)
        if index in shared and not available:
            reason = 'ambiguous_shared_cue'
        elif options and not available:
            reason = 'native_occurrence_already_used'
        if choice is None:
            if not existing:
                rejected.append([index, reason])
            continue
        occupied.update(choice['identities'])
        for word in choice['words']:
            letters = unit_spelling(row['text'], word['from'], word['to'])
            used_words[letters].append((index, word['start'], word['end']))
        new_words = sorted(existing + choice['words'], key=lambda w: w['from'])
        row['words'] = new_words
        row['start'] = min(row['start'], new_words[0]['start'])
        row['end'] = max(row['end'], max(w['end'] for w in new_words))
        accepted.append({
            'row': index, 'previousUnits': len(existing), 'addedUnits': len(choice['words']),
            'provider': choice['key'][0], 'recordId': choice['key'][1],
            'basis': choice['basis'], 'reference': bool(choice['reference']),
            'coveredFraction': round(choice['coverage'], 3),
            'start': choice['words'][0]['start'], 'end': max(w['end'] for w in choice['words']),
            'archivedClockDelta': choice['shift'], 'currentClockAnchors': choice['clockAnchors'],
            **({'currentClockSegment': choice['remap']} if choice['remap'] else {}),
            'native': choice['evidence'],
        })
    return accepted, rejected


def formatted_stamp(time):
    minute, millis = divmod(round(time * 1000), 60000)
    return f'{minute:02d}:{millis // 1000:02d}.{millis % 1000:03d}'


def tag_text(text, words):
    buffer = text.encode('utf-16-le')
    parts = []
    cursor = 0
    for word in words:
        parts.extend((
            buffer[cursor:word['from'] * 2].decode('utf-16-le'),
            f"<{formatted_stamp(word['start'])}>",
            buffer[word['from'] * 2:word['to'] * 2].decode('utf-16-le'),
            f"<{formatted_stamp(word['end'])}>",
        ))
        cursor = word['to'] * 2
    return ''.join(parts) + buffer[cursor:].decode('utf-16-le')


def sync_enhanced(path, play, targets, accepted, groups, anchors, remap):
    raw = path.read_text()
    lines = raw.splitlines()
    cues = []
    for index, line in enumerate(lines):
        tags = list(LRC.finditer(line))
        if not tags:
            continue
        start = int(tags[-1][1]) * 60 + float(tags[-1][2])
        text = INLINE.sub('', line[tags[-1].end():])
        if text.strip():
            cues.append((index, start, text))
    pool = {(target.get('cueStart', round(target['start'], 3)), target['text']): target
            for change in accepted for target in [targets[change['row']]]}
    by_source = {(change['provider'], change['recordId']) for change in accepted}
    native = [g for g in groups if source_key(g[0][0]) in by_source]
    for index, (line, cue, text) in enumerate(cues):
        target = pool.get((cue, text.strip()))
        if target and (play['format'] == 'lrc' or not INLINE.search(lines[line])):
            words = target['words']
        elif INLINE.search(lines[line]):
            continue
        else:
            end = next((at for _, at, _ in cues[index + 1:] if at > cue), play['duration'])
            chosen, _ = best_match(locate(
                {'text': text.strip(), 'start': cue, 'end': end}, native, anchors, play['duration'], remap=remap,
            ))
            if not chosen or not any(
                change['provider'] == chosen['key'][0] and change['recordId'] == chosen['key'][1]
                and change['start'] < max(w['end'] for w in chosen['words'])
                and chosen['words'][0]['start'] < change['end']
                for change in accepted
            ):
                continue
            words = chosen['words']
        tag = list(LRC.finditer(lines[line]))[-1]
        left = text[:len(text) - len(text.lstrip())]
        rendered = left + tag_text(text.strip(), words) + text[len(text.rstrip()):]
        lines[line] = lines[line][:tag.end()] + rendered
    return '\n'.join(lines) + ('\n' if raw.endswith('\n') else '')


def sync_bilingual(path, play, targets, accepted, groups, anchors, remap):
    bilingual = read(path)
    rows = [{
        'text': row.get('display_text') or row.get('display_japanese') or row.get('japanese') or '',
        'start': row['start'], 'end': row['end'], **({'words': row['words']} if row.get('words') else {}),
    } for row in bilingual['lines']]
    direct = play['format'] == 'bilingual_json' and [r['text'] for r in rows] == [r['text'] for r in targets]
    changed_rows = {row['row'] for row in accepted}
    by_source = {(change['provider'], change['recordId']) for change in accepted}
    native = [g for g in groups if source_key(g[0][0]) in by_source]
    for index, (row, target) in enumerate(zip(bilingual['lines'], rows)):
        if not target['text'].strip():
            continue
        shared = [targets[index]] if direct and index in changed_rows else [] if direct else [
            targets[change['row']] for change in accepted
            if targets[change['row']]['text'] == target['text']
            and abs(targets[change['row']]['start'] - target['start']) <= .7
            and targets[change['row']]['start'] < target['end']
            and targets[change['row']]['end'] > target['start']
        ]
        if len(shared) == 1:
            target['words'] = shared[0]['words']
        elif not shared and play['format'] == 'lrc':
            chosen, _ = best_match(locate(target, native, anchors, play['duration'], row.get('id'), remap))
            if chosen and any(
                change['provider'] == chosen['key'][0] and change['recordId'] == chosen['key'][1]
                and change['start'] < max(w['end'] for w in chosen['words'])
                and chosen['words'][0]['start'] < change['end']
                for change in accepted
            ):
                target['words'] = sorted(target.get('words', []) + chosen['words'], key=lambda w: w['from'])
        if target.get('words'):
            row['words'] = target['words']
            row['start'] = min(row['start'], row['words'][0]['start'])
            row['end'] = max(row['end'], max(w['end'] for w in row['words']))
    return bilingual


def apply_playback(play, targets, accepted):
    if play['format'] != 'lrc':
        return
    promoted = {(targets[x['row']]['cueStart'], targets[x['row']]['text']) for x in accepted}
    original = {(r['cueStart'], r['text']): r for r in play.get('wordLines', [])}
    play['wordLines'] = [
        {k: r[k] for k in ('start', 'text', 'end', 'words', 'cueStart')}
        if (r['cueStart'], r['text']) in promoted else original[r['cueStart'], r['text']]
        for r in targets if r.get('words')
    ]
    if 'lineTimings' in play:
        play['lineTimings'] = [
            row for row in play['lineTimings'] if (row['cueStart'], row['text']) not in promoted
        ]


def changes_for_song(song, capture, history, provenance, qq_records, report_path, write):
    folder = ROOT / song['directory']
    play = read(folder / 'lyrics.json')
    targets = playback_rows(play)
    missing = sum(not row.get('words') for row in targets)
    if not missing and all(
        all(any(w['from'] <= left and right <= w['to'] for w in row['words'])
            for left, right in spelling(row['text'])[1])
        for row in targets
    ):
        return None
    review = {'musicId': song['musicId'], 'title': song['title'], 'wordTimingSearch': False, 'providers': {}}
    result = review['archiveReview'] = {'previousUntimedRows': missing}
    if song['musicId'] in HOLD:
        result.update(
            status='requires_recording_or_previous_review',
            reason='已记录换源、录音错配、局部或整曲时间偏差，或已有逐行人工核验。',
        )
        return review
    if not capture:
        result['status'] = 'no_selected_native_archive'
        return review
    stage = capture['song']
    vocal = stage.get('selected_vocal_id') or stage.get('selected_game_version', {}).get('vocal_id')
    if (
        stage.get('time_origin') != 'selected_game_recording_start_including_pre_roll'
        or vocal != play.get('vocalId') or abs((stage.get('duration') or 0) - play['duration']) > .05
    ):
        result.update(status='different_game_rendition', archiveVocalId=vocal, currentVocalId=play.get('vocalId'))
        return review
    if not song['hasWordTiming']:
        result['status'] = 'requires_recording_or_previous_review'
        return review
    source_path = folder / 'sources.json'
    sources = read(source_path)
    candidates = {str(x['id']): x for x in history.get('fetched', [])}
    excluded = INCOMPATIBLE_QRC.get(song['musicId'], {})
    if excluded:
        review['providers']['qqmusic'] = {
            'queries': [], 'fetched': [],
            'reviewedSavedRecords': [
                {
                    'id': rid, 'format': 'qrc', 'title': candidate.get('title'),
                    'artists': candidate.get('artists'), 'source_url': candidate.get('source_url'),
                    'fetchedInPreviousBatch': True, 'hasLyricWordUnits': True,
                    'nativeSourceUnitCount': candidate.get('native_unit_count'),
                    'rawEvidence': 'yokohama:/data/watagashi/lyrics-alignment-trial/deliverables/qq-native-sources/'
                    + candidate['words_json_path'],
                    'decision': 'not_adopted', 'reason': reason,
                }
                for rid, reason in excluded.items()
                if (candidate := candidates.get(rid, {})).get('words_json_path')
            ],
        }
        result['excludedQrc'] = excluded
    native = list(archive_rows(capture, sources['sources'], candidates, provenance, excluded))
    if not native:
        result['status'] = 'no_traceable_active_native_source'
        return review
    groups = prepare_groups(native)
    anchors = existing_anchors(targets, groups)
    ids = matching_ids(targets, capture['bilingual']) if play['format'] == 'bilingual_json' else [None] * len(targets)
    remap = next((
        entry['segments'] for entry in reversed(sources['sources'])
        if entry['usage'] == '时间轴映射修正' and entry.get('segments')
    ), [])
    records = {
        rid: qq_records[rid] for provider, rid in {source_key(row) for row in native}
        if provider == 'qqmusic' and rid in qq_records and song['musicId'] in qq_records[rid]['music_ids']
    }
    if records:
        derived = list(project_qrc_clocks(targets, groups, records, remap, capture['artifacts']))
        groups.extend(prepare_groups(derived))
        native.extend(derived)
    accepted, rejected = update_rows(targets, groups, anchors, play['duration'], ids, song['musicId'], remap)
    result.update(
        status='added_native_units' if accepted else 'no_additional_units_verified',
        currentUntimedRows=missing - sum(not x['previousUnits'] for x in accepted),
        remainingUntimedRows=rejected,
        selectedJobId=stage['selected_job_id'], vocalId=vocal,
    )
    if not accepted:
        return review
    result['rows'] = accepted
    result['sources'] = []
    used_files = {unit['archive'] for change in accepted for unit in change['native']}
    used_files.update(unit['clock'][0] for change in accepted for unit in change['native'] if 'clock' in unit)
    used_files.add('song-result.json')
    result['archiveFiles'] = {}
    for filename in sorted(used_files):
        artifact = capture['artifacts'].get(filename, {})
        result['archiveFiles'][filename] = {
            'path': artifact.get('path') or f"yokohama:{capture['path']}/{filename}",
            'sha256': artifact.get('sha256'),
        }
        used_clocks = {
            unit['anchoredClock'] for change in accepted for unit in change['native']
            if filename == unit['archive'] and 'anchoredClock' in unit
        }
        if used_clocks:
            result['archiveFiles'][filename]['anchoredClocks'] = {
                index: artifact['anchoredClocks'][index] for index in sorted(used_clocks)
            }
            result['previousPlaybackSha256'] = hashlib.sha256((folder / 'lyrics.json').read_bytes()).hexdigest()
    report = str(report_path.relative_to(ROOT)) if report_path.is_relative_to(ROOT) else str(report_path)
    for key, related in itertools.groupby(
        sorted(accepted, key=lambda x: (x['provider'], x['recordId'])),
        key=lambda x: (x['provider'], x['recordId']),
    ):
        added = list(related)
        first_unit = added[0]['native'][0]
        meta = next(
            row['metadata'] for row in native
            if source_key(row) == key and row['archive'] == first_unit['archive']
            and row['archive_row'] == first_unit['row'] and row['array'] == first_unit['array']
        )
        if not meta.get('rawEvidence') and meta['proof'].get('source_record_file'):
            filename = meta['proof']['source_record_file']
            meta['rawEvidence'] = f"yokohama:{capture['path']}/source-snapshot/provider-sources/{filename}"
            meta['rawSha256'] = meta['proof'].get('record_sha256')
        if not meta.get('rawEvidence'):
            filename = added[0]['native'][0]['archive']
            meta['rawEvidence'] = result['archiveFiles'][filename]['path']
            meta['rawSha256'] = result['archiveFiles'][filename]['sha256']
        result['sources'].append({'provider': key[0], **meta, 'fetchedFromArchive': True,
                                  'decision': 'adopted_additional_units'})
        sources['sources'].append({
            'usage': '逐字时间轴（补齐）', 'provider': PROVIDERS[key[0]][0],
            'recordId': key[1], 'url': meta['url'], 'license': None,
            'note': '按当前默认游戏录音的既有映射补入已保存的原生单元。保留来源的分词、停顿及游戏剪辑边界。',
            'format': meta['format'], 'vocalId': vocal, 'assetbundle': play.get('assetbundle'),
            'selectedJobId': stage['selected_job_id'], 'rows': [x['row'] for x in added],
            'alignmentEvidence': report,
        })
    if write:
        apply_playback(play, targets, accepted)
        enhanced = folder / 'game.enhanced.lrc'
        enhanced.write_text(sync_enhanced(enhanced, play, targets, accepted, groups, anchors, remap))
        bilingual = folder / 'game.bilingual.json'
        if bilingual.exists():
            output = encoded(sync_bilingual(bilingual, play, targets, accepted, groups, anchors, remap))
            if output != bilingual.read_text():
                bilingual.write_text(output)
        (folder / 'lyrics.json').write_text(encoded(play, compact=True))
        source_path.write_text(encoded(sources))
    return review


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('capture', type=Path)
    parser.add_argument('history', type=Path)
    parser.add_argument('report', type=lambda s: Path(s).resolve())
    parser.add_argument('--date', required=True)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--only', nargs='+', type=int)
    parser.add_argument('--cuts', type=Path, action='append', default=[])
    parser.add_argument('--provenance', type=Path)
    parser.add_argument('--qq-records', type=Path)
    args = parser.parse_args()
    capture = read(args.capture)
    for path in args.cuts:
        for mid, supplement in read(path).items():
            if mid in capture and capture[mid]['path'] == supplement['path']:
                capture[mid]['rows'].extend(supplement['rows'])
                for name, artifact in supplement['artifacts'].items():
                    capture[mid]['artifacts'].setdefault(name, {}).update(artifact)
    provenance = read(args.provenance) if args.provenance else {}
    qq_records = read(args.qq_records) if args.qq_records else {}
    history = read(args.history)['qq']
    reviews = []
    for song in read(ROOT / 'catalog.json')['songs']:
        music_id = song['musicId']
        if args.only and music_id not in args.only:
            continue
        review = changes_for_song(
            song, capture.get(str(music_id)), history.get(str(music_id), {}), provenance.get(str(music_id), {}), qq_records,
            args.report, args.write,
        )
        if review:
            reviews.append(review)
    summary = collections.Counter()
    for song in reviews:
        review = song['archiveReview']
        summary[review['status']] += 1
        summary['additionalTimedRows'] += sum(not row['previousUnits'] for row in review.get('rows', []))
        summary['additionalUnits'] += sum(row['addedUnits'] for row in review.get('rows', []))
    args.report.write_text(
        '{"date":' + json.dumps(args.date)
        + ',"scope":"复核 yokohama 已拉取的游戏版原生逐字映射与当前歌词。此次批次未重新请求歌词平台。",'
        + '"rowIndex":"zero-based","summary":' + json.dumps(summary, ensure_ascii=False)
        + ',"songs":[\n' + ',\n'.join(json.dumps(s, ensure_ascii=False, separators=(',', ':')) for s in reviews)
        + '\n]}\n'
    )
    print(dict(summary))


if __name__ == '__main__':
    main()
