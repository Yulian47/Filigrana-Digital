<?php
// Filigrana Digital — kontaktskjema og brief. Sender e-post via PHP mail() på Simply.com.
// type=contact: lett til oss + automatisk svar til kunden med lenke til brief.html
// type=brief:   brief til oss + kort bekreftelse til kunden
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
const TO = 'post@filigranadigital.no';
const FROM = 'post@filigranadigital.no';
const SITE = 'https://www.filigranadigital.no';
const HOSTS = ['filigranadigital.no', 'www.filigranadigital.no'];

function out(int $code, bool $ok, array $x = []): never { http_response_code($code); echo json_encode(['ok' => $ok] + $x); exit; }
function clean(string $s, int $max): string { $s = trim(preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F]/', '', $s)); return mb_substr($s, 0, $max); }
function line(string $s): string { return trim(preg_replace('/[\r\n]+/', ' ', $s)); }
function esc(string $s): string { return htmlspecialchars($s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8'); }
/** Finner innstillingsfilen: mail-config.php (anbefalt), ellers mail-config.sample.php hvis passordet der er fylt inn. */
function mail_cfg(): ?array {
  foreach (['mail-config.php', 'mail-config.sample.php'] as $f) {
    $p = __DIR__ . '/' . $f; if (!is_file($p)) continue;
    $c = require $p; if (is_array($c) && !empty($c['user']) && !empty($c['pass']) && $c['pass'] !== 'FYLL_INN_PASSORDET_HER') return $c;
  }
  return null;
}
/** Minimal SMTP-klient (STARTTLS + AUTH LOGIN). Brukes når mail-config.php finnes; ellers faller send() tilbake til mail(). */
function smtp_read($fp): string { $r = ''; while (($l = fgets($fp, 1024)) !== false) { $r .= $l; if (strlen($l) < 4 || $l[3] === ' ') break; } return $r; }
function smtp_cmd($fp, string $c, string $ok): bool { if ($c !== '') fwrite($fp, $c . "\r\n"); $r = smtp_read($fp); $GLOBALS['SMTP_LAST'] = (str_starts_with($c, 'AUTH') || $c === '' ? $c : preg_replace('/^[A-Za-z0-9+\/=]{12,}$/', '[auth]', $c)) . ' => ' . trim($r); return str_starts_with($r, $ok); }
function smtp_send(string $to, string $data): bool {
  $c = mail_cfg(); if ($c === null) { $GLOBALS['SMTP_LAST'] = 'fant ingen mail-config.php med utfylt passord ved siden av send.php'; return false; }
  $host = $c['host'] ?? 'websmtp.simply.com'; $port = (int)($c['port'] ?? 587);
  $ctx = stream_context_create(['ssl' => ['verify_peer' => $c['verify'] ?? true, 'verify_peer_name' => $c['verify'] ?? true]]);
  $fp = @stream_socket_client("tcp://$host:$port", $en, $es, 15, STREAM_CLIENT_CONNECT, $ctx); if (!$fp) { $GLOBALS['SMTP_LAST'] = "kunne ikke koble til $host:$port ($es)"; return false; }
  stream_set_timeout($fp, 20);
  try {
    if (!str_starts_with(smtp_read($fp), '220')) return false;
    if (!smtp_cmd($fp, 'EHLO filigranadigital.no', '250')) return false;
    if (($c['starttls'] ?? true)) {
      if (!smtp_cmd($fp, 'STARTTLS', '220')) return false;
      if (!stream_socket_enable_crypto($fp, true, STREAM_CRYPTO_METHOD_TLS_CLIENT)) return false;
      if (!smtp_cmd($fp, 'EHLO filigranadigital.no', '250')) return false;
    }
    if (!smtp_cmd($fp, 'AUTH LOGIN', '334') || !smtp_cmd($fp, base64_encode($c['user']), '334') || !smtp_cmd($fp, base64_encode($c['pass']), '235')) return false;
    if (!smtp_cmd($fp, 'MAIL FROM:<' . FROM . '>', '250') || !smtp_cmd($fp, 'RCPT TO:<' . $to . '>', '25')) return false;
    if (!smtp_cmd($fp, 'DATA', '354')) return false;
    $data = preg_replace('/\r\n|\r|\n/', "\r\n", $data); $data = preg_replace('/^\./m', '..', $data);
    fwrite($fp, $data . "\r\n.\r\n"); $ok = str_starts_with(smtp_read($fp), '250');
    @fwrite($fp, "QUIT\r\n"); return $ok;
  } finally { @fclose($fp); }
}
function send(string $to, string $subject, string $body, array $extra, ?string $html = null): bool {
  $h = ['From: Filigrana Digital <' . FROM . '>', 'MIME-Version: 1.0', 'X-Mailer: filigranadigital.no'];
  if ($html !== null) {
    $b = 'fg_' . bin2hex(random_bytes(8));
    $h[] = 'Content-Type: multipart/alternative; boundary="' . $b . '"';
    $msg = "--$b\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($body))
         . "--$b\r\nContent-Type: text/html; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($html)) . "--$b--\r\n";
  } else { $h[] = 'Content-Type: text/plain; charset=UTF-8'; $h[] = 'Content-Transfer-Encoding: base64'; $msg = chunk_split(base64_encode($body)); }
  $subj = mb_encode_mimeheader($subject, 'UTF-8', 'B', "\r\n");
  // 1) autentisert SMTP (DKIM fra Simply) hvis mail-config.php finnes
  $full = implode("\r\n", array_merge(['Date: ' . date('r'), 'Message-ID: <' . bin2hex(random_bytes(10)) . '@filigranadigital.no>', 'To: ' . $to, 'Subject: ' . $subj], $h, $extra)) . "\r\n\r\n" . $msg;
  if (smtp_send($to, $full)) return true;
  error_log('FG-MAIL: SMTP ikke brukt, faller tilbake til mail(): ' . ($GLOBALS['SMTP_LAST'] ?? '?'));
  // 2) reserve: PHP mail()
  return mail($to, $subj, $msg, implode("\r\n", array_merge($h, $extra)), '-f' . FROM);
}
/** Pen HTML-e-post med knapper (kompatibel med Gmail/Outlook/Apple Mail): $buttons = [[tekst, url, 'primary'|'ghost'], ...] */
function mail_html(string $lang, string $first, array $paras, array $buttons, string $ref, string $copyLabel, string $copy, string $thanks, string $sign, string $mid = ''): string {
  $hi = $lang === 'en' ? 'Hi' : 'Hei';
  $refL = $lang === 'en' ? 'Your reference' : 'Din referanse';
  $p = ''; foreach ($paras as $t) { $p .= '<p class="tx" style="margin:0 0 16px;font:400 16px/1.6 Arial,Helvetica,sans-serif;color:#2a4452;">' . $t . '</p>'; }
  $btn = '';
  foreach ($buttons as [$label, $url, $kind, $note]) {
    if ($kind === 'primary') $st = 'background:#F2AA42;color:#0E222D;border:2px solid #F2AA42;'; else $st = 'background:#ffffff;color:#187C8C;border:2px solid #187C8C;';
    $btn .= '<tr><td align="center" style="padding:6px 0 4px;"><a class="' . ($kind === 'primary' ? 'btn-p' : 'btn-g') . '" href="' . esc($url) . '" style="display:block;max-width:360px;margin:0 auto;padding:16px 28px;border-radius:999px;font:700 15px Arial,Helvetica,sans-serif;letter-spacing:.06em;text-transform:uppercase;text-decoration:none;text-align:center;' . $st . '">' . esc($label) . '</a></td></tr>'
          . ($note !== '' ? '<tr><td class="note" align="center" style="padding:0 0 16px;font:400 13px Arial,Helvetica,sans-serif;color:#6b8290;">' . esc($note) . '</td></tr>' : '<tr><td style="height:12px;"></td></tr>');
  }
  $copyHtml = $copy !== '' ? '<div class="copy" style="margin:22px 0 0;padding:16px 18px;background:#f3f7f9;border-radius:12px;font:400 14px/1.55 Arial,Helvetica,sans-serif;color:#4b6573;"><b style="color:#0E222D;">' . esc($copyLabel) . '</b><br><br>' . nl2br(esc($copy)) . '</div>' : '';
  return '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark"><meta name="supported-color-schemes" content="light dark"><style>:root{color-scheme:light dark;supported-color-schemes:light dark}@media (prefers-color-scheme:dark){.bg{background:#04090d!important}.card{background:#0b161c!important}.tx{color:#c3d2d9!important}.h1{color:#f5fafc!important}.copy,.ck{background:#12222a!important;color:#9fb4be!important}.copy b,.ck b,.tx b,.h1 b{color:#f5fafc!important}.ft{border-top-color:#1f3340!important;color:#93a8b3!important}.btn-g{background:#0b161c!important;color:#62CCD7!important;border-color:#62CCD7!important}.note{color:#93a8b3!important}a.lk{color:#62CCD7!important}.ckrow{color:#c3d2d9!important}}[data-ogsc] .bg{background:#04090d!important}[data-ogsc] .card{background:#0b161c!important}[data-ogsc] .tx,[data-ogsc] .ckrow{color:#c3d2d9!important}[data-ogsc] .h1{color:#f5fafc!important}[data-ogsc] .copy,[data-ogsc] .ck{background:#12222a!important;color:#9fb4be!important}[data-ogsc] .ft{color:#93a8b3!important}</style></head>'
   . '<body class="bg" style="margin:0;padding:0;background:#eef3f6;"><table class="bg" role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#eef3f6;"><tr><td align="center" style="padding:24px 12px;">'
   . '<table class="card" role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px;background:#ffffff;border-radius:18px;overflow:hidden;">'
   . '<tr><td style="background:#0E222D;border-bottom:4px solid #F2AA42;padding:22px 32px;"><table role="presentation" cellpadding="0" cellspacing="0"><tr><td style="padding-right:14px;vertical-align:middle;"><a href="' . esc(SITE . '/' . $lang . '/') . '"><img src="' . esc(SITE) . '/assets/email-logo.png" width="52" height="52" alt="" style="display:block;border:0;outline:none;"></a></td><td style="vertical-align:middle;font:700 26px Arial,Helvetica,sans-serif;color:#ffffff;letter-spacing:-.01em;">Filigrana <span style="color:#62CCD7;">Digital</span></td></tr></table></td></tr>'
   . '<tr><td style="padding:32px 32px 12px;"><h1 class="h1" style="margin:0 0 18px;font:700 26px/1.25 Arial,Helvetica,sans-serif;color:#0E222D;">' . esc($hi . ' ' . $first) . ',</h1>' . $p . $mid
   . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:8px 0 8px;">' . $btn . '</table>'
   . '<p class="tx" style="margin:14px 0 0;font:400 14px/1.5 Arial,Helvetica,sans-serif;color:#4b6573;">' . esc($refL) . ': <b style="color:#0E222D;">' . esc($ref) . '</b></p>' . $copyHtml
   . '<p class="tx" style="margin:28px 0 8px;font:400 16px/1.6 Arial,Helvetica,sans-serif;color:#2a4452;">' . esc($thanks) . '<br><b>' . esc($sign) . '</b></p></td></tr>'
   . '<tr><td class="ft" style="padding:18px 32px 26px;border-top:1px solid #e3ebf0;font:400 13px/1.6 Arial,Helvetica,sans-serif;color:#7d929d;">Filigrana Digital · 4344 Bryne, Norge<br><a class="lk" href="mailto:post@filigranadigital.no" style="color:#187C8C;text-decoration:none;">post@filigranadigital.no</a> · +47 46 36 95 63 · <a class="lk" href="' . esc(SITE . '/' . $lang . '/') . '" style="color:#187C8C;text-decoration:none;">filigranadigital.no</a></td></tr>'
   . '</table></td></tr></table></body></html>';
}


/** Enkel lagring av henvendelser (kun navn, e-post, språk, pakke, tid) for én påminnelse om brief. Slettes etter 45 dager. */
function leads_path(): string { $d = __DIR__ . '/fg-data'; if (!is_dir($d)) { @mkdir($d, 0750, true); @file_put_contents($d . '/.htaccess', "Require all denied\n"); } return $d . '/leads.json'; }
function leads_update(callable $fn): void {
  $p = leads_path(); $fp = @fopen($p, 'c+'); if (!$fp) return;
  if (flock($fp, LOCK_EX)) {
    $raw = stream_get_contents($fp); $a = json_decode($raw ?: '[]', true); if (!is_array($a)) $a = [];
    $a = $fn($a); $cut = time() - 45 * 86400; foreach ($a as $k => $v) { if (($v['t'] ?? 0) < $cut) unset($a[$k]); }
    ftruncate($fp, 0); rewind($fp); fwrite($fp, json_encode($a, JSON_UNESCAPED_UNICODE)); fflush($fp); flock($fp, LOCK_UN);
  }
  fclose($fp);
}
function lead_mark(string $ref, array $set): void { leads_update(function (array $a) use ($ref, $set) { $a[$ref] = array_merge($a[$ref] ?? ['t' => time()], $set); return $a; }); }
function reminder_mail(string $lang, string $first, string $ref, string $pkg): array {
  $url = SITE . '/brief.html?l=' . $lang . '&ref=' . $ref . ($pkg !== '' ? '&pkg=' . $pkg : '');
  if ($lang === 'en') {
    $sub = 'Do you need help with the brief?'; $paras = ['A few days ago you contacted us, and we are ready to start as soon as we have your short brief. It takes about 2 minutes, and you can skip anything you are unsure of. Your draft is saved in your browser, so you can continue where you stopped.', 'If something is unclear, just reply to this email and we will help. This is the only reminder we send.'];
    $btn = [['Fill in the brief', $url, 'primary', 'takes about 2 minutes']]; $th = 'Warm regards,';
  } else {
    $sub = 'Trenger du hjelp med briefen?'; $paras = ['For noen dager siden tok du kontakt med oss, og vi er klare til å starte så snart vi har den korte briefen din. Den tar ca. 2 minutter, og du kan hoppe over det du er usikker på. Utkastet ditt lagres i nettleseren, så du kan fortsette der du slapp.', 'Er noe uklart, svar bare på denne e-posten, så hjelper vi deg. Dette er den eneste påminnelsen vi sender.'];
    $btn = [['Fyll ut briefen', $url, 'primary', 'tar ca. 2 minutter']]; $th = 'Vennlig hilsen';
  }
  $html = mail_html($lang, $first, $paras, $btn, $ref, '', '', $th, 'Filigrana Digital');
  $txt = ($lang === 'en' ? "Hi $first,\n\n" : "Hei $first,\n\n") . implode("\n\n", $paras) . "\n\n" . $btn[0][0] . ":\n$url\n\n" . ($lang === 'en' ? 'Your reference' : 'Din referanse') . ": $ref\n\n$th\nFiligrana Digital\npost@filigranadigital.no";
  return [$sub, $txt, $html];
}
/** Sender én påminnelse til henvendelser eldre enn 3 dager (maks 14) uten brief eller aksept. Returnerer antall sendt. */
function run_reminders(): int {
  $due = []; $now = time();
  leads_update(function (array $a) use (&$due, $now) {
    foreach ($a as $ref => $v) {
      if (!empty($v['brief']) || !empty($v['acc']) || !empty($v['rem']) || !empty($v['chk']) || empty($v['email'])) continue;
      $age = $now - ($v['t'] ?? $now); if ($age < 3 * 86400 || $age > 14 * 86400) continue;
      $a[$ref]['rem'] = $now; $due[$ref] = $v;
    }
    return $a;
  });
  $n = 0;
  foreach ($due as $ref => $v) {
    $first = mb_convert_case(trim(preg_split('/\s+/u', (string)($v['name'] ?? ''))[0]), MB_CASE_TITLE, 'UTF-8'); $lang = ($v['lang'] ?? 'no') === 'en' ? 'en' : 'no';
    if ($first === '') $first = $lang === 'en' ? 'there' : 'der';
    [$sub, $txt, $html] = reminder_mail($lang, $first, (string)$ref, (string)($v['pkg'] ?? ''));
    if (send((string)$v['email'], $sub, $txt, ['Reply-To: Filigrana Digital <' . TO . '>', 'Auto-Submitted: auto-generated'], $html)) $n++;
    else { leads_update(function (array $a) use ($ref) { if (isset($a[$ref])) unset($a[$ref]['rem']); return $a; }); error_log('FG-MAIL: kunne ikke sende påminnelse ' . $ref); }
  }
  return $n;
}

// cron: https://www.filigranadigital.no/send.php?cron=NØKKEL (nøkkel = 'cron_key' i mail-config.php), kjøres f.eks. hver time
if ($_SERVER['REQUEST_METHOD'] === 'GET' && isset($_GET['cron'])) {
  $k = (string)(mail_cfg()['cron_key'] ?? '');
  if ($k === '' || str_starts_with($k, 'BYTT_') || !hash_equals($k, (string)$_GET['cron'])) out(403, false);
  out(200, true, ['sent' => run_reminders()]);
}
if (isset($_GET['diag'])) { // SMTP-test uten å sende e-post (krever cron_key). Viser aldri passordet.
  $cfg = mail_cfg(); $k = (string)(($cfg['cron_key'] ?? '')); if ($k === '' || !hash_equals($k, (string)$_GET['diag'])) out(403, false);
  $cfg2 = null; foreach (['mail-config.php', 'mail-config.sample.php'] as $f) if (is_file(__DIR__ . '/' . $f)) $cfg2 = $f;
  $r = ['config_file' => $cfg2, 'host' => $cfg['host'] ?? null, 'user' => $cfg['user'] ?? null, 'pass_length' => strlen((string)($cfg['pass'] ?? ''))];
  $fp = @stream_socket_client('tcp://' . ($cfg['host'] ?? 'websmtp.simply.com') . ':' . (int)($cfg['port'] ?? 587), $en, $es, 10);
  if (!$fp) out(200, false, $r + ['step' => 'connect', 'error' => $es]);
  stream_set_timeout($fp, 10); $ok = str_starts_with(smtp_read($fp), '220'); $r['step'] = 'banner';
  if ($ok && smtp_cmd($fp, 'EHLO filigranadigital.no', '250')) { $r['step'] = 'ehlo'; if (smtp_cmd($fp, 'STARTTLS', '220')) { $r['step'] = 'starttls'; if (@stream_socket_enable_crypto($fp, true, STREAM_CRYPTO_METHOD_TLS_CLIENT) && smtp_cmd($fp, 'EHLO filigranadigital.no', '250')) { $r['step'] = 'tls'; $a = smtp_cmd($fp, 'AUTH LOGIN', '334') && smtp_cmd($fp, base64_encode($cfg['user']), '334') && smtp_cmd($fp, base64_encode($cfg['pass']), '235'); $r['step'] = $a ? 'auth_ok' : 'auth_failed'; } } }
  $r['last'] = preg_replace('/[A-Za-z0-9+\/=]{20,}/', '[x]', (string)($GLOBALS['SMTP_LAST'] ?? '')); @fclose($fp);
  out(200, ($r['step'] ?? '') === 'auth_ok', $r);
}
if ($_SERVER['REQUEST_METHOD'] !== 'POST') out(405, false);
$o = parse_url($_SERVER['HTTP_ORIGIN'] ?? '', PHP_URL_HOST);
if ($o !== null && $o !== false && !in_array($o, HOSTS, true)) out(403, false);

$d = json_decode(file_get_contents('php://input', false, null, 0, 120000) ?: '', true);
if (!is_array($d)) out(400, false);
if (!empty($d['website'])) out(200, true); // honeypot

$type = in_array($d['type'] ?? '', ['brief', 'accept'], true) ? $d['type'] : 'contact';
$lang = in_array($d['lang'] ?? ($d['language'] ?? ''), ['no', 'en'], true) ? ($d['lang'] ?? $d['language']) : 'no';
$name = line(clean((string)($d['name'] ?? ''), 120));
$email = line(clean((string)($d['email'] ?? ''), 160));
$subject = line(clean((string)($d['subject'] ?? 'Ny prosjektforespørsel'), 180));
$body = clean((string)($d['body'] ?? ''), $type === 'accept' ? 60000 : 12000);
if ($name === '' || $body === '') out(422, false, ['err' => 'fields']);
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) out(422, false, ['err' => 'email']);

$f = sys_get_temp_dir() . '/fg_rl_' . sha1(($_SERVER['REMOTE_ADDR'] ?? '') . $type);
if (is_file($f) && time() - filemtime($f) < 20) out(429, false, ['err' => 'rate']);
@touch($f);

// referanse som kobler henvendelse og brief
$ref = preg_replace('/[^A-Za-z0-9]/', '', (string)($d['ref'] ?? ''));
$ref = $ref !== '' ? strtoupper(substr($ref, 0, 12)) : strtoupper(substr(bin2hex(random_bytes(3)), 0, 6));
$pkg = preg_replace('/[^A-Za-z0-9_-]/', '', (string)($d['package'] ?? ''));
// gratis sjekk av synlighet (Google og AI-søk): eget svar, ingen brief-påminnelse
$check = $type === 'contact' && !empty($d['check']);
$site = line(clean((string)($d['site'] ?? ''), 200));

// aksept: legg til serverside bevis og logg
if ($type === 'accept') {
  $m = is_array($d['meta'] ?? null) ? $d['meta'] : [];
  $org = preg_replace('/\D/', '', (string)($m['org'] ?? ''));
  if (strlen($org) !== 9) out(422, false, ['err' => 'org']);
  $now = new DateTimeImmutable('now', new DateTimeZone('Europe/Oslo'));
  $proof = "=== Bevis / Proof ===\nTidspunkt / Time: " . $now->format('Y-m-d H:i:s T') . "\nIP: " . ($_SERVER['REMOTE_ADDR'] ?? '') . "\nUser-Agent: " . line((string)($_SERVER['HTTP_USER_AGENT'] ?? '')) . "\nRef: $ref\n\n";
  $body = $proof . $body;
  $dir = __DIR__ . '/accept-log';
  if (!is_dir($dir)) { @mkdir($dir, 0750, true); @file_put_contents($dir . '/.htaccess', "Require all denied\n"); }
  @file_put_contents($dir . '/log.jsonl', json_encode(['t' => $now->format('c'), 'ip' => $_SERVER['REMOTE_ADDR'] ?? '', 'ua' => $_SERVER['HTTP_USER_AGENT'] ?? '', 'ref' => $ref, 'name' => $name, 'email' => $email, 'company' => line((string)($m['company'] ?? '')), 'org' => $org, 'role' => line((string)($m['role'] ?? '')), 'version' => line((string)($m['version'] ?? '')), 'hash' => line((string)($m['hash'] ?? '')), 'pkg' => $pkg !== '' ? $pkg : preg_replace('/[^A-Za-z0-9_-]/', '', (string)($m['pkg'] ?? ''))], JSON_UNESCAPED_UNICODE) . "\n", FILE_APPEND | LOCK_EX);
}

// 1) til oss
$ownSubject = $type === 'contact' ? '[' . $ref . '] ' . ($check ? 'Gratis sjekk av nettside — ' . $name : $subject) : $subject;
$ownBody = ($type === 'contact' ? "Ref: $ref\n" : '') . $body;
$pkg = $pkg !== '' ? $pkg : preg_replace('/[^A-Za-z0-9_-]/', '', (string)(($d['meta']['pkg'] ?? '')));
if ($type === 'contact') lead_mark($ref, ['t' => time(), 'name' => $name, 'email' => $email, 'lang' => $lang, 'pkg' => $pkg] + ($check ? ['chk' => 1] : []));
elseif ($type === 'brief') lead_mark($ref, ['brief' => time()]);
elseif ($type === 'accept') lead_mark($ref, ['acc' => time()]);
if ($type === 'brief') $ownBody .= "\n\n---\nDemo innen 3 dager. Etter godkjent demo, send kunden avtalelenken:\n" . SITE . '/aksept.html?l=' . $lang . '&ref=' . $ref . ($pkg !== '' ? '&pkg=' . $pkg : '') . "\n";
$ok = send(TO, $ownSubject, $ownBody, ['Reply-To: ' . $name . ' <' . $email . '>']);
if (!$ok) out(500, false);
$cc = (mail_cfg()['copy'] ?? ''); // valgfri direkte kopi (se mail-config.php)
if ($cc !== '' && filter_var($cc, FILTER_VALIDATE_EMAIL)) { @send($cc, $ownSubject, $ownBody, ['Reply-To: ' . $name . ' <' . $email . '>']); }

// 2) automatisk svar til kunden
$first = mb_convert_case(trim(preg_split('/\s+/u', $name)[0]), MB_CASE_TITLE, 'UTF-8'); // звертання на ім'я, з великої літери
if ($first === '') $first = $lang === 'en' ? 'there' : 'der';
$acceptUrl = SITE . '/aksept.html?l=' . $lang . '&ref=' . $ref . ($pkg !== '' ? '&pkg=' . $pkg : '');
$briefUrl = SITE . '/brief.html?l=' . $lang . '&ref=' . $ref . ($pkg !== '' ? '&pkg=' . $pkg : '');
$html = null;
if ($check) {
  $sx = $site !== '' ? ($lang === 'en' ? 'your website (' . $site . ')' : 'nettsiden din (' . $site . ')') : ($lang === 'en' ? 'your website' : 'nettsiden din');
  if ($lang === 'en') {
    $cs = 'We have received your free check, ' . $first . ' – report within 3 days';
    $P = ['Thank you for your request! We have taken ' . esc($sx) . ' in for a <b>free check</b>.',
          'We look at how your business is found on Google and in AI search such as ChatGPT: speed, structure, texts, Google Business Profile and technical SEO.',
          'Within <b>3 days</b> you will receive a short report by email, with what works, what can be improved and our recommendations.',
          'The check is free and without obligation. If you would like us to fix the findings afterwards, it costs from <b>3 900 NOK</b> excl. VAT, and you decide.'];
    $cb = "Hi $first,\n\n" . html_entity_decode(strip_tags(implode("\n\n", $P)), ENT_QUOTES, 'UTF-8') . "\n\nYour reference: $ref\n\n---\nA copy of what you sent us:\n\n$body\n\n---\n\nKind regards,\nFiligrana Digital\npost@filigranadigital.no\n" . SITE . "/en/\n\nThis is an automatic message, but you are welcome to reply to it directly.";
    $html = mail_html('en', $first, $P, [], $ref, 'A copy of what you sent us', $body, 'Kind regards,', 'Filigrana Digital');
  } else {
    $cs = 'Vi har mottatt din gratis sjekk, ' . $first . ' – rapport innen 3 dager';
    $P = ['Takk for forespørselen! Vi har tatt ' . esc($sx) . ' inn til en <b>gratis sjekk</b>.',
          'Vi ser på hvordan bedriften din blir funnet på Google og i AI-søk som ChatGPT: hastighet, struktur, tekster, Google Business Profile og teknisk SEO.',
          'Innen <b>3 dager</b> får du en kort rapport på e-post, med hva som fungerer, hva som kan bli bedre og våre anbefalinger.',
          'Sjekken er gratis og uforpliktende. Vil du at vi retter funnene etterpå, koster det fra <b>3 900 kr</b> eks. mva., og det er du som bestemmer.'];
    $cb = "Hei $first,\n\n" . html_entity_decode(strip_tags(implode("\n\n", $P)), ENT_QUOTES, 'UTF-8') . "\n\nDin referanse: $ref\n\n---\nEn kopi av det du sendte oss:\n\n$body\n\n---\n\nVennlig hilsen\nFiligrana Digital\npost@filigranadigital.no\n" . SITE . "/no/\n\nDette er en automatisk melding, men du kan gjerne svare direkte på den.";
    $html = mail_html('no', $first, $P, [], $ref, 'En kopi av det du sendte oss', $body, 'Vennlig hilsen', 'Filigrana Digital');
  }
} elseif ($type === 'contact') {
  if ($lang === 'en') {
    $cs = 'Welcome to Filigrana Digital, ' . $first . ' – one quick step to get started';
    $cb = "Hi $first,\n\nWelcome – and thank you for getting in touch! You are now in good hands at Filigrana Digital. We have received your enquiry and will reply personally within one business day.\n\n"
        . "So that we can prepare properly and understand you and your business from the very start, we would like to ask you for one small favour: a short brief. It takes about 2 minutes of your time, and your answers help us shape a website that fits your business, wins you customers and is found on Google. Skip anything you are unsure of – we will go through it together.\n\n"
        . "Fill in the brief here:\n$briefUrl\n\n"
        . "Your reference: $ref (please keep it in any correspondence)\n\n"
        . "---\nA copy of what you sent us:\n\n$body\n\n---\n\n"
        . "Warm regards,\nFiligrana Digital\n4344 Bryne, Norway\npost@filigranadigital.no\n" . SITE . "/en/\n\nThis is an automatic message, but you are welcome to reply to it directly.";
  } else {
    $cs = 'Velkommen til Filigrana Digital, ' . $first . ' – ett raskt steg for å komme i gang';
    $cb = "Hei $first,\n\nVelkommen – og takk for at du tok kontakt! Du er nå i gode hender hos Filigrana Digital. Vi har mottatt henvendelsen din og svarer deg personlig innen én virkedag.\n\n"
        . "For at vi skal være godt forberedt, og forstå deg og virksomheten din fra første stund, har vi en liten bønn: en kort brief. Den tar ca. 2 minutter av tiden din, og svarene hjelper oss å lage en nettside som passer virksomheten din, gir deg kunder og blir funnet på Google. Hopp over det du er usikker på – vi går gjennom det sammen.\n\n"
        . "Fyll ut briefen her:\n$briefUrl\n\n"
        . "Din referanse: $ref (oppgi den gjerne i videre korrespondanse)\n\n"
        . "---\nEn kopi av det du sendte oss:\n\n$body\n\n---\n\n"
        . "Vennlig hilsen\nFiligrana Digital\n4344 Bryne\npost@filigranadigital.no\n" . SITE . "/no/\n\nDette er en automatisk melding, men du kan gjerne svare direkte på den.";
  }
  if ($lang === 'en') {
    $html = mail_html('en', $first, [
      'Welcome – and thank you for getting in touch! You are now in good hands at Filigrana Digital. We have received your enquiry and will reply personally within <b>one business day</b>.',
      'So that we can prepare properly and understand you and your business from the very start, we would like to ask you for one small favour: a <b>short brief</b>. It takes about 2 minutes, and your answers help us shape a website that fits your business, wins you customers and is found on Google. Skip anything you are unsure of – we will go through it together.',
    ], [['Fill in the brief', $briefUrl, 'primary', 'takes about 2 minutes']], $ref, 'A copy of what you sent us', $body, 'Warm regards,', 'Filigrana Digital');
  } else {
    $html = mail_html('no', $first, [
      'Velkommen – og takk for at du tok kontakt! Du er nå i gode hender hos Filigrana Digital. Vi har mottatt henvendelsen din og svarer deg personlig innen <b>én virkedag</b>.',
      'For at vi skal være godt forberedt, og forstå deg og virksomheten din fra første stund, har vi en liten bønn: en <b>kort brief</b>. Den tar ca. 2 minutter, og svarene hjelper oss å lage en nettside som passer virksomheten din, gir deg kunder og blir funnet på Google. Hopp over det du er usikker på – vi går gjennom det sammen.',
    ], [['Fyll ut briefen', $briefUrl, 'primary', 'tar ca. 2 minutter']], $ref, 'En kopi av det du sendte oss', $body, 'Vennlig hilsen', 'Filigrana Digital');
  }
} elseif ($type === 'accept') {
  $cut = strpos($body, "\n=== ", 5); $copyTxt = $cut !== false ? trim(substr($body, 0, $cut)) : $body;
  $L = ['no' => ['sub' => 'Bekreftelse på aksept og neste steg – Filigrana Digital', 'p' => ['Takk! Du har godtatt vilkårene og tilbudet fra Filigrana Digital. En kopi av akseptet og vilkårene står nederst i denne e-posten.', '<b>Neste steg:</b> du får faktura for første delbetaling (50 %), og vi starter arbeidet så snart den er betalt. For at vi ikke skal miste tid, kan du allerede nå sende oss materialet under.'],
         'ckT' => 'Sjekkliste: dette trenger vi fra deg', 'ck' => [['Logo', 'helst som SVG eller PNG i høy oppløsning, og fargene/skriften dere bruker, hvis dere har dem'], ['Bilder', 'egne bilder av virksomhet, produkter eller team (du må ha rett til å bruke dem)'], ['Tekster', 'hvis pakken din forutsetter at du leverer dem, ellers tar vi dem i briefen'], ['Tilgang til domenet', 'innlogging hos domeneleverandøren, eller overføringskode. Domenet skal ligge i ditt navn'], ['Google Business Profile', 'hvis dere har en: legg post@filigranadigital.no til som administrator'], ['Kontaktinfo', 'åpningstider, adresse (hvis ønskelig vist) og lenker til sosiale medier']],
         'rep' => 'Svar på denne e-posten med filene, eller send en lenke til en delt mappe. Del aldri passord i e-post: send tilgang på en måte vi avtaler sammen.', 'cl' => 'Kopi av akseptet', 'th' => 'Vennlig hilsen'],
        'en' => ['sub' => 'Confirmation of acceptance and next steps – Filigrana Digital', 'p' => ['Thank you! You have accepted the terms and offer from Filigrana Digital. A copy of the acceptance and the terms is at the bottom of this email.', '<b>Next step:</b> you will receive an invoice for the first payment (50%), and we start as soon as it is paid. To save time, you can already send us the material below.'],
         'ckT' => 'Checklist: what we need from you', 'ck' => [['Logo', 'preferably as SVG or high-resolution PNG, plus your colours and fonts if you have them'], ['Photos', 'your own photos of the business, products or team (you must have the right to use them)'], ['Texts', 'if your package requires you to supply them; otherwise we cover this in the brief'], ['Domain access', 'login at your domain provider, or a transfer code. The domain must be registered in your name'], ['Google Business Profile', 'if you have one: add post@filigranadigital.no as a manager'], ['Contact details', 'opening hours, address (if you want it shown) and links to social media']],
         'rep' => 'Reply to this email with the files, or send a link to a shared folder. Never share passwords by email: we will agree on a safe way to hand over access.', 'cl' => 'Copy of the acceptance', 'th' => 'Kind regards']][$lang];
  $cs = $L['sub'];
  $ckTxt = ''; $ckHtml = '';
  foreach ($L['ck'] as [$a, $b]) { $ckTxt .= "[ ] $a: $b\n"; $ckHtml .= '<tr><td class="ckrow" valign="top" style="padding:7px 10px 7px 0;font:700 15px Arial,Helvetica,sans-serif;color:#187C8C;width:22px;">&#9744;</td><td class="ckrow" style="padding:7px 0;font:400 15px/1.5 Arial,Helvetica,sans-serif;color:#2a4452;"><b>' . esc($a) . '</b> – ' . esc($b) . '</td></tr>'; }
  $mid = '<div class="ck" style="margin:6px 0 18px;padding:16px 18px;background:#f3f7f9;border-radius:12px;"><p class="tx" style="margin:0 0 8px;font:700 16px Arial,Helvetica,sans-serif;color:#0E222D;">' . esc($L['ckT']) . '</p><table role="presentation" cellpadding="0" cellspacing="0" width="100%">' . $ckHtml . '</table><p class="tx" style="margin:10px 0 0;font:400 14px/1.5 Arial,Helvetica,sans-serif;color:#4b6573;">' . esc($L['rep']) . '</p></div>';
  $cb = ($lang === 'en' ? 'Hi' : 'Hei') . " $first,\n\n" . strip_tags(str_replace('<b>', '', implode("\n\n", $L['p']))) . "\n\n" . $L['ckT'] . ":\n" . $ckTxt . "\n" . $L['rep'] . "\n\nRef: $ref\n\n" . $L['th'] . "\nFiligrana Digital\npost@filigranadigital.no\n\n---\n$body";
  $html = mail_html($lang, $first, $L['p'], [], $ref, $L['cl'], $copyTxt, $L['th'], 'Filigrana Digital', $mid);
} else {
  if ($lang === 'no') { $cs = 'Takk for briefen – demoen din kommer innen 3 dager'; $cb = "Hei $first,\n\nTakk! Vi har mottatt briefen din (ref. $ref).\n\nDu får en gratis demo av forsiden din innen 3 dager. Liker du den, sender vi deg avtalen (tilbud og vilkår) som du godtar elektronisk, og du velger å betale samlet (50 % ved aksept og 50 % ved lansering) eller i 12 like månedlige betalinger uten renter og gebyrer. Deretter bygger vi resten av nettsiden. Er ikke demoen noe for deg, skylder du ingenting.\n\nVennlig hilsen\nFiligrana Digital\npost@filigranadigital.no\n" . SITE . "/no/"; }
  else { $cs = 'Thank you for the brief – your demo arrives within 3 days'; $cb = "Hi $first,\n\nThank you! We have received your brief (ref. $ref).\n\nYou will get a free demo of your front page within 3 days. If you like it, we send you the agreement (offer and terms), which you accept electronically, and you choose to pay in full (50% on acceptance and 50% at launch) or in 12 equal monthly payments with no interest and no fees. Then we build the rest of the website. If the demo is not for you, you owe nothing.\n\nKind regards\nFiligrana Digital\npost@filigranadigital.no\n" . SITE . "/en/"; }
}
if ($type === 'brief') { $html = mail_html($lang, $first, $lang === 'en' ? ['Thank you! We have received your brief.', 'You will get a <b>free demo of your front page within 3 days</b>. If you like it, we send you the agreement (offer and terms), which you accept online, and you choose to pay in full or in 12 equal monthly payments with no interest. Then we build the rest of the website. If the demo is not for you, you owe nothing.'] : ['Takk! Vi har mottatt briefen din.', 'Du får en <b>gratis demo av forsiden din innen 3 dager</b>. Liker du den, sender vi deg avtalen (tilbud og vilkår), som du godtar elektronisk, og du velger å betale samlet eller i 12 like månedlige betalinger uten renter. Deretter bygger vi resten av nettsiden. Er ikke demoen noe for deg, skylder du ingenting.'], [], $ref, '', '', $lang === 'en' ? 'Kind regards,' : 'Vennlig hilsen', 'Filigrana Digital'); }
@send($email, $cs, $cb, ['Reply-To: Filigrana Digital <' . TO . '>', 'Auto-Submitted: auto-replied'], $html);
// svar først, deretter (hvis PHP-FPM) kjør ev. påminnelser i bakgrunnen, maks én gang i timen
http_response_code(200); echo json_encode(['ok' => true, 'ref' => $ref]);
if (function_exists('fastcgi_finish_request')) fastcgi_finish_request();
// varsel til Telegram-boten (kun type, pakke og språk, uten kontaktopplysninger)
try { if (is_file(__DIR__ . '/tg.php')) { require_once __DIR__ . '/tg.php'; tg_send(($type === 'brief' ? '📝 Ny brief (gratis demo)' : ($type === 'accept' ? '✅ Akseptert tilbud' : ($check ? '🔎 Gratis sjekk av nettside' : '🔔 Ny henvendelse'))) . " · ref $ref" . ($pkg !== '' ? " · pakke: $pkg" : '') . " · språk: $lang"); } } catch (Throwable $e) { error_log('FG-TG: ' . $e->getMessage()); }
if (function_exists('fastcgi_finish_request')) {
  $lf = sys_get_temp_dir() . '/fg_rem_' . sha1(__DIR__);
  if (!is_file($lf) || time() - filemtime($lf) > 3600) { @touch($lf); try { run_reminders(); } catch (Throwable $e) { error_log('FG-MAIL reminders: ' . $e->getMessage()); } }
}
exit;
