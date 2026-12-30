# 更新记录

记录歌词、译文、注音、分唱和时间轴的修正，新的在前。当前统计见 [README](README.md)。逐曲来源见各曲 `sources.json` 与 [来源与检索历史清单](reports/source-history-audit.csv)。

## 2026-12-30

- 收录 7.2.0.51 的 7 首新曲，共 241 行双语歌词、2,956 个逐字／逐词单元，均以虚拟歌手版为默认版本。《メンタルチェンソー》（823）、《クローバー♧クラブ -C♧C-》（771）、《アイラ》（832）、《今はいいんだよ。》（822）采用 QQ音乐同录音的原生逐字，按剪口映射后用游戏人声校准。《骸骨楽団とリリア》（768）、《デイバイデイズ》（821）、《テレパシ》（806）以平台逐字作初值，按游戏人声逐字重定，属声学估计。《デイバイデイズ》的二重唱没有逐行歌手来源，行内未标歌手。5 首 SEKAI 版的分唱待补。[逐字证据](reports/evidence/2026-12-30-new-songs-vocal-alignment.json) · [来源与检索](reports/word-timing-search/2026-12-30-new-songs.json)
- 《アイラ》（832）的中文译文改为 Claude Opus 5.6 的译文，23 行全部重译。原先采用的网易云译文有四处与日文不符，已撤下，来源记录保留。原文、注音和时间轴不变。
- 更换 8 首取自网易云的中文译文，共 338 行，只改译文。《初音ミクの激唱》（388）、《ジグソーパズル》（796）改用 MoeSekai 译文（雪莹ちゃん）。《テレパシ》（806，Fir）、《今はいいんだよ。》（822，咕咕雞）、《アンヘル》（562，池夏爻律）、《イガク》（515，月勳）、《デイバイデイズ》（821，月勳）、《メンタルチェンソー》（823，月勳）改用译者允许署名转载的投稿。《骸骨楽団とリリア》（768）、《クローバー♧クラブ -C♧C-》（771）、《まるで二重振り子のセカイ！》（827）没有找到可转载的译文，暂未更换。以后不再采用网易云译文。[检索与逐曲结论](reports/word-timing-search/2026-12-30-translations.json)
- 《骸骨楽団とリリア》（768）、《クローバー♧クラブ -C♧C-》（771）、《デイバイデイズ》（821）、《メンタルチェンソー》（823）、《まるで二重振り子のセカイ！》（827）的中文译文改为 Claude Opus 5.6 的译文，共 177 行。821、823 当日换上的转载译文有误译，译者要求不得修改，因此一并重译。至此库内不再使用网易云译文。原文、注音和时间轴不变。

## 2026-12-28

- 第 37 批核对 《ジグソーパズル》、《正解》、《敗走》、《ヘレディティ》、《再会》 的行内缺字与实唱，更新 5 首共 10 行。《ジグソーパズル》按三次实际发声校准长音和换接。《正解》补两声合唱。《敗走》把跨剪口的一个问句合回同一行。《ヘレディティ》移出两版都未唱出的引语。《再会》保留换接前的连读。第 25 至 37 批共复核 125 首。新增逐行覆盖检查，可用当前播放稿核对漏行与行内缺字。[新旧时间](reports/evidence/2026-12-28-game-cut-37.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-cut-37.json)
- 第 36 批核对 《バイオレンストリガー》、《初音ミクの消失−劇場版−》、《エメラルド》、《旅に帰る》、《レム》、《ラビットホール》、《推定ラブソング》、《オブソミート》、《アンチサイノウ》、《バカ通信》 的行内缺字与实唱，更新 10 首共 157 行。《ラビットホール》补回尾声四行和每轮短呼，复核中段英语剪口。《初音ミクの消失−劇場版−》将读音归入注音，分开高速主唱与插入的四句引语。《レム》和《推定ラブソング》分别量取叠唱与应答。《エメラルド》把剪口末音接回本句。[新旧时间](reports/evidence/2026-12-28-game-cut-36.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-cut-36.json)
- 第 35 批核对 《SAN値直葬》、《サヨナラ天国また来て地獄》、《あなたの空が泣くのなら》、《とびだせ！わんだぴょい》、《人マニア》、《少女A》、《星に一番近い場所》、《ファイター》、《0.0000034》、《花結び》 的行内缺字与实唱，更新 10 首共 25 行。《サヨナラ天国また来て地獄》移出原唱后段误映到游戏尾奏和静音的四行。《とびだせ！わんだぴょい》同步两版的「ビシバシ」和「夢叶って」。《0.0000034》保留促音停顿并复核「君の世界」。《花結び》更正助词和译文。[新旧时间](reports/evidence/2026-12-28-game-cut-35.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-cut-35.json)
- 第 34 批核对 《回る空うさぎ》、《スターナイトスノウ》、《四角い地球を丸くする》、《Fondant Step》、《Connecting》、《東京サマーセッション》、《とうほう☆ワンダーランド》、《ありのままのストーリーを》、《このまんまでいこう》、《透明なパレット》 的行内缺字与实唱，更新 10 首共 103 行。《四角い地球を丸くする》按两次实唱分别使用「思うままで」和「歩幅で」。《ありのままのストーリーを》补三处叹声，移出游戏唱段结束后的两行。《東京サマーセッション》保留台词，情绪括注归回原文。《透明なパレット》按最后一遍补回助词。[新旧时间](reports/evidence/2026-12-28-game-cut-34.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-cut-34.json)
- 第 33 批核对 《夏に透明》、《スター》、《ファイアダンス》、《スマイル*シンフォニー》、《ハローセカイ》、《アクセラレイト》、《ペンタトニック》、《吉原ラメント 再来盤》、《D/N/A》、《征け》 的行内缺字与实唱，更新 10 首共 127 行。《夏に透明》与《アクセラレイト》把切在换段处的末音接回，保留换唱角色。《ファイアダンス》复核英文接唱，《スマイル*シンフォニー》分开四处 SOS。《ペンタトニック》按实唱同步主版本和五组分唱。《D/N/A》分别测量两次「紅く」的进入。[新旧时间](reports/evidence/2026-12-28-game-cut-33.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-cut-33.json)
- 第 32 批核对 《花に風》、《オールセーブチャレンジ》、《イレヴンス》、《Blackjack》、《終焉逃避行》、《パリィ》、《フュージョン》、《花溺れ》、《アイリッド》、《プロトディスコ》 的行内缺字与实唱，更新 10 首共 187 行。《終焉逃避行》按两段不同偏移校准时间。《パリィ》和《アイリッド》恢复漏列的英文应答。《フュージョン》按游戏短句改回连读，移出完整录音剪掉的叙述行。《オールセーブチャレンジ》调回相邻两行顺序。《Blackjack》将外来语读法移至注音。[新旧时间](reports/evidence/2026-12-28-game-cut-32.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-cut-32.json)
- 第 31 批核对 《コールボーイ》、《ヘイヴン》、《如月アテンション》、《CH4NGE》、《あちこちデートさん》、《夏夜ノ唄》、《きみとぼくのレゾナンス》、《カルチャ》、《メズマライザー》、《ワールド・ランプシェード [reunion]》 的行内缺字与实唱，更新 10 首共 144 行。《カルチャ》按实装的四轮应答恢复六行，逐轮定时。《きみとぼくのレゾナンス》把剪接后一行仅剩的尾音接回前一句。《ヘイヴン》核对「可燃性」与译文。《コールボーイ》保留原有分唱插话另测叠声，核对英文接唱及尾音。[新旧时间](reports/evidence/2026-12-28-game-cut-31.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-cut-31.json)
- 第 30 批核对 《マインドブランド》、《ちがう!!!》、《Shadow Shadow》、《フューエル》、《明鏡止水》、《だめにんげんだ!》、《Henceforth》、《ダイジョブですか？》、《私は雨》、《ポッピンキャンディ☆フィーバー！》 的行内缺字与实唱，更新 10 首共 200 行。《ちがう!!!》按实际保留的声部拼接两处快唱，补尾声笑声。《だめにんげんだ!》分开曾经误用同一时间的三次反复。《フューエル》补回两组重叠应答。按游戏人声核对英文遮字、剪接差异与误植字母。[新旧时间](reports/evidence/2026-12-28-game-cut-30.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-cut-30.json)
- 第 29 批核对 《ショウタイム×オーディエンス》、《林檎売りの泡沫少女》、《心泥夢(syndrome)》、《オペラ！スペースオペラ！》、《サイバーパンクデッドボーイ》、《Supernova》、《抜錨》、《ハッピーチートデー》、《あいのうた》、《成敗いたAAAAAす！》 的行内缺字与实唱，更新 10 首共 76 行。《Supernova》按游戏原稿补回两句问候及原分唱。《林檎売りの泡沫少女》区分两次不同歌词的剪接。《サイバーパンクデッドボーイ》补入与播报重叠的两声短叹。《ハッピーチートデー》按实装人声结束位置撤下尾奏上的一行。[新旧时间](reports/evidence/2026-12-28-game-cut-29.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-cut-29.json)
- 第 28 批核对 《ラッキー☆オーブ》、《limbo》、《くうになる》、《レグルス》、《Cool Me Down》、《ときめきジェットコースター》、《flos》、《1000年生きてる》、《ハイドアンド・シーク》、《一千光年》 的行内缺字与实唱，更新 10 首共 146 行。《ラッキー☆オーブ》按游戏实唱展开尾奏六轮呼声。《レグルス》恢复切入处首字并核对分行顺序。《flos》补回三处植物名，独立歌词保留拉丁拼写。《Cool Me Down》等修正剪接处重复的短句，同步校准有连续音素证据的偏移。[新旧时间](reports/evidence/2026-12-28-game-cut-28.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-cut-28.json)
- 第 27 批核对 《Just Be Friends》、《リモコン》、《ジェヘナ》、《ÅMARA(大未来電脳)》、《おこちゃま戦争》、《Be The MUSIC!》、《Hello Builder》、《生命性シンドロウム》、《魔法少女とチョコレゐト》、《Gimme more!》 的行内缺字与实唱，更新 10 首共 70 行。按游戏剪辑核对十首尾声、应答和高速唱词。《おこちゃま戦争》补出开场省略语的实际读法及重复称呼，校正前中段旧时钟。《Hello Builder》区分先后四组呼声。《ÅMARA(大未来電脳)》把画面转述的中文放回实际声部。《魔法少女とチョコレゐト》的消音按遮罩音效分组。多人叠声及失真段中不能分开的声音按短语计时。[新旧时间](reports/evidence/2026-12-28-game-cut-27.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-cut-27.json)
- 第 26 批核对 《初音ミクの消失》、《ダーリンダンス》、《去り人達のワルツ》、《リンちゃんなう！》、《Help me, ERINNNNNN!!》、《チルノのパーフェクトさんすう学園》、《テトリス》、《ラズベリー＊モンスター》、《アイ・メイカー！》、《プシ》 的行内缺字与实唱，更新 10 首共 42 行。按游戏实际人声分开唱词、对白注记、问答标号和章节提示。《アイ・メイカー！》只保留剪接前最后一个可辨短音。《Help me, ERINNNNNN!!》保留每次喊声、和声和角色，动作颜文字见双语底稿。[新旧时间](reports/evidence/2026-12-28-game-cut-26.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-cut-26.json)
- 第 25 批核对 《ODDS＆ENDS》、《Brand New Day》、《にっこり^^調査隊のテーマ》、《Q》、《僕らまだアンダーグラウンド》、《ジウダス》、《Goodbye》、《腐れ外道とチョコレゐト》、《魔法みたいなミュージック！》、《ディスコティックブルー》 的行内缺字与实唱，更新 10 首共 13 行。按游戏剪辑处理交叠尾音、片头残响和对白旁注。保留实际唱到的短音，不为剪掉的整句分配时间。《Goodbye》合并剪接处两个重叠的末词。《腐れ外道とチョコレゐト》校准接入后的两句。同步[本轮复核前的缺口快照](reports/word-timing-search/2026-12-28-game-cut-inventory.json)。[新旧时间](reports/evidence/2026-12-28-game-cut-25.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-cut-25.json)
- 第 24 批核对 《キラピピ★キラピカ》、《Hello Builder》、《東京テディベア》、《Beyond the way》、《エンヴィーベイビー》、《MOTTO!!!》、《初めての恋が終わる時》、《世界を照らすテトラッド》、《さよならプリンセス》、《HERO》 的行内缺字与实唱，更新 10 首共 88 行。《キラピピ★キラピカ》和《さよならプリンセス》按实装剪接恢复连续唱词和分唱。《初めての恋が終わる時》补回请求句后半及最后的长音。《世界を照らすテトラッド》同步两种演唱的文字并校正原轴。《Hello Builder》两组短声的次数未能与实际发声逐一对应，保留已确认的中段长呼。[新旧时间](reports/evidence/2026-12-28-game-word-gaps-24.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-word-gaps-24.json)
- 第 23 批核对 《キティ》、《リアライズ》、《きゅうくらりん》、《すきなことだけでいいです》、《アイムマイン》、《メランコリック》、《人生》、《天樂》、《下剋上》、《ずんだパーリナイ》 的行内缺字与实唱，更新 10 首共 40 行。《キティ》将两条同时显示的同文改成实唱的前后两句。《天樂》校正 17 行时钟并修复两处正文中的注音。《きゅうくらりん》按当前演唱补入参考录音剪口后的尾音。《人生》保留游戏稿助词，另记原谱异文。[新旧时间](reports/evidence/2026-12-28-game-word-gaps-23.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-word-gaps-23.json)
- 第 22 批核对 《ひつじがいっぴき》、《Booo!》、《豚になってyeah yeah》、《星界ちゃんと可不ちゃんのおつかい合騒曲》、《Mr. Showtime》、《Vampire's ∞ pathoS》、《演劇》、《円尾坂の仕立屋》、《眠らせ姫からの贈り物》、《相生》 的行内缺字与实唱，更新 10 首共 33 行。《演劇》补回停顿后的最后一行独唱和翻译。《Mr. Showtime》同步两种分唱的特殊读音及词尾。《相生》校正两次感谢的用字及末段分行。另核《魔法みたいなミュージック！》，剪接处保留原有三个单元。补回第 20、21 批同曲检索时遗漏的两条存档记录。[新旧时间](reports/evidence/2026-12-28-game-word-gaps-22.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-word-gaps-22.json)
- 第 21 批核对 《泥中に咲く》、《パラジクロロベンゼン》、《虚ろを扇ぐ》、《天ノ弱》、《フェレス》、《それがあなたの幸せとしても》、《フロート・プランナー》、《ストロボラスト》、《おこちゃま戦争》、《ももいろの鍵》 的行内缺字与实唱，更新 10 首共 48 行。《おこちゃま戦争》补齐同时对白的短语，按本次实唱重对末段。《フェレス》恢复一句开头，依 116 个音素对位点把后续 18 行后移 418 毫秒。《ももいろの鍵》修正两处助词及一句缩约语尾。[新旧时间](reports/evidence/2026-12-28-game-word-gaps-21.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-word-gaps-21.json)
- 第 20 批核对 《ジウダス》、《エゴロック》、《サラマンダー》、《Journey》、《君の夜をくれ》、《エイリアンエイリアン》、《バグ》、《腐れ外道とチョコレゐト》、《the WALL》、《仮死化》 的行内缺字与实唱，更新 10 首共 21 行。《Journey》补入三组开场呼声及原生词点。《the WALL》补回副歌一行，更新相应分唱。《バグ》将四个短音归回实唱所在行。另核《Goodbye》剪口，保留末词。[新旧时间](reports/evidence/2026-12-28-game-word-gaps-20.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-word-gaps-20.json)
- 第 19 批核对 《にっこり^^調査隊のテーマ》、《ワールドワイドワンダー》、《妄想感傷代償連盟》、《ガランド》、《Q》、《トリコロージュ》、《踊》、《Peaky Peaky》、《メタモリボン》、《雨とペトラ》 的行内缺字与实唱，更新 10 首共 28 行。《トリコロージュ》修正助词、同音误字及译文。《Q》将重复读音移回罗马音栏，保留第二处的剪口尾音。《踊》补回实唱的一次短声。另复核《僕らまだアンダーグラウンド》的括注，未确认独立声。[新旧时间](reports/evidence/2026-12-28-game-word-gaps-19.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-word-gaps-19.json)
- 第 18 批核对 《トキヲ・ファンカ》、《ダーリンダンス》、《少女レイ》、《Happy Halloween》、《右肩の蝶》、《ミライ》、《愛して愛して愛して》、《初音天地開闢神話》、《ロウワー》、《悪ノ娘》 的行内缺字与实唱，更新 10 首共 38 行。《トキヲ・ファンカ》恢复副歌的首字并逐句核对快唱，另修正两处清浊音。同步[澄清第 14、15 批的旧词点归属范围](reports/word-timing-search/2026-12-28-prior-timing-row-scope.json)，不改变这两批的播放文件。[新旧时间](reports/evidence/2026-12-28-game-word-gaps-18.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-word-gaps-18.json)
- 第 17 批核对 《セカイはまだ始まってすらいない》、《アイディスマイル》、《トラフィック・ジャム》、《リモコン》、《からくりピエロ》、《ray》、《心拍数♯0822》、《ナンセンス文学》、《ショウタイム・ルーラー》、《オルターエゴ》 的行内缺字与实唱，更新 10 首共 54 行。《アイディスマイル》补回两句及对应译文、注音、罗马音与分唱，按游戏实际剪接校对文字。《オルターエゴ》依同一段录音校正偏早的逐字时间。《リモコン》恢复原有独立首帧。另核《Just Be Friends》剪口残声，未使用不确定的应答。[新旧时间](reports/evidence/2026-12-28-game-word-gaps-17.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-word-gaps-17.json)
- 第 16 批核对 《スイートマジック》、《RAD DOGS》、《ODDS＆ENDS》、《いかないで》、《ポジティブ☆ダンスタイム》、《どりーみんチュチュ》、《トンデモワンダーズ》、《ビターチョコデコレーション》、《六兆年と一夜物語》、《KING》 的行内缺字与实唱，更新 10 首共 16 行。《ODDS＆ENDS》按实唱和双语稿修正一处用字及两处读音。该曲及另核的《Brand New Day》各有一条剪口残句，继续只标实际保留的尾音。[新旧时间](reports/evidence/2026-12-28-game-word-gaps-16.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-word-gaps-16.json)
- 第 15 批核对 《劣等上等》、《ワーワーワールド》、《Gimme×Gimme》、《恋愛裁判》、《チュルリラ・チュルリラ・ダッダッダ！》、《限りなく灰色へ》、《乙女解剖》、《from Y to Y》、《サンドリヨン 10th Anniversary》、《愛されなくても君がいる》 的行内缺字与实唱，更新 10 首共 16 行。《恋愛裁判》将两处括号读音还原成注音。《愛されなくても君がいる》末段两轮和声分别计时。[新旧时间](reports/evidence/2026-12-28-game-word-gaps-15.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-word-gaps-15.json)
- 第 14 批核对 《Tell Your World》、《ヒバナ -Reloaded-》、《タイムマシン》、《ビバハピ》、《drop pop candy》、《脱法ロック》、《ドクター＝ファンクビート》、《ミラクルペイント》、《Ready Steady》、《ジャックポットサッドガール》 的行内缺字与实唱，更新 10 首共 25 行。《Tell Your World》另补双语稿漏掉的一行和本次补译，保留原注音与罗马音。[新旧时间](reports/evidence/2026-12-28-game-word-gaps-14.json) · [来源与取舍](reports/word-timing-search/2026-12-28-game-word-gaps-14.json)
- 按游戏实唱复核《ネクストネスト》《いーあるふぁんくらぶ》《ジェヘナ》《Be The MUSIC!》《アンヘル》《初音狂奏曲第01番「彗惺」》的拟声、应答、叠唱与拖音，补入 13 行原先只有逐句的歌词。另补《プシ》被下一行盖住的句尾和《アイ・メイカー！》剪接后的实唱，重校《去り人達のワルツ》的 15 行人声并撤下已剪去的末句。保留不能分辨的声部和非演唱提示。[实测词点与旧轴](reports/evidence/2026-12-28-partial-game-vocals.json) · [核对记录](reports/word-timing-search/2026-12-28-partial-game-vocals.json)
- 逐行复查此次补入逐字的 114 首，按《Help me, ERINNNNNN!!》游戏录音恢复 53 至 63 秒间漏掉的四行应援，共 37 个逐字单元。沿用[原游戏稿的分唱与译文](reports/singer-search/sekaipedia-2026-12-28.json)，补正注音和罗马音，原有 34 行的文字与时间不变。[应答时间及行号](reports/evidence/2026-12-28-game-chant-0502.json) · [游戏稿与空段核对](reports/word-timing-search/2026-12-28-game-text-audit.json)
- 第 12 批按游戏人声补入逐字的 4 首为《Highlight》、《Life Will Change》、《CRASH THE PARTY》、《アルティメットセンパイ》。共 172 行、1,068 个逐字或逐词单元。《Life Will Change》按实唱及项目完整稿补回中间三行及分唱，去掉独立稿末尾未唱的三行。《CRASH THE PARTY》补齐两组开场短呼，原有 60 行分唱随原文移动，两版沿用同一时间轴。新增两行只在 SEKAI 版有可靠的歌手记录。[分唱资料](reports/singer-search/sekaipedia-2026-12-28.json)保留版本与行号。《Highlight》撤下独立稿缺乏实唱依据的一行。《アルティメットセンパイ》按左右声道辨认拟声与应答。另核对《ラプス》《ロケットサイダー》《青く駆けろ！》《君が飛び降りるのならば》《デロスサントス》《Gimme more!》的[七处长音收尾](reports/word-timing-search/2026-12-28-vocal-tails.json)。本批之后，收录的 732 首均有逐字或逐词时间，部分行仍有未标时的文字。[逐行核对](reports/evidence/2026-12-28-game-vocals-12.json) · [录音与采用记录](reports/word-timing-search/2026-12-28-game-vocals-12.json)
- 第 11 批按游戏人声补入逐字的 10 首为《CIRCUS PANIC!!!》、《ヤミナベ!!!!》、《初音ミクの消失》、《初音ミクの激唱》（0131）、《初音ミクの激唱》（0388）、《Nyanyanyanyanyanyanya!》、《UNDERWATER》、《ECHO》、《Copycat》、《Sharing The World》。共 382 行、3,775 个逐字或逐词单元。《Nyanyanyanyanyanyanya!》按实装四轮呼声校正为 64 行、847 次起声。《CIRCUS PANIC!!!》《Copycat》《Sharing The World》共撤下五条被剪或无法证实的独立稿来源行，补齐前两首双语稿中的预告与呼应，前者补译四行，后者沿用已有译文。《Sharing The World》另统一一处英文用词。《初音ミクの消失》复核高速段和独白的读音，表演提示不设字轴。《初音ミクの激唱》两套剪辑实测共同唱段相差 139.2 秒，补齐长版双语稿并保留旧逐字停用记录。修复注音合并时的秒值误差和仅含罗马音的复核条目处理，更新两版回归检查。[逐行核对](reports/evidence/2026-12-28-game-vocals-11.json) · [录音与采用记录](reports/word-timing-search/2026-12-28-game-vocals-11.json)
- 第 10 批按游戏人声补入逐字的 10 首为《メリーゴーラウンド》、《『んっあっあっ。』》、《笑えたらえーやん！》、《ULTIM@TE☆BE∀M!!》、《Gimme more!》、《チルノのパーフェクトさんすう学園》、《Help me, ERINNNNNN!!》、《リンちゃんなう！》、《裏表ラバーズ》、《おぎゃりないざー》。共 433 行、4,085 个逐字或逐词单元。《リンちゃんなう！》按实际呼声次数修复中段错接，保留清屏标签。《裏表ラバーズ》《おぎゃりないざー》《Help me, ERINNNNNN!!》同步校对注音、罗马音或分词。《チルノのパーフェクトさんすう学園》按起声顺序调整一处短呼。分开标记多处同时唱出的主句与应答，保留重叠。颜文字与笑声符号不另计唱音。《Gimme more!》两处括号内的伴唱没有可靠的独立边界，保留原文。[逐行核对](reports/evidence/2026-12-28-game-vocals-10.json) · [录音与采用记录](reports/word-timing-search/2026-12-28-game-vocals-10.json)
- 第 9 批按游戏人声补入逐字的 10 首为《ドリーム・キス》、《いちにのさんで》、《FREELY TOMORROW》、《SnowMix♪》、《shake it!》、《Hand in Hand》、《フロイライン＝ビブリォチカ》、《NEO》、《告白》、《FUN!!》。共 362 行、2,879 个逐字或逐词单元。《ドリーム・キス》《いちにのさんで》《SnowMix♪》按实装剪接撤下五个独立稿残行。《SnowMix♪》恢复双语稿漏掉的第一次副歌及结尾短呼，分别标注。《Hand in Hand》补回双语稿两行，按项目日文补译「強い気持ちは」。《FREELY TOMORROW》去掉显示稿的重复字。《フロイライン＝ビブリォチカ》校对混排字形读音并保留两层人声的重叠。逐次核对快读、英文应答与停顿。[逐行核对](reports/evidence/2026-12-28-game-vocals-09.json) · [录音与采用记录](reports/word-timing-search/2026-12-28-game-vocals-09.json)
- 第 8 批按游戏人声补入逐字的 10 首为《結ンデ開イテ羅刹ト骸》、《デロスサントス》、《ディスコティックブルー》、《こわれちゃった！！》、《オーバーコード》、《プシ》、《Internet Junk Junkie》、《フィッシュアンドTips》、《心拍ペアリング》、《マンハッタン》。共 329 行、2,666 个逐字或逐词单元。《デロスサントス》《Internet Junk Junkie》《オーバーコード》按实装剪口撤下原独立稿共五行，复核数字、人名和短呼声。《フィッシュアンドTips》按实唱次序移动末段英文短句和对应译文，修正一处重复用字。《心拍ペアリング》《こわれちゃった！！》复核注音或罗马音。《ディスコティックブルー》被剪掉开头的首行只保留逐句显示。《プシ》略过问答标记和剪口附近无法定位的三个字。长音与回声按各次录音分别核对。[逐行核对](reports/evidence/2026-12-28-game-vocals-08.json) · [录音与采用记录](reports/word-timing-search/2026-12-28-game-vocals-08.json)
- 第 7 批按游戏人声补入逐字的 10 首为《惑星ループ》、《Who?》、《天才ロック》、《い〜やい〜やい〜や》、《卑怯戦隊うろたんだー》、《導火愛》、《ひかりのあつめかた》、《アリア》、《天藍のアイスヘヴン》、《ストラタでまちあわせ》。共 278 行、2,459 个逐字或逐词单元。《惑星ループ》和《Who?》按每次呼声单独取点。《天才ロック》按实唱名称标注两处符号组合。《アリア》对照原双语稿与独立歌词校正三处文字差异和读音。《天藍のアイスヘヴン》撤下淡出与静音段误入的两行英语。[逐行核对](reports/evidence/2026-12-28-game-vocals-07.json) · [录音与采用记录](reports/word-timing-search/2026-12-28-game-vocals-07.json)

