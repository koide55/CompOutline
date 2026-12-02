"""第12〜13回の図。"""
import math

from svgkit import Fig


# ---------------------------------------------------------------- 第12回
def _lock(f, x, y, closed=True, cls='accT s'):
    """南京錠。閉じていれば施錠、開いていれば公開鍵で誰でも掛けられる状態。"""
    f.rect(x - 13, y, 26, 22, cls=cls, rx=3)
    if closed:
        f.path(f'M{x - 8},{y} L{x - 8},{y - 9} A8,8 0 0 1 {x + 8},{y - 9} L{x + 8},{y}',
               cls='s')
    else:
        f.path(f'M{x - 8},{y} L{x - 8},{y - 9} A8,8 0 0 1 {x + 8},{y - 9} L{x + 8},{y - 5}',
               cls='s')


def f1201():
    """公開鍵暗号による秘密の送信"""
    f = Fig(700, 400)
    f.box(40, 90, 130, 60, ['送信者'], cls='tint s', tcls='t-s')
    f.box(530, 90, 130, 60, ['受信者'], cls='tint s', tcls='t-s')

    # ① 公開鍵を配る
    f.arrow(526, 76, 174, 76, cls='sm', marker='am')
    f.text(350, 58, '① 公開鍵を配る（盗まれてよい）', cls='t-xs lbl')
    _lock(f, 350, 84, closed=False)

    # ② 暗号化して ③ 送る
    f.rect(210, 172, 110, 34, cls='bg s')
    f.text(265, 189, '平文', cls='t-xs')
    f.arrow(170, 120, 206, 168, cls='sa')
    f.text(150, 168, '② 公開鍵で', cls='t-xs lbl', anchor='end')
    f.text(150, 184, '   暗号化', cls='t-xs lbl', anchor='end')
    f.rect(380, 172, 110, 34, cls='tint2 s')
    f.text(435, 189, '暗号文', cls='t-xs')
    _lock(f, 350, 178)
    f.arrow(320, 189, 376, 189, cls='sa')
    f.arrow(490, 189, 526, 148, cls='sa')
    f.text(560, 178, '④ 秘密鍵で復号', cls='t-xs lbl', anchor='start')

    # 盗聴者
    f.box(300, 250, 130, 46, ['盗聴者'], cls='none s dash', tcls='t-s')
    f.arrow(400, 214, 400, 246, cls='sm', marker='am')
    f.text(446, 274, '暗号文は読めるが、秘密鍵がないので復号できない',
           cls='t-xs acc b', anchor='start')

    f.text(350, 336, '錠は誰でも掛けられるが、開けられるのは鍵を持つ本人だけ', cls='t-s b')
    f.text(350, 360, 'n 人が通信するのに必要な鍵は 2n 個（共通鍵なら n(n−1)/2 個）',
           cls='t-xs lbl')
    f.text(350, 384, '公開鍵暗号は遅いので、実際は共通鍵を渡すのに使う（ハイブリッド方式）',
           cls='t-xs lbl')
    return f


def f1202():
    """ディジタル署名の生成と検証"""
    f = Fig(700, 430)
    # 生成
    f.text(350, 34, '署名する側', cls='b')
    f.box(40, 56, 110, 44, ['文書'], cls='bg s', tcls='t-s')
    f.box(220, 56, 120, 44, ['ハッシュ関数'], cls='tint s', tcls='t-xs')
    f.box(400, 56, 110, 44, ['ハッシュ値'], cls='tint2 s', tcls='t-xs')
    f.box(570, 56, 90, 44, ['署名'], cls='accT s', tcls='t-s')
    f.arrow(150, 78, 216, 78, cls='sm', marker='am')
    f.arrow(340, 78, 396, 78, cls='sm', marker='am')
    f.arrow(510, 78, 566, 78, cls='sa', label='秘密鍵', lcls='t-xs lbl', dy=-8)

    f.line(40, 136, 660, 136, cls='sm dot')

    # 検証
    f.text(350, 166, '検証する側', cls='b')
    f.box(40, 190, 110, 44, ['受け取った文書'], cls='bg s', tcls='t-xs')
    f.box(220, 190, 120, 44, ['ハッシュ関数'], cls='tint s', tcls='t-xs')
    f.box(400, 190, 110, 44, ['ハッシュ値 A'], cls='tint2 s', tcls='t-xs')
    f.arrow(150, 212, 216, 212, cls='sm', marker='am')
    f.arrow(340, 212, 396, 212, cls='sm', marker='am')

    f.box(40, 262, 110, 44, ['受け取った署名'], cls='accT s', tcls='t-xs')
    f.box(400, 262, 110, 44, ['ハッシュ値 B'], cls='tint2 s', tcls='t-xs')
    f.arrow(150, 284, 396, 284, cls='sa', label='公開鍵で処理', lcls='t-xs lbl', dy=-8)

    f.box(560, 222, 100, 62, ['A と B を', '比べる'], cls='tint s', tcls='t-xs', lh=16)
    f.arrow(510, 212, 556, 240, cls='sm', marker='am')
    f.arrow(510, 284, 556, 268, cls='sm', marker='am')
    f.text(350, 332, '一致 → 本人が署名し、改竄もされていない', cls='t-xs b')
    f.text(350, 350, '不一致 → 改竄されたか、偽の署名', cls='t-xs lbl')

    f.text(350, 386, '秘密鍵を持つのは本人だけなので、それを作れたのは本人しかいない',
           cls='t-s b')
    f.text(350, 410, '署名は文書を秘密にしない。秘密にしたければ暗号化も併せて行う',
           cls='t-xs lbl')
    return f


