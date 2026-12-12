"""Read the alignment archive and emit native timing evidence to stdout.

Run on the maintenance server with one of stage, cuts, selected-cuts, or provenance;
pass the archive root with --archive or $LYRICS_ARCHIVE. Paths in the output are
written relative to it as `alignment-archive/...`. Only
the relevant source/target line metadata, native units, and evidence pointers
are emitted. The archive is read-only. No audio or provider requests are used.
"""

import argparse
from collections import defaultdict
from functools import lru_cache
import hashlib
import json
import math
import os
from pathlib import Path
import sys
import unicodedata


ARCHIVE_LABEL = 'alignment-archive'
WORD_ARRAYS = {
    'game.words.json': ('rows', 'project_mapping_rows'),
    'source-game.words.json': ('rows',),
    'source-snapshot/karaoke-words.json': ('rows',),
    'source-snapshot/provider-evidence.json': ('records',),
}
ROW_FIELDS = (
    'text start end source_type timing_level provider record_id record_sha256 '
    'true_word_axis source_instance_id instance_id source_index provider_row_index '
    'source_row_indices source_indices original_group_index source_start source_end '
    'source_start_ms source_end_ms segment segment_index clock_index clipped '
    'clipped_start clipped_end boundary_clipped shared_interval row_interval_basis '
    'match_basis similarity'
)
WORD_FIELDS = (
    'text start end provider record_id provider_word_index provider_row_index '
    'source_start_ms source_end_ms source_duration_ms source_end_bound_ms '
    'end_is_explicit end_basis segment segment_index clock_index partial_word '
    'boundary_clipped display_bound_clipped'
)
CLOCK_FIELDS = (
    'mode rate offset source_start source_end target_start target_end validation '
    'anchor_count median_residual p90_residual max_residual cut_map_sha256 source_lrc_sha256'
)
CREDIT_LABELS = {
    '词', '詞', '曲', '作词', '作詞', '作曲', '編曲', '编曲', '歌手', '制作', '编配', '混音', '母带',
    'lyric', 'lyrics', 'lyricist', 'composer', 'composed', 'arranger', 'arranged',
}


def select(document, fields):
    return {key: document[key] for key in fields.split() if key in document}


def read(path):
    return json.loads(path.read_bytes())


def sha256(content):
    return hashlib.sha256(content).hexdigest()


def archive_rows(document, arrays):
    for name in arrays:
        if name == 'records':
            for record_index, record in enumerate(document.get(name, [])):
                for group in ('word_groups', 'projected_rows'):
                    for i, row in enumerate(record.get(group, [])):
                        yield f'records.{record_index}.{group}', i, row, record['proof']
        else:
            for i, row in enumerate(document.get(name, [])):
                yield name, i, row, {}


def compact_row(row, proof):
    result = select(row, ROW_FIELDS)
    for key in ('provider', 'record_id', 'record_sha256'):
        if key in proof:
            result.setdefault(key, proof[key])
    if 'references' in row:
        result['references'] = [select(ref, 'index line_id japanese_sha256') for ref in row['references']]
    result['words'] = [select(word, WORD_FIELDS) for word in row['words']]
    return result


def stage_artifact(document, content):
    artifact = {'sha256': sha256(content)}
    artifact.update(select(document, 'vocal_id selected_vocal_id selected_job_id duration time_origin'))
    artifact.update(select(document.get('canonical_binding', {}), 'job_id rendition_key lyrics_version revision'))
    if document.get('records'):
        artifact['proofs'] = []
        for record in document['records']:
            proof = record['proof']
            item = select(proof, CLOCK_FIELDS + (
                ' provider record_id source_url source_format provider_title provider_artists '
                'provider_duration source_record_file record_sha256 source_domain target_domain'
            ))
            if 'anchors' in proof:
                item['anchors'] = [select(a, 'source_index target_index source_start source_phrase_end '
                                         'target_start target_phrase_end residual') for a in proof['anchors']]
            artifact['proofs'].append(item)
    return artifact


