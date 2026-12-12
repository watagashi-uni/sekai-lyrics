"""Refresh the Excel snapshot with the current playback files and JP master metadata."""

import argparse
from collections import Counter
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
from zoneinfo import ZoneInfo

from openpyxl import load_workbook
from openpyxl.styles import PatternFill

from merge_common import rows


ROOT = Path(__file__).resolve().parent.parent
REPORTS = ROOT / 'reports'
WORKBOOK = REPORTS / 'lyrics-coverage.xlsx'
TIME_ZONE = ZoneInfo('Asia/Shanghai')
COLORS = {
    '有': 'E2F0D9',
    '全部行': 'E2F0D9',
    '部分行': 'FFF2CC',
    '无需歌词（纯音乐）': 'FFF2CC',
}


def read_json(file):
    return json.loads(file.read_bytes())


def release_time(milliseconds):
    if milliseconds:
        return datetime.fromtimestamp(milliseconds / 1000, TIME_ZONE).replace(tzinfo=None)


def start_table(sheet, headers):
    styles = [cell._style for cell in sheet[2]]
    sheet.delete_rows(2, sheet.max_row - 1)
    for column, name in enumerate(headers, 1):
        sheet.cell(1, column, name)
    return styles


def append_styled(sheet, values, styles):
    sheet.append(values)
    row = [sheet.cell(sheet._current_row, column) for column in range(1, len(values) + 1)]
    for cell, style in zip(row, styles, strict=True):
        cell._style = style
        if isinstance(cell.value, str):
            cell.data_type = 's'
    return row


def finish_table(sheet):
    (table,) = sheet.tables.values()
    table.ref = table.autoFilter.ref = sheet.auto_filter.ref = sheet.dimensions
    for cell, column in zip(sheet[1], table.tableColumns, strict=True):
        column.name = cell.value


def partial_line_notes():
    notes = {}
    reports = [
        *(REPORTS / 'word-timing-search').glob('*-current-line-only-review.json'),
        *(REPORTS / 'word-timing-search').glob('*-sung-residual-classification.json'),
    ]
    for file in sorted(reports):
        for song in read_json(file)['songs']:
            review = song['archiveReview']
            notes[song['musicId'], review['currentPlaybackSha256']] = review['reason']
    return notes


def source_fields(sources, usage_check):
    providers = {
        row['provider'] for row in sources
        if not row['usage'].startswith('历史') and usage_check(row['usage'])
    }
    return ' / '.join(sorted(providers)) or '未注明'


