<?php
// Filigrana Digital: liten Telegram-hjelper (kun funksjoner, ingen utskrift). Token og chat-id ligger i tg-config.php (ikke i GitHub).
function tg_cfg(): ?array {
  $p = __DIR__ . '/tg-config.php'; if (!is_file($p)) return null;
  $c = require $p;
  if (!is_array($c) || empty($c['token']) || empty($c['chat_id']) || str_starts_with((string)$c['token'], 'FYLL_INN')) return null;
  return $c;
}
/** Kaller Telegram Bot API. Returnerer 'result' ved suksess, ellers null. Feil logges uten å vise token. */
function tg_api(string $method, array $params): mixed {
  $c = tg_cfg(); if ($c === null) return null;
  $ch = curl_init('https://api.telegram.org/bot' . $c['token'] . '/' . $method);
  curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 6, CURLOPT_CONNECTTIMEOUT => 4, CURLOPT_POSTFIELDS => $params]);
  $r = curl_exec($ch); $code = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE);
  $j = is_string($r) ? json_decode($r, true) : null;
  if ($r === false || $code !== 200 || !is_array($j) || empty($j['ok'])) { error_log('FG-TG: ' . $method . ' feilet (' . $code . ')'); return null; }
  return $j['result'] ?? true;
}
/** Sender tekst til boten. Returnerer Telegram message_id (int) eller null. */
function tg_send_id(string $text): ?int {
  $c = tg_cfg(); if ($c === null) return null;
  $r = tg_api('sendMessage', ['chat_id' => (string)$c['chat_id'], 'text' => mb_substr($text, 0, 3900), 'disable_web_page_preview' => 'true']);
  return is_array($r) && isset($r['message_id']) ? (int)$r['message_id'] : null;
}
function tg_send(string $text): bool { return tg_send_id($text) !== null; }
