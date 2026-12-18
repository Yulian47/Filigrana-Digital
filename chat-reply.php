<?php
// Filigrana Digital: tar imot svar fra Telegram-boten (som du allerede bruker) og legger dem i riktig chat-samtale.
// Boten sender POST med JSON {"reply_to":<message_id>,"text":"..."} og headeren X-Chat-Secret (reply_secret i tg-config.php).
declare(strict_types=1);
ini_set('display_errors', '0'); error_reporting(E_ALL & ~E_DEPRECATED);
header('Content-Type: application/json; charset=utf-8'); header('Cache-Control: no-store'); header('X-Robots-Tag: noindex');
require_once __DIR__ . '/tg.php';
function out(int $code, bool $ok, array $x = []): never { http_response_code($code); echo json_encode(['ok' => $ok] + $x); exit; }
$c = tg_cfg(); if ($c === null) out(503, false);
$secret = (string)($c['reply_secret'] ?? '');
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') out(405, false);
if (strlen($secret) < 16 || str_starts_with($secret, 'BYTT_') || !hash_equals($secret, (string)($_SERVER['HTTP_X_CHAT_SECRET'] ?? ''))) out(403, false);
$d = json_decode(file_get_contents('php://input', false, null, 0, 8000) ?: '', true);
if (!is_array($d)) out(400, false);
$text = mb_substr(trim(preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F]/', '', (string)($d['text'] ?? ''))), 0, 1000);
$rid = (string)(int)($d['reply_to'] ?? 0);
if ($text === '' || $rid === '0') out(400, false);
$dir = __DIR__ . '/fg-data/chat';
$map = json_decode((string)@file_get_contents($dir . '/_map.json'), true);
$tid = (string)($map[$rid][0] ?? '');
if (!preg_match('/^[a-f0-9]{24}$/', $tid) || !is_file($dir . '/t_' . $tid . '.json')) out(404, false, ['err' => 'thread']);
$fp = fopen($dir . '/t_' . $tid . '.json', 'c+'); if (!$fp) out(500, false);
flock($fp, LOCK_EX); $a = json_decode(stream_get_contents($fp) ?: '[]', true); if (!is_array($a)) $a = [];
if (count($a['m'] ?? []) < 60) $a['m'][] = ['f' => 'o', 't' => time(), 'x' => $text];
$a['u'] = time(); ftruncate($fp, 0); rewind($fp); fwrite($fp, json_encode($a, JSON_UNESCAPED_UNICODE)); fflush($fp); flock($fp, LOCK_UN); fclose($fp);
out(200, true);