def main(master_dir, output, revision):
    music = {item['id']: item for item in read_json(master_dir / 'musics.json')}
    vocals = {item['id']: item for item in read_json(master_dir / 'musicVocals.json')}
    instrumental = {item['musicId'] for item in vocals.values() if item['musicVocalType'] == 'instrumental'}
    catalog = {item['musicId']: item for item in read_json(ROOT / 'catalog.json')['songs']}
    ids = sorted(music.keys() | catalog.keys(), key=lambda mid: (
        music.get(mid, {}).get('publishedAt') or catalog.get(mid, {}).get('publishedAt') or float('inf'),
        mid,
    ))
    notes = partial_line_notes()

    wb = load_workbook(WORKBOOK)
    intro, songs, sources = wb['说明与统计'], wb['歌曲清单'], wb['来源明细']
    headers = [cell.value for cell in songs[1]]
    headers[5] = '当前有逐字轴'
    headers[9] = '逐句显示行数'
    song_styles = start_table(songs, headers)
    link_style = sources['F2']._style
    source_styles = start_table(sources, [cell.value for cell in sources[1]])
    intro_styles = start_table(intro, ['项目', '内容'])

    stats = Counter()
    for mid in ids:
        metadata = music.get(mid, {})
        entry = catalog.get(mid)
        title = metadata.get('title', str(mid)) if entry is None else entry['title']
        released = release_time(metadata.get('releasedAt'))
        published = release_time(metadata.get('publishedAt') or (entry or {}).get('publishedAt'))
        if entry is None:
            display = '无需歌词（纯音乐）' if mid in instrumental else '无'
            coverage = '不适用' if mid in instrumental else '无'
            text = 'master 标记 instrumental' if mid in instrumental else '当前播放资源未收录'
            stats['纯音乐无需歌词' if mid in instrumental else '当前未收录'] += 1
            record = [display, coverage, coverage, 0, 0, 0, 0, *(['—'] * 6), None, '—', text]
        else:
            directory = ROOT / entry['directory']
            body = (directory / 'lyrics.json').read_bytes()
            playback = json.loads(body)
            current = rows(playback)
            timed = sum(bool(line.get('words')) for line in current)
            units = sum(len(line.get('words', [])) for line in current)
            assert (bool(timed), timed, units) == (
                entry['hasWordTiming'], entry['wordTimedLines'], entry['wordUnits'],
            ), mid
            line_only = len(current) - timed
            coverage = ('部分行' if line_only else '全部行') if timed else '无'
            stats['有播放歌词'] += 1
            stats['播放器有逐字'] += bool(timed)
            stats['播放逐字行数'] += timed
            stats['播放逐字单元数'] += units
            stats['仅逐句' if coverage == '无' else coverage] += 1
            stats['部分行歌曲保留逐句行数'] += line_only if coverage == '部分行' else 0
            bilingual = playback['format'] == 'bilingual_json'
            translation = (
                any(line.get('translation') for line in current) if bilingual
                else bool(playback.get('translationLrc', '').strip())
            )
            track_sources = read_json(directory / 'sources.json')['sources']
            vocal_id = playback.get('vocalId')
            vocal = vocals.get(vocal_id, {})
            asset = playback.get('assetbundle') or vocal.get('assetbundleName')
            memo = []
            if coverage == '部分行':
                memo.append(f'{line_only} 行逐句显示')
                reason = notes.get((mid, sha256(body).hexdigest()))
                if reason:
                    memo.append(reason)
            if not translation:
                memo.append('无中文译文')
            credits = playback.get('credits') or {}
            translator = credits.get('translation') if isinstance(credits, dict) else credits
            record = [
                '有', '有' if timed else '无', coverage, len(current), timed, line_only, units,
                '双语分唱 JSON' if bilingual else 'LRC',
                '有' if entry['performerTagged'] else '无', '有' if translation else '无',
                source_fields(track_sources, lambda use: '歌词' in use and '逐字' not in use),
                source_fields(track_sources, lambda use: '时间' in use or '轴' in use),
                translator, vocal_id, asset, '。'.join(memo),
            ]

            seen = set()
            for source in track_sources:
                record_id = source.get('recordId')
                evidence = source.get('evidence') or source.get('alignmentEvidence')
                description = ' · '.join(str(value) for value in (source.get('note'), evidence) if value)
                link = source.get('url')
                fields = (
                    source['usage'], source['provider'], str(record_id) if record_id else None,
                    link, source.get('license'), description,
                )
                if fields in seen:
                    continue
                seen.add(fields)
                detail = append_styled(sources, [mid, title, *fields], source_styles)
                if isinstance(link, str) and link.startswith(('https://', 'http://')):
                    detail[5].hyperlink = link
                    detail[5]._style = link_style
                else:
                    detail[5]._style = detail[4]._style
        song_row = append_styled(songs, [mid, title, published, released, *record], song_styles)
        for cell in song_row[4:7]:
            cell.fill = PatternFill('solid', fgColor=COLORS.get(cell.value, 'F2F2F2'))

    stats['总歌曲数'] = len(ids)
    for label in (
        '总歌曲数', '有播放歌词', '播放器有逐字', '全部行', '部分行',
        '部分行歌曲保留逐句行数', '仅逐句', '播放逐字行数', '播放逐字单元数',
        '纯音乐无需歌词', '当前未收录',
    ):
        append_styled(intro, [label, stats[label]], intro_styles)
    for label, value in (
        ('生成时间', datetime.now(TIME_ZONE).strftime('%Y-%m-%d %H:%M:%S UTC+8')),
        ('播放数据提交', revision),
        ('排序规则', '按游戏 master 的 publishedAt 从早到晚，同一时刻按音乐 ID 排序。'),
        ('游戏发布时间', '采用 master 的发布时间，包含历史占位时间和未来时间。原曲发行时间单列。'),
        ('收录范围', 'JP master 与仓库当前播放目录的并集。纯音乐单列。'),
        ('播放器逐字覆盖', '按当前播放文件中的行计。全部行每行都有逐字，部分行同时有逐字和逐句。'),
        ('逐字单元', '一个时间单元可以对应一个字、词或短语。'),
        ('来源口径', '来自当前各曲的 sources.json，保留已记录的历史用途。'),
    ):
        append_styled(intro, [label, value], intro_styles)

    finish_table(songs)
    finish_table(sources)
    wb.save(output)
    print(json.dumps(stats, ensure_ascii=False))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('master', type=Path, help='directory containing JP master musics.json and musicVocals.json')
    parser.add_argument('--output', type=Path, default=WORKBOOK)
    parser.add_argument('--revision', required=True, help='Git revision of the exported playback data')
    args = parser.parse_args()
    main(args.master, args.output, args.revision)
