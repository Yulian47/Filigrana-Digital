<?php
// Filigrana Digital: live chat med et menneske. Besøkende skriver på nettsiden, meldingen går til Telegram-boten,
// og svaret (Reply i Telegram) vises i chat-vinduet via chat-reply.php (boten sender svaret videre). Samtaler lagres anonymt i fg-data/chat i 7 dager.
declare(strict_types=1);
ini_set('display_errors', '0'); error_reporting(E_ALL & ~E_DEPRECATED);
header('Content-Type: application/json; charset=utf-8'); header('Cache-Control: no-store'); header('X-Robots-Tag: noindex');
require_once __DIR__ . '/tg.php';
const HOSTS = ['filigranadigital.no', 'www.filigranadigital.no'];
function out(int $code, bool $ok, array $x = []): never { http_response_code($code); echo json_encode(['ok' => $ok] + $x, JSON_UNESCAPED_UNICODE); exit; }
function chat_dir(): string { $d = __DIR__ . '/fg-data/chat'; if (!is_dir($d)) { @mkdir($d, 0750, true); @file_put_contents(__DIR__ . '/fg-data/.htaccess', "Require all denied\n"); @file_put_contents($d . '/.htaccess', "Require all denied\n"); } return $d; }
function locked(string $file, callable $fn): array {
  $fp = @fopen($file, 'c+'); if (!$fp) return [];
  flock($fp, LOCK_EX); $raw = stream_get_contents($fp); $a = json_decode($raw ?: '[]', true); if (!is_array($a)) $a = [];
  $a = $fn($a); ftruncate($fp, 0); rewind($fp); fwrite($fp, json_encode($a, JSON_UNESCAPED_UNICODE)); fflush($fp); flock($fp, LOCK_UN); fclose($fp); return $a;
}
function valid_tid(string $t): bool { return (bool)preg_match('/^[a-f0-9]{24}$/', $t); }
if (tg_cfg() === null) out(503, false, ['err' => 'off']);
$origin = isset($_SERVER['HTTP_ORIGIN']) ? parse_url((string)$_SERVER['HTTP_ORIGIN'], PHP_URL_HOST) : null;
if ($origin !== null && $origin !== false && !in_array($origin, HOSTS, true)) out(403, false);
$dir = chat_dir(); $now = time();

// ── hent svar (poll): ?a=poll&tid=...&n=<antall svar mottatt hittil>
if ($_SERVER['REQUEST_METHOD'] === 'GET') {
  if (($_GET['a'] ?? '') !== 'poll') out(400, false);
  $tid = (string)($_GET['tid'] ?? ''); if (!valid_tid($tid)) out(400, false);
  $f = $dir . '/t_' . $tid . '.json'; if (!is_file($f)) out(200, true, ['msgs' => [], 'n' => 0]);
  $a = json_decode((string)file_get_contents($f), true); $o = array_values(array_filter($a['m'] ?? [], fn($m) => ($m['f'] ?? '') === 'o'));
  $n = max(0, (int)($_GET['n'] ?? 0));
  out(200, true, ['msgs' => array_map(fn($m) => (string)$m['x'], array_slice($o, $n)), 'n' => count($o)]);
}
if ($_SERVER['REQUEST_METHOD'] !== 'POST') out(405, false);

// ── send melding fra besøkende
$d = json_decode(file_get_contents('php://input', false, null, 0, 6000) ?: '', true);
if (!is_array($d) || ($d['a'] ?? '') !== 'send') out(400, false);
$text = trim(preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F]/', '', (string)($d['text'] ?? ''))); $text = mb_substr($text, 0, 600);
if ($text === '') out(400, false);
$lang = ($d['lang'] ?? 'no') === 'en' ? 'en' : 'no';
$page = mb_substr((string)(parse_url((string)($d['page'] ?? ''), PHP_URL_PATH) ?: ''), 0, 80);
// grenser: per besøkende (hashet IP, ikke lagret permanent) og per døgn totalt
$ip = hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . '|fg-chat'); $blocked = false;
locked($dir . '/_rate.json', function (array $a) use ($now, $ip, &$blocked) {
  foreach ($a as $k => $v) { $a[$k] = array_values(array_filter($v, fn($t) => $t > $now - 600)); if (!$a[$k]) unset($a[$k]); }
  $h = $a[$ip] ?? []; if (count($h) >= 12 || ($h && end($h) > $now - 2)) { $blocked = true; return $a; }
  $h[] = $now; $a[$ip] = $h; return $a;
});
if ($blocked) out(429, false, ['err' => 'rate']);
$over = false; locked($dir . '/_day-' . date('Ymd') . '.json', function (array $a) use (&$over) { $n = (int)($a['n'] ?? 0); if ($n >= 200) { $over = true; return $a; } $a['n'] = $n + 1; return $a; });
if ($over) out(429, false, ['err' => 'cap']);

$tid = (string)($d['tid'] ?? ''); $new = false;
if (!valid_tid($tid)) { $tid = bin2hex(random_bytes(12)); $new = true; }
$f = $dir . '/t_' . $tid . '.json'; if (!$new && !is_file($f)) $new = true;
$short = substr($tid, 0, 6);
$head = ($new ? '💬 Ny chat' : '💬 Chat') . " [$short] · " . $lang . ($page !== '' ? ' · ' . $page : '');
$mid = tg_send_id($head . "\n\n" . $text . "\n\n↩️ Svar med Reply på denne meldingen.");
if ($mid === null) out(502, false, ['err' => 'upstream']);
locked($f, function (array $a) use ($now, $lang, $page, $text, $mid) {
  if (!$a) $a = ['c' => $now, 'l' => $lang, 'p' => $page, 'm' => [], 'ids' => []];
  if (count($a['m']) < 60) $a['m'][] = ['f' => 'v', 't' => $now, 'x' => $text];
  $a['ids'][] = $mid; $a['u'] = $now; return $a;
});
locked($dir . '/_map.json', function (array $a) use ($mid, $tid, $now) { $a[(string)$mid] = [$tid, $now]; foreach ($a as $k => $v) if (($v[1] ?? 0) < $now - 7 * 86400) unset($a[$k]); return $a; });
if (random_int(1, 40) === 1) foreach (glob($dir . '/{t_*,_day-*}.json', GLOB_BRACE) ?: [] as $x) if (filemtime($x) < $now - 7 * 86400) @unlink($x);
out(200, true, ['tid' => $tid]);
