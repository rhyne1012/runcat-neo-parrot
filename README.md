# runcat-neo-parrot 🦜

> **Unofficial.** Not affiliated with or endorsed by RunCat or its developers.
> 非官方專案，與 RunCat 及其開發者無關。

*Your CPU is working hard. The parrot is partying harder.*

<img src="preview.gif" alt="A black pixel parrot headbanging" width="255">

A monochrome headbanging parrot for [RunCat Neo](https://github.com/runcat-dev/RunCatNeo), the macOS menu bar app. RunCat Neo 1.1 doesn't come with a parrot, so here is one: the classic 32px parrot from RunCat for Windows, redrawn pixel by pixel to fill the menu bar.

## Install

1. [Download this repo as a ZIP](../../archive/refs/heads/main.zip) and unzip it.
2. In RunCat Neo's settings, add a custom runner.
3. Add `frames/parrot-frame-0.png` to `parrot-frame-9.png`, in order.
4. Pick the parrot. Let it party.

The frames are black on transparent. RunCat Neo 1.1 recolors them to match the menu bar: they show up white on a dark one (a light one is untested).

## 安裝

1. [下載 ZIP](../../archive/refs/heads/main.zip) 並解壓縮。
2. 在 RunCat Neo 的設定裡新增自訂角色（Custom Runner）。
3. 依 0 到 9 的順序加入 `frames/` 裡的 10 張 PNG。
4. 選用鸚鵡，開始甩頭。

影格是黑色加透明背景，RunCat Neo 1.1 會依選單列自動變色：深色選單列上會變成白色（淺色選單列尚未測試）。

## How it was redrawn

The original parrot is about 27px tall and RunCat Neo wants exactly 36px. A plain resize leaves gray edges, so each frame is enlarged 4x with EPX (a pixel-art scaler), then reduced 3:1 by majority vote. Every pixel ends up fully black or fully transparent, at 43×36.

原圖的鸚鵡約 27px 高，RunCat Neo 規定 36px。直接放大會有灰邊，所以先用 EPX 放大 4 倍，再以多數決縮成 1/3，每一格只會是全黑或透明。

To rebuild the frames:

```sh
pip install pillow
mkdir src
for i in 0 1 2 3 4 5 6 7 8 9; do
  curl -fL "https://raw.githubusercontent.com/runcat-dev/RunCat365/547cf38dca68481dc2a69b53baac969c7aff3af6/RunCat/resources/parrot/light_parrot_$i.ico" -o "src/light_parrot_$i.ico"
done
python3 scripts/redraw.py src frames
```

## Credits and license

- Original frames: the RunCat parrot by Takuto Nakamura ([Kyome22](https://github.com/Kyome22)), from [RunCat365](https://github.com/runcat-dev/RunCat365) at commit [`547cf38`](https://github.com/runcat-dev/RunCat365/tree/547cf38dca68481dc2a69b53baac969c7aff3af6/RunCat/resources/parrot), Apache License 2.0.
- Found through [rainbowflesh/runparrot](https://github.com/rainbowflesh/runparrot).
- The design resembles the Party Parrot meme. According to [Cult of the Party Parrot's LICENSE](https://github.com/jmhobbs/cultofthepartyparrot.com/blob/main/LICENSE), the original parrot GIF is by Geiger Powell, who "has given permission for unlimited use and adaptation of the gif". No files from that project are used here.

**Changes:** the original ICO frames were cropped, enlarged, redrawn and converted to PNG. See [NOTICE](NOTICE).

Released under the [Apache License 2.0](LICENSE).

原圖是 Takuto Nakamura（Kyome22）在 RunCat365 的鸚鵡，採 Apache License 2.0；本專案只做裁切、放大、重畫與轉檔，並以相同授權釋出。造型近似 Party Parrot 迷因，依 Cult of the Party Parrot 的 LICENSE 所述，原始 GIF 作者 Geiger Powell 允許無限制地使用與改作；本專案沒有使用該專案的檔案。

This parrot is a small adaptation, not an original character, so it is not submitted to the official [Runner Gallery](https://runcat-dev.github.io/RunnerGallery/).
這隻鸚鵡是小幅改作，不是原創角色，因此沒有投稿到官方 Runner Gallery。
