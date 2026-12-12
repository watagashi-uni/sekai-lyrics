# Sekai Lyrics 维护规则

本仓库维护游戏版同步歌词及其来源记录。开始修改前阅读 `docs/maintenance.md`、`docs/format.md` 和 `docs/sources.md`；上级目录的工作区规则同样适用。

## 来源与检索历史必须持续维护

以后新增、修改、删除或复核歌词、译文、注音、分唱、逐句轴、逐字轴，以及搜索新的歌词来源时，都要维护相关记录。即使只查了来源、没有采用任何结果，也必须留下检索历史，避免重复搜索。

每次相关工作都检查并同步以下四份文件；不受影响的内容不必重写：

- `reports/source-history-audit.json`：逐曲详细证据、当前来源、历史检索结果和统计。
- `reports/source-history-audit.csv`：全部歌曲的来源、逐字覆盖及检索状态总表。
- `reports/word-timing-followup.csv`：当前没有逐字的歌曲及下一步建议。补入逐字后移出；撤下全部逐字后加入。
- `reports/qq-word-candidates.csv`：已保存的 QQ QRC 候选及其核验状态。保留未采用、失效和被否决候选的历史及原因，不因当前不可用而直接删除记录。

### 每次检索要记录什么

至少记录歌曲 ID、检索日期、平台、搜索词、候选记录 ID／链接、标题与歌手、是否实际拉取、返回格式（LRC／QRC／YRC／KRC 等）、是否包含歌词逐字单元、采用或未采用的原因，以及证据文件位置。区分网络失败、接口失败、空结果、无逐字、版本不匹配和对齐失败。

采用来源时，同时更新 `lyrics/<四位ID>/sources.json`，明确该来源用于文字、译文、逐句时间还是逐字时间；保存记录 ID、版本及时间映射依据。撤下的轴改标为历史来源并说明原因。逐字来源不止一个时，尽可能记录其对应行或时间段，不能只写平台名。

检索历史应保存在仓库内可追溯的 JSON 证据中，并在总表中关联；不要只写在聊天、临时目录或远端日志里。必要时扩展现有清单结构和生成脚本，以容纳新的搜索批次、核验结论及证据。远端原始记录可以保留路径引用，但关键结论和来源编号要写回仓库。不得提交凭据、音频、模型或整套原始资源库。

### 状态不能混淆

- “搜索命中”“实际拉取”“有原生逐字”“匹配当前游戏录音”“已采用”是不同状态。
- 搜到 QRC 不代表可用，必须核对同曲、歌手／录音版本、剪辑和时间映射；元数据或署名单元不算歌词逐字。
- 拉取过网易云普通 LRC，不代表检查过 YRC。只有存在相应请求及结果证据，才能标记逐字接口已查。
- 没找到记录只能标记“未找到证据／待核查”，不能写成“从未搜索”或“平台没有歌词”。
- 部分行有逐字不代表全曲逐字齐全；统计必须依据当前 `lyrics.json`。
- 历史映射成功不保证当前仍在使用；保留历史日期，区分旧快照与当前状态。

## 生成清单的注意事项

`scripts/collect-source-history.py` 在 yokohama 上只读收集历史元数据，`scripts/build-source-history-audit.py` 将其与本地当前歌词汇总。调用示例见生成脚本的说明。维护服务器、远端路径和发布工具的本地备忘见 `private/README.md`（该目录不进 Git）。

生成器会自动合并 `reports/word-timing-search/*.json` 中按歌曲记录的补查批次及维护决定，以及 `reports/singer-search/*.json` 中的分唱检索。新的逐字补查批次命名为 `reports/word-timing-search/<日期>-<主题>.json`，分唱检索命名为 `reports/singer-search/<moesekai|sekaipedia>-<日期>.json`；其他报告的放置位置见 `reports/README.md`。新增检索先写入批次文件，再重建四份清单。重建后检查新增记录、否决理由及证据链接均已带入。远端收集范围有限，审计日期和证据覆盖应以实际输入为准。

清单至少核对：歌曲 ID 唯一、总数与 `catalog.json` 一致、逐字覆盖与当前播放数据一致、跟进表与当前无逐字歌曲集合一致、QRC 候选可追溯到实际拉取证据。历史报告不必改写成新结论，但必须链接后续修正。

## 歌词修改后的交付

1. 同步相关 `lyrics.json`、独立 LRC、`game.bilingual.json` 和 `sources.json`；保持译文对应、注音偏移及分唱版本正确。
2. 不补造逐字时间，不按字数平均拆时间，不把重复句的时间套到另一遍副歌。
3. 文字或注音改变时按维护文档重新生成罗马音（`add-romaji.py --only <ID>`，只跑新增或修改的歌曲）；同步 `catalog.json`、上述四份清单以及受影响的 README 统计。更新说明写入 `CHANGELOG.md`（按日期分节，新的在前），README 只保留当前统计和使用说明，不再追加更新段落。
4. 执行 `node scripts/build-playback.mjs`、`node scripts/validate.mjs`；涉及演唱版本格式时执行 `node scripts/test-version-schema.mjs`。仅维护检索记录时核验清单，不必重建播放资源。
5. `reports/lyrics-coverage.xlsx` 是独立历史快照，不能因更新 CSV／JSON 就声称 Excel 已更新。
6. 获准发布 COS 时，在维护服务器上用 `scripts/publish-cos.py` 增量发布（先 `--dry-run` 核对改动范围，单曲用 `--only`），见 `docs/maintenance.md` 的“增量发布”。推送到 GitHub `main` 后，yokohama 上的 `sekai-lyrics-publish.timer` 会在 10 分钟内自动构建并发布，因此推送 `main` 即等于发布 COS。脚本先上传新增哈希文件并回读校验，最后更新 `version.json`，不覆盖、不删除已有哈希资源。
