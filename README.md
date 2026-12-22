<h1 align="center"><img src="docs/images/hero.webp" alt="ClipBind PDF — Combine clipboard images into one PDF / コピーした画像を、まとめて1つのPDFに。" width="100%"></h1>

<p align="center">
  <a href="https://github.com/Kou-256/ClipBind-PDF/releases/latest"><img src="https://img.shields.io/badge/Download%20for%20Windows-5a3fd0?style=for-the-badge" alt="Download for Windows" /></a>
  <a href="https://clipbind-pdf.vercel.app"><img src="https://img.shields.io/badge/Website-1d1a3a?style=for-the-badge" alt="Website" /></a>
</p>
<p align="center"><a href="#日本語">日本語</a> ・ <a href="#english">English</a></p>

<img src="docs/images/flow.webp" alt="Copy images, arrange them, create a PDF / 画像をコピーし、並べ替えて、PDFにする" width="100%">

## 日本語

コピーした画像を1つのPDFにまとめる、無料のWindowsアプリです。スクリーンショットを続けて撮り、最後に「PDFを作成」を押すだけです。

![ClipBind PDFの画面（日本語・ライト）](docs/screenshot-ja-light.png)

- **自動追加** — 画像をコピーするたびに一覧へ追加（スクリーンショット、ブラウザーの画像など）。
- **クリップボード履歴から取り込み** — Win+V の履歴にある画像を、コピーした順にまとめて追加。
- **並べ替え** — ドラッグで並べ替え、回転、削除、元に戻す。
- **PDF を作成** — A3・A4・A5・B4・B5・Letter・Legal・Tabloid・はがき（画像ごとに縦横を自動選択）、または画像サイズのページ。画質は 3 段階。
- **更新の確認** — 新しいバージョンが出たら通知（1 日 1 回。設定でオフにできます）。
- **設定** — ファイル名のテンプレート（`{date}` `{time}` `{pages}`）、保存先（既定はダウンロード）、確認せずに保存、保存後に開く。
- ライト / ダーク、日本語 / 英語に対応。高 DPI や倍率の違うマルチモニターでもくっきり表示。

**ダウンロード:** [Releases](https://github.com/Kou-256/ClipBind-PDF/releases/latest)の `ClipBindPDF-Setup-x.y.z.exe` を実行します。.NETのインストールは不要です。Windows 10 (1809) 以降・64ビットに対応しています。

## English

A free Windows app that combines the images you copy into one PDF. Take your screenshots, then press **Create PDF**.

![ClipBind PDF (English, dark)](docs/screenshot-en-dark.png)

- **Auto-add** — every image you copy (screenshots, images from a browser…) is added to the list automatically.
- **Import clipboard history** — load all images in your Win+V history at once, in the order you copied them.
- **Arrange** — drag to reorder, rotate, remove, undo.
- **Create PDF** — A3, A4, A5, B4, B5, Letter, Legal, Tabloid or postcard paper (portrait/landscape chosen per image), or one page per image size, three quality levels.
- **Update check** — tells you when a new version is out (once a day, can be turned off in Settings).
- **Settings** — file name template (`{date}`, `{time}`, `{pages}`), save folder (Downloads by default), save without asking, open after saving.
- Light / dark theme, Japanese / English UI, crisp on high-DPI and mixed-DPI monitors.

**Download:** run `ClipBindPDF-Setup-x.y.z.exe` from [Releases](https://github.com/Kou-256/ClipBind-PDF/releases/latest). No .NET installation needed. Windows 10 (1809) or later, 64-bit.

## Shortcuts / ショートカット

| Key | Action | 操作 |
| --- | --- | --- |
| Ctrl+V | Paste image | 画像を貼り付け |
| Ctrl+H | Import clipboard history | クリップボード履歴から取り込み |
| Ctrl+O | Add files | ファイルを追加 |
| Ctrl+S | Create PDF | PDFを作成 |
| Ctrl+Z | Undo remove | 削除を元に戻す |
| Alt+← / → | Move earlier / later | 前へ / 後へ移動 |
| Ctrl+L / Ctrl+R | Rotate left / right | 左 / 右に回転 |
| Ctrl+, | Settings | 設定 |

## Build / ビルド

Requires the .NET 10 SDK and [Inno Setup 6](https://jrsoftware.org/isinfo.php).

```powershell
powershell -ExecutionPolicy Bypass -File build.ps1   # -> dist\ClipBindPDF-Setup-<version>.exe
```

For a quick run without the installer: `dotnet run -c Release`.

Website: edit `site-src/index.html`, then run `python scripts/build-site.py` to regenerate `site/index.html` (Japanese), `site/en/index.html` (English) and `site/sitemap.xml`.

## License / ライセンス

[MIT](LICENSE)
