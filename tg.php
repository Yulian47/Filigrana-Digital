<?php
// Filigrana Digital: liten Telegram-hjelper (kun funksjoner, ingen utskrift). Token og chat-id ligger i tg-config.php (ikke i GitHub).
function tg_cfg(): ?array {
  $p = __DIR__ . '/tg-config.php'; if (!is_file($p)) return null;
  $c = require $p;
  if (!is_array($c) || empty($c['token']) || empty($c['chat_id']) || str_starts_with((string)$c['token'], 'FYLL_INN')) return null;
  return $c;
}
/** Sender en tekstmelding til Telegram-boten. Returnerer true ved suksess. Feil logges uten å vise token. */
function tg_send(string $text): bool {
  $c = tg_cfg(); if ($c === null) return false;
  $ch = curl_init('https://api.telegram.org/bot' . $c['token'] . '/sendMessage');
  curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 6, CURLOPT_CONNECTTIMEOUT => 4,
    CURLOPT_POSTFIELDS => ['chat_id' => (string)$c['chat_id'], 'text' => mb_substr($text, 0, 3900), 'disable_web_page_preview' => 'true']]);
  $r = curl_exec($ch); $code = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE);
  if ($r === false || $code !== 200) { error_log('FG-TG: sending feilet (' . $code . ')'); return false; }
  return true;
}
