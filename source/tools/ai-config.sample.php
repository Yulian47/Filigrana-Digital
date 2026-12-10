<?php
// KOPIER til «ai-config.php» (samme mappe som ai.php) og fyll inn nøkkelen. Filen er beskyttet mot nedlasting av .htaccess.
// Del aldri nøkkelen i chat, e-post eller GitHub. Sett en månedlig kostnadsgrense i Anthropic-konsollen.
return [
  'key'        => 'FYLL_INN_API_NOKKELEN_HER',   // Anthropic API-nøkkel (sk-ant-...)
  'model'      => 'claude-haiku-5-5',            // rask og billig modell for kundespørsmål
  'max_tokens' => 450,                           // maks lengde på svaret
  'per_ip_hour'=> 25,                            // maks spørsmål per besøkende per time
  'daily_cap'  => 300,                           // maks spørsmål totalt per døgn (kostnadsvern)
  'diag_key'   => 'BYTT_TIL_LANG_TILFELDIG_NOKKEL', // for ai.php?diag=... (test av forbindelsen)
];
