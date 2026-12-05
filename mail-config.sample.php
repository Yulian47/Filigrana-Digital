<?php
// KOPIER denne filen til «mail-config.php» (samme mappe som send.php) og fyll inn passordet til skjema-postkassen.
// Når filen finnes, sender skjemaene via websmtp.simply.com med innlogging (DKIM-signert; uten dette avviser Gmail m.fl. e-posten pga. DMARC).
// Filen er beskyttet mot nedlasting av .htaccess. Del aldri passordet i chat eller e-post.
return [
  'host' => 'websmtp.simply.com',   // Simply: SMTP-server for skript på webhotellet (DKIM-signert)
  'port' => 587,
  'user' => 'post@filigranadigital.no',
  'pass' => 'FYLL_INN_PASSORDET_HER',
  // Valgfritt: en personlig adresse som alltid får en direkte kopi av hver henvendelse (omgår videresending). Tom = ingen kopi.
  'copy' => '',
  // Nøkkel for påminnelser via cron (se README). Bytt til en lang tilfeldig streng (minst 24 tegn).
  'cron_key' => 'BYTT_TIL_LANG_TILFELDIG_NOKKEL',
];
