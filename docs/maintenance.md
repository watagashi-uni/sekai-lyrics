# 更新与校验

`lyrics/<四位音乐ID>/lyrics.json` 是播放资源的维护入口。LRC 和 `game.bilingual.json` 是可独立使用的成品，不会由构建脚本自动互相转换。

更新歌曲时：

1. 更新对应成品文件，保留参考版本、音频起点和来源信息。
2. 逐字单元只能使用实际保存的时间，核对 UTF-16 文字范围和发生位置；不能因为一句歌词相同，就误套另一遍副歌的时间。
3. 保留原项目分唱及来源署名，必要时同步更新 `sources.json`。作词、作曲由播放器从游戏 master 读取，歌词 `credits` 仅维护译者等来源署名。作词、作曲和编曲字段均省略。
4. LRC 歌曲的译文要逐行对应：`translationLrc` 的每一行使用所翻译原文行的时间标签，同一时间标签只有一行；一句译文跨几行原文时按原文行拆开，拆不开的整句放在第一行。`game.lrc`、`game.zh-CN.lrc` 与 `lyrics.json` 的 `lrc`、`translationLrc` 必须完全一致。
5. 运行 `python3 scripts/update-catalog.py` 更新 `catalog.json` 的统计。
6. 更新罗马音：`uv run --no-project --with Janome==0.5.0 python scripts/add-romaji.py --only 797,562`，只填这次新增或修改过文字、注音的歌曲 ID。内容不变的文件保持原字节（行尾换行、缩进和已保存的 `cueStart` 都不动），不带 `--only` 处理整库，用于核对：应当是 0 个文件改动。改正文字形时，同步 `romaji.sekaipedia.json` 中同一行的文字，否则匹配不上，会退回自动生成。LRC 行首改动时，同步 `rubyLines`／`romajiLines` 的 `cueStart`。
7. 执行 `node scripts/build-playback.mjs` 和 `node scripts/validate.mjs`。
8. 发布：推送到 GitHub `main` 后自动发布；需要手动发布时用 `scripts/publish-cos.py` 增量上传（见下文）。

## 增量发布

每首歌是一个按内容哈希命名的文件，`version.json` 只是“音乐 ID → 哈希”的指针。改一首歌只会改变这一首的哈希，所以只需上传这一首的新文件，再更新 `version.json`。

`scripts/publish-cos.py` 以 COS 上当前的 `lyrics/version.json` 为基准，不需要另存“上一版索引”：

```sh
# 在维护服务器的仓库检出中，先 build-playback，再用装有 boto3、brotli 的 Python 运行：
python scripts/publish-cos.py --dry-run     # 列出与线上不同的歌曲
python scripts/publish-cos.py               # 发布全部改动
python scripts/publish-cos.py --only 1,226  # 只发布这几首，其余保持线上版本
```

- 只上传哈希与线上不同、且 COS 上还没有的 `<musicId>.<hash>.json`（Brotli、`immutable`），逐个回读校验；最后写 `version.json`。
- 已发布的哈希文件不覆盖、不删除，持有旧索引的客户端仍可读取。
- 本地缺少线上已有的歌曲时默认拒绝发布，确需下架时加 `--allow-remove`。
- `--only` 写出的 `version.json` 是线上索引加指定歌曲的新哈希，与仓库中的 `playback/version.json` 不同，属预期情况。
- `version.json` 使用 `Cache-Control: no-cache`：浏览器每次用 ETag 重新验证（通常是 304）。前端最多每分钟重新验证一次索引，哈希变了才拉新文件；没变就沿用缓存。
- COS 客户端取自 `sekai_zh.publish.client()`，从 `$SEKAI_ZH_ROOT` 导入，未设置时取运行该脚本的虚拟环境所在项目；脚本本身不读取、不输出凭据。维护服务器上的实际环境见 `private/README.md`（不进 Git）。

### 推送后自动发布