## 2026-12-27

- 第 6 批按游戏人声补入逐字的 10 首为《プレデター》、《at》、《ノーモアフィクション》、《ダンサーインザバニー》、《Bad ∞ End ∞ Night》、《セツナトリップ》、《紗痲》、《このふざけた素晴らしき世界は、僕の為にある》、《ヤンキーボーイ・ヤンキーガール》、《厨病激発ボーイ》。共 337 行、3,031 个逐字或逐词单元。《at》和《紗痲》按起声先后调整叠唱行与对应译文，保留原始行引用和分唱。《厨病激発ボーイ》按混音中约 1,010 Hz 的遮音声标注「××」。《セツナトリップ》在吉他独奏前结束喊声，《プレデター》在主唱收尾后清空歌词。[逐行核对](reports/evidence/2026-12-27-game-vocals-06.json) · [录音与采用记录](reports/word-timing-search/2026-12-27-game-vocals-06.json)
- 第 5 批按游戏人声补入逐字的 10 首为《フレー》、《シティライツ》、《パレットには君がいっぱい》、《グッバイ宣言》、《おどりゃんせ》、《アディショナルメモリー》、《オツキミリサイタル》、《デーモンロード》、《ヘッジホッグ》、《アブノーマリティ･ダンシンガール》。共 306 行、2,835 个逐字或逐词单元。《シティライツ》撤去被剪段残行。《パレットには君がいっぱい》按三段实际唱次同步双语稿和译文中的重复词。《アブノーマリティ･ダンシンガール》复核「1人」和「0時」的读音。《ヘッジホッグ》重新划分末段五次「痛い」的句界。[逐行核对](reports/evidence/2026-12-27-game-vocals-05.json) · [录音与采用记录](reports/word-timing-search/2026-12-27-game-vocals-05.json)
- 第 4 批按游戏人声补入逐字的 10 首为《金時計》、《Fire◎Flower (Rerec)》、《Forward》、《Worlders》、《ロスタイムメモリー》、《on the rocks》、《泡沫未来》、《＊ハロー、プラネット。》、《星宙メランコリア》、《あなたしか見えないの》。共 177 行、1,886 个逐字或逐词单元。《泡沫未来》和《＊ハロー、プラネット。》按实装剪口撤下共三行残留歌词，按原稿读音对应假名与汉字。《on the rocks》和《星宙メランコリア》复核四处注音，前者同步修正罗马音。《あなたしか見えないの》保留两行的叠唱，《Worlders》拆分原先共用句界的唱段。[逐行核对](reports/evidence/2026-12-27-game-vocals-04.json) · [录音与采用记录](reports/word-timing-search/2026-12-27-game-vocals-04.json)
- 第 3 批按游戏人声补入逐字的 10 首为《Dear》、《えれくとりっく・えんじぇぅ》、《テトリス》、《モニタリング》、《深海シティアンダーグラウンド》、《比較症候群》、《フォニイ》、《夜もすがら君想ふ》、《SToRY》、《ドリーマーズビート》。共 273 行、2,829 个逐字或逐词单元。《モニタリング》按原混音中约 891 Hz 的遮音声定位 XX，分别标注三次 MWAH。《Dear》撤下未唱的倒数，恢复首行原稿的「揺さぶる」与注音，并按游戏剪辑缩短一行译文。《テトリス》撤下跨剪口误入的一行，三个书面 Q. 保留显示，不计入发声。[逐行核对](reports/evidence/2026-12-27-game-vocals-03.json) · [录音与采用记录](reports/word-timing-search/2026-12-27-game-vocals-03.json)
- 来源清单生成器支持在无待跟进歌曲时输出带表头的空表。QRC 候选表中的 28 个历史临时文件引用改用相对记录名，保留来源编号、原始文件名与核验结果。
- 第 2 批按游戏人声补入逐字的 10 首为《プロポーズ》、《星を探して♭♭》、《PERFECT GREEN。》、《magic number》、《彗星ノ銀河》、《カラフルファンデーション》、《春嵐》、《君が飛び降りるのならば》、《あの夏が飽和する。》、《きのせい》。共 240 行、2,617 个逐字或逐词单元。《プロポーズ》末段七次「僕を壊して」分别对齐。《春嵐》第一遍「揺れる炭酸」移到间奏之前。《彗星ノ銀河》撤下已在游戏剪辑中删去的一行，来源时间 107.332 秒落在剪去的 79.766–119.296 秒内。未改动游戏译文或分唱。[逐行核对](reports/evidence/2026-12-27-game-vocals-02.json) · [录音与采用记录](reports/word-timing-search/2026-12-27-game-vocals-02.json)
- 第 1 批按游戏人声补入逐字的 10 首为《光》、《アストロノーツ》、《glow》、《夜明けと蛍》、《ラプス》、《シャルル》、《ロケットサイダー》、《ラムネ》、《鎖の少女-Re Alive-》、《青く駆けろ！》。共 165 行、1,720 个逐字或逐词单元。《シャルル》的 23 行按实际唱次区分重复词。《ラプス》末段的两句分别移到 97.310、103.050 秒。《青く駆けろ！》保留两组歌手的接唱重叠。4 首的独立 LRC 按播放原文和译文重新分行，另 6 首保留原分行。时间为声学估计。[逐行核对](reports/evidence/2026-12-27-game-vocals-01.json) · [录音与采用记录](reports/word-timing-search/2026-12-27-game-vocals-01.json)

## 2026-12-26

- 收录《まるで二重振り子のセカイ！》（827，初音ミク），共 39 行双语歌词、351 个逐字／逐词单元。原文取自霧四面体的作者文章，与 KARENT 逐行核对。中文译文取自网易云音乐，译者 Eternal_QAQ_。分别核对了首尾重复唱句和两段高速「ゆら」，保留第一遍副歌末尾的长音。[实装对齐记录](reports/evidence/0827-2026-12-26-vocal-alignment.json)
- 提前收录《BOSS》（856，KAITO，日服 12 月 29 日开放），共 19 行双语歌词、141 个逐字／逐词单元。按 NIL 原词的转载与实装剪辑核对，保留前 15 行和末尾 4 行英文。中文由 OpenAI Codex 翻译。日文读音参考 UtaTen，「瞳」读作「め」。[实装对齐记录](reports/evidence/0856-2026-12-26-vocal-alignment.json)
- 两首均按游戏录音的人声音素与频谱标注时间，未取得可用的平台原生逐字。高速连唱和英语弱读词的边界为估计值。日文行均带注音和罗马音。[检索与采用记录](reports/word-timing-search/2026-12-26-0827-0856.json)

## 2026-12-21

- 收录《キラー（REMIX）》（778，初音ミク），共 48 行双语歌词、392 个逐字／逐词单元。日文、雪莹ちゃん的译文、注音和罗马音取自原版《キラー》（474）的完整版，按混音剪辑补入桥段和重复采样。未取得可用的平台滚动歌词，时间按游戏人声的音素与频谱标注。两遍副歌分别对齐，波形核对了 8 次完整的「キラーチューン」唱句。短喊声与切片处的边界为估计值，零碎的循环音节未单独列行。[检索与对齐记录](reports/word-timing-search/2026-12-21-0778-killer-remix.json)

## 2026-12-13

- 整理工作区，播放数据（`lyrics/*/lyrics.json`、独立 LRC、`game.bilingual.json` 与 `playback/`）逐字节不变：删除早期自用的 Excel 覆盖清单及其生成脚本、2026-11 合并时期的一次性脚本和 `deploy/`；`reports/` 根部的历史快照移入 `reports/archive/`，合并时期的说明移到 [docs/merge-2026-11.md](docs/merge-2026-11.md)；`source-history-audit.json` 的 `searchBatches` 改为只存批次引用（约 36 MB → 8.5 MB）。
- 《ミューテーション》（837）补入中文译文，共 11 行，译者署名 Claude Opus 5.5。按作者原词逐行翻译；目前没有人工译文来源，游戏上线后如有人工译文再比对。注音仍未加。
- 提前收录《ミューテーション》（837，12-14 上线，虚拟歌手版）共 11 行，全部带逐字。文字按作者 もくろ 在 YouTube（cWWrWLTQyE8）说明栏公开的歌词；逐字时间取自酷狗 UGC 的 KRC 841373198，按作者原曲音源与实装音频的波形对齐：前段减 9.000 秒，游戏 82.2 秒后接到原曲尾段，末句长音「ら」的终点取全曲末句。还没有中文译文和注音（B 站官方投稿只有 AI 字幕，未采用）；「失くして」的罗马音人工改为 nakushite。第 6、11 行首字比实装起声早 0.3–0.4 秒，保留来源时间，待上线后复核。QQ 音乐、网易云（只有署名、无 YRC）、LRCLIB、AMLL、MoeSekai 均无歌词。[检索与对齐记录](reports/word-timing-search/2026-12-13-0837-mutation.json)
- 收录《PERFECT GREEN。》（769）的游戏版歌词，共 12 行逐句。文字、译文（虐酱）、注音和分唱取自 MoeSekai 的 SEKAI 版游戏剪辑；时间取自 B 站 BV1PcCBzuEur 的人工日文 CC 字幕，按官方 2DMV 与实装音频的波形对齐加 7.038 秒。开头两句「(Kick Back…)」和末句「ルララ～」没有时间来源，暂不收录。
- 收录《ダンサーインザバニー》（841）的游戏版歌词，共 33 行逐句。各平台和 MoeSekai 都还没有歌词，文字、译文、罗马音、分唱和时间取自 B 站 BV1xGCxzGEGo 游戏版分唱视频的画面字幕：按字幕切换帧定时间，逐段目视读字，分唱按高亮角色卡判断；视频音频与实装完全对齐，加 8.800 秒。
- 两首都只有逐句，没有逐字；句首用分离人声核对过。QQ 音乐（769 有曲无词）、酷狗、网易云、LRCLIB、AMLL 均无带时间的歌词。[检索与对齐记录](reports/word-timing-search/2026-12-13-0769-0841-new-songs.json)

## 2026-12-12

- 整理 `reports/`：逐字补查批次移入 `reports/word-timing-search/`，分唱检索移入 `reports/singer-search/`，手动发布记录移入 `reports/cos-publish/`，根目录 `PROGRESS.md` 移为 `reports/review/start-calibration-2026-11-progress.md`。文件内容与歌词、播放数据不变，仓库内引用和两个生成脚本已同步；新旧路径对照见 [reports/README.md](reports/README.md)。

## 2026-12-01

- 《アンヘル》1:52 处剪口两侧的「嗚」「せ」并为「嗚呼」，起点改为 112.28 秒；酷狗 KRC 漏了这个词，原唱卡拉 OK 视频和实装人声均为「嗚呼」，不补逐字。《カルチャ》删去没有唱的「誰もロックンロールスターなんて識りやしない？」，它的「な」「い」两个原生单元归还上一行「踊れない？」。[依据](reports/word-timing-search/2026-12-01-romaji-2.json)
- 《悪徳のジャッジメント》「法廷の主」读 nushi，两处「金」读 kane；《千年の独奏歌》「枯草踏みしめて」的注音和罗马音拆开。补上 45、137、150、251、714 脚本读不出的 6 行罗马音，其中《フロイライン＝オジョウサマ》「〆(導い)て」读 michibiite。
- 补上 56 行罗马音，涉及 10 首：《アンヘル》31 行、《ネクストネスト》12 行、《メルト》4 行、《円尾坂の仕立屋》3 行，《Hand in Hand》《39みゅーじっく！》《Q》《千年の独奏歌》《悪徳のジャッジメント》《ブラックジャック》各 1 行。11 月 29 日改正字形、去掉行内读音后没有重新生成。读音取自 Sekaipedia，《アンヘル》「業」读 karuma、「刃」读 yaiba、「灯」读 hi。另修正 540 第 10 行的 `shihaishichou shi` 为 `shihai shichau shi`，统一 280 两处「しがらみ噛み砕いて」的空格，460「目映い宝石のような世界だ」的注音和罗马音改挂到现在的行首。6 首人工罗马音输入的旧字形与正文对齐。时间、正文与译文不变。[逐行依据](reports/word-timing-search/2026-12-01-romaji.json)
- `add-romaji.py` 增加 `--only`，并且不再改写内容未变的文件。
- 新增《ラプラスショコラ》初音ミク版：日文按作者投稿说明，译文与注音取自 MoeSekai，QQ 原生逐字按单曲音频分两段映射到实装，41 行全部有逐字，副歌三处按实装人声微调起声。セカイver. 的分唱在 MoeSekai 与 Sekaipedia 均未找到，待补。[逐字核对](reports/word-timing-search/2026-12-01-0797.json)
- 补上 9 个缺少分唱的セカイver.：《再会》取自 MoeSekai，《フラジール》《KING》的あんスタ联动版、《群青讃歌》剧场版和《ペンタトニック》五个团体版取自 Sekaipedia。联动客串的あんスタ成员以外部演唱者标名。[Sekaipedia](reports/singer-search/sekaipedia-2026-12-01.json) · [MoeSekai](reports/singer-search/moesekai-2026-12-01.json)
- 补上 8 首セカイver. 里个别未标歌手的行：《drop pop candy》《チュルリラ・チュルリラ・ダッダッダ！》《リモコン》《PaⅢ.SENSATION》《ゴーストルール》《とびだせ！わんだぴょい》《エメラルド》《ヘレディティ》。《チュルリラ・チュルリラ・ダッダッダ！》另改正一行原先标错的歌手。《リモコン》第 28 行文字与来源不同，只补歌手，文字未改。[逐行依据](reports/singer-search/sekaipedia-2026-12-01.json)