def f1203():
    """証明書の信頼の連鎖"""
    f = Fig(700, 420)
    certs = [('サーバ証明書', 'www.example.com', 300),
             ('中間 CA 証明書', '中間認証局', 200),
             ('ルート CA 証明書', 'ルート認証局（自己署名）', 100)]
    for name, subj, y in certs:
        f.box(180, y, 240, 62, [name, subj], cls='tint s' if y > 100 else 'accT s',
              tcls='t-s', lh=20)
    for y in (300, 200):
        f.arrow(300, y, 300, y - 38, cls='sa')
        f.text(316, y - 20, '上の秘密鍵で署名されている', cls='t-xs lbl', anchor='start')
    # 自己署名のループ
    f.path('M180,120 C140,120 140,160 180,150', cls='sa', arrow='aa')
    f.text(126, 136, '自己署名', cls='t-xs lbl', anchor='end')

    # トラストストア
    f.rect(150, 74, 300, 114, cls='none s dash', rx=8)
    f.text(300, 62, 'ブラウザ／OS に組み込まれたトラストストア', cls='t-s b')

    f.text(300, 386, '最終的な信頼の根拠は「ブラウザや OS の開発元がこの CA を信頼した」こと',
           cls='t-s b')

    f.rect(470, 200, 200, 150, cls='none sm', rx=6)
    f.text(570, 222, '検証は下から上へ', cls='t-s b')
    f.lines(486, 246, ['① 名前がアクセス先と一致するか',
                       '② 有効期限内か',
                       '③ 発行者の署名が正しいか',
                       '④ 失効していないか',
                       '⑤ トラストストアに到達したか'],
            cls='t-xs', anchor='start', lh=19)
    f.text(570, 366, 'どれか1つでも欠ければ警告', cls='t-xs acc b')
    f.text(300, 410, '起点が数百の CA に分散していることが、この仕組みの弱点でもある',
           cls='t-xs lbl')
    return f


# ---------------------------------------------------------------- 第13回
def f1301():
    """プログラミングと機械学習の違い"""
    f = Fig(680, 340)
    for k, (oy, title, ins, out) in enumerate([
            (56, '従来のプログラミング', ['規則（人間が書く）', '入力データ'], '答え'),
            (196, '機械学習', ['入力データ', '答え（正解ラベル）'], '規則（モデル）')]):
        f.text(340, oy - 22, title, cls='b')
        for i, lab in enumerate(ins):
            f.box(40, oy + i * 46, 190, 38, [lab], cls='tint s', tcls='t-xs')
            f.arrow(230, oy + i * 46 + 19, 286, oy + 42, cls='sm', marker='am')
        f.box(290, oy + 20, 120, 44, ['計算機'], cls='tint2 s', tcls='t-s')
        f.arrow(410, oy + 42, 466, oy + 42, cls='sa')
        f.box(470, oy + 20, 180, 44, [out], cls='accT s', tcls='t-s')
    f.text(340, 322, '与えるものと出てくるものが入れ替わっている', cls='t-s b')
    return f