维护服务器每 10 分钟用 `git ls-remote` 查看 GitHub `main`。出现新提交后，它在独立检出中依次执行 `node scripts/build-playback.mjs`、`node scripts/validate.mjs` 和 `scripts/publish-cos.py`，所以推送到 `main` 后最多约 10 分钟就会上线。任一步失败都不会更新 `version.json`；失败的提交不会每次检查都重试，修复后推送新提交即可。

- 自动发布会运行仓库中的这三个脚本，并持有 COS 写权限，所以能推送 `main` 的人等同于能发布 COS。不要改动这三个脚本的位置和调用方式。
- 定时任务、日志、重跑和暂停的具体做法只记在本机 `private/README.md`，部署文件在 `private/deploy/`，均不进 Git。

`add-furigana.mjs` 默认从每首歌的 `game.bilingual.json` 提取读音。有原项目完整数据时，可传入 `music_<ID>.json` 所在目录，从相同歌词的完整版和其它演唱版本补齐读音。`lyrics.json` 中已保存的读音（曾用完整数据补齐或人工修正过）一律保留，脚本只给还没有读音的位置补读音；文字改动过的行按新文字重新提取。`--only 795,402` 只处理指定歌曲；`--rebuild` 丢弃已保存的读音、按本次输入重新推导，输入不全时会删掉读音，一般不用。内容未变的文件不改写。播放 LRC 拆分原项目歌词行时，先恢复原项目整行的读音，再按时间和匹配片段映射到各播放行。重建播放文件时直接运行 `build-playback.mjs`，它会保留 `lyrics.json` 中已经保存的注音。

歌曲当て字等复核结果写入 `readings.reviewed.json`，记录来源并按完整文字匹配；它优先于上游注音和罗马音。131／388 的替换证据、旧行分组及源视频到游戏音频的偏移见 `reports/archive/gekishou-source-review.json`。当前两版逐字按实装人声分析，不能重新套用已停用的 QQ 逐字轴。短版 0131 的 23 行与长版 0388 第 8 至 30 行是同一段录音，长版的句界和词点都晚 139.2 秒。长版前七行单独校准，两处间奏和结尾保留清屏标签。逐行证据见 `reports/evidence/2026-12-28-game-vocals-11.json`。回归检查：`uv run --no-project --with Janome==0.5.0 python scripts/test-reviewed-readings.py`，验证间奏清空、两版时间关系，以及旧来源重新导入时修正不会丢失。

只复核文字、注音而未检索逐字的批次（`reports/word-timing-search/*.json`）在歌曲项中写 `"wordTimingSearch": false`，来源清单不会把它算作逐字补查，也不改变无逐字歌曲的建议下一步。

## 从已有游戏版映射补逐字

在维护服务器上只读采集选定游戏版本的历史成品、源单元和剪辑映射。采集文件用于本地复核，采用的记录号、归档文件哈希、行号和原生时刻写入来源清单。

同一首歌的游戏演唱版本共用逐字轴。来源录音可以是游戏中实装的任一版本。用该录音核对唱段及重复次序，确认原生词点能映射到共用游戏剪辑后再写入。来源记录应区分逐字来源对应的演唱版本和用于对齐的游戏版本。

两个采集器从 `$LYRICS_ARCHIVE`（对齐归档的根目录）读取，输出中的服务器路径改写为相对的 `alignment-archive/...`。`<server>` 与 `<archive>` 的实际值见 `private/README.md`。

