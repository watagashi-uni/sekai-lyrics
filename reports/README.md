# reports 目录说明

这里放来源清单、检索批次、校准与复核记录。播放数据不读取本目录，移动或新增这里的文件不会改变 `playback/` 的哈希。

## 目录

| 位置 | 内容 | 谁写入 |
| --- | --- | --- |
| `source-history-audit.json`、`source-history-audit.csv`、`word-timing-followup.csv`、`qq-word-candidates.csv` | 四份来源与检索清单，随维护持续更新 | `scripts/build-source-history-audit.py` |
| `word-timing-search/` | 逐字补查、文字／注音复核等按歌曲记录的批次，文件名为 `<日期>-<主题>.json` | 手写或各补查脚本的输出；生成器读取全部文件 |
| `singer-search/` | MoeSekai、Sekaipedia 分唱检索批次，文件名为 `<moesekai\|sekaipedia>-<日期>.json` | `scripts/import-sekaipedia-singers.py` 等；生成器读取全部文件 |
| `review/` | 校准与复核的说明文档（含句首校准的分批进度表） | 手写 |
| `evidence/` | 单曲或单批次的对齐与核对证据 | 手写或脚本输出 |
| `cos-publish/` | 手动发布到 COS 时留下的发布记录，文件名为 `[<ID>-]<日期>[-<提交>].json` | 手写 |

同一天的后续批次在文件名后依次加 `-02`、`-03`。生成器按「子目录名、去掉 `.json` 的文件名」排序合并批次。

## 根目录下的单份报告

仍在使用：

- `lyrics-coverage.xlsx`：Excel 覆盖清单，`scripts/build-coverage-xlsx.py` 单独生成，是独立快照。
- `version-singers.json`（`scripts/unify-version-singers.mjs` 生成）、`version-singers-review.md`：演唱版本分唱对应结果与人工核对清单。
- `instrumental.json`：纯音乐清单。

合并与复核时的历史快照（结论可能已被后续批次修正，以 `CHANGELOG.md` 与各批次为准）：

- 合并：`merge-report.json`、`version-import.json`、`audio-version-mapping.json`、`skipped-versions.json`、`timing-comparison.json`、`timing-audio-check.json`、`focused-asr-audit.json`
- 时间轴复核：`abnormality-timing-review.json`、`audio-timing-review-2026-11-14.json`、`end-calibration-2026-11.json`、`start-calibration-2026-11.json`、`lyric-delay-screen-2026-11-28.json`、`native-word-timing-cohort-2026-11-26.json`
- 来源与分唱：`gekishou-source-review.json`、`credits-restore-2026-11-15.json`、`sekai-singers-review-2026-11-14.json`、`moesekai-six-import.json`、`moesekai-seven-audio-review.json`

## 2026-12 目录调整

原先全部放在本目录下的批次已移入子目录，文件内容不变，仓库内引用已同步：

- `reports/word-timing-search-<名称>.json` → `reports/word-timing-search/<名称>.json`
- `reports/moesekai-singer-search-<日期>.json` → `reports/singer-search/moesekai-<日期>.json`
- `reports/sekaipedia-singer-search-<日期>.json` → `reports/singer-search/sekaipedia-<日期>.json`
- `reports/cos-publish-<名称>.json` → `reports/cos-publish/<名称>.json`
- 根目录 `PROGRESS.md` → `reports/review/start-calibration-2026-11-progress.md`

`lyrics-coverage.xlsx` 是此前生成的快照，表内文字可能仍写旧文件名，按上表对应即可。
