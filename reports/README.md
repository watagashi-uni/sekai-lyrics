# reports 目录说明

这里放来源清单、检索批次、校准与复核记录。播放数据不读取本目录，移动或新增这里的文件不会改变 `playback/` 的哈希。

## 目录

| 位置 | 内容 | 谁写入 |
| --- | --- | --- |
| `source-history-audit.json`、`source-history-audit.csv`、`word-timing-followup.csv`、`qq-word-candidates.csv` | 四份来源与检索清单，随维护持续更新。JSON 的 `searchBatches` 只引用批次文件，不再复制批次内容 | `scripts/build-source-history-audit.py` |
| `word-timing-search/` | 逐字补查、文字／注音复核等按歌曲记录的批次，文件名为 `<日期>-<主题>.json` | 手写或各补查脚本的输出；生成器读取全部文件 |
| `singer-search/` | MoeSekai、Sekaipedia 分唱检索批次，文件名为 `<moesekai\|sekaipedia>-<日期>.json` | `scripts/import-sekaipedia-singers.py` 等；生成器读取全部文件 |
| `review/` | 校准与复核的说明文档（含句首校准的分批进度表） | 手写 |
| `evidence/` | 单曲或单批次的对齐与核对证据 | 手写或脚本输出 |
| `cos-publish/` | 手动发布到 COS 时留下的发布记录，文件名为 `[<ID>-]<日期>[-<提交>].json` | 手写 |
| `archive/` | 2026-11 合并与复核时的单份历史快照，结论可能已被后续批次修正，以 `CHANGELOG.md` 与各批次为准 | 不再写入 |

同一天的后续批次在文件名后依次加 `-02`、`-03`。生成器按「子目录名、去掉 `.json` 的文件名」排序合并批次。

根目录另有仍在使用的：

- `version-singers.json`（`scripts/unify-version-singers.mjs` 生成）、`version-singers-review.md`：演唱版本分唱对应结果与人工核对清单。
- `instrumental.json`：纯音乐清单。

`archive/` 中的快照：

- 合并：`merge-report.json`、`version-import.json`、`audio-version-mapping.json`、`skipped-versions.json`、`timing-comparison.json`、`timing-audio-check.json`、`focused-asr-audit.json`（说明见 `docs/merge-2026-11.md`）
- 时间轴复核：`abnormality-timing-review.json`、`audio-timing-review-2026-11-14.json`、`end-calibration-2026-11.json`、`start-calibration-2026-11.json`、`lyric-delay-screen-2026-11-28.json`、`native-word-timing-cohort-2026-11-26.json`
- 来源与分唱：`gekishou-source-review.json`、`credits-restore-2026-11-15.json`、`sekai-singers-review-2026-11-14.json`、`moesekai-six-import.json`、`moesekai-seven-audio-review.json`

## 路径约定

服务器上对齐归档中的原始记录写成 `alignment-archive/...`（相对于归档根目录），其他服务器只用“维护服务器”“备用服务器”等泛称。实际主机和路径不进仓库，见本机 `private/README.md`。

## 目录调整记录

- 2026-12：原先放在本目录下的批次移入子目录，例如 `reports/word-timing-search-<名称>.json` → `reports/word-timing-search/<名称>.json`、`reports/moesekai-singer-search-<日期>.json` → `reports/singer-search/moesekai-<日期>.json`、`reports/cos-publish-<名称>.json` → `reports/cos-publish/<名称>.json`、根目录 `PROGRESS.md` → `reports/review/start-calibration-2026-11-progress.md`。
- 2026-12-13：上列历史快照从本目录根部移入 `archive/`，仓库内引用已同步；删除 Excel 覆盖清单 `lyrics-coverage.xlsx` 及其生成脚本；`source-history-audit.json` 的 `searchBatches` 改为只存引用。
