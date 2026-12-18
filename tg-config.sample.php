<?php
// KOPIER til «tg-config.php» (samme mappe som tg.php) og fyll inn. Filen er beskyttet mot nedlasting av .htaccess.
// Del aldri token eller hemmeligheter i chat, e-post eller GitHub.
return [
  'token'        => 'FYLL_INN_BOT_TOKEN_HER',            // fra @BotFather, f.eks. 123456789:AA...
  'chat_id'      => 'FYLL_INN_CHAT_ID_HER',              // din egen chat-id (tall)
  'cron_key'     => 'BYTT_TIL_LANG_TILFELDIG_NOKKEL',    // for report.php?key=...
  'reply_secret' => 'BYTT_TIL_LANG_TILFELDIG_HEMMELIGHET', // delt hemmelighet mellom boten og chat-reply.php (min. 16 tegn). Samme verdi settes som SITE_CHAT_SECRET i boten.
];
