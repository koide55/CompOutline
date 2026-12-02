# スライド

講義ノート（`lectures/`）と図（`figures/`）から `.pptx` を組み立てる。
**全16回・422枚**。第1〜12回は PowerPoint に描かせて1枚ずつ確認済み。
第13〜16回は LibreOffice と HTML 版（ブラウザ）で描いて確認した。

| パス | 内容 |
| --- | --- |
| `第NN回_*.pptx` | 各回のスライド（PowerPoint 版） |
| `html/第NN回_*.html` | 各回のスライド（HTML 版）。**1ファイルで完結する** |
| `decks/lecNN.js` | 各回の内容（何を並べるか）。**pptx と HTML で共用** |
| `tools/kit.js` | pptx の体裁 |
| `tools/kit-html.js` | HTML の体裁 |
| `tools/build.js` | pptx を組み立てる |
| `tools/build-html.js` | HTML を組み立てる |
| `tools/figs2png.sh` | 図の SVG を貼り付け用の PNG にする（pptx 版のみ必要） |
| `tools/render.sh` | PowerPoint で開いて1枚ずつの画像にする（pptx 版のみ必要） |

## HTML 版

```bash
node slides/tools/build-html.js        # 全16回（回番号を渡せばその回だけ）
open slides/html/第01回_計算とは何か.html
```

**内容（`decks/lecNN.js`）は pptx 版とまったく同じものを読む。** 体裁だけが別である。
図の SVG は data URI で埋め込まれるので、**出力は1ファイルで完結する**。
PNG への変換（`figs2png.sh`）が要らず、教室の計算機にはファイルを1つ持って行けばよい。

| | pptx | HTML |
| --- | ---: | ---: |
| 第1回の大きさ | 約 970 KB | **84 KB** |
| 全16回 | 約 18 MB | **約 1.4 MB** |

### 操作

| キー | 動作 |
| --- | --- |
| → ↓ Space | 次へ |
| ← ↑ | 前へ |
| 数字 + Enter | その番号へ |
| O | 一覧表示 |
| F | 全画面 |
| **C** | **組版チェック（溢れた枚を赤で示す）** |
| P | 印刷（PDF 保存。1枚1ページで出る） |
| ? | 操作の一覧 |

### 組版チェックが効く

pptx 版では `build.js` が字数から溢れを**見積もり**、
確かめるには `render.sh` で PowerPoint に描かせるしかなかった。

HTML では **C キーで、実際に描いた結果の高さを測る**。見積もりではなく事実である。
第1〜16回すべてで溢れが無いことを、この方法で確認した。

### 座標の微調整について

`decks/lecNN.js` にある `cardH` `noteY` `codeH` `stepH` は、
**pptx が絶対座標でしか置けないために手で詰めた値**である。HTML 版はこれを読み飛ばす。
CSS が中身の高さを知っているので、同じ手当てが要らない。
`per`（カードの列数）`colW`（表の列幅比）`accent` `mono` のように
**内容に属する指定はそのまま効く**。

内容と体裁を分けてあるので、**体裁の変更は `kit.js` を1箇所直せば全16回に効く。**

## 作り直す

```bash
python3 -m venv .venv && .venv/bin/pip install cairosvg pillow   # 最初の1回だけ
cd slides && npm install pptxgenjs                                # 最初の1回だけ
```

```bash
slides/tools/figs2png.sh              # 図70点を PNG に
node slides/tools/build.js            # 全16回を組む（回番号を渡せばその回だけ）
slides/tools/render.sh 第01回_計算とは何か.pptx   # 画像にして確認
```

`figs2png.sh` は日本語を `Arial Unicode MS` で描く（macOS 前提）。
これが無い Linux では日本語が豆腐になるので、変換のときだけ fontconfig で別の書体に差し替える。
`<match target="pattern">` で family `Arial Unicode MS` を `IPAPGothic` などに `assign` する
設定ファイルを作り、`FONTCONFIG_FILE=… slides/tools/figs2png.sh` と渡せばよい。SVG には手を入れない。

