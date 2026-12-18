<?php
// Filigrana Digital: mottar svar fra Telegram-boten (webhook) og legger dem i riktig chat-samtale. Kun meldinger fra din egen chat godtas.
// Engangsoppsett: åpne tg-hook.php?setup=<cron_key> i nettleseren (registrerer webhooken uten å vise token).
declare(strict_types=1);
ini_set('display_errors', '0'); error_reporting(E_ALL & ~E_DEPRECATED);
require_once __DIR__ . '/tg.php';
const SITE = 'https://www.filigranadigital.no';
$c = tg_cfg(); if ($c === null) { http_response_code(503); exit; }
function chat_dir(): string { $d = __DIR__ . '/fg-data/chat'; if (!is_dir($d)) { @mkdir($d, 0750, true); @file_put_contents(__DIR__ . '/fg-data/.htaccess', "Require all denied\n"); @file_put_contents($d . '/.htaccess', "Require all denied\n"); } return $d; }
function locked(string $file, callable $fn): array {
  $fp = @fopen($file, 'c+'); if (!$fp) return [];
  flock($fp, LOCK_EX); $raw = stream_get_contents($fp); $a = json_decode($raw ?: '[]', true); if (!is_array($a)) $a = [];
  $a = $fn($a); ftruncate($fp, 0); rewind($fp); fwrite($fp, json_encode($a, JSON_UNESCAPED_UNICODE)); fflush($fp); flock($fp, LOCK_UN); fclose($fp); return $a;
}
$secret = (string)($c['hook_secret'] ?? '');
// ── engangsoppsett
if (isset($_GET['setup'])) {
  header('Content-Type: text/plain; charset=utf-8');
  $k = (string)($c['cron_key'] ?? '');
  if ($k === '' || str_starts_with($k, 'BYTT_') || !hash_equals($k, (string)$_GET['setup'])) { http_response_code(403); exit; }
  if ($secret === '' || str_starts_with($secret, 'BYTT_')) { echo "Fyll inn hook_secret i tg-config.php først.\n"; exit; }
  $r = tg_api('setWebhook', ['url' => SITE . '/tg-hook.php', 'secret_token' => $secret, 'allowed_updates' => json_encode(['message'])]);
  echo $r === null ? "feilet (se feillogg)\n" : "webhook registrert\n"; exit;
}
// ── innkommende oppdatering fra Telegram
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { http_response_code(405); exit; }
if ($secret === '' || !hash_equals($secret, (string)($_SERVER['HTTP_X_TELEGRAM_BOT_API_SECRET_TOKEN'] ?? ''))) { http_response_code(403); exit; }
$u = json_decode(file_get_contents('php://input', false, null, 0, 20000) ?: '', true);
$msg = is_array($u) ? ($u['message'] ?? null) : null;
http_response_code(200);
if (!is_array($msg) || (string)($msg['chat']['id'] ?? '') !== (string)$c['chat_id'] || !isset($msg['text'])) exit;   // kun din egen chat
$text = mb_substr(trim(preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F]/', '', (string)$msg['text'])), 0, 1000); if ($text === '') exit;
$dir = chat_dir(); $now = time(); $tid = '';
$rid = (string)($msg['reply_to_message']['message_id'] ?? '');
if ($rid !== '') { $map = json_decode((string)@file_get_contents($dir . '/_map.json'), true); $tid = (string)($map[$rid][0] ?? ''); }
if ($tid === '') {   // ikke Reply: bruk eneste aktive samtale siste 30 min, ellers be om Reply
  $act = []; foreach (glob($dir . '/t_*.json') ?: [] as $f) { $a = json_decode((string)@file_get_contents($f), true); if (is_array($a) && ($a['u'] ?? 0) > $now - 1800) $act[] = basename($f, '.json'); }
  if (count($act) === 1) $tid = substr($act[0], 2);
  else { tg_send('Bruk «Reply» på chat-meldingen du vil svare på' . (count($act) > 1 ? ' (det er ' . count($act) . ' aktive samtaler).' : ' (ingen aktiv samtale siste 30 min).')); exit; }
}
if (!preg_match('/^[a-f0-9]{24}$/', $tid) || !is_file($dir . '/t_' . $tid . '.json')) exit;
locked($dir . '/t_' . $tid . '.json', function (array $a) use ($now, $text) { if (count($a['m'] ?? []) < 60) $a['m'][] = ['f' => 'o', 't' => $now, 'x' => $text]; $a['u'] = $now; return $a; });
