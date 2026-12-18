<?php
// Filigrana Digital: daglig oppsummering til Telegram. Kjøres av cron (php report.php [antall døgn]) eller via report.php?key=<cron_key>.
// Inneholder kun anonym statistikk og spørsmål fra KI-assistenten (uten personopplysninger).
declare(strict_types=1);
require __DIR__ . '/tg.php';
$cli = PHP_SAPI === 'cli';
if (!$cli) header('Content-Type: text/plain; charset=utf-8');
$c = tg_cfg();
if ($c === null) { if (!$cli) http_response_code(503); echo "off\n"; exit; }
if (!$cli) {
  $k = (string)($c['cron_key'] ?? '');
  if ($k === '' || str_starts_with($k, 'BYTT_') || !hash_equals($k, (string)($_GET['key'] ?? ''))) { http_response_code(403); exit; }
}
$days = max(1, min(31, (int)($cli ? ($argv[1] ?? 1) : ($_GET['days'] ?? 1))));
$since = time() - $days * 86400;
$dir = __DIR__ . '/fg-data';

// KI-assistent: spørsmål
$q = []; $f = $dir . '/ai-log.jsonl';
if (is_file($f)) foreach (file($f, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) ?: [] as $ln) { $j = json_decode($ln, true); if (is_array($j) && ($j['t'] ?? 0) >= $since) $q[] = $j; }
$no = count(array_filter($q, fn($x) => ($x['l'] ?? '') === 'no')); $en = count($q) - $no; $fail = count(array_filter($q, fn($x) => empty($x['ok'])));
$cnt = []; foreach ($q as $x) { $k = mb_strtolower(trim(preg_replace('/\s+/u', ' ', (string)($x['q'] ?? ''))), 'UTF-8'); if ($k !== '') $cnt[$k] = ($cnt[$k] ?? 0) + 1; }
arsort($cnt);

// Henvendelser
$lead = ['contact' => 0, 'brief' => 0, 'accept' => 0]; $pk = [];
$lf = $dir . '/leads.json';
if (is_file($lf)) { $a = json_decode((string)file_get_contents($lf), true); if (is_array($a)) foreach ($a as $v) {
  if (($v['t'] ?? 0) >= $since && isset($v['name'])) { $lead['contact']++; $p = (string)($v['pkg'] ?? ''); if ($p !== '') $pk[$p] = ($pk[$p] ?? 0) + 1; }
  if (($v['brief'] ?? 0) >= $since) $lead['brief']++;
  if (($v['acc'] ?? 0) >= $since) $lead['accept']++;
} }

$t = "📊 Filigrana Digital · siste " . ($days === 1 ? '24 timer' : $days . ' døgn') . "\n\n";
$t .= "Henvendelser: " . $lead['contact'] . " · Briefer (gratis demo): " . $lead['brief'] . " · Akseptert: " . $lead['accept'] . "\n";
if ($pk) { $t .= 'Pakker: '; foreach ($pk as $p => $n) $t .= "$p ×$n  "; $t .= "\n"; }
$t .= "\nKI-assistent: " . count($q) . " spørsmål (NO $no · EN $en)" . ($fail ? " · $fail uten svar" : '') . "\n";
if ($cnt) {
  $t .= "\nOfte stilt / siste spørsmål:\n"; $i = 0;
  foreach ($cnt as $k => $n) { if (++$i > 12) break; $t .= '• ' . mb_substr($k, 0, 140) . ($n > 1 ? " ×$n" : '') . "\n"; }
} else $t .= "Ingen spørsmål i perioden.\n";
$ok = tg_send($t);
echo $ok ? "sent\n" : "failed\n";
