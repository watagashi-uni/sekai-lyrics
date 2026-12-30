# Sekai Lyrics

Project SEKAI 游戏音频用的同步歌词成品，包含日文、已有的中文译文、原项目的分唱标记，以及可用的逐字／逐词时间轴。

## 来源

- **歌词文本与中文译文**：大多来自 [pjsk.moe](https://pjsk.moe/) 的歌词项目（下文称“原项目”），包括日文歌词、中文译文及译者署名、分唱标记和注音。原项目的上游资料如 Sekaipedia 记录在各歌曲的 `sources.json` 中。
- **时间轴**来自 QQ音乐、网易云音乐、酷狗音乐、LRCLIB 等音乐平台的逐字／逐句歌词，按游戏音频匹配剪辑与时间偏移。部分歌曲按游戏录音的音素和频谱标注逐字，另有官方 MV 和字幕等来源。声学估计会在难分的连音处保留词组，具体方法见各曲来源记录。

每首歌的具体来源见 `sources.json` 和 `lyrics.json`。

下表反映当前仓库中的播放数据。逐次修正见 [更新记录](CHANGELOG.md)。

| 项目 | 数量 |
| --- | ---: |
| 已收录歌曲 | 739 |
| 附加演唱版本 | 158 |
| 带附加版本的歌曲 | 119 |
| 默认及附加播放版本合计 | 897 |
| 使用 Sekaipedia 人工罗马音的行 | 17,613 |
| 使用复核修正罗马音的行 | 618 |
| 使用自动生成罗马音的行 | 3,070 |
| 带ふりがな的歌曲 | 718 |
| 带ふりがな的歌词行 | 18,110 |
| 有逐字时间轴并可用于播放的歌曲 | 739 |
| 每行正文均有逐字覆盖的歌曲 | 739 |
| 播放 JSON 中有逐字时间轴的歌词行 | 22,853 |
| 播放 JSON 中的逐字／逐词单元 | 236,435 |
| 使用带分唱信息的双语 JSON 的歌曲 | 503 |
| 使用 LRC 的歌曲 | 236 |

“有逐字”表示至少一行有逐字单元。“每行正文均有逐字覆盖”要求每一行都有时间单元，并且正文中的字母、数字、汉字、假名和长音符号都落在单元范围内。标点和空格不单独计数。一个单元可以对应一个字、一个词或一组连读的音。只有起点的单元按[格式说明](docs/format.md)瞬时高亮。覆盖统计不衡量听感误差。

运行 `python3 scripts/check-word-coverage.py` 可从当前播放稿复算覆盖情况。结果中的 `issues` 列出仍需核对的歌曲编号、从 0 开始的行号与正文缺字的 UTF-16 偏移。

## 下载与目录

- [来源与检索历史清单](reports/source-history-audit.csv)汇总当前时间轴来源、QQ 搜索与拉取结果、网易云记录编号、MoeSekai 和 Sekaipedia 分唱核查及证据路径。[详细证据](reports/source-history-audit.json)、[无逐字跟进表](reports/word-timing-followup.csv)、[已保存 QQ QRC 候选](reports/qq-word-candidates.csv)。
- [歌曲目录](catalog.json)：歌曲 ID、标题、播放版本、时长、逐字覆盖及来源摘要。
- [`lyrics/`](lyrics/)：按音乐 ID 分目录的歌词成品。
- [`playback/`](playback/)：可直接用于静态托管、按内容哈希命名的播放资源。
- [2026-11 合并报告](reports/archive/merge-report.json)（[说明](docs/merge-2026-11.md)）：罗马音、时间轴改动、版本来源统计及尚未解决的项目；逐行明细链接见报告。
- [更新记录](CHANGELOG.md)：合并后的歌词、注音、分唱与时间轴修正，新的在前。
- [无逐字歌曲句尾校准记录](reports/review/end-calibration-2026-11.md)：2026-11 按游戏人声轨校准不在 sekai_lyrics `timed/` 中的 515 首歌，含方法与置信门槛、逐首汇总、修改明细和待复核清单；逐行改前／改后与依据见[校准报告](reports/archive/end-calibration-2026-11.json)。
- [句首校准记录](reports/review/start-calibration-2026-11.md)：2026-11 沿用句尾校准方法、按人声起声校准 `catalog.json` 中 706 首（16 首当时已人工复核的歌除外）的句首，含规则、逐首汇总、修改明细和待复核清单；逐行依据见[校准报告](reports/archive/start-calibration-2026-11.json)，分批进度见[进度表](reports/review/start-calibration-2026-11-progress.md)。
- [整首偏移待复核清单](reports/review/whole-song-offset-review-2026-11.md)：句尾校准中因整体映射偏移整首待复核的歌曲、216 的映射修正方法与核对位置、各首偏移初测与初步归类，以及已按此方法修正的歌曲。
- [格式说明](docs/format.md)、[播放接入](docs/playback.md)、[来源与使用说明](docs/sources.md)、[更新步骤](docs/maintenance.md)。

纯音乐清单见 [instrumental.json](reports/instrumental.json)。本仓库不包含音频或视频。

仓库结构：

```text
catalog.json   # 歌曲目录
lyrics/<ID>/   # 每首歌的歌词成品与来源（见下）
playback/      # 由 lyrics/ 生成的播放资源；推送 main 后自动发布到 COS
reports/       # 来源清单、检索批次、校准与复核记录，见 reports/README.md
scripts/       # 生成、校验、导入与发布脚本
docs/          # 格式、播放接入、来源与维护说明
CHANGELOG.md   # 更新记录
AGENTS.md      # 维护规则
```

每首歌的目录示例：

```text
lyrics/0003/
  lyrics.json             # 前端使用的精简播放数据，包含可用的逐字轴
  game.lrc                # 日文逐句 LRC
  game.zh-CN.lrc          # 中文逐句 LRC
  game.enhanced.lrc       # 有逐字数据的行带内联时间标签
  game.bilingual.json     # 原项目歌词、分唱、注音与逐句时间（存在时）
  sources.json            # 已保存的来源信息
  romaji.sekaipedia.json  # Sekaipedia 人工罗马音输入（存在时）
  readings.reviewed.json  # 复核过的注音与罗马音（存在时）
  versions.reviewed.json  # 附加演唱版本的人工结论（存在时）
  moesekai.source.json    # MoeSekai 来源记录（存在时）
```

字段说明见[格式说明](docs/format.md)。

## 时间轴与版本

**全部游戏时间轴均从选定游戏音频文件的起点开始，包含前置空白。** 用 `audio.currentTime` 直接同步，不再减去 `fillerSec` 或 `filterSec`。如自行裁掉音频开头，则需要同步减去裁切秒数。

每首歌保留一个选定游戏版本作为默认，`vocalId` 或 `assetbundle` 表示该版本。所有演唱版本共用同一条伴奏和时间轴，只是歌手不同；已核验的附加演唱版本放在可选的 `versions` 中，只保存时长、演唱者和每个默认行的分唱（`singers`，按默认行下标）。分唱只用于它所属的版本。

## 生成播放资源

Node.js 20 或以上，无需安装依赖：

```sh
node scripts/build-playback.mjs
node scripts/validate.mjs
```

`playback/version.json` 列出每首歌的内容哈希，歌曲资源为 `<musicId>.<hash>.json`。更新时先上传歌曲文件，最后上传 `version.json`；`scripts/publish-cos.py` 只上传与线上不同的歌曲，用法见[更新步骤](docs/maintenance.md#增量发布)。

## 当前边界

- 这些数据是现有成果的整理与播放映射，不代表已经逐字人工听审，也不承诺收齐全部和声、拟声词或所有翻唱版本。
- 带逐字的句子按原始时间单元播放；文字对应关系不能可靠确认的部分保留逐句显示。
- 明确标注“重复两次”且来源确有两段对应时间轴的行，会在播放文本里展开；保留的双语原项目文件仍可用来核对原文。
- `ÅMARA(大未来電脳)` 的部分人造语采用 `XXXXXX` 占位并保留对应时间。
- 部分歌曲没有中文译文，或者只有部分句子有译文。播放器应允许隐藏译文。
- 原项目未提供歌词的 `イガク`（515）和 `アンヘル`（562）以已保存的平台歌词和第三方译文提供 LRC。

歌曲、歌词、译文及上游资料的权利归各自权利人；本仓库没有为所有内容声明统一的开源许可，具体以已记录的上游许可和权利人授权为准。