## 2026-11-29

- 19 首的日语正文里有被简繁转换改成中文字形的汉字，改回日语字形：《アンヘル》《ネクストネスト》《メルト》《円尾坂の仕立屋》等整句简体的行，以及「嚙→噛」「剝→剥」「繫→繋」「篭→籠」「噓→嘘」「搔→掻」「盜→盗」「腦→脳」「罪狀→罪状」「最后→最後」。译文不变，逐字时间与注音位置不变。歌曲特意使用的旧字形和中文保留（《天樂》、《いーあるふぁんくらぶ》的中文、《スーサイドパレヱド》的「乱聲」等）。[逐行记录](reports/word-timing-search/2026-11-29-kanji-forms.json)
- 全库核对错位注音和误入正文的行内读音，修正 78 首。《拝啓ドッペルゲンガー》把「エージェント」恢复为「代行者」的注音，并同步 LRC、双语资料与罗马音。保留原始逐句、逐字时间与特意使用的当て字。括号本身占用原有词点的行保留该段文字。[逐行复核](reports/word-timing-search/2026-11-29-inline-ruby.json)

## 2026-11-28

- 《ジグソーパズル》按镜音レン实装音轨逐句复核。校正 25 行，其中 23 行的逐字起点提前 0.11–0.28 秒，并分别核对三次长音的起声。[延迟复核](reports/word-timing-search/2026-11-28-0796-line-clock-recheck.json)
- 全库排查误入歌词行的曲名、作者、歌手与转载署名。从 27 首的播放数据撤下 29 条曲目信息，另清理 43 首的独立 LRC。Excel 同步标示 11 首为部分行，共 27 行保留逐句显示。[《39》原档核对](reports/word-timing-search/2026-11-28-0331-credit-fragment.json) · [播放清理](reports/word-timing-search/2026-11-28-playback-credit-residue.json) · [独立 LRC 清理](reports/word-timing-search/2026-11-28-standalone-lrc-metadata-review.json)
- 《ストラタでまちあわせ》撤下误放在前奏的重复句，把首句校到 34.463 秒。《嬢王》补上「不遇」和「跳梁跋扈」的注音。[首句核对](reports/word-timing-search/2026-11-28-0738-intro-cue.json) · [注音核对](reports/word-timing-search/2026-11-28-0465-reading.json)
- 复核 15 首部分逐字曲目。《生命性シンドロウム》和《彗惺》有六行实际主唱，《ジェヘナ》另有一行英语说唱采样。此次补查未取得这些位置可采用的同录音词界。[逐句保留分类](reports/word-timing-search/2026-11-28-sung-residual-classification.json)
- 按当前播放文件重建 Excel。725 首中有 598 首每行都有逐字、15 首为部分行、112 首仅逐句；在歌曲清单注明部分行保留逐句的数量和依据。[Excel 覆盖清单](reports/lyrics-coverage.xlsx)
- 复核 22 首的实装局部延迟候选。《パメラ》补回四处 ah，《トリコロージュ》补回「の」。《ぼかろころしあむ》的「微四倍」提前约 0.49 秒，并校准《カナデトモスソラ》《ノンブレス・オブリージュ》《妄想感傷代償連盟》和《あちこちデートさん》中确认错位的词界。[延迟复核](reports/archive/lyric-delay-screen-2026-11-28.json) · [仍用逐句显示的行及依据](reports/word-timing-search/2026-11-28-current-line-only-review.json)
- 《ULTRA C》用镜音リン、レン同录音卡拉的逐字扫色补回 Ha 和 Ah，按实装校准接下来的两行。[核验记录](reports/word-timing-search/2026-11-28-0471-local-audio-review.json)
- 按上下句复核实装延迟。《CR詠ZY》一处句首提前约 0.76 秒，《ドーナツホール 2024》校准 5 处，《モア！ジャンプ！モア！》《カレシのジュード》和《㋰責任集合体》也调整了能确认的首音。[延迟复核](reports/archive/lyric-delay-screen-2026-11-28.json)
- 《脳漿炸裂ガール》补回四处呼声和两遍应答。《踊れオーケストラ》补入「楽しい」前的两个「た」。《サイバーパンクデッドボーイ》补入 16 个逐字单元，「意味わかんねぇ」从正确唱次的首字开始高亮。[脳漿炸裂ガール](reports/word-timing-search/2026-11-28-0229-inline-vocal-cues.json) · [踊れオーケストラ](reports/word-timing-search/2026-11-28-0240-native-lead-syllables-delay.json) · [サイバーパンクデッドボーイ](reports/word-timing-search/2026-11-28-0452-context-delay-review.json)
- 《ゴーストルール》用同录音原唱卡拉字幕补回四次 Hey 和五次「セイ」，并校准这些呼声前后的正文。[逐次唱段复核](reports/word-timing-search/2026-11-28-0199-raw-hey-say.json)

- 《ジグソーパズル》用实装和同录音的声乐谱校准两句，补回「の模様」「ジグザグザグ」等保留唱词。《スロウライト》用作者原唱和伴奏复核，补回「鏡」及末遍 Fly。[ジグソーパズル](reports/word-timing-search/2026-11-28-0796-intraline-score-delay.json) · [スロウライト](reports/word-timing-search/2026-11-28-0826-physical-lead-words.json)
- 《Ribbon》按实装、同录音发行和作者分轨校准 17 行，句首提前约 0.26–0.81 秒。复核《Brand New Day》《イガク》《とうほう☆ワンダーランド》和《レグルス（REMIX）》的候选，沿用现有逐字。[Ribbon](reports/word-timing-search/2026-11-28-0717-direct-vocal-delay.json) · [延迟筛查](reports/archive/lyric-delay-screen-2026-11-28.json)
- 《アンヘル》校准两段连唱的 7 个句首及两个相邻尾字，其中三次「無い」分别对应各自的实际发声。[アンヘル](reports/word-timing-search/2026-11-28-0562-direct-audio-delay.json)

- 《QUEEN》用 GUMI 同录音卡拉字幕补齐 6 次「パパパパ」的 24 个逐字点。《Q》补回剪口后仍唱出的「ぱ」。《おこちゃま戦争》补入两段对白中的 9 个逐字点。[QUEEN](reports/word-timing-search/2026-11-28-native-0506-queen-adlibs.json) · [Q](reports/word-timing-search/2026-11-28-0539-0202-inline-voice-review.json) · [おこちゃま戦争](reports/word-timing-search/2026-11-28-0307-retained-short-phrases.json)
- 《妄想感傷代償連盟》按同录音分色字幕补回剪口前的「あぁ」。尾段拟声继续保留原显示。[两段唱次核验](reports/word-timing-search/2026-11-28-native-0194-ah-adlibs.json)
- 《威風堂々》核对六个实装音轨，裁去两行双语字幕中仅完整版保留的歌词，同步译文与注音。[剪口核验](reports/word-timing-search/2026-11-28-native-0095-kept-splice-words.json)
- 延迟筛查补用明确匹配的游戏音源包，纳入缺少演唱版本编号的《イガク》和《アンヘル》。[延迟筛查](reports/archive/lyric-delay-screen-2026-11-28.json)

- 复核上一轮剩余的 7 首延迟候选。《Miku》《ミライ》《スノーマン》《悪徳のジャッジメント》《番凩》校准实装可确认的字词，《Flyer!》补回原生逐字中的 Wow，《ハジメテノオト》沿用剪口保留的首字时间。[Miku、ミライ、Flyer!](reports/word-timing-search/2026-11-28-0153-0180-0182-context-delays.json) · [スノーマン、悪徳のジャッジメント](reports/word-timing-search/2026-11-28-0343-0348-residual-delay.json) · [番凩](reports/word-timing-search/2026-11-28-0403-connected-vocal-anchors.json) · [ハジメテノオト](reports/word-timing-search/2026-11-28-0470-game-cut-phase-exception.json)
- 《いーあるふぁんくらぶ》按原生逐字和实装人声补回开场地名及「你好漢語」。《おこちゃま戦争》用双声部卡拉字幕还原重叠的对白词点。《ちがう!!!》补上两处能与实装对应的喊声。[いーあるふぁんくらぶ](reports/word-timing-search/2026-11-28-native-0174-published-vocal-stems.json) · [おこちゃま戦争](reports/word-timing-search/2026-11-28-0307-simultaneous-dialogue-wipes.json) · [ちがう!!!](reports/word-timing-search/2026-11-28-0475-shout-and-backing-wipes.json)
- 《YY》补齐 14 行的括号应答和合唱，《キャットフード》补齐 5 行中的回唱、剪口哼唱和片假名词尾。[两首实装字幕核验](reports/word-timing-search/2026-11-28-0266-0530-intraline-ass.json)
- 《偽物人間40号》补上后两次 JUNKIE 的同录音词点，《ファイアダンス》补上实装开头的 DECO。复核 235 首的行内缺口及已选原生档案。[偽物人間40号](reports/word-timing-search/2026-11-28-native-0571-latin-calls.json) · [ファイアダンス](reports/word-timing-search/2026-11-28-native-0576-0543-phrase-probes.json) · [行内档案复核](reports/word-timing-search/2026-11-28-native-inline-archive-recheck.json)

- 《ジェヘナ》片尾两句补入 15 个经实装和同录音复核的英语词与词组，剪口处的另一次说唱仍沿用逐句。《Be The MUSIC!》复核四条叠说对白的声道及卡拉字幕，确认混音中仍无法分清各角色的词界。[ジェヘナ](reports/word-timing-search/2026-11-28-0272-english-physical-timing.json) · [Be The MUSIC!](reports/word-timing-search/2026-11-28-native-0336-spatial-dialogue.json)
- 复核上轮留下的实装唱段。《妄想アスパルテーム》和《脳天》校准偏晚唱句，《ハウトゥー世界征服》校准末遍「優しい」的首字和前句末韵母。《ハジメテノオト》的剪口残音保留现有原生词界。[妄想アスパルテーム](reports/word-timing-search/2026-11-28-0544-same-game-recording-vocal-anchors.json) · [脳天](reports/word-timing-search/2026-11-28-0545-remaining-vocal-anchors.json) · [ハウトゥー世界征服](reports/word-timing-search/2026-11-28-0672-last-chorus-vocal-clock.json) · [ハジメテノオト](reports/word-timing-search/2026-11-28-0470-cut-vowel-followup.json)
- 《リモコン》和《傀儡のうつつ》继续校准实装确认偏晚的字界。《導火愛》另校准 11 个句首，其中一处旧提示晚约 1.65 秒。[三首复核](reports/word-timing-search/2026-11-28-native-0146-0735-0737-final-delay.json)

- 《偽物人間40号》补回「嗚呼」及原生逐字中保留的重复词，校准前半段的局部延迟。《クリスタルスノウ》按初音ミク实装和两份同录音发行校准副歌首字、片尾字界及提前显示的句轴。[偽物人間40号](reports/word-timing-search/2026-11-28-0571-playback-vocal-clock.json) · [クリスタルスノウ](reports/word-timing-search/2026-11-28-0593-playback-vocal-clock.json)
- 《ネクストネスト》补上开场标题采样，《円尾坂の仕立屋》补齐第一句对白的两个实装发声组。《彗惺》新增同录音工程检索记录，两处唱句继续使用逐句提示。[ネクストネスト](reports/word-timing-search/2026-11-28-0043-intro-sampling.json) · [円尾坂の仕立屋](reports/word-timing-search/2026-11-28-0347-physical-opening-speech.json) · [彗惺](reports/word-timing-search/2026-11-28-0755-vocal-project-followup.json)
- 按实装录音校准《Miku》《ミライ》《Flyer!》《街》《仮死化》的偏晚词点。《星空オーケストラ》复核后沿用现有轴。[前三首](reports/word-timing-search/2026-11-28-0153-0180-0182-direct-delays.json) · [后三首](reports/word-timing-search/2026-11-28-0217-0267-0282-direct-delay.json)
- 复核《みくみくにしてあげる♪【してやんよ】》《拝啓ドッペルゲンガー》和《レイニースノードロップ》上轮留下的时间点，修正实装证实的偏晚字界。[实装复核](reports/word-timing-search/2026-11-28-0124-0175-0283-residual-delay.json)

- 《正解》和《CRASH THE PARTY》按实装复核历史筛查点。旧的大幅偏差来自相邻唱段，沿用现有时间轴。[实装复核](reports/word-timing-search/2026-11-28-0804-0679-direct-delay.json)

- 《アイスドロップ》按实装及同唱发行校准 189 个原生词点，提前中位数为 139 毫秒，并修正一处误跟上句尾音的字幕。《群青讃歌》复核后沿用现有轴，补记对应的 QQ 原生记录。[アイスドロップ](reports/word-timing-search/2026-11-28-0140-native-delay.json) · [群青讃歌](reports/word-timing-search/2026-11-28-0141-native-delay-review.json)
- 按实装校准《独りんぼエンヴィー》《みくみくにしてあげる♪【してやんよ】》和《レイニースノードロップ》的偏晚唱词。《独りんぼエンヴィー》用团体和初音ミク两版核对 7 句。《タイムマシン》实装复核未复现延迟，保留原轴。[独りんぼエンヴィー](reports/word-timing-search/2026-11-28-0074-direct-native-delay.json) · [みくみくにしてあげる](reports/word-timing-search/2026-11-28-0124-native-delay.json) · [レイニースノードロップ](reports/word-timing-search/2026-11-28-0283-direct-delay-review.json) · [タイムマシン](reports/word-timing-search/2026-11-28-0008-direct-delay-review.json)
- 修正《potatoになっていく》《Ready Steady》《トンデモワンダーズ》的局部延迟。《アイムマイン》校准 6 个可核实的首字，《オーバーライド》修正 4 处偏晚词点，补回两个同录音原生句尾。「豪快さ」两字按实装首音对时。[三首逐曲记录](reports/word-timing-search/2026-11-28-0052-0054-0127-direct-delay.json) · [アイムマイン](reports/word-timing-search/2026-11-28-0368-direct-delay-review.json) · [オーバーライド](reports/word-timing-search/2026-11-28-0521-direct-native-delay.json)
- 清理《悪ノ娘》《上弦の月》和《ヘレディティ》在实装剪口留下的旧字幕。《生命性シンドロウム》复核桥段快速效果，四句的词界仍待确定。[悪ノ娘](reports/word-timing-search/2026-11-28-0190-retire-cut-line.json) · [上弦の月](reports/word-timing-search/2026-11-28-0658-retire-cut-line.json) · [ヘレディティ](reports/word-timing-search/2026-11-28-0811-retire-cut-line.json) · [生命性シンドロウム](reports/word-timing-search/2026-11-28-native-0543-bridge-phrasing-review.json)

- 按实装录音校准《リモコン》《メモリア》《傀儡のうつつ》的字词边界。《リモコン》和《メモリア》按各个保留唱段映射原生 QRC。《傀儡のうつつ》调整七处可确认的偏晚唱句。[リモコン](reports/word-timing-search/2026-11-28-0146-native-album-clock.json) · [メモリア](reports/word-timing-search/2026-11-28-0488-native-clock.json) · [傀儡のうつつ](reports/word-timing-search/2026-11-28-0735-local-vocal-clock.json)
- 《1925》按同录音校准 21 行，保留开头剪过的原生词点。《スノーマン》校准 19 行，《Snow Fairy Story》提前前 17 行并保留原剪口。[1925](reports/word-timing-search/2026-11-28-0306-native-phase.json) · [スノーマン](reports/word-timing-search/2026-11-28-0343-native-phase.json) · [Snow Fairy Story](reports/word-timing-search/2026-11-28-0612-native-delay.json)
- 《脳天》恢复实装首遍的词点、译文和注音，另校准偏晚唱句。《導火愛》按实装与作者伴奏校准 20 个句首，并撤下剪口中未保留的字幕。[脳天](reports/word-timing-search/2026-11-28-0545-native-delay.json) · [導火愛](reports/word-timing-search/2026-11-28-0737-line-delay-and-cut.json)
- 《デビルじゃないもん》补回开头的两声呼喊。《ハッピーチートデー》移除淡出后残留的字幕，《アイリッド》撤下实装剪去的一句，并同步译文。[デビルじゃないもん](reports/word-timing-search/2026-11-28-native-0412-intro-tags.json) · [ハッピーチートデー](reports/word-timing-search/2026-11-28-native-0463-final-cut-display.json) · [アイリッド](reports/word-timing-search/2026-11-28-native-0560-cut-phrase-display.json)

- 《神のまにまに》用同录音卡拉字幕补回尾声前两组合唱，按实唱同步七组合唱词点。《生命性シンドロウム》补上四次括号应答。《正解》补上实装气声「はー」。[神のまにまに](reports/word-timing-search/2026-11-28-0201-choir-and-vocal-lag.json) · [生命性シンドロウム](reports/word-timing-search/2026-11-28-native-0543-bridge-sung-responses.json) · [正解](reports/word-timing-search/2026-11-28-0804-game-breath.json)
- 按实装校准《RAD DOGS》《Decade》和《METEOR》。核对《RAD DOGS》四个实装演唱版本后移除都已被剪掉的「Hey Yo！」，保留剪接后实际进入的「アー」。[RAD DOGS](reports/word-timing-search/2026-11-28-0101-native-delay.json) · [Decade](reports/word-timing-search/2026-11-28-0319-native-delay.json) · [METEOR](reports/word-timing-search/2026-11-28-0337-exact-release-clock.json)
- 修正《拝啓ドッペルゲンガー》《妄想アスパルテーム》《ハウトゥー世界征服》已确认偏晚的唱句，余下难辨的快速口白和唱段继续复核。[拝啓ドッペルゲンガー](reports/word-timing-search/2026-11-28-0175-local-delay.json) · [妄想アスパルテーム](reports/word-timing-search/2026-11-28-0544-local-vocal-delays.json) · [ハウトゥー世界征服](reports/word-timing-search/2026-11-28-0672-local-vocal-delays.json)
- 移除《Ribbon》和《アルカリレットウセイ》剪辑后残留的完整版字幕。《Ribbon》同时用已采用的逐字时间同步五个旧逐句标签。[Ribbon](reports/word-timing-search/2026-11-28-native-0717-retire-faded-line.json) · [アルカリレットウセイ](reports/word-timing-search/2026-11-28-native-0726-retire-cut-display.json)
- 《ONESELF》用分离人声锁定实装末段的第二遍副歌，补回五句共 46 个原生词点。《君に贈る未来》补回两个实唱词组，移除两个剪口没有保留的字幕。[ONESELF](reports/word-timing-search/2026-11-28-native-0227-isolated-closing-vocals.json) · [君に贈る未来](reports/word-timing-search/2026-11-28-native-0802-voice-groups-and-cuts.json)
- 按实装校准《ワールズエンド・ダンスホール》《難聴系男子が倒せない》《だんだん早くなる》《人マニア》的时间。《人マニア》补回开场采样和两次独立喊声。《だんだん早くなる》保留 MV 题签的逐句显示。[ワールズエンド・ダンスホール](reports/word-timing-search/2026-11-28-0119-native-yrc-delay.json) · [難聴系男子が倒せない](reports/word-timing-search/2026-11-28-0341-native-delay.json) · [だんだん早くなる](reports/word-timing-search/2026-11-28-0485-native-clock-repair.json) · [人マニア](reports/word-timing-search/2026-11-28-0664-native-phase-callouts.json)
- 对照实装调整《悪徳のジャッジメント》《番凩》《ハジメテノオト》中已确认偏晚的各句，清除《悪徳のジャッジメント》被剪掉后残留的字幕。其余低置信度的时间继续复核。[悪徳のジャッジメント](reports/word-timing-search/2026-11-28-0348-cut-and-lag.json) · [番凩](reports/word-timing-search/2026-11-28-0403-diva-source-lag.json) · [ハジメテノオト](reports/word-timing-search/2026-11-28-0470-recorded-vocal-lag.json)
- 按实装人声修正《合成するミライ》《レイヤーノート》《陽だまりのセツナ》《Palette》的偏晚时间，分别核对剪辑前后。补回《陽だまりのセツナ》剪口的「伝うよ」，清除《レイヤーノート》剪口多出的「か」。[两处分段校时](reports/word-timing-search/2026-11-28-0512-0532-native-lag.json) · [陽だまりのセツナ、Palette](reports/word-timing-search/2026-11-28-0314-0824-delay-repair.json)
- 《クイーンオブハート》改用同一巡音ルカ录音的逐字高亮，按实装声部校时，并补回剪口保留的英语词组。[逐行校准记录](reports/word-timing-search/2026-11-28-0592-native-remap.json)
- 为《心泥夢》《傀儡のうつつ》补入实装可确认的回声和气声时间，为《アイ・メイカー！》补回转场后的「やっと」。《オブソミート》移除纯伴奏尾奏中的重复字幕。[逐曲核验](reports/word-timing-search/2026-11-28-native-0444-0735-0784-echo-and-outro.json)
- 《スター》的「どこまでも行こう！」采用读音「ゆこう」，同步注音和罗马音。[复核记录](reports/word-timing-search/2026-11-28-0570-reading.json)
- 按实装人声校准《ヒビカセ》《少女A》的分段逐字轴。两首均修复了剪口残句，《少女A》使用同录音网易云 YRC 及核对过的 QQ 单元。[ヒビカセ](reports/word-timing-search/2026-11-28-0109-native-remap.json) · [少女A](reports/word-timing-search/2026-11-28-0666-native-delay-repair.json)
- 为《KING》《ダイジョブですか？》《PaⅢ.SENSATION》《トレジャーガーデン》《レム》及另外三首补回逐字。清理已证实被剪掉的显示残行，保留同一实装的各次唱段。[尾句](reports/word-timing-search/2026-11-28-native-0138-0487-outros.json) · [剪辑](reports/word-timing-search/2026-11-28-native-0137-0195-0583-cuts.json) · [拟声](reports/word-timing-search/2026-11-28-native-0686-0765-stems-and-karaoke.json) · [早段](reports/word-timing-search/2026-11-28-native-0295-0271-nico-openings.json) · [重叠与尾声](reports/word-timing-search/2026-11-28-native-0387-0444-physical-occurrences.json)
- 对 725 首播放歌词做第一轮延迟筛查，汇总历史人声起点及同演唱对照。实装复核确认《ヒビカセ》《少女A》《クイーンオブハート》有偏晚的段落。[全库筛查](reports/archive/lyric-delay-screen-2026-11-28.json)
- 《ネトゲ廃人シュプレヒコール》按初音ミク与团体实装的各次起声重新校准。《熱風》和《イレヴンス》按同录音发行校准逐字时间，另核对跨剪口的唱次。[ネトゲ廃人シュプレヒコール](reports/word-timing-search/2026-11-28-0298-phrase-lag.json) · [熱風、イレヴンス](reports/word-timing-search/2026-11-28-0489-0539-phrase-lag.json)
- 按初音ミク实装和同唱单曲校准《再会》，三段共用词轴提前 0.24625 秒。第一处剪辑后的首字按实装人声单独校准。[时间轴证据](reports/word-timing-search/2026-11-28-0830-qrc-clock.json)