```sh
capture_dir=$(mktemp -d)
set -o pipefail
for view in stage cuts selected-cuts provenance; do
  timeout 60 ssh -o BatchMode=yes -o ConnectTimeout=10 <server> \
    "set -o pipefail && LYRICS_ARCHIVE=<archive> python3 - $view | gzip -c" \
    < scripts/collect-native-word-timing.py | gzip -dc > "$capture_dir/$view.json"
done
timeout 60 ssh -o BatchMode=yes -o ConnectTimeout=10 <server> LYRICS_ARCHIVE=<archive> python3 - \
  < scripts/collect-source-history.py > "$capture_dir/history.json"
python3 scripts/recover-native-word-timing.py \
  "$capture_dir/stage.json" "$capture_dir/history.json" "$capture_dir/preview.json" \
  --cuts "$capture_dir/cuts.json" --cuts "$capture_dir/selected-cuts.json" \
  --provenance "$capture_dir/provenance.json" --date YYYY-MM-DD
```

先复核预览中的重复句、剪接点和分段平移，再将输出改为仓库内的新批次报告并加 `--write`。可用 `--only` 指定歌曲 ID。脚本保留歌词、译文和分唱，匹配时跳过缺少原生时刻的括号内内容，遇到剪接只保留可验证的单元。批次归档复核记录使用 `wordTimingSearch: false`，已拉取的 QQ 记录另列采用结果和原始证据。

同一个已采用的 QQ 记录还有原生单元时，可在维护服务器上通过采集器的 `qq-records --ids 124 207` 导出指定歌曲的 QRC，传给导入器的 `--qq-records`。仅在原生毫秒值和文字均能对应现有游戏版单元、且至少三句已采用歌词能约束同段时钟时，才从锚点覆盖范围内补入单元。映射参数、锚点、原生文件哈希和播放文件校验值写入报告。

写入后先运行 `python3 scripts/update-catalog.py`，再将同一份 `history.json` 传给 `scripts/build-source-history-audit.py`，最后构建并校验播放资源。

构建脚本会按 `lyrics.json` 的原始字节计算 SHA-256，取前 16 个十六进制字符作为文件名。仅改变 JSON 排版也会改变哈希。已发布的哈希文件不覆盖。仓库的 `playback/` 只保留当前 `version.json` 引用的文件，构建时自动删除其余旧哈希文件；COS 上的旧文件不删除，供缓存着旧索引的客户端读取。

本仓库只收录可分享的文档和歌词成品；上传凭据、环境配置、音频、模型检查点、内部运行目录，以及服务器名、服务器路径和部署信息不应进入 Git。服务器上的原始记录用 `alignment-archive/...` 等相对路径引用。

## 全库筛查歌词延迟

运行 `python3 scripts/screen-lyric-delay.py /tmp/lyric-delay.json`，把历史声学起点与当前播放文件按演唱版本和有序原文重新匹配。正值表示当前显示比声学起点晚。可通过 `--consensus-dir` 补入已保存的 `*/evidence/consensus-report.json`，通过 `--ordered-upstream-comparison` 补入同演唱的上游逐句比较。用 `--review-batch` 从旧到新关联逐曲实装复核报告，脚本会校验每首歌最后一份复核报告记录的播放文件哈希。

历史中位数在歌词起点后来分段变动、演唱版本不同或无法可靠重连时标为未知。筛查候选须核对实装各唱段及每处剪辑，再依据可信的同录音原生词点修正。筛查脚本只输出报告。[首次全库筛查](../reports/archive/lyric-delay-screen-2026-11-28.json)

实装复核排除延迟时，可记录 `delayReviewStatus: "no_delay_confirmed"` 与当前播放哈希。生成报告保留历史筛查证据，并把该曲移出剩余延迟候选。

`remainingLocalOnsetLeads` 列出等待实装复核的有逐字歌曲。只有历史同录音模型在至少两条不同的句子各给出 450 毫秒或更大的疑似延迟，且置信度至少 0.8 时才列入。逐句复核时要听连同前句的音轨，确认模型抓到本句的首音再改时间。

## 从 Sekaipedia 补行内分唱