`build.js` は組みながら**文字の溢れを見積もって警告する**。
実際に描くまで分からないのが本当だが、明らかな溢れはここで捕まる。

## スライドの型

`decks/lecNN.js` には、回の情報と `slides` 配列を書く。
表紙・今回の問い・到達目標・演習・まとめは、データから自動で組まれる。

`preface` 配列を置くと、**表紙の直後**に差し込まれる。
第1回のガイダンス（進め方・理解度確認・個人情報・成績評価）で使っている。
置かない回は何も起きない。

| kind | 使いどころ |
| --- | --- |
| `section` | 節の区切り（濃色） |
| `cards` | 並列な要素をカードで。`callout` で囲みを添えられる |
| `bullets` | 箇条書き |
| `figure` | 図1点＋説明。縦横比を保って自動で収める |
| `table` | 表。`callout` と `sub` を添えられる |
| `code` | コード片。`side` で右に解説を置ける |
| `split` | 左右2段。各段に code / table / items / body を置ける |
| `statement` | 主張の囲み＋「A → B」の対応 |
| `steps` | 番号つきの手順を横に並べる |

## 体裁

図の SVG と**同じ配色**を使っている。スライドと図が別物に見えないようにするため。

| 用途 | 色 |
| --- | --- |
| 濃色スライドの地 / 明色スライドの本文 | `#16191D` |
| 明色スライドの地 | `#FFFFFF` |
| 補助の面 | `#EEF1F5` |
| 強調 | `#0B5CAD` |
| 補足の文字（**明色の地の上でのみ**） | `#5F6672` |
| 補足の文字（**濃色の地の上**） | `#9AA3B0` |

補足の文字を2色持っているのは、明色用の灰色を濃色スライドに使うと読めないため。
実際に第1回でその失敗をした。

- **濃色と明色を挟む** — 表紙・今回の問い・節の区切り・まとめを濃色、本文を明色に
- **意匠はマス目** — 濃色スライドの下端にマス目を並べ、回ごとに違う位置を塗る。
  第1回のチューリングマシンのテープに由来する
- **見出しの下に飾り線を引かない** — 余白と地色で区切る
- 書体は `Yu Gothic`。Windows 8.1+ に標準で入っており、
  macOS では PowerPoint が同梱している（`PowerPoint.app/Contents/Resources/DFonts/`）。
  ヒラギノは macOS 専用なので使わない

## 検証

3段構えで見る。

| 何を | どうやって |
| --- | --- |
| 溢れの見積もり | `build.js` が組みながら警告する |
| 構造 | pptx スキルの `scripts/office/validate.py` |
| 座標 | `tools/pptx_shapes.py` で枠外へのはみ出しと重なりを検出 |
| **見た目** | `tools/render.sh` で PowerPoint に描かせて1枚ずつ見る |

**見た目の確認がいちばん効く。** 座標が正しくても、
日本語が折り返して箱からあふれるのは、実際に描いてみないと分からない。
第1回では次の2件が、描画してはじめて見つかった。

- 吹き出しの見出しが2行に折り返し、下の説明文に食い込んでいた
- 濃色スライドの補足文字に明色用の灰色を使っていて、投影すると読めなかった

### PowerPoint で描かせるときの注意

**同じパスのファイルを開き直しても、PowerPoint がメモリ上の古い内容を
書き出すことがある。** pptx を作り直したのに描画が変わらないときは、まずこれを疑う。

`render.sh` は毎回一意な名前に複製してから開くことで、これを避けている。
手で `osascript` を叩くときも同じようにすること。

PDF の保存先は **HFS 形式のパス**（`Macintosh HD:Users:…`）で渡す。
POSIX パスだと保存が失敗する。`render.sh` の中では
`(POSIX file "…") as text` で変換している。

`render.sh` は開いている他の書類には触れず、自分が開いた複製だけを閉じる。