def f1302():
    """ニューラルネットワークの構造"""
    f = Fig(700, 420)
    layers = [(120, 4, '入力層'), (260, 6, '隠れ層1'), (400, 6, '隠れ層2'), (540, 3, '出力層')]
    pos = []
    for x, n, name in layers:
        col = []
        for i in range(n):
            y = 178 - (n - 1) * 30 / 2 + i * 30
            col.append((x, y))
        pos.append(col)
        f.text(x, 330, name, cls='t-s b')
    for a in range(len(pos) - 1):
        for (x1, y1) in pos[a]:
            for (x2, y2) in pos[a + 1]:
                f.line(x1 + 11, y1, x2 - 11, y2, cls='sm')
    for a, col in enumerate(pos):
        for (x, y) in col:
            f.circle(x, y, 11, cls='tint s' if a else 'accT s')
    f.text(180, 80, '重み w', cls='t-xs acc b')
    f.line(176, 88, 168, 116, cls='sa')

    # 1ユニットの中身
    f.rect(430, 40, 250, 96, cls='none sm dash', rx=6)
    f.text(555, 58, '1つのユニットの中身', cls='t-s b')
    f.text(555, 82, '入力の重み付き和', cls='t-xs')
    f.arrow(555, 92, 555, 104, cls='sm', marker='am')
    f.text(555, 118, '活性化関数（非線形）→ 出力', cls='t-xs')

    f.text(350, 366, '非線形の活性化関数がないと、何層重ねても1つの線形変換にしかならない',
           cls='t-s b')
    f.text(350, 392, '重みを少しずつ動かして誤差を小さくしていく（勾配降下法）', cls='t-xs lbl')
    f.arrow(560, 292, 120, 292, cls='sa dash')
    f.text(340, 308, '誤差逆伝播（出力側から逆にたどる）', cls='t-xs acc b')
    return f


def f1303():
    """勾配降下法と学習率"""
    f = Fig(720, 456)
    X0, X1, Y0, Y1 = 80, 660, 350, 60          # 描画領域
    wmin, wmax, Lmax = -1.5, 6.5, 70

    def px(w):
        return X0 + (w - wmin) / (wmax - wmin) * (X1 - X0)

    def py(L):
        return Y0 - L / Lmax * (Y0 - Y1)

    def L(w):
        return (2 * w - 6) ** 2

    # 軸
    f.arrow(X0, Y0, X1 + 14, Y0, cls='sm', marker='am')
    f.arrow(px(0), Y0 + 10, px(0), Y1 - 16, cls='sm', marker='am')
    f.text(X1 + 18, Y0, 'w', cls='t-s i', anchor='start')
    f.text(px(0) + 8, Y1 - 18, '損失 L(w) = (2w − 6)²', cls='t-xs lbl', anchor='start')
    for w in range(-1, 7):
        f.line(px(w), Y0, px(w), Y0 + 5, cls='sm')
        f.text(px(w), Y0 + 16, str(w), cls='t-xs lbl')
    # 放物線
    pts = []
    w = wmin
    while w <= wmax + 1e-9:
        if L(w) <= Lmax:
            pts.append(f'{px(w):.1f},{py(L(w)):.1f}')
        w += 0.05
    f.path('M' + ' L'.join(pts), cls='s')
    f.text(px(3) + 14, Y0 + 30, '↑ 谷底 w = 3', cls='t-xs b', anchor='start')

    # η = 0.1
    good = [1, 2.6, 2.92]
    for a, b in zip(good, good[1:]):
        f.line(px(a), py(L(a)), px(b), py(L(b)), cls='sa', arrow='aa')
    for w in good:
        f.circle(px(w), py(L(w)), 5, cls='acc s')
    f.text(px(1) - 10, py(L(1)) + 2, 'w = 1 から開始', cls='t-xs', anchor='end')
    f.text(px(2.1), py(12), '2.6 → 2.92', cls='t-xs acc b', anchor='start')

    # η = 0.3
    bad = [1, 5.8, -0.92]
    for a, b in zip(bad, bad[1:]):
        f.line(px(a), py(L(a)), px(b), py(L(b)), cls='sm dash', arrow='am')
    for w in bad[1:]:
        f.circle(px(w), py(L(w)), 5, cls='bg s')
    f.text(px(5.8) + 10, py(L(5.8)), '5.8（飛び越えた）', cls='t-xs', anchor='start')
    f.text(px(-0.92) + 10, py(L(-0.92)) - 4, '−0.92（さらに高い）', cls='t-xs', anchor='start')

    # 凡例
    f.line(470, 84, 506, 84, cls='sa')
    f.text(514, 84, 'η = 0.1：谷底へ近づく', cls='t-xs', anchor='start')
    f.line(470, 106, 506, 106, cls='sm dash')
    f.text(514, 106, 'η = 0.3：行き過ぎて発散', cls='t-xs', anchor='start')

    f.text(360, 412, '勾配と逆向きに、学習率 η の幅だけ動かす：  w ← w − η × dL/dw',
           cls='t-s b')
    f.text(360, 436, '小さすぎると遅い。大きすぎると谷を飛び越えて、振動・発散する',
           cls='t-xs lbl')
    return f


