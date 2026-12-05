# Fight Club — Desk Brawler

一个桌宠格斗游戏的设计稿：1920s 禁酒令地下酒吧的外壳，AI 驱动的 NPC，NYC 街道网格地图。

## logo/

VVN 像素 logo：三只手比 ASL 字母 V V N。

- `VVN_logo_vertical.png` — 竖排（当前看稿版本）
- `VVN_logo_neon.png` — 横排 + 粉色霓虹字母
- `VVN_logo.png` / `VVN_logo_diag.png` — 早期统一肤色版 / 分色结构图

生成方式（纯 Python，无第三方依赖）：

```bash
cd logo
python3 v_hand.py Vfin      # V 手
python3 n_lean.py Nfin      # N 手（手指倾斜版；n_final.py 为不倾斜版）
python3 stack.py VVN_logo_vertical.png
python3 compose.py c VVN_logo_neon.png neon
```

`hand.py` 是共用的像素渲染器。