## 2026-11-27

- 为 6 首歌补齐 8 个逐字行、30 个字词时间点。《ネクストネスト》同步两组独立拟声，《悪ノ娘》恢复笑声和两次口白，《悪徳のジャッジメント》同步开场的两段口白。《脳漿炸裂ガール》两处括注用同录音扫色分组，《キャットフード》和《人マニア》按实装人声核对开场音节。补存未采用的喊声、伴奏、消音和幕字候选证据。[拟声、口白与原唱](reports/word-timing-search/2026-11-27-native-0043-0190-0348-0530-raster.json) · [括注](reports/word-timing-search/2026-11-27-native-0174-0229-old-karaoke.json) · [喊声和消音](reports/word-timing-search/2026-11-27-native-0664-0700-stem-and-censor-clock.json)

- 为《マトリョシカ》《コスモスパイス》《ドレミファロンド》新增 4 个逐字行、36 个原生字词单元。用作者 MV 恢复四声倒数，用同录音卡拉扫色补齐《コスモスパイス》首句和三处独立叠唱，并分别核对《ドレミファロンド》首尾六次「はい」的实装发声。记录《生命性シンドロウム》《彗惺》《正解》的新候选来源及缺词核验。[倒数](reports/word-timing-search/2026-11-27-native-0221-count-in-official-mv.json) · [首句及叠唱](reports/word-timing-search/2026-11-27-native-0233-independent-karaoke.json) · [喊声](reports/word-timing-search/2026-11-27-native-0603-karaoke-callouts.json) · [桥段](reports/word-timing-search/2026-11-27-native-0543-album-and-mod-bridge.json) · [末段](reports/word-timing-search/2026-11-27-native-0755-0804-chart-and-karaoke.json)

- 按当前可玩录音复核《Tell Your World》《ODDS＆ENDS》《Miku》《Change me》《ストロボラスト》《インタビュア》和《ラッキー☆オーブ》，从游戏歌词移除 9 条确认被剪掉的旧显示。保留同词的实际唱次与原生逐字。记录《ジェヘナ》英语采样和《ÅMARA(大未来電脳)》口白的新来源核验结果。[实装剪口](reports/word-timing-search/2026-11-27-native-cut-placeholder-removal.json) · [英语采样](reports/word-timing-search/2026-11-27-native-0272-f777-sample-leads.json) · [作者口白工程](reports/word-timing-search/2026-11-27-native-0285-author-speech-project.json)

- 为 6 首歌复核实装歌词，新增 16 行逐字、79 个原生字词单元。《脱法ロック》补开场发声及两遍合唱，《メルト》补齐首尾拟声，《セカイはまだ始まってすらいない》恢复两次各六声叠唱。《イレヴンス》补回开场两遍，并为八个实际唱次同步首声。《好き！雪！本気マジック》采用原作者独立拼读字幕的完整区间。《それでもいいんだよ》移除重复显示和被剪去的旧句，并将保留唱次的逐字同步到双语稿。[脱法ロック](reports/word-timing-search/2026-11-27-native-0021-original-chant-score.json) · [メルト](reports/word-timing-search/2026-11-27-native-0047-melt-scat-ass.json) · [叠唱 Hey](reports/word-timing-search/2026-11-27-native-0051-overlapping-hey-scores.json) · [イレヴンス](reports/word-timing-search/2026-11-27-native-0539-ad-lib-score.json) · [拼读字幕](reports/word-timing-search/2026-11-27-native-0611-sapporo-cue.json) · [剪辑和重复显示](reports/word-timing-search/2026-11-27-native-0274-duplicated-occurrence.json)

- 补齐《Surges》五处重叠唱句，恢复《私は、私達は》此前只显示后半的长音，共补 6 行、63 个原生词点。[Surges](reports/word-timing-search/2026-11-27-native-0632-overlap-sweeps.json) · [私は、私達は](reports/word-timing-search/2026-11-27-native-0287-melisma-score.json)

- 为 6 首歌补入 9 行逐字、71 个字词单元。《こちら、幸福安心委員会です。》用初音同录音卡拉补齐两处口白，按原唱修正一处省音。《アイロニ》《ラズベリー＊モンスター》《ブループラネット》按实际保留唱次补回呼声，移除《ラズベリー＊モンスター》剪口孤立问号的旧逐字标签。《snooze》分别核验初音原唱和声乐谱时钟，补回末次口白。《サイバーパンクデッドボーイ》用分离人声核实两次拼接词界，末句保留两字的逐句显示。来源清单保留已有核验结论，同时记录后续读取的原始档案。[口白扫色](reports/word-timing-search/2026-11-27-native-0279-spoken-karaoke.json) · [アイロニ](reports/word-timing-search/2026-11-27-native-0293-yeah-score-and-sweeps.json) · [ラズベリー＊モンスター](reports/word-timing-search/2026-11-27-native-0705-chant-score.json) · [作者和声 MIDI](reports/word-timing-search/2026-11-27-native-0357-otoiro-chorus.json) · [snooze](reports/word-timing-search/2026-11-27-native-0554-vocal-score-clock.json) · [实装拼接](reports/word-timing-search/2026-11-27-native-0452-vocal-splice.json)

- 为 8 首歌补入 17 行逐字，净增 194 个字词单元。《レグルス》补齐剪口保留的唱词，并移除四个可玩版本均已剪去的旧显示行。《一千光年》按单独转录的第二唱次补末段英文；《イガク》和《ジャンキーナイトタウンオーケストラ》补回各自留在实装里的短喊声。《上弦の月》用同录音 QRC 细化五行。[剪口和末段副歌](reports/word-timing-search/2026-11-27-native-0423-0477-retained-qq.json) · [英文声部和拟声](reports/word-timing-search/2026-11-27-native-0439-0515-vocal-events.json) · [ブループラネット](reports/word-timing-search/2026-11-27-native-0357-0554-independent-controls.json) · [中段喊声](reports/word-timing-search/2026-11-27-native-0084-adlib-scores.json) · [间奏喊声](reports/word-timing-search/2026-11-27-native-0551-interval-ass.json) · [QRC 细化](reports/word-timing-search/2026-11-27-native-0658-kaito-qrc-precision.json)

- 为 10 首歌净增 177 行逐字、1,394 个原生字词单元。《パメラ》《ぼかろころしあむ》《星空のメロディー》和《スターダストメドレー》的全部现有播放行都有逐字。《ジャンキーナイトタウンオーケストラ》按两个实际唱次补入 29 行，另有一行拟声待核。《ネクストネスト》按同录音 QRC 补入 13 行。《I know 愛脳.》补回开头五行，并从实装轴移除分轨确认已剪掉的末尾三句。[归档 QRC 与剪口](reports/word-timing-search/2026-11-27-native-0043-0212-0504-full-qrc.json) · [パメラ](reports/word-timing-search/2026-11-27-native-0653-retained-qq.json) · [ぼかろころしあむ](reports/word-timing-search/2026-11-27-native-0692-retained-qq.json) · [另外三首归档](reports/word-timing-search/2026-11-27-native-0137-0190-0348-archive-edges.json) · [ジャンキーナイト](reports/word-timing-search/2026-11-27-native-0084-spliced-karaoke.json) · [スターダストメドレー](reports/word-timing-search/2026-11-27-native-0380-independent-karaoke.json)

- 为 9 首歌补入 100 行逐字、1,166 个原生字词单元。《ドーナツホール 2024》《Cool Me Down》《カゲロウデイズ》和《ウィーアーピコピコハンマーズ!!!!》的所有现有播放行都有逐字。《それでもいいんだよ》按实际演唱恢复前置叠唱，《あちこちデートさん》保留有证据的剪口字音。《スターダストメドレー》《好き！雪！本気マジック》和《ジャンキーナイトタウンオーケストラ》补入已核实唱段。[两首归档 QRC](reports/word-timing-search/2026-11-27-native-0220-0425-archived-qrc.json) · [首段归档](reports/word-timing-search/2026-11-27-native-0171-0688-0632-openings.json) · [叠唱和剪口](reports/word-timing-search/2026-11-27-native-0274-0516-karaoke-gap-recovery.json) · [メドレー](reports/word-timing-search/2026-11-27-native-0380-verified-provider-windows.json) · [雪ミク](reports/word-timing-search/2026-11-27-native-0611-retained-album-words.json) · [ジャンキーナイト](reports/word-timing-search/2026-11-27-native-0084-opening-karaoke.json)

- 为 46 首已有逐字但仍有缺行的旧歌复核历史阶段文件，其中 42 首读到了带词点的归档。记录来源编号、路径和哈希，录音及唱次待逐曲核验。[阶段资料清单](reports/word-timing-search/2026-11-27-native-unbounded-stage-candidates.json)

- 收录《再会》的游戏版歌词。以初音ミク虚拟歌姬版为参考，按三个保留唱段映射 28 行、317 个原生逐字点，并同步 Mes 中文译文、注音和罗马音。第一处剪口的末字保留原文显示。[版本及剪辑证据](reports/word-timing-search/2026-11-27-0830-miku-game-cut.json) · [平台检索](reports/word-timing-search/2026-11-27-native-0830-saikai-source-candidates.json)

- 补齐《星屑ユートピア》《アヤノの幸福理論》《空想フォレスト》的剩余逐字，并为《だんだん早くなる》补回 35 行，含四次分别对时的绕口令。四首共新增 56 个逐字行、360 个词点。《だんだん早くなる》的画面题名保留原显示。《彗惺》两句仍缺可核验的词界。[和声和剪口](reports/word-timing-search/2026-11-27-native-0261-middle-and-splice.json) · [じん初音新录](reports/word-timing-search/2026-11-27-native-jin-new-recordings.json) · [绕口令](reports/word-timing-search/2026-11-27-native-0485-matched-karaoke.json) · [彗惺](reports/word-timing-search/2026-11-27-native-0755-typing-lyrics.json)

- 新增 18 行逐字，词点净增 278 个。《ダブルラリアット》按同录音卡拉补齐 13 行并校正已有三行，《ジグソーパズル》用实装人声核过的声乐谱补齐最后三句。《星屑ユートピア》补入最后两行，《豚になってyeah yeah》补了 5 处行内字音。重新核对了最初清单未收录的完整来源。《彗惺》的两句仍待确认可用词界。 [来源复核](reports/word-timing-search/2026-11-27-native-cohort-and-source-recheck.json)

- 为 4 首歌补齐 7 处字音。《帝国少女》《快晴》按同录音卡拉和实装人声找回剪口后的句首，《ラッキー☆オーブ》用同录音卡拉和独立声乐谱校正三处缺字及相邻词界，《limbo》补齐第三遍的「こ」。《ハッピーチートデー》撤下落在实装尾部静音里的 6 个旧词点，保留原文和译文。行内还有 2 首的 6 个候选待核查，《彗惺》还有 2 句需要确认词界。 [剩余候选和证据](reports/word-timing-search/2026-11-27-native-remaining-candidate-audit.json) · [尾部剪辑复核](reports/word-timing-search/2026-11-27-native-0463-0709-vocal-edge-controls.json)

- 核对 51 首歌的 168 个行内候选，补齐 10 个字音位置，逐字单元净增 9。《シネマ》《月光》依据同阵容人声保留剪口附近的发音。《アイリッド》改用经核验的声乐谱校正相邻词界，把「良い」按原生音符作一个词点并补上鼻音。当前还有 7 首的 24 个行内候选待核，《彗惺》有 2 句待确认逐字边界。 [行内候选证据](reports/word-timing-search/2026-11-27-native-inline-candidate-review.json) · [アイリッド](reports/word-timing-search/2026-11-27-native-0560-nasal-clock.json) · [彗惺](reports/word-timing-search/2026-11-27-native-0755-video-display-recheck.json)

- 为 3 首歌补入 17 个原生逐字单元，新增 1 行逐字。《トリノコシティ》用同阵容发行和实装分离人声复核剪口，补齐「取り残された」的句尾，并恢复实装唱到的下一句及其归档译文、注音和分唱。《KING》补回重叠唱词，《アイリッド》补回剪后保留的「痛」。[トリノコシティ、彗惺](reports/word-timing-search/2026-11-27-native-0242-0755-vocal-clock-review.json) · [KING、威風堂々](reports/word-timing-search/2026-11-27-native-early-vocal-layer-review.json) · [アイリッド、ハローセカイ](reports/word-timing-search/2026-11-27-native-0560-0578-score-and-cut.json) · [两首剪口和重复唱次](reports/word-timing-search/2026-11-27-native-0413-0475-vocal-phase-review.json)

- 为 11 首歌补回 14 个原生逐字单元。《LEMON MELON COOKIE》补回剪口前一遍的「かじ」，《花溺れ》与《アイリッド》按实装保留截到的起音和尾音。分离人声并对照作者伴奏后，确认《君に贈る未来》的候选字音随实装剪辑删掉。整行仍有两处待核验，均在《初音狂奏曲第01番「彗惺」》。 [句尾与唱次](reports/word-timing-search/2026-11-27-native-low-continuous-tail-units.json) · [分轨与剪口](reports/word-timing-search/2026-11-27-native-mid-separated-track-cut-cues.json) · [花溺れ、君に贈る未来](reports/word-timing-search/2026-11-27-native-0557-0802-vocal-edits.json) · [アイリッド](reports/word-timing-search/2026-11-27-native-0560-retained-vowel.json) · [LEMON MELON COOKIE、彗惺](reports/word-timing-search/2026-11-27-native-0709-0755-alternate-edit-evidence.json)

- 为 8 首歌补入 33 个原生逐字单元，新增 2 行逐字。《すきなことだけでいいです》恢复尾段第一次叠唱，《Catch the Wave》补上实装中的「もっと」整词。《エンヴィーベイビー》按原生歌词和独立 LRC 修正最后一遍的「クレイジー」并补齐字点。还有 3 处整行待核对独立词点。 [叠唱](reports/word-timing-search/2026-11-27-native-0367-first-overlapping-reply.json) · [Catch the Wave](reports/word-timing-search/2026-11-27-native-0699-vocal-occurrence.json) · [剪口与唱次](reports/word-timing-search/2026-11-27-native-nearby-edit-instances.json) · [末段核验及整行跟进](reports/word-timing-search/2026-11-27-native-0402-0809-audible-fragments.json)

- 为 19 首歌补回 47 个原生逐字单元。《アイ・メイカー！》补回括号内的「どうする？」，《Be The MUSIC!》补回第一遍独立应答，《転生林檎》和《ももいろの鍵》按实装剪口保留对应字音。逐曲复核目前 59 处只有逐句时间的播放行，其中 5 处仍待核实独立词点或确认实际唱次。 [前段歌曲](reports/word-timing-search/2026-11-27-native-early-intact-recording-edges.json) · [括号应答和剪接唱段](reports/word-timing-search/2026-11-27-native-mid-distinct-replies-and-readings.json) · [句首、句尾和回唱](reports/word-timing-search/2026-11-27-native-0522-0802-recording-edges.json) · [句末录音核对](reports/word-timing-search/2026-11-27-native-0565-0659-vocal-boundaries.json) · [未覆盖播放行](reports/word-timing-search/2026-11-27-native-line-only-residual-audit.json)

- 为 33 首歌补回 269 个行内原生逐字单元。《LEMON MELON COOKIE》按可玩初音ミク录音补回 53 个词点，《ラビットホール》补全剪接后实际接上的唱词，《初音ミクの消失−劇場版−》补回 16 个高速段字点。《抜錨》和《花溺れ》恢复多处旧句界外的字词。《ラブカ？》保留实装淡出仍有声的一段。 [LEMON MELON COOKIE、ラビットホール等](reports/word-timing-search/2026-11-27-native-0521-0774-retained-lexical-units.json) · [劇場版高速段](reports/word-timing-search/2026-11-27-native-0709-theatrical-fast-passage.json) · [《抜錨》等句首及句尾](reports/word-timing-search/2026-11-27-native-mid-raw-boundary-cues.json) · [花溺れ等](reports/word-timing-search/2026-11-27-native-0557-0695-extra-edges.json) · [ラブカ？剪口](reports/word-timing-search/2026-11-27-native-mid-crossfade-recheck.json) · [早段六曲](reports/word-timing-search/2026-11-27-native-early-audible-edges.json) · [其他行内词点](reports/word-timing-search/2026-11-27-native-mid-raw-boundary-followup.json) · [其他句尾](reports/word-timing-search/2026-11-27-native-0495-0763-preserved-ends.json)

- 为 9 首歌补入 213 个原生逐字单元，新增 18 行逐字。《きゅうくらりん》补齐开场六行和副歌剪口保留的六个字。《サマータイムレコード》《ハウトゥー世界征服》补齐所有播放行的逐字。《脳漿炸裂ガール》补齐另外两句及四处各唱两声的「さあ」。《キラピピ★キラピカ》《メリュー》《我らステインバスターズ！》按实装录音复原剪口保留的唱词。 [きゅうくらりん](reports/word-timing-search/2026-11-27-native-0361-native-open-and-first-chorus.json) · [サマータイムレコード](reports/word-timing-search/2026-11-27-native-0395-sekai-album-phrases.json) · [ハウトゥー世界征服](reports/word-timing-search/2026-11-27-native-0672-final-occurrence.json) · [两句与前三处应答](reports/word-timing-search/2026-11-27-native-0229-adjacent-phrases-and-saa.json) · [第四处应答](reports/word-timing-search/2026-11-27-native-0229-fourth-saa.json) · [キラピピ★キラピカ](reports/word-timing-search/2026-11-27-native-0386-resumed-vowel.json) · [同录音句尾](reports/word-timing-search/2026-11-27-native-0178-0218-retained-vowels.json) · [我らステインバスターズ！](reports/word-timing-search/2026-11-27-native-0400-final-chorus-cues.json)

