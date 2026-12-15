#!/usr/bin/env python3
"""Build the Compressvip Alfred workflow (.alfredworkflow = zip of info.plist + icon)."""
import os
import uuid
import plistlib
import zipfile
import shutil

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "src")
OUT = os.path.join(BASE, "Compressvip.alfredworkflow")

os.makedirs(SRC, exist_ok=True)

UA = str(uuid.uuid4()).upper()
KW = str(uuid.uuid4()).upper()
SC = str(uuid.uuid4()).upper()

SCRIPT = r'''#!/bin/bash
# Compressvip — open selected images in the browser-based image compressor.
# Selected files are placed on the clipboard as real file references, then
# compressvip.com opens in the default browser. Press Cmd+V on the page to
# load them. Compression runs locally in the browser — nothing is uploaded.

readonly SITE="https://www.compressvip.com/"

if [ "$#" -gt 0 ]; then
  /usr/bin/osascript -l JavaScript -e '
function run(argv) {
  ObjC.import("AppKit");
  var pb = $.NSPasteboard.generalPasteboard;
  pb.clearContents();
  var items = [];
  for (var i = 0; i < argv.length; i++) {
    items.push($.NSURL.fileURLWithPath($(argv[i])));
  }
  pb.writeObjects($.NSArray.arrayWithArray(items));
  return items.length;
}' "$@" > /dev/null 2>&1
fi

/usr/bin/open "$SITE"
'''

obj_ua = {
    "config": {
        "acceptsmulti": True,
        "filetypes": [
            "public.jpeg", "public.png", "public.webp", "public.gif",
            "public.tiff", "public.heic", "public.image",
        ],
        "name": "Compress with Compressvip",
    },
    "type": "alfred.workflow.trigger.action",
    "uid": UA,
    "version": 1,
}

obj_kw = {
    "config": {
        "argumenttype": 1,
        "keyword": "compressvip",
        "subtext": "Open Compressvip — browser-based image compression",
        "title": "Compressvip",
        "withspace": True,
    },
    "type": "alfred.workflow.input.keyword",
    "uid": KW,
    "version": 2,
}

obj_sc = {
    "config": {
        "concurrently": False,
        "escaping": 102,
        "script": SCRIPT,
        "scriptargtype": 1,
        "scriptfile": "",
        "type": 11,  # /bin/bash
    },
    "type": "alfred.workflow.action.script",
    "uid": SC,
    "version": 2,
}

conn = {
    "destinationuid": SC,
    "modifiers": 0,
    "modifiersubtext": "",
    "vitoclose": False,
}

data = {
    "bundleid": "com.compressvip.alfred.compress",
    "connections": {UA: [dict(conn)], KW: [dict(conn)]},
    "createdby": "Compress",
    "description": "Open images in Compressvip — free browser-based image compression. Files never leave your device.",
    "name": "Compressvip",
    "objects": [obj_ua, obj_kw, obj_sc],
    "readme": (
        "# Compressvip for Alfred\n\n"
        "Compress images with [Compressvip](https://www.compressvip.com/) — a free, "
        "browser-based image compressor. Compression runs entirely in your browser, "
        "so your files never leave your device. No upload, no limits, no watermarks.\n\n"
        "## Usage\n\n"
        "**Universal Action:** select one or more images in Finder, right-click → "
        "Quick Actions → *Compress with Compressvip* (or trigger the Universal Action "
        "and search for Compressvip). The files are copied to your clipboard and "
        "compressvip.com opens in your default browser. Press **Cmd+V** on the page "
        "to load them, then download the compressed results.\n\n"
        "**Keyword:** type `compressvip` and press Enter to open the site directly.\n\n"
        "Supports JPEG, PNG, WebP, GIF, TIFF and HEIC. Multiple files are handled at once."
    ),
    "uidata": {
        UA: {"xpos": 35, "ypos": 60},
        KW: {"xpos": 35, "ypos": 200},
        SC: {"xpos": 240, "ypos": 130},
    },
    "version": "1.0",
    "webaddress": "https://www.compressvip.com/",
}

plist_path = os.path.join(SRC, "info.plist")
with open(plist_path, "wb") as f:
    plistlib.dump(data, f, fmt=plistlib.FMT_XML, sort_keys=True)

logo = r"F:\seo-userdata\compressvip\data\sites\compressvip.com\logo.png"
shutil.copyfile(logo, os.path.join(SRC, "icon.png"))

if os.path.exists(OUT):
    os.remove(OUT)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as zf:
    zf.write(plist_path, "info.plist")
    zf.write(os.path.join(SRC, "icon.png"), "icon.png")

print("built:", OUT)
print("size:", os.path.getsize(OUT), "bytes")
print("objects:", len(data["objects"]))
