# Oppsett av e-post, forwards og påminnelser (Simply.com)

## 1. mail-config.php (viktigst: uten den sendes skjema-e-post uautentisert og avvises av Gmail pga. DMARC)
1. I filbehandleren/FTP: kopier `mail-config.sample.php` til `mail-config.php` i samme mappe som `send.php`.
2. Åpne `mail-config.php` og fyll inn:
   - `pass` = passordet til postboksen post@filigranadigital.no (Simply-panelet → E-post)
   - `cron_key` = en lang tilfeldig streng (minst 24 tegn, bokstaver og tall)
   - `copy` = (valgfritt) din personlige adresse for direkte kopi. La stå tom hvis du ikke vil ha kopi.
   - `host` = `websmtp.simply.com`, `port` = 587 (er allerede satt)
3. Del aldri passordet i chat. Filen er beskyttet mot nedlasting av `.htaccess`.
4. Test: send en henvendelse fra kontaktskjemaet. I Simply-panelet → E-post → Logg skal du se utsendelsen.

## 2. Fjern de gamle videresendingene fra post@
Simply-panelet → E-post → Videresending: slett begge regler for post@filigranadigital.no (de peker til ukr.net og gmail.com).
Videresending bryter DKIM/SPF og avvises av Gmail. Les i stedet post@ i postboksen (IMAP: mail.simply.com, port 993) eller sett opp postboksen i Gmail/telefon.
Skjemaene sender allerede e-post direkte til postboksen, og `copy` i mail-config.php gir en direkte kopi uten videresending.

## 3. Påminnelse etter 3 dager (cron)
Simply-panelet → Webhotell → Cron-jobber → ny jobb:
- URL: `https://www.filigranadigital.no/send.php?cron=<DIN cron_key>`
- Tidsplan: hver time (`0 * * * *`)
Svaret er `{"ok":true,"sent":N}`. Kun henvendelser som er 3–14 dager gamle og uten brief/aksept får én påminnelse.
(Hvis PHP kjører som FPM, sendes påminnelser også automatisk etter innsendinger, maks én gang i timen. Cron er den sikre veien.)