- 为 28 首歌补入 360 个原生逐字单元，新增 10 行逐字。《脳漿炸裂ガール》用同录音的 QQ 原生 QRC 校正两段剪辑时钟，补回六行。《傀儡のうつつ》《レム》各补回两句，按文字异写、注音和括号应答对应原生词。《イレヴンス》恢复实装实际保留唱次的句尾，《ファイター》由声乐谱补回两段括号伴唱。 [脳漿炸裂ガール](reports/word-timing-search/2026-11-27-native-0229-verified-qq-recording.json) · [前段句界](reports/word-timing-search/2026-11-27-native-low-retained-phrase-ends.json) · [中段句界](reports/word-timing-search/2026-11-27-native-mid-retained-phrase-ends.json) · [Be The MUSIC! 两次副歌](reports/word-timing-search/2026-11-27-native-0336-two-refrains.json) · [同录音及剪口](reports/word-timing-search/2026-11-27-native-0494-0788-retained-phrases.json) · [末段应答](reports/word-timing-search/2026-11-27-native-0555-0695-retained-phrases.json) · [ファイター](reports/word-timing-search/2026-11-27-native-0684-backing-score.json)

- 为 5 首歌净增 92 个逐字单元和 1 行逐字。《はしる! とおく! とどく!》按实装剪辑补回旧句界外的唱词和第二段应答。《烈火》补齐剪口后的五声 Oh。《私は雨》把主唱归回第一遍，补齐实际两次应答并修正多写的一次。《ルカルカ★ナイトフィーバー》补回开场 Woo，《ヘレディティ》补上片尾三个「ラ」。 [旧句界](reports/word-timing-search/2026-11-27-native-0498-retained-phrase-ends.json) · [开场与应答](reports/word-timing-search/2026-11-27-native-0216-0498-opening-and-response.json) · [烈火](reports/word-timing-search/2026-11-27-native-0497-chorus-splice.json) · [私は雨](reports/word-timing-search/2026-11-27-native-0492-native-dare.json) · [ヘレディティ](reports/word-timing-search/2026-11-27-native-0755-0811-secondary-karaoke.json)

- 为 9 首歌净增 33 个逐字单元。《踊》拆出重叠的两声 Woah、Yeah 和白石杏的 Say No 应答。《Flyway》按剪口后实际保留的唱次恢复两个长音。《ダーリンダンス》《虚ろを扇ぐ》《白い雪のプリンセスは》《さよならプリンセス》和《アンチサイノウ》补齐多处括号呼声、和声及遗漏的正文。《Gimme×Gimme》补回剪口前的 Woo，《JUMPIN’ OVER !》按作者声乐分轨补齐第二遍「いっせえので」和 Woah。 [踊](reports/word-timing-search/2026-11-27-native-0205-choir.json) · [Flyway](reports/word-timing-search/2026-11-27-native-0310-cut-vowels.json) · [ダーリンダンス](reports/word-timing-search/2026-11-27-native-0158-0168-backing-cues.json) · [虚ろを扇ぐ](reports/word-timing-search/2026-11-27-native-0280-woo-sub-track.json) · [两首プリンセス](reports/word-timing-search/2026-11-27-native-0413-0355-princess-cues.json) · [アンチサイノウ](reports/word-timing-search/2026-11-27-native-0788-chorus-response-cues.json) · [Gimme×Gimme](reports/word-timing-search/2026-11-27-native-0083-woo-cues.json) · [JUMPIN’ OVER !](reports/word-timing-search/2026-11-27-native-0422-author-voice-timing.json)

- 为 5 首歌补入 24 个逐字单元。《Just Be Friends》按实装剪口复原片尾的正文与应答。《青色絵具》和《メランコリック》按各次独立标记补回拟声，《成敗いたAAAAAす！》补入三处拟声与尾音，《ハイドレンジア》补齐重叠回唱。 [Just Be Friends](reports/word-timing-search/2026-11-27-native-0027-outro-edit-instances.json) · [青色絵具](reports/word-timing-search/2026-11-27-native-0232-0265-0295-residual-audio.json) · [メランコリック](reports/word-timing-search/2026-11-27-native-0369-yeah-refrain.json) · [成敗いたAAAAAす！](reports/word-timing-search/2026-11-27-native-0472-official-response-and-cut.json) · [ハイドレンジア](reports/word-timing-search/2026-11-27-native-0763-0811-backing-visuals.json)

- 为 7 首歌补齐括号回唱、拟声及呼声，净增 54 个逐字单元。《プロトディスコ》补齐最后一行逐字。《ライアーダンサー》按实装剪辑重对副歌正文和应答，将独立 LRC 中被剪掉的唱段移入核验记录。 [from Y to Y、ショウタイム・ルーラー](reports/word-timing-search/2026-11-27-native-0160-0158-0096-overlapping-vocals.json) · [ガランド](reports/word-timing-search/2026-11-27-native-0200-native-oh.json) · [Voices、Beyond the way](reports/word-timing-search/2026-11-27-native-0398-0236-backing-voices.json) · [ライアーダンサー](reports/word-timing-search/2026-11-27-native-0509-vocal-answers.json) · [プロトディスコ](reports/word-timing-search/2026-11-27-native-0561-0539-public-vocal-scores.json)

- 为 5 首歌补入 62 个原生时间单元，新增 4 行逐字。《ロンリーユニバース》尾段两句叠唱都已补上。《スイートマジック》补齐 12 次「はい！」，《コールボーイ》和《そこに在る、光。》按各自独立字幕恢复行内插话及叠唱。《アイ・メイカー！》补入作者画面的「NO」和实装剪口保留的长喊声「あ」。 [スイートマジック](reports/word-timing-search/2026-11-27-native-0041-0088-bracketed-hai.json) · [ロンリーユニバース](reports/word-timing-search/2026-11-27-native-0269-shuntia-backing.json) · [コールボーイ](reports/word-timing-search/2026-11-27-native-0505-distinct-vocal-callouts.json) · [そこに在る、光。](reports/word-timing-search/2026-11-27-native-0564-distinct-refrain-highlights.json) · [アイ・メイカー！的剪口](reports/word-timing-search/2026-11-27-native-0741-interlude-0576-film.json)

- 为 10 首歌补入 58 个原生时间单元，新增 11 行逐字，7 首的每个播放行都有逐字。《星を繋ぐ》补入前段两次「woah」和末段四遍合声。《Peaky Peaky》将「は!」移回实装前奏。《アイディスマイル》《リモコン》《ちがう!!!》补回正文内的独立叠唱。 [ブレス・ユア・ブレス、Peaky Peaky](reports/word-timing-search/2026-11-27-native-0072-0153-0207-vocal-parts.json) · [アイディスマイル](reports/word-timing-search/2026-11-27-native-0116-background-vocal-notes.json) · [リモコン](reports/word-timing-search/2026-11-27-native-0146-0122-inline-calls.json) · [踊れオーケストラ、アトラクトライト](reports/word-timing-search/2026-11-27-native-0240-0271-0321-vocal-scores.json) · [星を繋ぐ](reports/word-timing-search/2026-11-27-native-0375-distinct-chorus-score.json) · [ちがう!!!](reports/word-timing-search/2026-11-27-native-0475-in-line-shouts.json) · [ファイター、LEMON MELON COOKIE](reports/word-timing-search/2026-11-27-native-684-729-811-vocal-scores.json)

- 补齐 3 首歌余下的 10 个播放行，共新增 111 个原生时间单元。《アイデンティティ》按声乐谱与官方人声分轨补齐六行拟声。《悪食娘コンチータ》从尾段独立声部补齐拟声。《カレシのジュード》按调声录像里的三个独立唱段补齐呼声。 [アイデンティティ、悪食娘コンチータ](reports/word-timing-search/2026-11-27-native-0231-0349-chorus-tracks.json) · [カレシのジュード](reports/word-timing-search/2026-11-27-native-0652-vocal-roll.json)

- 为 6 首歌新增 15 行逐字和 86 个原生时间单元，5 首的每个播放行都有逐字。《ちがう!!!》按实装剪辑分别匹配开头、剪口后和片尾的「HEY!」。《愛されなくても君がいる》补入实装中各次英文呼声，《阿吽のビーツ》和《バイオレンストリガー》按字幕的独立转色补入重复句。《ロンリーユニバース》增加一行和声，《初音ミクの消失−劇場版−》补齐末段四行。 [愛されなくても君がいる](reports/word-timing-search/2026-11-27-native-0108-0174-0195-chorus-score-rechecks.json) · [阿吽のビーツ](reports/word-timing-search/2026-11-27-native-0245-distinct-visual-phrases.json) · [ロンリーユニバース](reports/word-timing-search/2026-11-27-native-0227-0269-0336-voice-overlays.json) · [ちがう!!!](reports/word-timing-search/2026-11-27-native-0475-distinct-score-chant.json) · [バイオレンストリガー](reports/word-timing-search/2026-11-27-native-0703-distinct-visual-phrases.json) · [初音ミクの消失−劇場版−](reports/word-timing-search/2026-11-27-native-late-score-rechecks.json)

- 补齐《ニア》《0.0000034》《YY》余下 37 个播放行，共新增 331 个原生时间单元。《ニア》的八遍英文应答采用各自卡拉字幕的着色帧。《0.0000034》和《YY》用原唱发行及实装音频校验独立声乐谱。《YY》也核对了升调的默认 Vivid BAD SQUAD 版。《生命性シンドロウム》另复查了同录音中段的两份字幕发布。 [ニア](reports/word-timing-search/2026-11-27-native-0073-english-responses.json) · [0.0000034](reports/word-timing-search/2026-11-27-native-0691-score-clock.json) · [YY](reports/word-timing-search/2026-11-27-native-0266-tail-score.json) · [生命性シンドロウム中段](reports/word-timing-search/2026-11-27-native-0543-morisumi-recheck.json)

- 为 15 首补入 60 行逐字和 577 个原生时间单元，12 首每个播放行都有逐字。《ミライ》采用实装初音ミク原唱，《erase or zero》复核了镜音レン、KAITO 原唱的两个剪辑段。《生命性シンドロウム》尾段采用四条独立卡拉字幕转色。《Brand New Day》《purpose》《のだ》补入实际保留到剪口的词点。 [脱法ロック、Brand New Day、ミライ](reports/word-timing-search/2026-11-27-earlyfill-native-recording-edits.json) · [ヒバナ -Reloaded-](reports/word-timing-search/2026-11-27-native-0006-paired-reloaded-choruses.json) · [千本桜](reports/word-timing-search/2026-11-27-native-0110-retained-loop-line.json) · [陽だまりのセツナ](reports/word-timing-search/2026-11-27-native-0314-original-first-chorus.json) · [Booo!、purpose、神っぽいな、おどロボ](reports/word-timing-search/2026-11-27-mid-native-cuts-and-karaoke.json) · [生命性シンドロウム](reports/word-timing-search/2026-11-27-native-0543-karaoke-tail.json) · [のだ](reports/word-timing-search/2026-11-27-native-0558-retained-last-question.json) · [東京サマーセッション、erase or zero、ジグソーパズル](reports/word-timing-search/2026-11-27-native-0621-0693-0796-playable.json)

- 为 3 首补入 31 行逐字和 277 个原生时间单元。《人生》从作者乐谱和 MIDI 分轨补齐 11 行的独唱与叠唱。《インタビュア》按卡拉 OK 中各自的字幕转色补回两轮尾段应答。《妄想感傷代償連盟》按实装两段剪辑补回末尾四组主唱，保留拟声文本。 [人生](reports/word-timing-search/2026-11-27-native-0370-creator-score-midi.json) · [インタビュア](reports/word-timing-search/2026-11-27-native-0330-visual-karaoke.json) · [妄想感傷代償連盟](reports/word-timing-search/2026-11-27-native-0194-0269-karaoke-tail.json)

- 为 14 首补入 107 行逐字和 1,291 个原生时间单元，7 首补齐全部播放行。《DAYBREAK FRONTLINE》按实装 Vivid BAD SQUAD 剪辑分别补回开场和末次副歌。《ブラック★ロックシューター》确认实装采用 2M MIX 后补齐头尾。《円尾坂の仕立屋》采用游戏最后保留的实际唱段，《ODDS＆ENDS》按人声与伴奏的分层剪口补回可确认的词点。 [愛されなくても君がいる](reports/word-timing-search/2026-11-27-low-native-0108-local-clock.json) · [ODDS＆ENDS](reports/word-timing-search/2026-11-27-low-native-0117-local-clock.json) · [トキヲ・ファンカ](reports/word-timing-search/2026-11-27-low-native-0150-local-clock.json) · [ブラック★ロックシューター](reports/word-timing-search/2026-11-27-native-0238-same-2m-mix.json) · [DAYBREAK FRONTLINE](reports/word-timing-search/2026-11-27-native-0253-full-cast.json) · [円尾坂の仕立屋](reports/word-timing-search/2026-11-27-native-0347-luka-cut.json) · [Hello Builder](reports/word-timing-search/2026-11-27-native-0387-cut-review.json) · [ド屑、失敗作少女、オールセーブチャレンジ](reports/word-timing-search/2026-11-27-mid-full-editions-and-cut-phrases.json) · [ドレミファロンド、Surges、Ribbon、ハナタバ](reports/word-timing-search/2026-11-27-native-0603-0717-0759-playable.json)

- 为 15 首补入 195 行和 2,276 个原生时间单元，9 首的每个播放行都有逐字。《ワールドイズマイン》从同录音卡拉补回尾声呼喊。《パラジクロロベンゼン》重新取得实装的正式参照录音，按原生稿和正式参照的唱词锚点换算速度。《サラマンダー》同阵容完整唱段与《エターナルアリア》的实际末段副歌均已补回可核实词点。 [ワールドイズマイン](reports/word-timing-search/2026-11-27-low-native-0048-original-diva-qrc.json) · [ワーワーワールド](reports/word-timing-search/2026-11-27-low-native-0077-group-full-qrc.json) · [夜咄ディセイブ](reports/word-timing-search/2026-11-27-low-native-0081-group-full-qrc.json) · [Q](reports/word-timing-search/2026-11-27-native-0202-chorus-cut.json) · [マトリョシカ](reports/word-timing-search/2026-11-27-native-0221-restored-yrc.json) · [サラマンダー](reports/word-timing-search/2026-11-27-native-0230-complete-release.json) · [コスモスパイス](reports/word-timing-search/2026-11-27-native-0233-playable-original.json) · [パラジクロロベンゼン](reports/word-timing-search/2026-11-27-native-0275-reference-clock.json) · [エターナルアリア](reports/word-timing-search/2026-11-27-native-0364-retained-coda.json) · [ダイジョブですか？、透明エレジー、エンヴィキャットウォーク](reports/word-timing-search/2026-11-27-mid-qrc-affine-and-omitted-parts.json) · [0.0000034、魔法少女とチョコレゐト、バイオレンストリガー](reports/word-timing-search/2026-11-27-native-0691-0700-0703-playable.json)

- 为 12 首补入 228 行逐字、2,766 个原生时间单元，9 首的所有播放行都有逐字。《トンデモワンダーズ》《KING》采用已确认的神代類实装版，《しっくおぶはうす！》采用镜音双子的同录音发行。《トリコロージュ》补回同阵容 KRC 的主唱，《ひつじがいっぴき》保留剪接两边各自的唱词。《サイバーパンクデッドボーイ》从另一个发行的原生 QRC 补回英语叠唱和结句。 [トンデモワンダーズ](reports/word-timing-search/2026-11-27-low-native-0127-rui-qrc.json) · [KING](reports/word-timing-search/2026-11-27-low-native-0138-rui-qrc.json) · [しっくおぶはうす！](reports/word-timing-search/2026-11-27-low-native-0185-original-qrc.json) · [トリコロージュ](reports/word-timing-search/2026-11-27-native-0203-same-cast-krc.json) · [千年の独奏歌、腐れ外道とチョコレゐト](reports/word-timing-search/2026-11-27-native-lrc-archive-recovery.json) · [YY](reports/word-timing-search/2026-11-27-native-0266-same-cast.json) · [ひつじがいっぴき](reports/word-timing-search/2026-11-27-native-0316-album-retained-choruses.json) · [脳内革命ガール](reports/word-timing-search/2026-11-27-native-0344-split-answers.json) · [实装录音与 QRC 恢复](reports/word-timing-search/2026-11-27-mid-game-original-and-restored-qrc.json)

- 为 12 首补入 158 行逐字、1,754 个原生时间单元，6 首补齐全部播放行。《スロウダウナー》按实装初音ミク、GUMI 原版的四个保留片段补回分唱，《妄想感傷代償連盟》用实装初音ミク原版补回两段副歌，《ボッカデラベリタ》恢复首尾唱段。共用的播放时间轴按已确认的实装录音映射，保留剪口两边各自的原生时间。 [实装原唱与正式发行](reports/word-timing-search/2026-11-27-native-recording-edits.json) · [セカイはまだ始まってすらいない](reports/word-timing-search/2026-11-27-low-native-0051-duet-qrc.json) · [心予報](reports/word-timing-search/2026-11-27-low-native-0188-album-qrc.json) · [サイバーパンクデッドボーイ、ロストアンブレラ](reports/word-timing-search/2026-11-27-mid-game-edition-qrc.json) · [インタビュア](reports/word-timing-search/2026-11-27-native-0330-final-phrase.json) · [キャットフード、スーサイドパレヱド](reports/word-timing-search/2026-11-27-native-0530-0606-vocal-variants.json)

- 为 8 首新增 119 行逐字、净增 1,226 个原生时间单元。《初音天地開闢神話》《おこちゃま戦争》从同录音卡拉 OK 补齐缺行，其中并行对白沿用各角色的独立转色时间。《サイハテ》《Iなんです》《偽物人間40号》补齐其余播放行。《Tell Your World》按三个实装剪辑段补回保留的唱词，《いーあるふぁんくらぶ》换用实装组合版正式发行的原生档案，《私は、私達は》补回主歌和尾段的原生拟声组。 [初音天地開闢神話](reports/word-timing-search/2026-11-27-native-0186-karaoke-frames.json) · [おこちゃま戦争](reports/word-timing-search/2026-11-27-low-native-twentysecond-0307.json) · [サイハテ、私は、私達は](reports/word-timing-search/2026-11-27-native-reconfirmed-full-releases.json) · [Iなんです](reports/word-timing-search/2026-11-27-native-0304-album-qrc.json) · [偽物人間40号](reports/word-timing-search/2026-11-27-native-0571-game-qrc.json) · [Tell Your World](reports/word-timing-search/2026-11-27-native-0001-exact-archive.json) · [いーあるふぁんくらぶ](reports/word-timing-search/2026-11-27-native-0174-shared-album-qrc.json)

- 为 6 首补入 70 行和 790 个原生时间单元。《Blackjack》补齐全部 30 行，《阿吽のビーツ》补入 24 行并逐次区分重复唱词，《君に贈る未来》按同原唱的两个剪辑段补入 14 行。《幾望の月》补齐缺行并校正下一行的原生词点。《PaⅢ.SENSATION》按初音未来等原唱实装版恢复两次演唱接在一起的一句。《アイリッド》按同录音卡拉 OK 校正开场为「Picture!」并补上时间。 [Blackjack](reports/word-timing-search/2026-11-27-low-native-twentyfirst-0542.json) · [阿吽のビーツ](reports/word-timing-search/2026-11-27-native-0245-game-duet.json) · [君に贈る未来](reports/word-timing-search/2026-11-27-native-0802-shared-clock.json) · [幾望の月](reports/word-timing-search/2026-11-27-native-0456-album-clock.json) · [PaⅢ.SENSATION](reports/word-timing-search/2026-11-27-native-0195-double-chorus-splice.json) · [アイリッド](reports/word-timing-search/2026-11-27-mid-cut-variants-and-picture.json)

- 为 64 首补回 152 个原生时间单元。独立增强 LRC 中已有明确起止的音符、星号、长音符号和问号同步到播放 JSON。《トラッシュ・アンド・トラッシュ！》独立的剪口问号也恢复了时间。《抜錨》按游戏录音的交叉淡化范围，补回前段保留的五个字。 [行内符号](reports/word-timing-search/2026-11-27-native-symbol-cues.json) · [剪口问号](reports/word-timing-search/2026-11-27-native-trash-cut-symbol.json) · [抜錨](reports/word-timing-search/2026-11-27-native-batsubyou-crossfade.json) · [アイリッド实装录音复查](reports/word-timing-search/2026-11-27-native-0560-short-vocal-review.json)

