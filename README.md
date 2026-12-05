# Filigrana Digital

Static bilingual website (Norwegian and English).

## GitHub Pages preview

The site is published at <https://yulian47.github.io/Filigrana-Digital/> from
the root of the `main` branch.

The site is served from a project subpath, so internal links and assets should
remain relative. `_headers` and `_redirects` are retained for compatible static
hosts; GitHub Pages does not apply those files.

## Struktur (oppdatert desember 2026)

- Rotmappen: ferdig bygget nettsted (`no/`, `en/`, `assets/`, `brief.html`, `aksept.html`, `send.php`, `.htaccess`, `sitemap.xml`). Last opp innholdet til webhotellet (Simply.com, PHP). GitHub Pages viser bare forhåndsvisningen; skjema (`send.php`) og `.htaccess` virker kun på PHP/Apache-hotell.
- `source/tools/`: kildekode til byggingen (`build2.py`, `content2.py`, maler og skript). Stiene i skriptene peker til `/home/user/...`; juster dem hvis du bygger lokalt. Se `source/docs/` for oppsett (e-post, cron, GA4/GTM).
- `source/contract/`: leieavtale og databehandleravtale (docx/pdf, mal).
- Hemmeligheter: `mail-config.php` (SMTP-passord) skal aldri ligge i repoet. Bruk `mail-config.sample.php` som mal på serveren.
