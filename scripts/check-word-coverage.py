"""检查当前游戏播放稿的行与正文覆盖。输出 JSON，行号从 0 开始。"""

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAMP = re.compile(r'\[(\d+):(\d+(?:\.\d+)?)\]')


def playback_lines(play):
    """独立匹配每个带文字的 LRC 时间标签，同一唱词可出现多次。"""
    if play['format'] == 'bilingual_json':
        yield from play['lines']
        return
    if play['format'] != 'lrc':
        raise ValueError(play['format'])

    cues = []
    for line in play['lrc'].splitlines():
        text = STAMP.sub('', line).strip()
        if text:
            for minutes, seconds in STAMP.findall(line):
                cues.append((60 * int(minutes) + float(seconds), text))
    remaining = list(play.get('wordLines', []))
    for stamp, text in sorted(cues, key=lambda cue: cue[0]):
        for i, line in enumerate(remaining):
            if line['text'].strip() == text and abs(line['cueStart'] - stamp) < 0.00051:
                yield remaining.pop(i)
                break
        else:
            yield {'text': text, 'words': []}
    if remaining:
        raise ValueError(f"歌曲 {play['musicId']} 有 {len(remaining)} 条逐字记录未匹配到 LRC")


def missing_offsets(text, words):
    """返回没有被逐字单元覆盖的正文字符起点，偏移与播放稿同为 UTF-16。"""
    length = len(text.encode('utf-16-le')) // 2
    covered = bytearray(length)
    for word in words:
        start, end = word['from'], word['to']
        if not 0 <= start < end <= length:
            raise ValueError(f'无效的 UTF-16 区间 [{start}, {end})')
        covered[start:end] = b'\x01' * (end - start)
    offset = 0
    for char in text:
        end = offset + (2 if ord(char) > 0xffff else 1)
        if (char.isalnum() or char == 'ー') and not all(covered[offset:end]):
            yield offset
        offset = end


def audit(plays):
    totals = Counter()
    issues = []
    for play in plays:
        missing_lines, partial = [], {}
        count = 0
        for row, line in enumerate(playback_lines(play)):
            count += 1
            words = line.get('words') or []
            if not words:
                missing_lines.append(row)
                continue
            totals['wordUnits'] += len(words)
            totals['pointCues'] += sum(w['start'] == w['end'] for w in words)
            offsets = list(missing_offsets(line['text'], words))
            if offsets:
                partial[row] = offsets
                totals['charactersOutsideUnits'] += len(offsets)
        totals['songs'] += 1
        totals['lines'] += count
        totals['lineOnlyRows'] += len(missing_lines)
        totals['partialRows'] += len(partial)
        if not count or missing_lines or partial:
            issues.append({'musicId': play['musicId'], 'lines': count,
                           'lineOnlyRows': missing_lines, 'missingOffsetsByRow': partial})
    return {
        'songs': totals['songs'], 'fullyCoveredSongs': totals['songs'] - len(issues),
        'lines': totals['lines'], 'wordTimedLines': totals['lines'] - totals['lineOnlyRows'],
        'lineOnlyRows': totals['lineOnlyRows'], 'partialRows': totals['partialRows'],
        'charactersOutsideUnits': totals['charactersOutsideUnits'],
        'wordUnits': totals['wordUnits'], 'pointCues': totals['pointCues'],
        'issues': issues,
    }


def inputs():
    catalog = json.loads((ROOT / 'catalog.json').read_text(encoding='utf-8'))
    for song in catalog['songs']:
        path = ROOT / song['directory'] / 'lyrics.json'
        play = json.loads(path.read_text(encoding='utf-8'))
        if play['musicId'] != song['musicId']:
            raise ValueError(f'歌曲编号与目录不符 {path}')
        yield play


if __name__ == '__main__':
    print(json.dumps(audit(inputs()), ensure_ascii=False, indent=2))