- 为 20 首净增 37 个原生时间单元，新增 2 行逐字。《ツギハギスタッカート》按作者画面恢复间奏音符，并作为一个整体标记显示。《limbo》用实际剪接保留的后一次演唱校正开头及「また考えている。」并同步译文。另从已有原生来源补回 18 首曲目的括注、异体字、剪接保留词尾和错过旧句界的字。 [间奏符号](reports/word-timing-search/2026-11-27-low-native-eighteenth-visual-cues.json) · [limbo](reports/word-timing-search/2026-11-27-mid-opening-verses.json) · [归档行内词点](reports/word-timing-search/2026-11-27-native-inline-archived-unit-mirrors.json) · [边界及剪口](reports/word-timing-search/2026-11-27-native-retained-inline-words.json) · [JUMPIN’ OVER !](reports/word-timing-search/2026-11-27-native-stage-final-and-radical.json)

- 《深海少女》采用日野森雫实装录音的独立拟声字幕，补上结尾长音的原生起点。《プロトディスコ》按同录音卡拉 OK 纠正错位的三个字，并补回剪口前第一遍「もっと」的三个词点。共新增 2 行、净增 4 个原生单元。 [深海少女](reports/word-timing-search/2026-11-27-native-shinkai-sustain.json) · [プロトディスコ](reports/word-timing-search/2026-11-27-mid-independent-cut-cues.json) · [剪口和叠唱复查](reports/word-timing-search/2026-11-27-native-mv-cut-and-backing-review.json) · [ニア等替代录音](reports/word-timing-search/2026-11-27-low-native-seventeenth-lookups.json) · [初音ミクの消失−劇場版−](reports/word-timing-search/2026-11-27-native-high-theatrical-cues.json)

- 为 4 首补入 13 个原生时间单元，新增 3 行逐字。《リモコン》按两侧独立剪辑映射补回尾段六个口令。《ポッピンキャンディ☆フィーバー！》从实装原唱版的卡拉 OK 补齐开场口号。《正解》采用重音テト版作者 MV 三个独立的应答起点。《アイ・メイカー！》补回行内遗漏的「い」。 [リモコン](reports/word-timing-search/2026-11-27-low-native-sixteenth.json) · [ポッピンキャンディ☆フィーバー！](reports/word-timing-search/2026-11-27-mid-alt-vocal-cue-tail.json) · [正解与アイ・メイカー！](reports/word-timing-search/2026-11-27-native-high-word-overlays.json) · [剪口与叠唱候选复查](reports/word-timing-search/2026-11-27-native-alternate-and-backing-lookups.json)

- 从游戏内实装的演唱版本核对共用逐字轴，为 13 首补入 47 行、310 个原生时间单元。《LEMON MELON COOKIE》采用初音未来版的 35 行。《ゴーストルール》保留原唱来源的四行，另外七行也有逐字。《帝国少女》《ちがう!!!》补回剪口实际保留的唱词，《リモコン》补入作者视频标注的拟声和口令。另按发行歌词校正《光線歌》等曲的对应字词。 [演唱版本、剪口与原文](reports/word-timing-search/2026-11-27-native-high-original-spelling.json) · [ゴーストルール](reports/word-timing-search/2026-11-27-low-native-fifteenth-0199-shared.json) · [帝国少女](reports/word-timing-search/2026-11-27-native-teikoku-splice.json) · [ちがう!!!](reports/word-timing-search/2026-11-27-mid-variant-cut-prefix.json) · [リモコン](reports/word-timing-search/2026-11-27-low-native-fifteenth-0146.json) · [候选检索](reports/word-timing-search/2026-11-27-native-fifteenth-video-index.json)

- 为 15 首补回 74 个时间单元。《ゴーストルール》的四次主唱分别对应原生 QRC 的四个词位，新增 4 行逐字。另核对了相邻来源分行，补上《豚になってyeah yeah》等曲的行内漏词。《月光》《虚ろを扇ぐ》《正解》按作者歌词核正相关文字和读音后补回原生时间。 [主唱与剪口](reports/word-timing-search/2026-11-27-native-cropped-stage-recovery.json) · [相邻来源分行](reports/word-timing-search/2026-11-27-native-inline-across-source-rows.json) · [歌词写法](reports/word-timing-search/2026-11-27-native-publisher-spelling-corrections.json) · [正解与人工修订](reports/word-timing-search/2026-11-27-native-high-licensed-lyrics-and-songle.json)

- 为 41 首恢复 89 个时间单元。37 首已带逐字的歌曲从同一 QRC 补回 52 行的漏字或漏词，保留原有文字和注音。另为《ヒビカセ》《アイリッド》《スマイル*シンフォニー》和《ラビットホール》补入 4 行逐字，含剪接前实际保留的单词起点。 [行内词位与时间](reports/word-timing-search/2026-11-27-native-inline-spellings.json) · [ヒビカセ](reports/word-timing-search/2026-11-27-low-native-thirteenth-0109.json) · [重叠辅唱](reports/word-timing-search/2026-11-27-mid-bilibili-vocal-continuations.json) · [ラビットホール](reports/word-timing-search/2026-11-27-native-high-puyo-cut-and-revisions.json)

- 为 6 首恢复 15 个时间单元，新增 6 行逐字，4 首补齐所有播放行。《キラピピ★キラピカ》按同录音字幕补上八个重叠拟声音节。《プロトディスコ》用同录音 YRC 补上两行辅唱，《夏に透明》用 QRC 补上剪口保留的尾音。《徳川カップヌードル禁止令》补回已有逐字行中漏掉的一个字。 [拟声逐帧记录](reports/word-timing-search/2026-11-27-native-kirapipi-karaoke-ticks.json) · [辅唱 YRC](reports/word-timing-search/2026-11-27-mid-yrc-vocal-groups.json) · [剪口尾音](reports/word-timing-search/2026-11-27-mid-native-cut-retention.json) · [行内 QRC](reports/word-timing-search/2026-11-27-native-row-internal-qrc.json) · [右肩の蝶](reports/word-timing-search/2026-11-27-low-native-twelfth-0177.json) · [旅に帰る](reports/word-timing-search/2026-11-27-native-high-nicokara-and-bilibili.json)

- 为 3 首补入 4 行、21 个原生时间单元。《Glory Steady Go!》从完整同录音的卡拉 OK 字幕补齐剪口后的七个拟声音节，42 个播放行现在均有逐字。《心泥夢(syndrome)》按同录音的卡拉 OK 高亮补齐两行念白，并同步校正逐句起止。《スマイル*シンフォニー》按原 MV 的四处独立文字出现补齐一行和声。 [剪口证据](reports/word-timing-search/2026-11-27-low-native-eleventh-0166.json) · [念白及和声](reports/word-timing-search/2026-11-27-mid-native-speech-and-chorus-frames.json) · [聚合歌词与视频复查](reports/word-timing-search/2026-11-27-native-recording-and-caption-lookups.json)

- 为 9 首补入 35 行逐字，净增 158 个原生时间单元，其中 7 首现在每个播放行都有逐字。《スター》采用同阵容 TTML 补齐 12 行，《HERO》采用同录音 ASS 补齐 7 行，《ÅMARA(大未来電脳)》用同录音 PetitLyrics 补入五处以 X 显示的语音。《花弁、それにまつわる音声》按独立卡拉 OK 高亮补齐第三次重复句，并修正第二次误用第一遍的轴。 [TTML 记录](reports/word-timing-search/2026-11-27-mid-native-ttml.json) · [ASS 记录](reports/word-timing-search/2026-11-27-mid-native-ass-retained.json) · [ÅMARA](reports/word-timing-search/2026-11-27-native-amara-petitlyrics.json) · [重复句复核](reports/word-timing-search/2026-11-27-native-high-karaoke-cue-verification.json) · [候选复核和标题更正](reports/word-timing-search/2026-11-27-native-special-vocal-candidate-review.json)
- 为 30 首补入 118 行逐字、830 个原生时间单元，其中 25 首现在每个播放行都有逐字。《混沌ブギ》补齐 31 行，《ガランド》补齐 11 个含采样和拟声的缺行，《Polar Star》补齐开头和两次合唱。《快晴》用独立卡拉 OK 和游戏音频核实了剪口后保留的两行。此次复核也从原有归档补入《Be The MUSIC!》的首个念白。 [卡拉 OK 字幕检索](reports/word-timing-search/2026-11-27-native-karaoke-mugen-index.json) · [同录音时间采用记录](reports/word-timing-search/2026-11-27-native-karaoke-mugen-adopted.json) · [快晴](reports/word-timing-search/2026-11-27-native-kaisei-retained-cues.json) · [混沌ブギ及其他](reports/word-timing-search/2026-11-27-mid-karaoke-mugen.json) · [Polar Star](reports/word-timing-search/2026-11-27-native-high-game-clock-rechecks.json) · [前段复查](reports/word-timing-search/2026-11-27-low-native-ninth-lookups.json)
- 为 9 首补入 20 行逐字、84 个原生时间单元，其中 6 首现在每个播放行都有逐字。《星空オーケストラ》采用同阵容正式发行的 QRC，《星界ちゃんと可不ちゃんのおつかい合騒曲》接回同一片段尚未使用的两次拟声。《Miku》《夏夜ノ唄》《パリィ》等采用同录音中实际显示的词组起点。 [QQ 与酷狗检索](reports/word-timing-search/2026-11-27-native-remaining-kugou-qq.json) · [卡拉 OK 与 MV 复核](reports/word-timing-search/2026-11-27-native-remaining-video-sources.json) · [重复拟声续段](reports/word-timing-search/2026-11-27-native-split-repeat-continuation.json) · [Miku](reports/word-timing-search/2026-11-27-low-native-eighth-0153.json) · [夏夜ノ唄与パリィ](reports/word-timing-search/2026-11-27-mid-native-karaoke-frames.json) · [其他逐字来源与录音](reports/word-timing-search/2026-11-27-native-high-community-and-recording-hashes.json)
- 为 14 首补入 44 行和 257 个原生时间单元，其中 10 首现在每个播放行都有逐字。《ずんだパーリナイ》按同录音卡拉 OK 的逐词高亮补齐 19 行。《ミラクルペイント》《スイートマジック》采用同阵容酷狗 KRC 补齐拟声。《Journey》按原始 QRC 绑定第一次回声，另从官方 MV 取得部分呼喊的实际画面起点。 [ずんだパーリナイ逐词高亮](reports/word-timing-search/2026-11-27-native-zunda-karaoke.json) · [Journey 第一次回声](reports/word-timing-search/2026-11-27-native-journey-echo.json) · [キラピピ★キラピカ 官方画面](reports/word-timing-search/2026-11-27-native-kirapipi-mv-onsets.json) · [卡拉 OK 与采样来源补查](reports/word-timing-search/2026-11-27-native-karaoke-source-lookups.json) · [前段酷狗检索](reports/word-timing-search/2026-11-27-low-native-seventh-kugou.json) · [ミラクルペイント](reports/word-timing-search/2026-11-27-low-native-seventh-miracle.json) · [スイートマジック](reports/word-timing-search/2026-11-27-low-native-seventh.json) · [中段喊词和剪口](reports/word-timing-search/2026-11-27-mid-native-callouts-and-cut.json) · [中段字幕复核](reports/word-timing-search/2026-11-27-mid-native-remaining-captions.json) · [后段官方画面](reports/word-timing-search/2026-11-27-native-high-official-word-cues.json)
- 为 30 首新增 65 行逐字、516 个原生单位，其中 20 首现在每个播放行都有逐字。《クリスタルスノウ》补齐最后 7 行，《Goodbye》使用独立的第二处副歌剪接尾部，《リモコン》补回第一次喊词的三个尾单位。《初音狂奏曲第01番「彗惺」》采用原作者 MV 实际标出的 13 个词组起点。 [剪口词块](reports/word-timing-search/2026-11-27-native-retained-cut-words.json) · [实唱顺序](reports/word-timing-search/2026-11-27-native-resolved-cut-order.json) · [《Goodbye》剪接](reports/word-timing-search/2026-11-27-native-goodbye-cut-tail.json) · [0200–0399 余行](reports/word-timing-search/2026-11-27-native-root-residual-cues.json) · [前段采用](reports/word-timing-search/2026-11-27-low-native-sixth.json) · [前段检索](reports/word-timing-search/2026-11-27-low-native-sixth-lookups.json) · [中段补齐](reports/word-timing-search/2026-11-27-mid-native-recovered-splits.json) · [中段复核](reports/word-timing-search/2026-11-27-mid-native-residual-evidence.json) · [后段复核及作者 MV](reports/word-timing-search/2026-11-27-native-high-row-dispositions.json)
- 为 46 首补入 132 行、1,321 个原生逐字单元，其中 29 首现在每个播放行都有逐字。补入《バグ》的合行与应答、《Voices》的主唱、《Vampire’s ∞ pathoS》的剪辑前尾字，以及《君の夜をくれ》的首尾唱段。按原生时点同步相应的双语歌词与独立增强 LRC。 [同录音缺行](reports/word-timing-search/2026-11-27-native-retained-lines.json) · [剪辑前后](reports/word-timing-search/2026-11-27-native-archived-cue-edges.json) · [发行与酷狗检索](reports/word-timing-search/2026-11-27-fifth-recording-lookups.json) · [0200 前的补齐](reports/word-timing-search/2026-11-27-low-native-fifth.json) · [0200 前的检索](reports/word-timing-search/2026-11-27-low-native-fifth-lookups.json) · [0400–0599 的补齐](reports/word-timing-search/2026-11-27-mid-native-split-phrases.json) · [0400–0599 的检索](reports/word-timing-search/2026-11-27-mid-native-platform-alternates.json) · [0600 起的复核](reports/word-timing-search/2026-11-27-native-high-provider-rechecks.json)
- 为 68 首补入 449 行、4,283 个原生单元。其中 47 首现在每个播放行都有逐字。《ももいろの鍵》补齐剩余 23 行，《雨とペトラ》的重复唱词按各自原生出现定位。《ÅMARA(大未来電脳)》采用酷狗与已核对同录音 QRC 对得上的拟声、台词和实唱。《Be The MUSIC!》的部分合行和应答按实际发声对应。[正式发行录音比对](reports/word-timing-search/2026-11-27-fourth-recording-lookups.json) · [同录音缺行](reports/word-timing-search/2026-11-27-native-publisher-lyric-variants.json) · [剪辑片段](reports/word-timing-search/2026-11-27-native-actual-cut-clocks.json) · [原生 KRC 补查](reports/word-timing-search/2026-11-27-native-krc-gaps.json) · [0200 前](reports/word-timing-search/2026-11-27-low-native-publisher-fourth.json) · [0400–0599](reports/word-timing-search/2026-11-27-mid-native-publisher-audio.json) · [0600 起](reports/word-timing-search/2026-11-27-native-high-remaining-recordings.json)
- 通过同录音的正式发行、原作者录音和现有剪辑档案，再为 58 首补入 333 行、3,623 个原生单元。其中 35 首现已每个播放行都有逐字。《カンタレラ》识别为 Grace Edition 并补齐，《うっせぇわ》《ラブカ？》《flos》《WAVE》的所有播放行也已覆盖。《ホワイトハッピー》的短声起点按同录音对照同步到 22.140 秒。[唱片录音比对](reports/word-timing-search/2026-11-27-native-album-waveforms.json) · [剪接和显示补查](reports/word-timing-search/2026-11-27-native-album-edits.json) · [Grace Edition](reports/word-timing-search/2026-11-27-0296-grace-native.json) · [前段同录音](reports/word-timing-search/2026-11-27-low-native-publisher-recordings.json) · [前段候选检索](reports/word-timing-search/2026-11-27-low-native-record-queries.json) · [后段同录音](reports/word-timing-search/2026-11-27-native-four-publisher-editions.json) · [后段 YRC](reports/word-timing-search/2026-11-27-yrc-late-exact-recordings.json) · [显示与原生单元](reports/word-timing-search/2026-11-27-native-stage-display-forms.json) · [0500](reports/word-timing-search/2026-11-27-0500-full-native-record.json) · [0306、0369](reports/word-timing-search/2026-11-27-0306-0369-equivalent-native.json)
- 复核重复唱段的原生出处。《アイディスマイル》前段两行恢复为逐句，后段保留这次原生出现。《Miku》第二次重放的四行保留逐句。 [重复唱段复核](reports/word-timing-search/2026-11-27-native-repeat-occurrences.json)
- 继续为 53 首已有完整逐字来源的歌补入 151 行、1,398 个原生单元，其中 14 首现已每行有逐字。按同一录音的波形和剪辑对应复原副歌、括号读法、合行及剪接保留片段，并从同发行的网易云 YRC 补入已核实的唱段。[发行录音与逐字时钟](reports/word-timing-search/2026-11-27-native-publisher-audio-clocks.json) · [显示写法复核](reports/word-timing-search/2026-11-27-native-audio-display-review.json) · [同录音 YRC 检索](reports/word-timing-search/2026-11-27-native-yrc-exact-recordings.json) · [0400 起的录音复核](reports/word-timing-search/2026-11-27-native-audio-followup-late.json) · [早段录音复核](reports/word-timing-search/2026-11-26-full-native-low-recordings.json) · [逐字锚点间的漏行](reports/word-timing-search/2026-11-26-complete-native-between-anchors.json) · [0646 剪辑](reports/word-timing-search/2026-11-27-0646-retained-native.json) · [0775 原录音](reports/word-timing-search/2026-11-27-0775-creator-recording.json)

## 2026-11-26

- 复核有完整逐字来源、游戏版仍有逐句行的歌曲，先为 67 首补入 629 行、6,951 个原生单元。其中 19 首现已每行有逐字。补入依据为选定游戏录音的波形／声谱剪辑图、原作者录音对照，以及当前剪辑内的同读法、分句和保留片段。逐曲记录了仍需核查的行。[范围与基准清单](reports/archive/native-word-timing-cohort-2026-11-26.json) · [原录音查找](reports/word-timing-search/2026-11-26-full-native-audio-lookup.json) · [早段同录音批次](reports/word-timing-search/2026-11-26-complete-source-audio-early.json) · [后段同录音批次](reports/word-timing-search/2026-11-26-native-audio-late.json)
- 继续核查漏段，另为 118 首补入 584 行、6,765 个原生单元，其中 37 首首次有逐字。通过已采用单元核对原始 QRC 时钟，通过游戏剪辑及人声证据核对原本只有逐句的歌曲。另从独立增强 LRC 补回同一演唱位置的原生时间。[游戏版原生归档](reports/word-timing-search/2026-11-26-remaining-native.json) · [增强 LRC](reports/word-timing-search/2026-11-26-remaining-standalone.json) · [无逐字复核 0400 前](reports/word-timing-search/2026-11-26-remaining-zero-early.json) · [无逐字复核 0400 起](reports/word-timing-search/2026-11-26-zero-word-archive-02-late.json)
- 复用已保存的游戏版原生时间，为 159 首歌补入 490 行、4,942 个逐字／逐词单元。括号和颜文字照常显示，有来源时间的部分单独高亮。剪接处只保留能映射到游戏录音的单元，同一时间标签下的重复句依实际出现次序对应。[逐行归档复核](reports/word-timing-search/2026-11-26-native-archive.json) · [增强 LRC 复核](reports/word-timing-search/2026-11-26-standalone-review.json)
- 其中 8 首此前只有逐句时间。《セカイ》的 24 行均已补入逐字，其他歌曲按已核对的唱段补入。录音或剪辑证据不足的候选保留在跟进表。[无逐字歌曲复核](reports/word-timing-search/2026-11-26-zero-word-archive.json)

## 2026-11-21

