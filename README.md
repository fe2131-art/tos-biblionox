# biblionox for TOS 7 (TerraMaster App Center package)

A TOS 7 Docker application package for biblionox 0.1.0,
packaged unmodified from the official upstream Docker image.
Official site: https://github.com/cephyrixzyth/Biblionox
Help / documentation: https://github.com/cephyrixzyth/Biblionox
Source repository: https://github.com/fe2131-art/tos-biblionox
Publisher: fe2131-art

## Package contents

The submitted package (`biblionox-fe2131art.tar.gz`, attached to this
repository's Releases) contains exactly four files at the root:
`config.ini`, `biblionox-fe2131art.lang`, `biblionox-fe2131art.svg` and
`docker-compose.yml`, per Chapter 9 of the TOS 7 Application
Development Guide. This repository holds the package sources
(`src/`), the build script (`build_packages.py`) and the upstream
licence text (`upstream-LICENSE.txt`).

## Privacy policy

Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data. Retention period: data is retained only until the user deletes it in the application or uninstalls with data deletion; nothing is retained by the packager. User rights: users can access, correct and delete all of their data at any time through the application and the NAS file manager. Deletion channel: delete the data in the application, remove the app data folder in the NAS file manager, or uninstall with data deletion. Third-party sharing: no data is shared with third parties except as stated in the third-party API disclosure below, and the data actually sent at runtime is limited to what that disclosure states. Security measures: keep the NAS and this application updated, protect the NAS account with a strong password, and use the application on a trusted network as described above. Privacy policy URL: https://github.com/fe2131-art/tos-biblionox#privacy-policy Licence: packaged unmodified from the official upstream Docker image under the AGPL-3.0 licence; the full licence text and attribution are in the public source repository https://github.com/fe2131-art/tos-biblionox (upstream-LICENSE.txt) and all trademarks belong to their owners. Third-party API disclosure: book details are looked up from Open Library (openlibrary.org) and Google Books (books.googleapis.com) when a book is added or re-matched. Manga and comic details may come from AniList (anilist.co), MangaUpdates (mangaupdates.com) and Comic Vine (comicvine.gamespot.com, which needs your free API key), and audiobook details from the Audible catalogue. Podcast episodes are fetched from the RSS feeds you follow. If you link a reading tracker, your status, progress, dates, ratings and highlights are sent to that tracker (Hardcover, AniList, MyAnimeList, MangaUpdates or Readwise), about once an hour. Phone push notifications go through Expo's push service (exp.host) to the phone apps when you use them; private mode sends no book titles and off disables pushes. Kobo store requests the server cannot answer are passed on to Kobo's store (kobo.com). The Home page's deals and free-books rows fetch listings from Apple Books, Google Books, Project Gutenberg, Standard Ebooks, LibriVox, eBay and RSS/Atom deal feeds you add, sending each source the row, the shop country, the library's main languages and its most-held authors. Optional services are contacted only if you configure them: online dictionary lookup on Wiktionary, a LibreTranslate-compatible translation server, an OpenAI-compatible speech server, a mail server for sending books to e-readers, a single sign-on provider, download clients and indexers, store import (Audible and Kobo), and webhook, ntfy, Apprise, Discord, Gotify or email notifications. This package configures none of them. No telemetry or automatic update check is documented in the upstream configuration docs. The connection to the server itself is plain HTTP on the trusted LAN. This package is not affiliated with or endorsed by the Biblionox project.

## Licence

Upstream licence: AGPL-3.0
(full text in `upstream-LICENSE.txt`). This packaging is not
affiliated with or endorsed by the upstream project; all
trademarks belong to their owners.

## Third-party API disclosure

Third-party API disclosure: book details are looked up from Open Library (openlibrary.org) and Google Books (books.googleapis.com) when a book is added or re-matched. Manga and comic details may come from AniList (anilist.co), MangaUpdates (mangaupdates.com) and Comic Vine (comicvine.gamespot.com, which needs your free API key), and audiobook details from the Audible catalogue. Podcast episodes are fetched from the RSS feeds you follow. If you link a reading tracker, your status, progress, dates, ratings and highlights are sent to that tracker (Hardcover, AniList, MyAnimeList, MangaUpdates or Readwise), about once an hour. Phone push notifications go through Expo's push service (exp.host) to the phone apps when you use them; private mode sends no book titles and off disables pushes. Kobo store requests the server cannot answer are passed on to Kobo's store (kobo.com). The Home page's deals and free-books rows fetch listings from Apple Books, Google Books, Project Gutenberg, Standard Ebooks, LibriVox, eBay and RSS/Atom deal feeds you add, sending each source the row, the shop country, the library's main languages and its most-held authors. Optional services are contacted only if you configure them: online dictionary lookup on Wiktionary, a LibreTranslate-compatible translation server, an OpenAI-compatible speech server, a mail server for sending books to e-readers, a single sign-on provider, download clients and indexers, store import (Audible and Kobo), and webhook, ntfy, Apprise, Discord, Gotify or email notifications. This package configures none of them. No telemetry or automatic update check is documented in the upstream configuration docs. The connection to the server itself is plain HTTP on the trusted LAN. This package is not affiliated with or endorsed by the Biblionox project.
