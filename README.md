# Compressvip for Alfred

An Alfred workflow that sends selected images to [Compressvip](https://www.compressvip.com/) — a free, browser-based image compressor. Compression runs entirely in your browser, so your files never leave your device. No upload, no limits, no watermarks, no registration.

![Workflow preview](workflow-preview.png)

## Install

1. Download `Compressvip.alfredworkflow` from the [Releases](../../releases) page (or use the raw link below).
2. Double-click the file — Alfred will import it.

## Usage

**Universal Action** — select one or more images in Finder, right-click → Quick Actions → *Compress with Compressvip* (or trigger the Universal Action and search for "Compressvip"). The selected files are copied to your clipboard and <https://www.compressvip.com/> opens in your default browser. Press **Cmd+V** on the page to load them, then download the compressed results.

**Keyword** — type `compressvip` and press Enter to open the site directly.

Supports JPEG, PNG, WebP, GIF, TIFF and HEIC. Multiple files are handled at once.

## How it works

The workflow places the selected files on the macOS clipboard as real file references (via JXA / `NSPasteboard`), then opens Compressvip. The site reads `clipboardData.files` on paste, so the images load directly into the compressor. No API key, no account, no server — all compression happens locally in the browser.

## Build from source

`build_workflow.py` regenerates the `.alfredworkflow` package (a zip of `info.plist` + `icon.png`):

```
python build_workflow.py
```

It requires Python 3 with the `Pillow` library for the preview image. The workflow itself has no Python dependency at runtime — only macOS, Alfred, and a browser.

## License

MIT