- 移除《レグルス（REMIX）》（777）和《ジグソーパズル》（796）歌词来源面板的编曲署名。
- **ジグソーパズル（796）逐字复核** 逐行核对首轮剩下的 27 行，补入 19 行、199 个酷狗原生单元。累计 29／37 行有逐字，共 303 个单元。8 行因缺词、重复问句错位、长音过早结束或歌词跨剪接仍用逐句。逐句起点有 3 处按人声证据调整，避免与上一句同时高亮。[逐行复核](reports/evidence/0796-2026-11-21-krc-recheck.json)
- **ジグソーパズル（796）** 从酷狗 KRC 301359758 采用 10 行、104 个原生逐字单元。按镜音连录音与游戏剪辑实测偏移映射，另外 27 行沿用逐句时间。MoeSekai 公开歌词正文未查到，保留桜与知世译文。[检索记录](reports/word-timing-search/2026-11-21-0796.json) · [逐行核对](reports/evidence/0796-2026-11-21-krc-alignment.json)
- 清理 9 首歌在歌词来源面板重复显示的作词、作曲署名。播放器从游戏 master 读取这两项，歌词数据保留译者署名。

## 2026-11-19

- **レグルス（REMIX）（777）** 收录镜音铃游戏版的 19 行歌词、中文译文和 276 个原生逐字单元。按原专辑与混音的三段人声波形对应关系映射 QQ QRC 470640538，混音视频到游戏音频的偏移为 +8.917 秒。中文译文沿用 MoeSekai 的雪莹ちゃん译本。
- **ジグソーパズル（796）** 收录镜音连游戏版的 37 行逐句歌词。日文取自まふまふ的 piapro 原文，逐句时间用作者 MV 的手动日文字幕并按四段剪辑映射，中文沿用网易云镜音连专辑版的桜与知世译本。

两首的候选来源、采用理由和剪辑映射见[检索记录](reports/word-timing-search/2026-11-19-0777-0796.json)和[音频核对证据](reports/evidence/new-songs-2026-11-19-alignment.json)。

## 2026-11-17

### 千本桜（110）、群青讃歌（141）、からくりピエロ（147）、NEO（366）、偽物人間40号（571）时间轴映射修正

句首校准全量中新发现的 5 首整首偏早歌，按 216／0010 的方法修正：有逐字的 4 首按 QQ 逐字单元级日语音素 CTC 测偏移，NEO 无逐字、按行级可信 CTC 起点并与网易云局部映射核对；平移后逐行检查首字与人声静音，再按句尾、句首校准规则重新出方案。5 首都在 shinonomeenana/sekai_lyrics `timed/` 中，不在句尾校准范围。现起点已与人声一致的个别逐句行不平移（与 216 前奏喊声的处理相同）。

- **110**：常数 +0.524 秒（110 个可信读音组），整首后移；第 17 行「環状線を走り抜けて」不动；第 1 行首字提前到起声 29.27。之后句尾规则改 1 行，句首规则改第 8、20 行「浮世の 随に」，第 2 行待复核。残差中位 −0.003 秒。
- **141**：常数 +0.510 秒（187 组），整首后移；末行句尾由音频结尾收到人声静音起点 103.61。没有待复核行，残差中位 +0.002 秒。
- **147**：分两段——第 1–18 行 +0.458 秒，末两行（第 19、20 行）+0.700 秒（常数平移在末段留 0.23 秒残差）。重新出方案都没有可改的行；第 17 行模型起点早约 0.97 秒，但独立 `game.enhanced.lrc` 该行有逐字标签，按规则不改。残差中位 +0.002 秒。
- **366**：行级 +0.879 秒（32 行；网易云局部映射 +0.873 秒），整首后移；第 9、40、41 行不动。之后句尾规则改 14 行（7 行起点移出静音、6 行句尾吸附静音、第 27、32 行再后移 0.63／0.56 秒），句首规则改第 1、31 行，第 19 行待复核。
- **571**：以 70 秒间奏为界分两段，+0.539／+0.620 秒；第 1 行与两处「(クソが)」念白不动。平移后第一处「(クソが)」早于「メーデーメーデー」，按原项目行序（`game.bilingual.json` index 15、16）交换两行并重新对齐。之后句尾规则改 6 行（第 4 行起点经人工复核保持 25.725：静音恰在此结束、无提示听写在 25.68 听到「あ」，未采用模型投票的 26.72），句首规则改第 9、24、27 行，第 16 行「(クソが)」待复核。残差中位 +0.009 秒。

逐行依据见各曲映射修正记录（`reports/word-timing-search/2026-11-17-<ID>-remap.json`）。句首校准记录与 PROGRESS 的总数随之更新：143 首共改起点 394 行、句尾随动 228 行、待复核 2347 行，整首待复核由 21 首减为 16 首。来源清单四份文件仍需按 维护服务器 上的历史输入重建；新生成的播放文件未发布到 COS。

### 句首校准（catalog 第 31 首起全部歌曲）

沿用句尾校准的方法和试点规则，按 `catalog.json` 顺序把试点之外的 676 首分 23 批校准句首，逐批提交（16 首当时已人工复核的歌不处理，与句尾校准相同）。其中 176 首在 shinonomeenana/sekai_lyrics `timed/` 中、此前没有按音频校过句首，与句尾校准后改过文字的 78、298、481、635 一起按默认音频重新分离人声并对齐；其余复用句尾校准的对齐结果。

- 连同试点共 706 首、21868 行：改动 140 首的 387 行起点（提前 287 行、推后 100 行，移动量中位 0.34 秒），另有 226 行句尾随下一句新起点调整。逐字单元未改，有逐字轴的行起点即首个单元，不移动。2485 行列为待复核（两个对齐器都不在置信区间、证据冲突、相邻重复句或整首待复核）。
- 第 1 批前补充规则：移动 0.5 秒以上时，新起点 0.15 秒内至少要有两项证据（英文歌 228 有两行被取到两个模型的中位，新起点处没有证据）。
- 逐批写入前检查方案。三行改列待复核：303 第 50 行在快速念白段，单独提前会把上一行压到 0.62 秒；348 第 16 行的上一行原只有 0.29 秒；446 第 42 行只有 Whisper 可信，无提示听写也不支持。混沌ブギ（499）第二遍的第 21、22 行原起点各早一句，对齐结果超出 1.5 秒窗口，按三个对齐器及与第一遍一致的间隔人工写入 67.42、68.52 秒。
- 整首待复核 21 首：新发现 千本桜（110）、群青讃歌（141）、からくりピエロ（147）、NEO（366）、偽物人間40号（571），中位 +0.52～+0.89 秒；试点的 44；[整首偏移待复核清单](reports/review/whole-song-offset-review-2026-11.md)中尚未修正的 14 首；以及 802（默认双语 JSON 与播放行不一一对应）。新发现的 5 首已补入该清单，清单另列出可信行太少、未判定的 4 首，星屑ユートピア（261）前三行的逐字错位，以及逐字行同向偏移 0.3–0.5 秒的 62 首。
- 第 19 批（44b2773）把 ホワイトハッピー（651）末行未改动的句尾按方案取整写成 136.167 秒，超出音频时长，播放资源构建中断、`version.json` 未更新，批处理脚本却没有停下。403a5e9 恢复原值并重建播放资源；此后写入时未变动的起止保持原值，任一检查失败即停止。其余已写入的 LRC 歌曲逐行比对过，没有同类取整。

来源清单四份文件需按 维护服务器 上的历史输入重建，本次未重建；新生成的播放文件未发布到 COS。分批进度见[进度表](reports/review/start-calibration-2026-11-progress.md)，规则、逐首汇总和待复核清单见[句首校准记录](reports/review/start-calibration-2026-11.md)，逐行依据见[校准报告](reports/archive/start-calibration-2026-11.json)。

## 2026-11-16

### 劣等上等（26）时间轴映射修正；Tell Your World（1）、メルト（47）偏移复核

句首校准试点中这 3 首的逐字行同向偏早 0.30–0.38 秒（低于整首待复核阈值），按 216 的方法逐首测单元级偏移：

- **26**：22 行 QQ 逐字单元级为常数 +0.442 秒（88 个可信读音组，渐变、分段都不更好），整首后移 0.442 秒，逐字单元相对时间不变；逐句行第 12 行原偏 +0.44 秒，平移后吻合。按句尾、句首校准规则重新出方案都没有可改的行，映射后可信单元残差中位 +0.013 秒。见[映射修正记录](reports/word-timing-search/2026-11-16-0026-remap.json)。
- **47**：不是整体偏移。各行偏移不一（第 3–5 行约 −0.3～+0.1 秒，其余约 +0.2～+0.4 秒），部分行内单元间距与游戏录音的演唱节奏不同；常数平移会让第 4、5 行晚 0.3–0.5 秒，属逐行源误差，未修改。
- **1**：不是整体偏移，QQ 逐字两段各自错位（第一段副歌约 +0.8 秒，第二段约 +0.4 秒）。另发现文字问题，待确认后修正，本次未修改：按 Sekaipedia 游戏版歌词（oldid 281846）与参考项目，第 9 行应为「遠く彼方へと響く」（现为「遠く彼方まで穿(うが)つ」），两段副歌之间缺三句重复的「君に伝えたいことが／君に届けたいことが／たくさんの点は線になって」，第 14 行「奏でていた 変わらない日々を疑わずに」不在游戏版中。

逐首说明见[整首偏移待复核清单](reports/review/whole-song-offset-review-2026-11.md)与[句首校准记录](reports/review/start-calibration-2026-11.md)的“后续修正”。

### ハッピーシンセサイザ（10）时间轴映射修正

句首校准试点发现本曲整首偏早（15 行起点同向偏移，中位 +0.57 秒）。本曲在 shinonomeenana/sekai_lyrics `timed/` 中，不在句尾校准范围。按 216／188 的方法修正：

- 第 3–10 行 QQ 逐字单元级偏移为常数 +0.499 秒（85 个可信读音组；渐变、分段都不更好），其余 18 行逐句行的行级偏移与之一致，整首后移 0.499 秒，逐字单元相对时间不变。参考项目 timed/0010 换算后与对齐起点一致，附加版本共用默认时间轴，随之平移。
- 第 5 行「見」首字在人声静音内早 0.16 秒，移到起声 41.09；第 3 行晚 0.145 秒，不足门槛，不改。
- 按句尾校准规则改 15 行：「届くようなメロディ　奏でるよ」「消してあげるから　この音で」「少しだけど　出来る事」「電子音で伝えるよ」等 8 行的句尾原本只到下一行起点前 0.6–1.2 秒，延到实际唱完；第 2 行句尾由间奏中的 29.39 收回到 18.00；6 行起点由静音内移到起声（0.05–0.17 秒）。
- 再按句首校准规则复核：整体偏移判定解除，句首都在 0.2 秒内，没有待复核行；映射后可信单元残差中位 +0.013 秒。

试点中同样整首待复核的 44 Hand in Hand（80 秒前 +0.56 秒、之后约 0）未修改，已与 1、26、47（逐字行偏移 0.30–0.38 秒，低于阈值）一并列入[整首偏移待复核清单](reports/review/whole-song-offset-review-2026-11.md)。逐行依据见[映射修正记录](reports/word-timing-search/2026-11-16-0010-remap.json)。

### 句首校准试点（catalog 前 30 首）

沿用句尾校准的对齐方法（默认版本游戏人声轨，日语音素 CTC、MMS、Whisper large-v3 强制对齐，网易云 LRC 局部偏移投票），按人声起声校准 `catalog.json` 顺序前 30 首的句首（1–54 号中的 30 首；其中 15 首在 shinonomeenana/sekai_lyrics `timed/` 中，此前未按音频校过句首）：

- 862 行中改动 16 行起点（4 首：1 有 2 行、48 有 7 行、49 有 4 行、54 有 3 行；提前 10 行、推后 6 行，移动量中位 0.45 秒，最大 0.87 秒），另有 8 行句尾随下一句新起点调整。逐字单元未改；有逐字轴的 506 行起点即首个单元，不移动。
- 48 第 11 行受上一句最后一个 QQ 逐字单元限制，只提前到 62.313 秒（仍比起声晚 0.29 秒）。41 开头两句同词重复，模型边界不可靠，列待复核。
- 10 ハッピーシンセサイザ（中位 +0.57 秒）、44 Hand in Hand（+0.54 秒）命中整体偏移测试，整首待复核；1、26、47 的逐字行有 0.30–0.38 秒的同向偏移，低于阈值，未改，已在记录中标注。
- 两个对齐器都不在置信区间的无逐字行列为待复核（明细见记录）。

来源清单四份文件需按 维护服务器 上的历史输入重建，本次未重建。规则、逐首汇总和待复核清单见[句首校准记录](reports/review/start-calibration-2026-11.md)，逐行依据见[校准报告](reports/archive/start-calibration-2026-11.json)。

### ナンセンス文学（158）、Packaged（604）、ダーリン（773）时间轴映射修正

整首偏移待复核清单 B 类（偏移随时间变化）3 首，按 216／188 的方法（单元级日语音素 CTC 测偏移、比较常数／渐变／分段、平移后逐行核对首字与人声静音、按句尾校准规则重新出方案）修正，逐字单元相对时间不变：

- **158**：全曲 QQ 逐字，偏移随时间线性增大，按 0.329 + 0.00205 × t 秒后移（22 秒处 0.374 秒，127 秒处 0.589 秒）。另延长 2 行句尾，1 行仍待复核。
- **604**：在第 12、13 行之间一步跳变，分两段后移（85.5 秒前 0.334 秒，之后 0.127 秒）；第 1、7 行首字按人声起声提前，第 8、10 行首字由静音内移到起声。没有其他可改的行，4 行仍待复核。
- **773**：现有时间偏晚，以间奏为界分两段提前（90 秒前 0.716 秒，之后 0.507 秒）；第 8、30 行首字按人声起声提前，第 10 行首字由静音内移到起声。另有 2 行句尾吸附人声静音，2 行仍待复核；第 7–9、12 行逐字仍比人声晚 0.13–0.34 秒，属 QQ 源逐行误差，未逐行修改。

三首重算后整体偏移判定都已解除，映射后可信单元残差中位都在 ±0.004 秒内。重新出方案时，投票所用的现有时间改为映射后时间；此前已修正的 216、188、231、330、334、558 按此重算，方案没有变化。发现、未修改：604 第 3 行「届」、第 17 行「こ」是 QQ 拆出的单字行，第 6 行「Packaged - 初音ミク」是 QQ 标题署名行，都不在双语 JSON 与 Sekaipedia 歌词里。核对位置与逐首说明见[整首偏移待复核清单](reports/review/whole-song-offset-review-2026-11.md)，逐行依据见各曲映射修正记录（[158](reports/word-timing-search/2026-11-16-0158-remap.json)、[604](reports/word-timing-search/2026-11-16-0604-remap.json)、[773](reports/word-timing-search/2026-11-16-0773-remap.json)）。

### 明鏡止水（481）删除未演唱的一句

- 删除 1:28.864 一句「夢の終着地」。它夹在「この傷が覚えているから」与「どんな将来も」之间，只有 0.096 秒，没有译文，罗马音为自动生成；Sekaipedia（oldid 289253，即当前修订）、原项目 `game.bilingual.json` 和 shinonomeenana/sekai_lyrics 的 `raw_lyrics/0481.json` 都没有这一句。网易云完整版 LRC（2112460974）在 2:20.51 有此句，游戏版把这一段剪掉：游戏人声轨在「から」长音（84.3–87.4 秒，同一音高）之后静音到 89.0 秒，再唱「どんな将来も」。句尾校准时三个对齐器都对不上这一句、已列待复核；经用户试听确认。
- `game.bilingual.json` 原本就没有这一句，只把「この傷が覚えているから」的句尾由 88.864 改为下一句起点 88.960；`lyrics.json` 中该句句尾 87.480 不变。此前报告中第 23 行（从 1 起）及之后的行号减 1。

依据见[复核记录](reports/word-timing-search/2026-11-16-0481-text.json)。

### エンヴィーベイビー（402）「Hey, it's a amazing.」句尾修正

- 两句「Hey, it's a amazing.」在仍在演唱时就结束：第 11 行 47.1075 → 47.7985、第 29 行 103.1085 → 103.9715 秒（均延至下一句「LA LA LA」起点）。依据本曲 QQ 逐字单元（「amazing」止于 47.753、103.958）、参考项目已校准的 timed（47.86、104.02）与默认音频：第 29 行人声轨在 102.95–103.95 有完整的音节；第 11 行后半是被人声分离归入伴奏的处理人声，未分离混音在 47.3–47.8 仍有音节状能量。起点与其它行未改。见[复核记录](reports/word-timing-search/2026-11-16-0402-ends.json)。

### アイデンティティ（231）、インタビュア（330）、Vampire's ∞ pathoS（334）、のだ（558）时间轴映射修正

整首偏移待复核清单 A 类其余 4 首，按 216／188 的方法（单元级日语音素 CTC 测偏移、比较常数／渐变／分段、平移后逐行核对首字与人声静音、按句尾校准规则重新出方案）修正，逐字单元相对时间不变：

- **334**：全曲 QQ 逐字，整首后移 0.708 秒；第 1、18 行首字按人声起声提前到 20.75、94.07 秒。另按句尾规则改 3 行句尾，8 行仍待复核。
- **558**：现有时间偏晚，以间奏为界分两段提前（78 秒前 0.678 秒，之后 0.598 秒）。另改 1 行句尾，9 行仍待复核。
- **330**：QQ 逐字（第 1–12 行）与参考音源逐句行偏移一致，末段叠唱副歌以网易云映射旁证，整首后移 0.674 秒。另有 7 行起点／句尾吸附人声静音，17 行仍待复核。
- **231**：QQ 逐字行与 LRCLIB／参考音源逐句行偏移一致，整首后移 0.476 秒；同起点成对行保持。另改 1 行，1 行仍待复核。

四首重算后整体偏移判定都已解除，映射后可信单元残差中位都在 ±0.012 秒内。核对位置与逐首说明见[整首偏移待复核清单](reports/review/whole-song-offset-review-2026-11.md)，逐行依据见各曲映射修正记录（[231](reports/word-timing-search/2026-11-16-0231-remap.json)、[330](reports/word-timing-search/2026-11-16-0330-remap.json)、[334](reports/word-timing-search/2026-11-16-0334-remap.json)、[558](reports/word-timing-search/2026-11-16-0558-remap.json)）。

### 复核记录移至 reports/review

- 句尾校准记录与整首偏移待复核清单是复核报告，不属于使用文档，由 `docs/` 移到 `reports/review/`（`end-calibration-2026-11.md`、`whole-song-offset-review-2026-11.md`）。README、更新记录、各曲 `sources.json` 的说明及来源清单中的引用同步更新；`docs/` 只保留格式、播放、来源与维护说明。

### 心予報（188）时间轴映射修正

- 句尾校准时整首列为待复核（19 行可信起点比现有时间晚，中位 0.58 秒）。按 216 的方法做单元级日语音素 CTC 对齐：QQ 逐字行偏移 +0.537 秒，参考音源逐句行约 +0.53 秒，常数平移最合适，整首后移 0.536 秒，逐字单元相对时间不变；修正后单元残差中位 +0.003 秒。
- 第 1 行首字在前奏静音内，改为人声起声 22.27 秒。最后一段「君と重なって 視線が愛 相まって」长音唱到 117.71 秒，「失敗したらグッバイステップ」原起点早约 1.9 秒，改为 118.00 秒；Sekaipedia 与网易云全曲 LRC 确认最后一段没有「ロマンス は止まらない」。重新按句尾规则核对，另改第 28 行起点（+0.02 秒）与末句句尾（141.216 → 135.43 秒），没有待复核行。附加版本 vocalId 424 共用默认时间轴。

逐行前后时间与依据见[映射修正记录](reports/word-timing-search/2026-11-16-0188-remap.json)。

### glow（339）长音句尾修正

- 第 2、4、5、7 行在句末长音仍在演唱时就结束：「…誰かがいた。」63.616 → 64.78、「…まだ痛いんだ。」83.558 → 88.95、「…奪ってしまう。」103.547 → 112.827、「…しがみついた。」128.415 → 137.61 秒。按默认音频人声轨的静音、能量与音高确认这些长音属于本句，对齐器句尾只到音素结束；第 5 行以下一句起点为上限。起点与其它句尾未改，独立 LRC 无结束标签，不受影响。本曲属于参考项目已校准的 timed/，不在句尾批量校准范围内，此次单独核对。见[复核记录](reports/word-timing-search/2026-11-16-0339-ends.json)。

### 整首偏移待复核清单

- 句尾校准中整首待复核、尚未处理的 23 首另列于[整首偏移待复核清单](reports/review/whole-song-offset-review-2026-11.md)，附 216 的修改方法与核对位置、各首的行级／单元级偏移初测和初步归类；确认 216 后再决定处理方式，清单中的歌曲尚未修改。