def f1304():
    """過学習の学習曲線"""
    f = Fig(700, 400)
    X0, X1, Y0, Y1 = 80, 640, 320, 50
    stop = 0.42

    def px(t):
        return X0 + t * (X1 - X0)

    def py(e):
        return Y0 - e * (Y0 - Y1)

    def train(t):
        return 0.08 + 0.82 * math.exp(-4.2 * t)

    def val(t):
        return 0.24 + 0.66 * math.exp(-4.2 * t) + 0.55 * max(0.0, t - stop) ** 1.6

    f.rect(px(stop), Y1, X1 - px(stop), Y0 - Y1, cls='tint')
    f.text((px(stop) + X1) / 2, Y1 + 22, '過学習', cls='t-s b')
    f.text((px(stop) + X1) / 2, Y1 + 42, '訓練データの暗記が進むだけ', cls='t-xs lbl')
    f.arrow(X0, Y0, X1 + 14, Y0, cls='sm', marker='am')
    f.arrow(X0, Y0, X0, Y1 - 14, cls='sm', marker='am')
    f.text(X1 + 14, Y0 + 20, '学習の進行（エポック）', cls='t-xs lbl', anchor='end')
    f.text(X0 - 10, Y1 - 14, '誤差', cls='t-xs lbl', anchor='end')

    for fn, cls in [(train, 's'), (val, 'sa')]:
        pts = [f'{px(i / 100):.1f},{py(fn(i / 100)):.1f}' for i in range(0, 101)]
        f.path('M' + ' L'.join(pts), cls=cls)
    f.text(px(0.98), py(train(0.98)) + 16, '訓練データでの誤差', cls='t-xs', anchor='end')
    f.text(px(0.98), py(val(0.98)) - 14, '検証データでの誤差', cls='t-xs acc b', anchor='end')

    f.line(px(stop), Y1, px(stop), Y0, cls='sm dash')
    f.text(px(stop) - 6, Y0 - 40, 'ここで止める', cls='t-xs b', anchor='end')
    f.text(px(stop) - 6, Y0 - 24, '（早期終了）', cls='t-xs lbl', anchor='end')

    f.text(350, 356, '訓練データの誤差は下がり続けても、未知のデータでの誤差は途中から上がる',
           cls='t-s b')
    f.text(350, 380, '評価は必ず学習に使っていないデータで行う', cls='t-xs lbl')
    return f


def f1305():
    """1層の計算は行列の掛け算"""
    f = Fig(700, 420)
    c = 40                                       # マス目の大きさ
    # y
    yx, yy = 90, 110
    f.text(yx + c / 2, yy - 22, 'y（出力）', cls='t-s b')
    for i in range(3):
        f.box(yx, yy + i * c, c, c, [f'y{"₁₂₃"[i]}'], cls='accT s' if i == 0 else 'tint s',
              tcls='t-s')
    f.text(yx + c + 30, yy + 1.5 * c, '=', cls='t-xl b')
    # W
    wx, wy = 200, 110
    f.text(wx + 2 * c, wy - 22, 'W（重み、3行 × 4列）', cls='t-s b')
    for r in range(3):
        for k in range(4):
            f.box(wx + k * c, wy + r * c, c, c, [f'w{"₁₂₃"[r]}{"₁₂₃₄"[k]}'],
                  cls='accT s' if r == 0 else 'bg s', tcls='t-xs')
    f.text(wx + 4 * c + 26, wy + 1.5 * c, '×', cls='t-xl b')
    # x
    xx, xy = 410, 90
    f.text(xx + c / 2, xy - 22, 'x（入力）', cls='t-s b')
    for i in range(4):
        f.box(xx, xy + i * c, c, c, [f'x{"₁₂₃₄"[i]}'], cls='accT s', tcls='t-s')

    # 吹き出し
    f.rect(480, 120, 200, 92, cls='none sm dash', rx=6)
    f.lines(580, 140, ['y₁ = w₁₁x₁ + w₁₂x₂', '      + w₁₃x₃ + w₁₄x₄',
                       ('掛けて足す × 4回', 'acc b')], cls='t-xs', lh=20)
    f.line(wx + 4 * c, wy + c / 2, 480, 150, cls='sm dot')

    f.text(350, 300, '出力 3 × 入力 4 = 12回の積和。各行の計算は互いに独立で、一斉にできる',
           cls='t-s b')
    f.text(350, 330, '入力 n・出力 n の層なら、データ1件で n² 回。n 件まとめれば n³ 回（行列 × 行列）',
           cls='t-xs')
    f.text(350, 358, '深層学習の計算は、ほぼ全部がこの形をしている。だから GPU と専用回路が効く',
           cls='t-xs lbl')
    return f


FIGURES = {
    '12-01': f1201, '12-02': f1202, '12-03': f1203,
    '13-01': f1301, '13-02': f1302, '13-03': f1303, '13-04': f1304,
    '13-05': f1305,
}