1. 从 [List of songs](https://www.sekaipedia.org/wiki/List_of_songs) 找歌曲页链接。用本地曲名、已存的来源链接或罗马音来源定位候选，再用歌曲页的 **Song ID** 对照 `catalog.json`。按 JP master 的 `musicVocals` 选出本地已有游戏时间轴、需要补分唱的 `vocalId`。
2. 抓取普通歌曲页的 HTML。解析器读取歌词表里的日文原词，纯英语歌词表读取英文原词。优先取 `data-singers` 和 `data-backing`，旧版取 `text-color` 的歌手名称。歌手别名和团体成员按 Sekaipedia 的定义换算成角色 ID，再用游戏 master 核对演唱类型及阵容。见 [Sekaipedia 颜色与团体定义](https://www.sekaipedia.org/wiki/Module:LyricColor/data)。
3. 先试跑并检查报告里的分页、阵容和歌词对应。匹配忽略大小写、空白和标点，保留本地显示文字。重复歌词由前后的唯一歌词约束；可能对应不同歌手的行留待复核。导入支持补上缺失标记，以及把歌手集合一致的整句标记细化为行内片段。优先保留已有行内分唱。
4. 写入后核对默认版的 `lyrics.json` 和 `game.bilingual.json`。附加版分唱写入 `versions[].singers`，沿用默认版播放行。LRC 默认版需要显示分唱时转为双语 JSON，沿用既有行的时间、译文、注音、罗马音和逐字单元。独立 LRC 继续提供原来的歌词和时间轴。

### 输入与运行

网页快照保存在临时目录。目录中需要以下文件。

| 文件 | 内容 |
| --- | --- |
| `index.html` | 原始歌曲目录 HTML，用于记录目录修订号和候选链接 |
| `targets.json` | 以歌曲 ID 字符串为键。每项包含 `title`、`directory`（如 `lyrics/0119`）、`vocalIds`（整数数组）、`candidates`（以 Wiki 页名为键的对象） |
| `pages.json` | 以候选 Wiki 页名为键。每项记录 `url`、`httpStatus`，可附 `attempts`。成功时另记录 `resolvedUrl`、`cacheKey`、`sha256`（未压缩 HTML 的哈希） |
| `html/<cacheKey>` | 成功返回的 UTF-8 HTML，使用 gzip 保存 |

从同一个 JP master `dataVersion` 读取 `musicVocals`、`gameCharacters`、`outsideCharacters`，分别保存为 master 输入目录中的 `vocals.json`、`characters.json`、`outside.json`。

```sh
capture_dir=/tmp/sekaipedia-capture
master_dir=/tmp/sekaipedia-master
master_version=7.1.0.60
batch_date=$(date +%F)

uv run --no-project --with lxml python scripts/import-sekaipedia-singers.py \
  "$capture_dir" "$master_dir" /tmp/sekaipedia-singers-preview.json \
  --master-version "$master_version"

uv run --no-project --with lxml python scripts/import-sekaipedia-singers.py \
  "$capture_dir" "$master_dir" "reports/singer-search/sekaipedia-$batch_date.json" \
  --master-version "$master_version" --date "$batch_date" --write

python3 scripts/update-catalog.py
python3 scripts/build-source-history-audit.py /tmp/source-history.json
node scripts/build-playback.mjs
node scripts/validate.mjs
node scripts/test-version-schema.mjs
```

将示例中的 `master_version` 换成实际输入的版本。试跑可用 `--ids 119 303 802` 指定歌曲。同一天的后续批次可在报告名里依次追加 `-02`、`-03` 等后缀，保留旧报告对应的来源链接。导入会在各曲 `sources.json` 记录页面修订、分页、`vocalId` 和已采用的零基播放行。重建来源清单所需的历史输入按 `scripts/build-source-history-audit.py` 开头的命令从维护服务器收集。逐曲证据和采用结果见[首次分唱核查](../reports/singer-search/sekaipedia-2026-11-15.json)。

## 2026-11 合并时期的工具

多演唱版本合并、上游时间比较和音频映射等一次性工具的说明与当时的结论见 [2026-11 合并记录](merge-2026-11.md)。