def stage_song(folder, entry):
    rows = {}
    artifacts = {}
    for filename, arrays in WORD_ARRAYS.items():
        path = folder / filename
        if not path.is_file():
            continue
        content = path.read_bytes()
        document = json.loads(content)
        found = False
        for name, i, row, proof in archive_rows(document, arrays):
            if not row.get('words'):
                continue
            compact = compact_row(row, proof)
            identity = json.dumps(compact, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
            rows.setdefault(identity, {**compact, 'locations': []})['locations'].append([filename, name, i])
            found = True
        if found:
            artifacts[filename] = stage_artifact(document, content)
    if not rows:
        return None
    details = {}
    for name in ('song-result.json', 'game.bilingual.json'):
        path = folder / name
        if path.is_file():
            content = path.read_bytes()
            details[name] = json.loads(content)
            artifacts[name] = {'sha256': sha256(content)}
    song = select(details.get('song-result.json', {}), (
        'selected_vocal_id selected_job_id canonical_job_id duration trim_start_seconds time_origin '
        'status review_required selected_candidate_tag assetbundle selected_game_version word_axis project_word_axis'
    ))
    for key in ('selected_job_id', 'time_origin'):
        song.setdefault(key, entry.get(key))
    bilingual = [select(line, 'id line_id index order start end japanese display_text display_japanese '
                        'shared_interval instance_id time_origin')
                 for line in details.get('game.bilingual.json', {}).get('lines', [])]
    return {'path': str(folder), 'song': song, 'artifacts': artifacts, 'bilingual': bilingual,
            'rows': list(rows.values())}


def capture_stage(stage):
    entries = read(stage / 'catalog.json')['songs']
    source_only = stage / 'source-only/index.json'
    if source_only.is_file():
        entries += read(source_only)['songs']
    for entry in sorted(entries, key=lambda entry: entry['music_id']):
        captured = stage_song(stage / entry['path'], entry)
        if captured:
            yield str(entry['music_id']), captured


def non_null(data, *keys):
    return next((data[key] for key in keys if data.get(key) is not None), None)


def native_key(word):
    text = ' '.join(unicodedata.normalize('NFKC', word.get('text', '')).split())
    start = non_null(word, 'source_start_ms', 'start_ms')
    end = non_null(word, 'source_end_ms', 'end_ms')
    if isinstance(start, (int, float)) and isinstance(end, (int, float)) and any(c.isalnum() for c in text):
        return round(start), round(end), text


@lru_cache(maxsize=16)
def native_index(path):
    content = path.read_bytes()
    index = defaultdict(set)
    for i, row in enumerate(json.loads(content).get('rows', [])):
        for word in row.get('words', []):
            key = native_key(word)
            if key:
                index[key].add(i)
    return index, sha256(content)


def qq_records(root):
    records = defaultdict(dict)
    for record in read(root / 'catalog.json')['records']:
        if record.get('source_format') != 'qrc' or not record.get('has_lyric_content') or not record.get('words_json_path'):
            continue
        record_id = str(record['id'])
        facts = {'recordId': record_id, 'provider': 'qqmusic', 'format': 'qrc',
                 'title': record.get('title'), 'artists': record.get('artists'), 'url': record.get('source_url')}
        for music_id in record.get('music_ids', []):
            records[music_id][record_id] = (root / record['words_json_path'], facts)
    return records


def selected_qq_records(folder):
    selected = folder / 'evidence/selected'
    metadata_path = selected / 'source.qqmusic.json'
    if not metadata_path.is_file():
        return
    metadata = read(metadata_path)
    for name in ('source.native-words.json', 'source.native-qrc.json'):
        path = selected / name
        if not path.is_file():
            continue
        raw = read(path)
        record_id = non_null(raw, 'record_id', 'qq_id', 'id')
        if raw.get('provider') == 'qqmusic' and record_id is not None and str(record_id) == str(metadata.get('id')):
            yield str(record_id), path, metadata


def provenance_song(folder, candidates):
    records = candidates.copy()
    for record_id, path, metadata in selected_qq_records(folder):
        records.setdefault(record_id, (path, {
            'recordId': record_id, 'provider': 'qqmusic', 'format': 'qrc',
            'title': metadata.get('title'), 'artists': metadata.get('artists'), 'url': metadata.get('source_url'),
        }))
    index = {record_id: native_index(path)[0] for record_id, (path, _) in records.items()}
    if not index:
        return None
    assignments = {}
    used = {}
    for filename in ('game.words.json', 'source-game.words.json'):
        path = folder / filename
        if not path.is_file():
            continue
        for name, i, row, _ in archive_rows(read(path), WORD_ARRAYS[filename]):
            if row.get('provider') != 'qqmusic' or row.get('record_id') or not row.get('words'):
                continue
            keys = {native_key(w) for w in row['words'] if not w.get('partial_word')} - {None}
            if not keys:
                continue
            matches = [record_id for record_id, words in index.items() if keys <= words.keys()]
            if len(matches) != 1:
                continue
            record_id = matches[0]
            source, facts = records[record_id]
            raw_rows = sorted({position for key in keys for position in index[record_id][key]})
            assignments.setdefault(filename, {}).setdefault(name, {})[str(i)] = {
                'recordId': record_id, 'rawRows': raw_rows, 'matchingUnits': len(keys),
            }
            used[record_id] = {**facts, 'evidence': str(source), 'sha256': native_index(source)[1]}
    if assignments:
        return {'assignments': assignments, 'records': used}


def capture_provenance(stage, archive):
    candidates = qq_records(archive / 'deliverables/qq-native-sources')
    for folder in sorted((stage / 'songs').iterdir()):
        if folder.name.isdigit():
            music_id = int(folder.name)
            captured = provenance_song(folder, candidates.get(music_id, {}))
            if captured:
                yield str(music_id), captured


def lyrics_text(text):
    label, separator, _ = text.replace('：', ':').partition(':')
    return any(ch.isalnum() for ch in text) and not (separator and label.strip().casefold() in CREDIT_LABELS)


def existing_mapping(rows, record_id, allow_missing_id):
    mapping = defaultdict(list)
    for row in rows:
        if row.get('provider') != 'qqmusic':
            continue
        for word in row.get('words', []):
            known_id = word.get('record_id', row.get('record_id'))
            if (known_id is None and not allow_missing_id) or (known_id is not None and str(known_id) != record_id):
                continue
            if any(word.get(flag) for flag in ('partial_word', 'display_bound_clipped', 'boundary_clipped')):
                continue
            text = word.get('text', '')
            a, b, start, end = (word.get(key) for key in ('source_start_ms', 'source_end_ms', 'start', 'end'))
            if lyrics_text(text) and all(isinstance(v, (int, float)) and math.isfinite(v) for v in (a, b, start, end)):
                mapping[text, a, b].append((start, end))
    return mapping


def clock_segments(clock):
    if clock['mode'] == 'bounded_game_clock':
        yield None, -math.inf, math.inf, 0
    elif clock['mode'] == 'full_reference':
        for i, segment in enumerate(clock.get('cut_map', {}).get('segments', [])):
            yield i, segment['source_start'], segment['source_end'], segment['source_minus_target']


def project_unit(word, clock, segment, shift, duration):
    a, b = word['start_ms'] / 1000, word['end_ms'] / 1000
    if not clock['source_start'] - 1e-7 <= a <= b <= clock['source_end'] + 1e-7:
        return None
    start, end = (clock['rate'] * t + clock['offset'] for t in (a, b))
    if segment[0] - 1e-7 <= start <= end <= segment[1] + 1e-7 and 0 <= start - shift <= end - shift <= duration:
        return round(start - shift, 6), round(end - shift, 6)


def contiguous_pieces(projections):
    piece = []
    for projection in projections:
        if projection is not None:
            piece.append(projection)
        elif piece:
            yield piece
            piece = []
    if piece:
        yield piece


def projected_cuts(raw_rows, clock, clock_index, duration, existing, record_id):
    for segment_index, lower, upper, shift in clock_segments(clock):
        supporting_rows = []
        additional = []
        for raw_position, row in enumerate(raw_rows):
            if not lyrics_text(row['text']):
                continue
            provider_row = row['row_index']
            projections = []
            for i, word in enumerate(row['words']):
                game = project_unit(word, clock, (lower, upper), shift, duration)
                projections.append((i, word, game) if game else None)
            known = set()
            for i, word, game in (entry for entry in projections if entry is not None):
                key = word['text'], word['start_ms'], word['end_ms']
                if any(max(abs(game[0] - start), abs(game[1] - end)) <= .000005
                       for start, end in existing.get(key, [])):
                    known.add(i)
            if known:
                supporting_rows.append(provider_row)
            for piece in contiguous_pieces(projections):
                if not any(i not in known and lyrics_text(word['text']) for i, word, _ in piece):
                    continue
                words = [{
                    'text': word['text'], 'start': game[0], 'end': game[1], 'end_is_explicit': True,
                    'source_start_ms': word['start_ms'], 'source_end_ms': word['end_ms'],
                    'source_duration_ms': word['duration_ms'], 'provider_word_index': i,
                    'provider_row_index': provider_row, 'clock_index': clock_index,
                    'segment_index': segment_index, 'record_id': record_id,
                } for i, word, game in piece]
                additional.append((raw_position, {
                    'text': ''.join(w['text'] for w in words), 'words': words,
                    'start': min(w['start'] for w in words), 'end': max(w['end'] for w in words),
                    'source_start_ms': min(w['source_start_ms'] for w in words),
                    'source_end_ms': max(w['source_end_ms'] for w in words),
                    'source_type': 'archived_verified_clock_complete_native_units',
                    'provider': 'qqmusic', 'record_id': record_id, 'true_word_axis': True,
                    'provider_row_index': provider_row, 'clock_index': clock_index,
                    'segment_index': segment_index, 'boundary_clipped': len(words) != len(row['words']),
                }))
        # Check the exact game projection against independent adopted occurrences
        # before using any intact units from the same supported segment.
        if len(set(supporting_rows)) >= 2:
            for raw_position, row in additional:
                yield raw_position, {**row, 'supporting_provider_rows': supporting_rows}


def raw_rows(document):
    for row in document.get('rows', []):
        if 'row_index' in row:
            yield row
        elif 'qrc_raw_row_index' in row:
            yield {
                'row_index': row['qrc_raw_row_index'], 'text': row['text'],
                'words': [{'text': w['text'], 'start_ms': w['source_start_ms'], 'end_ms': w['source_end_ms'],
                           'duration_ms': w['source_duration_ms']} for w in row['words']],
            }


def selected_cut_sources(folder, duration):
    clock_path = folder / 'evidence/selected/clock-evidence.json'
    game_path = clock_path.with_name('game.words.json')
    if not clock_path.is_file() or not game_path.is_file() or read(game_path).get('duration') != duration:
        return
    clocks = read(clock_path)
    array = 'clocks'
    value = clocks.get(array, [])
    if isinstance(clocks.get('full_reference'), dict):
        array, value = 'full_reference', [{**clocks['full_reference'], 'mode': 'full_reference'}]
    for record_id, path, _ in selected_qq_records(folder):
        yield record_id, path, clock_path, array, value, (path.with_name('source.qqmusic.json'),)


def round2_cut_sources(folder):
    for path in sorted((folder / 'evidence').glob('**/source.native.projection.json')):
        clock_path = path.with_name('clocks.json')
        original_path = path.with_name('source.native.raw.json')
        if not clock_path.is_file() or not original_path.is_file():
            continue
        original, derived = read(original_path), read(path)
        signatures = lambda doc: [(row['row_index'], row['words']) for row in doc['rows']]
        if original['record_id'] != derived['record_id'] or signatures(original) != signatures(derived):
            raise ValueError(f'Original native tokens differ from projection evidence in {path}')
        yield str(original['record_id']), original_path, clock_path, 'clocks', read(clock_path), (path,)


def cut_song(folder, *, selected):
    game_path = folder / 'game.words.json'
    if not game_path.is_file():
        return None
    game = read(game_path)
    duration = game['duration']
    known_rows = game['rows'] + game.get('project_mapping_rows', []) if selected else game['rows']
    sources = selected_cut_sources(folder, duration) if selected else round2_cut_sources(folder)
    result = {'path': str(folder), 'artifacts': {}, 'rows': []}
    for record_id, path, clock_path, clock_array, clocks, metadata in sources:
        if not isinstance(clocks, list):
            continue
        existing = existing_mapping(known_rows, record_id, allow_missing_id=selected)
        if not existing:
            continue
        raw = list(raw_rows(read(path)))
        for i, clock in enumerate(clocks):
            if not {'mode', 'rate', 'offset', 'source_start', 'source_end'} <= clock.keys():
                continue
            if clock.get('game_duration', duration if selected else None) != duration:
                continue
            if not clock.get('identity', {}).get('eligible', selected) or not .998 <= clock['rate'] <= 1.002:
                continue
            for position, row in projected_cuts(raw, clock, i, duration, existing, record_id):
                row['locations'] = [[str(path.relative_to(folder)), 'rows', position]]
                row['clock_location'] = [str(clock_path.relative_to(folder)), clock_array, i]
                result['rows'].append(row)
        if any(row['locations'][0][0] == str(path.relative_to(folder)) for row in result['rows']):
            for artifact in (game_path, path, clock_path, *metadata):
                result['artifacts'][str(artifact.relative_to(folder))] = {'sha256': sha256(artifact.read_bytes())}
            result['artifacts'][str(clock_path.relative_to(folder))]['proofs'] = [select(c, CLOCK_FIELDS) for c in clocks]
    if result['rows']:
        return result


def capture_cuts(stage, *, selected):
    for folder in sorted((stage / 'songs').iterdir()):
        if folder.name.isdigit():
            captured = cut_song(folder, selected=selected)
            if captured:
                yield str(int(folder.name)), captured


def capture_qq_records(archive, music_ids):
    root = archive / 'deliverables/qq-native-sources'
    for record in read(root / 'catalog.json')['records']:
        if (
            record.get('source_format') != 'qrc' or not record.get('has_lyric_content')
            or not music_ids.intersection(record['music_ids'])
        ):
            continue
        path = root / record['words_json_path']
        content = path.read_bytes()
        facts = select(record, 'id title artists source_url qrc_xml_sha256 native_unit_count music_ids')
        facts.update(
            path=str(path),
            sha256=sha256(content),
            rows=[
                [row['row_index'], row['text'], [[w['text'], w['start_ms'], w['end_ms']] for w in row['words']]]
                for row in json.loads(content)['rows'] if row['words']
            ],
        )
        yield str(record['id']), facts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('component', choices=['stage', 'cuts', 'selected-cuts', 'provenance', 'qq-records'])
    parser.add_argument('--archive', type=Path, default=os.environ.get('LYRICS_ARCHIVE'))
    parser.add_argument('--ids', type=int, nargs='+', default=[])
    args = parser.parse_args()
    if not args.archive:
        parser.error('pass --archive or set LYRICS_ARCHIVE')
    root = str(args.archive.resolve())
    stage = args.archive.resolve() / 'round3/stage/song-lyrics-v3'
    if args.component == 'stage':
        songs = capture_stage(stage)
    elif args.component == 'provenance':
        songs = capture_provenance(stage, args.archive.resolve())
    elif args.component == 'qq-records':
        if not args.ids:
            parser.error('qq-records requires --ids')
        songs = capture_qq_records(args.archive.resolve(), set(args.ids))
    else:
        songs = capture_cuts(stage, selected=args.component == 'selected-cuts')
    # Emit each song separately so a full stage export does not accumulate in memory.
    print('{', end='')
    for i, (music_id, song) in enumerate(songs):
        if i:
            print(',', end='')
        print(f'{json.dumps(music_id)}:', end='')
        # Server paths are written relative to the archive root.
        print(json.dumps(song, ensure_ascii=False, separators=(',', ':')).replace(root, ARCHIVE_LABEL), end='')
    print('}')


if __name__ == '__main__':
    main()
