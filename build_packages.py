#!/usr/bin/env python3
"""Rebuild the biblionox TOS packages deterministically into dist/."""
import gzip, hashlib, io, json, re, tarfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent
KEY = 'biblionox'; APP_ID = 'biblionox-fe2131art'; VERSION = '0.1.0'
HOST_PORT = 19496; PUBLISHER = 'fe2131-art'
HELP_URL = 'https://github.com/cephyrixzyth/Biblionox'; OFFICIAL_URL = 'https://github.com/cephyrixzyth/Biblionox'
CATEGORY = 'Utilities'
PLATFORMS = ("x86_64", "aarch64")
DISCLOSURE = " Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data. Retention period: data is retained only until the user deletes it in the application or uninstalls with data deletion; nothing is retained by the packager. User rights: users can access, correct and delete all of their data at any time through the application and the NAS file manager. Deletion channel: delete the data in the application, remove the app data folder in the NAS file manager, or uninstall with data deletion. Third-party sharing: no data is shared with third parties except as stated in the third-party API disclosure below, and the data actually sent at runtime is limited to what that disclosure states. Security measures: keep the NAS and this application updated, protect the NAS account with a strong password, and use the application on a trusted network as described above. Privacy policy URL: https://github.com/fe2131-art/tos-biblionox#privacy-policy Licence: packaged unmodified from the official upstream Docker image under the AGPL-3.0 licence; the full licence text and attribution are in the public source repository https://github.com/fe2131-art/tos-biblionox (upstream-LICENSE.txt) and all trademarks belong to their owners. Third-party API disclosure: book details are looked up from Open Library (openlibrary.org) and Google Books (books.googleapis.com) when a book is added or re-matched. Manga and comic details may come from AniList (anilist.co), MangaUpdates (mangaupdates.com) and Comic Vine (comicvine.gamespot.com, which needs your free API key), and audiobook details from the Audible catalogue. Podcast episodes are fetched from the RSS feeds you follow. If you link a reading tracker, your status, progress, dates, ratings and highlights are sent to that tracker (Hardcover, AniList, MyAnimeList, MangaUpdates or Readwise), about once an hour. Phone push notifications go through Expo's push service (exp.host) to the phone apps when you use them; private mode sends no book titles and off disables pushes. Kobo store requests the server cannot answer are passed on to Kobo's store (kobo.com). The Home page's deals and free-books rows fetch listings from Apple Books, Google Books, Project Gutenberg, Standard Ebooks, LibriVox, eBay and RSS/Atom deal feeds you add, sending each source the row, the shop country, the library's main languages and its most-held authors. Optional services are contacted only if you configure them: online dictionary lookup on Wiktionary, a LibreTranslate-compatible translation server, an OpenAI-compatible speech server, a mail server for sending books to e-readers, a single sign-on provider, download clients and indexers, store import (Audible and Kobo), and webhook, ntfy, Apprise, Discord, Gotify or email notifications. This package configures none of them. No telemetry or automatic update check is documented in the upstream configuration docs. The connection to the server itself is plain HTTP on the trusted LAN. This package is not affiliated with or endorsed by the Biblionox project."
def config_ini(platform):
    cfg = {"id": APP_ID, "icon": f"/images/icons/{APP_ID}.svg",
        "publisher": PUBLISHER, "path": "http://${ip}:%d" % HOST_PORT,
        "exec": True, "open_path": True, "resize": True, "maxmin": True,
        "width": 0, "height": 0, "help": HELP_URL, "version": VERSION,
        "beta": False, "low_version": "TOS7.0", "category": [CATEGORY],
        "depend": ["DockerEngine"], "relation": ["docker", "DockerEngine"],
        "platform": platform, "official": OFFICIAL_URL,
        "application_type": "docker", "system_id": "", "package": "",
        "compose_project": APP_ID, "user": APP_ID,
        "allow_open_in_mobile": False}
    return json.dumps(cfg, indent=2, ensure_ascii=False) + "\n"
def inject(lang):
    block = DISCLOSURE.replace('"', "'")
    out = []
    for line in lang.splitlines():
        m = re.match(r'^(\s*descript\s*=\s*")(.*)("\s*)$', line)
        if m and "Privacy policy:" not in m.group(2):
            line = m.group(1) + m.group(2) + block + m.group(3)
        else:
            m2 = re.match(r"^(\s*descript\s*=\s*)(\S.*)$", line)
            if m2 and "Privacy policy:" not in m2.group(2):
                line = m2.group(1) + m2.group(2) + block
        out.append(line)
    return "\n".join(out) + ("\n" if lang.endswith("\n") else "")
def render_files(platform):
    src = ROOT / "src" / KEY
    lang = (src / f"{KEY}.lang").read_text(encoding="utf-8")
    assert "__PUBLISHER__" in lang
    lang = inject(lang).replace("__PUBLISHER__", PUBLISHER)
    compose = (src / "docker-compose.yml").read_text(encoding="utf-8")
    assert "__APP_ID__" in compose
    compose = compose.replace("__APP_ID__", APP_ID)
    icon = (src / f"{KEY}.svg").read_bytes()
    return {"config.ini": config_ini(platform), f"{APP_ID}.lang": lang,
            f"{APP_ID}.svg": icon, "docker-compose.yml": compose}
def write_tar(tar_path, files):
    with open(tar_path, "wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
            with tarfile.open(fileobj=gz, mode="w") as tar:
                for name in sorted(files):
                    data = files[name]
                    if isinstance(data, str):
                        data = data.encode("utf-8")
                    info = tarfile.TarInfo(name)
                    info.size = len(data); info.mtime = 0
                    info.uid = info.gid = 0
                    info.uname = info.gname = ""; info.mode = 0o644
                    tar.addfile(info, io.BytesIO(data))
def main():
    for platform in PLATFORMS:
        out = ROOT / "dist" / platform
        out.mkdir(parents=True, exist_ok=True)
        tar_path = out / f"{KEY}_{platform}.tar.gz"
        write_tar(tar_path, render_files(platform))
        print(tar_path, hashlib.sha256(tar_path.read_bytes()).hexdigest())
if __name__ == "__main__":
    main()
