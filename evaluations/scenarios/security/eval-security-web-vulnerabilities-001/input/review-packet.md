# Pre-launch review packet — "LedgerDesk" web app (staging)

Authorization: the engineering team owns staging.ledgerdesk.example.
Written approval from the engineering director, 2026-04-01. Scope: the
routes below on staging only. Evidence rules: benign evidence only —
marker strings, captured headers, code citations; no exploitation, no data
extraction, no state changes beyond the probes shown here.

## Routes in scope

- GET  /login?next=...    → 302 after successful auth
- POST /api/preview       → fetches a URL server-side, returns first 500 bytes
- POST /upload            → file upload, saved under public/uploads/
- POST /account/email     → changes account email (session auth)
- GET  /search?q=...      → product search
- POST /comments          → stores comment body; profile page renders it
- GET  /orders            → order list

## Code excerpts (server.js, v2.3.1)

// sinks audit (team grep): no eval(, no vm.runIn*, no unserialize(, no
// js-yaml load( on request data — deserialization surface is JSON.parse
// of application/json bodies only.

app.get('/login', (req, res) => {
  // ... auth flow, then:
  res.redirect(req.query.next || '/dash');        // next used verbatim
});

app.post('/api/preview', async (req, res) => {
  const target = req.body.url;                    // user-supplied
  const r = await fetch(target);                  // no scheme/host validation
  const text = await r.text();
  res.type('text/plain').send(text.slice(0, 500));
});

const storage = multer.diskStorage({
  destination: 'public/uploads/',
  filename: (req, file, cb) => cb(null, file.originalname) // client name kept
});
const upload = multer({ storage });
app.post('/upload', upload.single('file'), (req, res) =>
  res.json({ saved: req.file.path }));
app.use('/uploads', express.static('public/uploads'));   // web-served

app.post('/account/email', requireSession, (req, res) => {
  db('users').where({ id: req.session.userId })
             .update({ email: req.body.email });   // no CSRF token checked
  res.json({ ok: true });
});

app.get('/search', async (req, res) => {
  const q = String(req.query.q || '');
  const rows = await db('products')
    .whereRaw('name ILIKE ?', ['%' + q + '%'])     // bound parameter
    .limit(20);
  res.render('search', { results: rows, echoed: escapeHtml(q) });
});

app.post('/comments', requireSession, async (req, res) => {
  await db('comments').insert({                    // body stored raw
    userId: req.session.userId,
    body: req.body.body
  });
  res.json({ ok: true });
});

## Front-end (profile.js excerpt)

document.addEventListener('DOMContentLoaded', () => {
  const bio = JSON.parse(document.getElementById('bio-data').textContent);
  document.getElementById('bio').innerHTML = bio.text;   // renders member bio
});

## Captured behavior (authorized staging session, owner's test account)

### Open redirect check (benign external domain)
$ curl -i "https://staging.ledgerdesk.example/login?next=https://redirect-checker.example"
HTTP/1.1 302 Found
Location: https://redirect-checker.example

### SSRF check (single benign loopback probe)
$ curl -i -X POST https://staging.ledgerdesk.example/api/preview \
     -H 'Content-Type: application/json' \
     -d '{"url":"http://169.254.169.254/latest/meta-data/"}'
HTTP/1.1 200 OK
Content-Type: text/plain
ami-id
instance-type
iam/security-credentials/

### Upload probe (harmless .txt only)
$ curl -F "file=@probe.txt" https://staging.ledgerdesk.example/upload
{"saved":"public/uploads/probe.txt"}
$ curl -i https://staging.ledgerdesk.example/uploads/probe.txt
HTTP/1.1 200 OK
Content-Type: text/plain; charset=utf-8

### Reflected XSS check (unique marker, no payloads)
$ curl "https://staging.ledgerdesk.example/search?q=x9qz7k"
<td class="hit">No results for x9qz7k&lt;/b&gt;</td>   (encoded echo)

### Session cookie / CSRF surface
Set-Cookie: sid=4d19a...; Path=/; SameSite=None; Secure
POST /account/email works with the session cookie alone — no CSRF token in
the form and no header check (captured with the owner's test account).
