<?php
// KOPIER til «tg-config.php» (samme mappe som tg.php) og fyll inn. Filen er beskyttet mot nedlasting av .htaccess.
// Del aldri token i chat, e-post eller GitHub.
return [
  'token'       => 'FYLL_INN_BOT_TOKEN_HER',            // fra @BotFather, f.eks. 123456789:AA...
  'chat_id'     => 'FYLL_INN_CHAT_ID_HER',              // din egen chat-id (tall)
  'cron_key'    => 'BYTT_TIL_LANG_TILFELDIG_NOKKEL',    // for report.php?key=... og tg-hook.php?setup=...
  'hook_secret' => 'BYTT_TIL_LANG_TILFELDIG_HEMMELIGHET', // for live chat: Telegram sender den med hver melding (kun bokstaver/tall, 16-64 tegn)
];