### ルカルカ★ナイトフィーバー（216）时间轴映射修正

- 句尾校准时整首列为待复核：27 行可信起点比现有时间晚，中位 0.70 秒，即历史 QQ 逐字映射整体偏早。按参考项目的日语音素 CTC 对每个逐字单元做强制对齐（149 个可信读音组），分两段修正映射：22–85 秒后移 0.764 秒，第二段（间奏之后）起后移 0.693 秒；前奏「ダメダメよ☆ (woo!)」与人声起声一致，不动。人声起音互相关与 Whisper 对齐的方向和段间差一致。修正后单元残差中位 +0.008 秒，各段都在 ±0.05 秒内。
- 映射后「右から左へ…」「君のこと誰よりも…」（第二段）和最后一句「ダメダメよ」三个段落开头的首字仍比起声晚 0.23–0.29 秒，按人声静音结束与 CTC 首音节起点改为 23.01、88.48、138.19 秒，单元句尾不变。逐字单元的相对时间不变，没有补造或重排逐字。
- 三个 LRC、`lyrics.json` 与 `game.bilingual.json` 同步；双语末 7 行原有另一套偏早 0.1–0.9 秒的时间，改为所覆盖的映射后 LRC 行时间。按句尾校准规则重算后整体偏移判定解除，7 行仍待复核（低置信喊声与逐字行句尾）。

逐行前后时间、映射依据与残差见[映射修正记录](reports/word-timing-search/2026-11-16-0216-remap.json)。

### ぼうけんのしょがきえました！（78）、ネトゲ廃人シュプレヒコール（298）文字修正

- **78**：1:32.380 一句「世またまた、やらかしたよ」去掉多出的「世」，改为「またまた、やらかしたよ」。旧文字来自 Sekaipedia（oldid 326791，即当前修订），同页罗马音 `mata mata, yarakashita yo`、本曲 `game.lrc`／`game.enhanced.lrc` 和游戏人声轨都没有这个音节。删去「世(ま)」注音，罗马音改由复核读音提供；`game.bilingual.json` 原文保留，修正写在 `display_japanese`／`display_segments`。时间轴未变。
- **298**：补回「閉めきった窓なんてもう覚えてない」之后漏掉的一句「ドロップ重視＝ドロップアウト人生」（草薙寧々，47.740–50.170 秒，逐句、无译文）。文字、分唱和罗马音依据 Sekaipedia oldid 328789 的 Game Version 歌词表及 shinonomeenana/sekai_lyrics 的 `raw_lyrics/0298.json`，`game.bilingual.json` 按原缺的 index 8 补回；时间按游戏人声轨两段静音及日语音素 CTC／MMS 对齐确定。「文化的ライフ崩壊前提」起点由 51.929 改为 50.470 秒：原起点来自只从「フ」开始的 QQ 逐字单元，「文化的ライ」实际在此之前演唱（经试听确认）；独立 LRC 该行改为整行，删去只覆盖「フ崩壊前提」的 5 个逐字单元。插入后默认版第 9 行起行号加 1，附加版（草薙寧々 solo）分唱同步。

依据见[复核记录](reports/word-timing-search/2026-11-16-0078-0298-text.json)。

### 无逐字歌曲的句尾校准（完成）

2026-11-15 开始的批量句尾校准已写完全部 515 首（不在 shinonomeenana/sekai_lyrics `timed/` 中、且当天未人工复核的歌曲）。按游戏默认版本音频的 htdemucs 人声轨，用参考项目的对齐方法（日语音素 CTC、MMS、Whisper large-v3 强制对齐，网易云 LRC 按邻句求局部偏移后投票，句尾吸附人声静音）核对；两个对齐器都不在置信区间、或证据冲突的行不改，列为待复核。逐字单元不改，LRC 逐字行不改。

- 252 首共改 858 行：缩短句尾 481 行（其中 126 行原句尾跨过间奏或拖到结尾，缩短超过 3 秒），延长 78 行（原句尾在仍在演唱时结束），起点调整 495 行（多为起点落在静音或上一句尾音里，299 行只改起点）。
- 4549 行列为待复核、未改。27 首因多数行起点同向偏移（疑似整体映射偏移）或人工复核发现整曲问题，整首待复核：114、158、188、214、216、221、231、245、251、255、256、284、330、334、390、392、420、456、542、547、558、604、645、666、737、773、802。其中 221、645 已于 2026-11-15 另行重做时间轴（见下），216、188、231、330、334、558、158、604、773 已于 2026-11-16 修正映射（见上）。
- 人工复核（不作为通用规则，依据写在报告中）：365、553、578、579、791 共 6 行保留原起点；363 末行、578 第 12 行列待复核；645、802 整首待复核。
- 校准中发现、未修改的文字问题：78「世またまた、やらかしたよ」多一个「世」；298 独立 `game.lrc` 第 15 行缺「文化的ライ」（双语 JSON 和演唱都有）；363 UNDERWATER 只有 6 行歌词，人声轨在 47.6–75.5、87.6–122.6 秒仍在演唱；802 改为双语默认版后 `lyrics.json`（旧 LRC 20 行）与 `game.bilingual.json`（17 行，句尾不同）不再一一对应，「暗い夜が怖くたって」「君が君でいられるように叫ぶんだ」在游戏录音里没有演唱，需先确定默认时间轴。其中 78、298 已于当日修正（见上）。

方法、置信门槛、规则修订和逐行待复核原因见[句尾校准记录](reports/review/end-calibration-2026-11.md)（原 `PROGRESS.md`），逐行改前／改后与依据见 [校准报告](reports/archive/end-calibration-2026-11.json)，各曲 `sources.json` 另记一条 `game_audio_review` 时间轴来源。

### ヤンキーボーイ・ヤンキーガール（586）拆行起点

- 源 LRC 每个时间点含两句，拆成双语两行后共用起点，第二行一开始就和第一行一起亮起，第一行结束后才单独显示。16 对第一行已有句尾的行，第二行起点改为第一行句尾，句尾不变。「純粋愚直な拳一つで／嘘を裁いて　殻を割って」与「素直になれないまま／誠実なまま」两对第一行原无句尾，改用 shinonomeenana/sekai_lyrics 的同行句尾（39.44、82.98 秒），第二行从该处开始；「誠実なまま」不再延续到间奏结束，按上游句尾止于 85.88 秒。逐行前后时间见 `lyrics/0586/sources.json`。

### CRASH THE PARTY（679）错字修正

- 0:38.460 一句由「我れらの隨に」改为「我らの随に」。旧文字来自 Sekaipedia（oldid 327860，当前修订 348146 仍同），与本曲按游戏录音核对的 `game.lrc`、`game.enhanced.lrc` 不符。注音改为 我(われ)・随(まにま)，罗马音仍为 `warera no manima ni`，改由复核读音提供。`game.bilingual.json` 原文保留，修正写在 `display_japanese`／`display_segments`；セカイver.（vocalId 1793）同行分唱文字同步。时间轴未变。见[复核记录](reports/word-timing-search/2026-11-16-crash-the-party-text.json)。

## 2026-11-15

### 0221、0624、0645 时间轴修正及 0635 缺字补回

- **マトリョシカ（221）** 按唯一的游戏版本 `vs_0221_01` 复核。将网易云 22717167 的原生 YRC 按 +8.623 秒映射到游戏时间，正文起点中位提前 1.05 秒。前奏数拍沿用经游戏复核的时间，22 行采用 240 个原生逐字单元，文字异体或唱词有出入的行使用逐句时间。
- **チルノのパーフェクトさんすう学園（624）** 撤下 29 行的 370 个等分逐字单元。QQ 575360392 的原始 QRC 中 85／86 行为整行等分。以与游戏音频匹配的网易云专辑录音 2697932176 按剪辑分两段映射，采用 37 行的 LRC 起点，并保留游戏声道复核的独立叠唱句。见[逐字检查与换源记录](reports/word-timing-search/2026-11-15-0624.json)。
- **深海シティアンダーグラウンド（645）** 改用 Leo/need セカイ版 `se_0645_01` 音频重做 27 行逐句轴。旧网易云 LRC 混入译文、罗马音时间，并错配重复副歌；末句起点由 128.357 秒修正为约 99.86 秒。
- **ありのままのストーリーを（635）** 补齐「君とならどこまでだって」，从原 QQ QRC 映射恢复末字「て」的 69.061–71.319 秒逐字单元。原有罗马音 `kimi to nara dokomade datte` 经核对正确。

逐行时间、候选来源和复核依据见[检索与复核记录](reports/word-timing-search/2026-11-15-0221-0635-0645.json)。

### Sekaipedia 行内分唱补充

参照 Sekaipedia 歌曲目录及歌页的歌手标签，核对 463 首已有多人演唱录音的歌曲。45 首的 50 个版本共更新 323 行歌手标记，其中 106 行含行内分唱。**ワールズエンド・ダンスホール（119）**、**リンちゃんなう！（303）**、**君に贈る未来（802）** 的默认版改为带分唱的双语 JSON。303 的源页另标客串的镜音铃，本次采用可在游戏 master 的初音ミク、巡音ルカ阵容内确认的歌词片段。现有文字、译文、注音、罗马音及时间轴沿用原数据。逐曲修订号、演唱版本及行号见[分唱核查记录](reports/singer-search/sekaipedia-2026-11-15.json)。

### `一億年恋してる`（795）错字修正

「それじぁここで」改为「それじゃここで」，两处「今度まだラーメンでも」改为「今度またラーメンでも」，与原项目和 MoeSekai 文字一致。均为同长度单字替换，逐字时间不变；「今度」补上原项目注音 こんど，三行罗马音重新生成。

### 补回译者署名与歌词文字来源

原项目早期的 v3 数据把译者（`translationCredits`）和上游来源（`provenance`）直接记在各演唱版本下，v1 数据记在顶层的 `attribution`／`attributions`；导入时只读了 v4 的 `translationEditions`，因此 63 首的 `lyrics.json` 缺译者署名或来源，播放端的“歌词来源与译者”不显示。现按导入时的原项目快照补回：58 首补译者（均为雪莹ちゃん，现有译文与快照逐行一致）及来源链接，41、409、420、803、824 补来源链接，各曲 `sources.json` 补上对应的“歌词文字/分唱”条目。803 是 v1 数据，按 MoeSekai 当前版本（revision 4）补来源。515、562 的译文是已保存的第三方译文，原项目没有对应数据，保持不变。歌词文字、时间轴、注音和分唱均不变。

`一億年恋してる`（795）原译文来源不明、没有署名，改用 MoeSekai 当前发布的译文（revision 1，译者雪莹ちゃん），文字来源为萌娘百科（CC BY-NC-SA 3.0）。日文、时间标签和分句保持不变，播放 LRC 合并行的译文用全角空格连接；来源快照存于 `moesekai.source.json`。逐曲补回内容和 795 的逐行改动见 [补录记录](reports/archive/credits-restore-2026-11-15.json)。Excel 仍为历史快照。

### `エンヴィーベイビー`（402）注音修正

复核全曲假名，与 [UtaTen 歌词页](https://utaten.com/lyric/tt21021501/) 的注音及 Sekaipedia 人工罗马音核对后修正：「愛の苑」「害の苑」的苑由 えん 改为 その（各 2 行）；「弄人　牢人」的人由 じん 改为 にん（2 行）；「相も変わらず」的相由 そう 改为 あい；「3つ重ねて」的 3 补注 みっ。其余注音与 UtaTen 一致；罗马音原本正确，重跑后不变；时间轴不变。见[复核记录](reports/word-timing-search/2026-11-15-envy-baby-reading.json)。

### `アストロノーツ`（792）改用专辑录音的逐句轴

按《夢のまにまに》专辑录音重新核验游戏剪辑，采用 LRCLIB 12490618 的12行逐句轴；游戏首句对应完整版109.96秒。撤下不同录音的18行147个QQ逐字单元及误带入残句。映射与来源见[复核证据](reports/evidence/0792-2026-11-15/adoption.json)。Excel保持历史快照。

### `悪食娘コンチータ`（349）注音修正

「腐臭漂う背徳の館」一句的ふりがな错位，「漂」的读音被并到「背徳」上；改为「腐臭（ふしゅう）漂（ただよ）う背徳（はいとく）の館（やかた）」。罗马音原本正确，重新生成核验；逐字时间不变。见[复核记录](reports/word-timing-search/2026-11-15-conchita-reading.json)。

### 无逐字歌曲的句尾校准（进行中）

对不在 shinonomeenana/sekai_lyrics `timed/` 中的歌曲，按游戏默认版本人声轨批量校准句尾（必要时校正起点），逐字单元不改。方法、置信门槛和逐首进度见[句尾校准记录](reports/review/end-calibration-2026-11.md)（原 `PROGRESS.md`），逐行明细见 [校准报告](reports/archive/end-calibration-2026-11.json)。截至 19:39 已写入 392／515 首，先前 2 首下载失败的已重试写入。2026-11-16 全部写完，见当日「无逐字歌曲的句尾校准（完成）」。

## 2026-11-14

### 逐字补查

补查了 16 首缺逐字且缺 QQ 逐曲检索索引的歌曲。采用 128 的网易云 YRC、717 的酷狗 KRC、826 的 QQ QRC，共补 53 行。候选录音、未采用原因和逐行时间映射见[补查记录](reports/word-timing-search/2026-11-14.json)。

### `アブノーマリティ･ダンシンガール`（766）时间轴修正

从 维护服务器 找回原轴来源（网易云 3446352760，录音偏移 +7.4205 秒）。原 24 行 LRC 导致 39 行正文中 15 对共用区间；现改用经游戏版人声轨复核的 39 行候选轴，并将间奏前一句收尾修正至 73.70 秒。文字、译文、注音和分唱保持原样。来源、候选比较及逐行改动见 [复核报告](reports/archive/abnormality-timing-review.json)。

### MoeSekai 文本更新

782、783、810、825、826、828 的歌词和中文译文改用 MoeSekai 当前发布版本，并补齐注音和对应演唱版本的分唱，译者署名为雪莹ちゃん。6 首改用双语 JSON，原有 192 个时间标签、参考音频和时长全部保留；分句差异按原区间合并或拆分，未有时间标签的上游行不补造时间。来源快照保存在各曲 `moesekai.source.json`，逐行对应及 7 条未映射上游行见 [迁移报告](reports/archive/moesekai-six-import.json)。Excel 仍为旧快照。后续音频核对已将 782 的快速重复句补于 **00:57.100–01:04.200**，带原项目译文、注音与分唱；其余 6 条按用户指定沿用网易云时间轴，不另补行。详见 [7 行音频复核](reports/archive/moesekai-seven-audio-review.json)。

### `とびだせ！わんだぴょい`（660）歌词修正

`とびだせ！わんだぴょい`（660）1:22.844 一句原项目漏了「ありの」，改为「ありのままでいたい」，与本曲 LRC 一致；补上的逐字时间取自 `game.enhanced.lrc`，罗马音经复核。所有演唱版本共用这一行。

### 分唱补充（全库排查）

另有 15 首有セカイver.，但分唱只标了虚拟歌手、另一版本，或者没有分唱。逐行分唱同样取自 shinonomeenana/sekai_lyrics（与本仓库默认行逐行文字一致才采用），两版时间轴用参考项目同一套游戏音频核对（3DMV 资源仓库的 ACB，按精确人声 cue 解码；本地缺的 17 个包按官方 7.1.0.60 目录补下）：混音互相关与人声分离轨逐行比对都在同一时间轴上（`モア！ジャンプ！モア！` 两版混音差别大，以人声为准），改默认版本的 5 首另用音素对齐确认置信度高的行两版起唱位置一致（`バカ通信` 前奏一句两版都经效果处理，无法用音频确认，保持原时间）：

- 默认改为セカイver.、LRC 改为带分唱的双语 JSON：`モア！ジャンプ！モア！`（99）、`Awake Now`（244）、`魔法少女幸福論`（715）、`ラヴィ`（723）、`バカ通信`（793）；
- 默认本来就是セカイver.、补上分唱并改为双语 JSON：`アスノヨゾラ哨戒班`（18）、`ペンタトニック`（585，最后一句「12345 今は未だ泣いてる君かも」的行尾原来只到前半句，延至 98.824 s）；
- 默认版本保留原项目分唱，セカイver. 作为附加版本补上：`劣等上等`（26）、`青く駆けろ！`（93）、`いーあるふぁんくらぶ`（174）、`グッバイ宣言`（198）、`25時の情熱`（409）、`SToRY`（574）、`とうほう☆ワンダーランド`（623，セカイver. 把「いこう！幻想とうほう☆ワンダーランド」一句唱成「僕ら「ワンダーランズ×ショウタイム」さ！」，经人声轨确认后显示版本歌词）、`旅に帰る`（742）。

原逐字轴和注音按出现顺序迁移，只有游戏歌词中没有的 QQ 残行单元未迁入；罗马音按现有流程重新导入、生成。逐首依据见 [复核记录](reports/archive/sekai-singers-review-2026-11-14.json) 和各曲 `sources.json`。README 统计包含此次修正。

### `ヴィラン`（170）分唱补充

`ヴィラン`（170）同样因为原项目这首没有分唱，只写了バーチャル・シンガーver.；セカイver. 两版混音不同，也没有通过附加版本的波形门槛。现在默认版本改为セカイver.（vocalId 469），格式由 LRC 改为带分唱的双语 JSON，逐行分唱取自 shinonomeenana/sekai_lyrics。两版混音在同一时间轴上，人声起唱经人声分离轨与音素解码核对一致；原逐字轴、注音按出现顺序迁到 30 个双语行（335 个单元迁入 334 个，游戏歌词中没有的“下”未迁入），28 行日文改用 Sekaipedia 人工罗马音，2 行 Oh... 不带罗马音。核对依据见该曲 `sources.json`。README 统计包含此次修正。

### `ノンブレス・オブリージュ`（268）分唱补充

`ノンブレス・オブリージュ`（268）初版来源没有分唱，所以只写了バーチャル・シンガーver.。现在默认版本改为セカイver.（vocalId 669），格式由 LRC 改为带分唱的双语 JSON。逐行分唱取自 shinonomeenana/sekai_lyrics；原逐字轴、注音按出现顺序迁到 53 个双语行，罗马音按现有流程重新生成。README 统计包含此次修正。

### 时间轴复核：559、761、277、623、756

`おどりゃんせ`（559）与 `星を探して♭♭`（761）按游戏セカイver.音频的人声轨逐句重定起止，分别修正 21／29 行和 17／19 行；`フォニイ`（277）按默认エイプリルフールver.音频修正 35／36 行，原先两句共用一个区间的 8 对行已分开，三方来源核对确认没有缺句。`とうほう☆ワンダーランド`（623）的 QQ 逐字轴映射到游戏音频时偏移取错，41 行连同逐字单元和三个 LRC 文件整体早约 1.1 秒，现统一后移 1.12 秒（按参考项目的多对齐器与网易云投票、人声轨逐字复核确定；首字和末句按人声轨单独修正）；其中一句两版实际唱的是第一次副歌的「セカイがぱぁっと広がるよ」（经试听确认），原写作最后一次副歌的「笑顔がぱぁっと弾けるよ」，已改正，译文与注音取自 MoeSekai。`Gimme more!`（756）按游戏セカイver.人声轨校准 21 行，主要是句尾：多句在仍在演唱时就结束，两句共用一个过短区间，末句拖进结尾静音；最后一段副歌的应答成对行保持原值。原句尾多直接取下一句起点，有的跨过间奏或延到音频结尾；另有几句起点落在上一句的拖音里。逐行改前／改后与依据见 [音频复核记录](reports/archive/audio-timing-review-2026-11-14.json)。

### `初音ミクの激唱`（131／388）换源

`初音ミクの激唱` 的 131／388 两版改用 Typing Tube 30166 的 2018 Remake 逐句轴，经作者公开视频与游戏音频的波形比对映射；维护者确认旧 QQ 逐字高亮效果极差并换源，修正当て字读音及短版开头误带入的歌词。详情见 [来源复核记录](reports/archive/gekishou-source-review.json)。README 统计包含此次修正，原合并报告和 Excel 仍保留各自的快照。

## 2026-11-14 合并更新

本批歌词数据合并更新，统计见 README。罗马音、时间轴改动、版本来源统计及尚未解决的项目见[合并报告](reports/archive/merge-report.json)。
