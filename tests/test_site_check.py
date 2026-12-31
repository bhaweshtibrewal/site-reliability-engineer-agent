"""site_check.py against a small server on this machine and invented answers. No request leaves the machine."""
import contextlib
import http.server
import importlib.util
import io
import pathlib
import socket
import ssl
import tempfile
import threading
import time

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "skills/site-reliability-engineer-agent/scripts/site_check.py"
spec = importlib.util.spec_from_file_location("site_check", SCRIPT)
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)


class Handler(http.server.BaseHTTPRequestHandler):
    commit = "0000000"
    odd = True

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/cut":
            self.connection.close()
            return
        if path == "/hang":
            time.sleep(1.5)
        code = int(path[1:]) if path[1:].isdigit() else 200
        to = {"/circle": "/circle", "/old": "/home", "/to-odd": "/caf\u00e9 menu".encode().decode("latin-1"), "/to-file": "file:///etc/hosts",
              "/to-meta": "http://169.254.169.254/latest", "/to-self": "http://localhost:%d/home" % SERVER.server_port}.get(path)
        code = 302 if to else 404 if self.path in ("/caf%C3%A9", "/caf%C3%A9%20menu", "/a%20b?q=%C3%A9%201") and not Handler.odd else code
        self.send_response(code)
        if to:
            self.send_header("Location", to)
        body = {"/empty": "", "/version": '{"commit":"%s"}' % Handler.commit}.get(path, "<h1>Sign in</h1>").encode()
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        with contextlib.suppress(OSError):
            self.wfile.write(body)

    def log_message(self, *args):
        pass


SERVER = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=SERVER.serve_forever, daemon=True).start()
BASE = "http://127.0.0.1:%d" % SERVER.server_port


def run(*argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = C.main(list(argv))
    return rc, out.getvalue(), err.getvalue()


def test_fine_needs_the_word():
    rc, out, _ = run(BASE + "/home?token=abc", "--text", "Sign in")
    assert rc == 0 and "FINE FROM HERE" in out and "abc" not in out, out
    rc, out, _ = run(BASE + "/empty", "--text", "Sign in")
    assert rc == 1 and "THE PAGE" in out and "is not in it" in out
    assert "only the status was checked" in run(BASE + "/home")[1]


def test_each_layer_is_named():
    for path, where in (("/500", "YOUR APP"), ("/503", "YOUR APP"), ("/404", "THE PAGE"), ("/403", "A GUARD"), ("/402", "billing"),
                        ("/circle", "THE REDIRECTS"), ("/cut", "YOUR APP")):
        rc, out, _ = run(BASE + path)
        assert rc == 1 and where in out, (path, out)
    rc, out, _ = run(BASE + "/hang", "--timeout", "0.5")
    assert rc == 1 and "no answer in time" in out
    rc, out, _ = run(BASE + "/old", "--text", "Sign in")
    assert rc == 0 and "ended at" in out


def test_closed_port_and_no_name():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    rc, out, _ = run("http://127.0.0.1:%d" % port)
    assert rc == 1 and "THE LINE" in out and "nothing listens" in out
    gone = {"layer": "name", "host": "x.example", "error": OSError()}
    keep = C.online
    try:
        C.online = lambda: True
        assert C.judge(gone)[1] == "THE NAME"
        C.online = lambda: False
        assert C.judge(gone)[1] == "YOUR OWN CONNECTION"
    finally:
        C.online = keep


def fact(status=200, body="", days=60, seconds=0.1, **headers):
    return {"layer": "done", "status": status, "body": body, "cert_days": days, "seconds": seconds, "hops": ["x"], "host": "x",
            "headers": {k.replace("_", "-"): v for k, v in headers.items()}}


def test_hosts_and_their_own_errors():
    assert C.host_of({"x-render-origin-server": "Render", "server": "cloudflare"}) == "Render"
    assert C.host_of({"server": "nginx"}) is None
    assert "firewall blocks Cloudflare" in C.judge(fact(521, server="cloudflare"))[2]
    assert C.judge(fact(521, server="nginx"))[1] == "YOUR APP"
    assert "billing" in C.judge(fact(402, x_vercel_error="DEPLOYMENT_DISABLED", x_vercel_id="1"))[2]
    assert C.judge(fact(404, x_railway_fallback="true", x_railway_request_id="1"))[1] == "THE HOST"


def test_certificate():
    def err(code):
        e = ssl.SSLCertVerificationError("bad")
        e.verify_code = code
        return C.judge({"layer": "certificate", "host": "x", "error": e})[2]
    assert "run out" in err(10) and "another name" in err(62) and "self-signed" in err(18) and "this Python" in err(20)
    assert C.judge(fact(days=3))[1] == "THE CERTIFICATE, SOON" and C.judge(fact(days=30))[0]
    assert C.judge(fact(seconds=9))[1] == "SLOW"


def services(text):
    with tempfile.TemporaryDirectory() as tmp:
        f = pathlib.Path(tmp, "s.csv")
        f.write_bytes(text.encode("utf-8-sig"))
        return run("--file", str(f))


def test_services_file():
    rc, out, _ = services('Name,URL,Text\n"Shop, main",%s/home,Sign in\nAPI,%s/500,\n' % (BASE, BASE))
    assert rc == 1 and "1 of 2 fine. RED: API" in out and "ok   Shop, main" in out, out
    rc, out, _ = services("name,url,text\nShop,%s/home,Sign in\n" % BASE)
    assert rc == 0 and "1 of 1 fine" in out
    for bad in ("", "name,url,text\n", "name,address\nShop,x\n"):
        rc, out, err = services(bad)
        assert rc == 2 and "fine" not in out and "stopped" in err, bad


def test_watch_waits_for_every_address():
    Handler.commit = "4f2a9c1d00"
    assert run(BASE + "/version", "--commit", "4f2a9c1")[0] == 0
    rc, out, _ = run(BASE + "/version", BASE + "/home", "--commit", "4f2a9c1", "--minutes", "0.01")
    assert rc == 1 and "NOT LIVE" in out and "/home" in out and "live: " in out
    assert run(BASE + "/version", "--commit", "main")[0] == 2


def test_bad_input_stops():
    for argv in ((), ("ftp://x.example",), ("https://user:pw" + chr(64) + "x.example",), ("--file", "/nonexistent.csv"), (BASE, "--every", "1")):
        assert run(*argv)[0] == 2, argv


def test_spaces_and_accents_are_sent_the_way_a_browser_sends_them():
    """They never left the machine and were reported as an app that dies."""
    for path in ("/caf\u00e9", "/a b?q=\u00e9 1", "/caf%C3%A9", "/to-odd"):
        rc, out, _ = run(BASE + path, "--text", "Sign in")
        assert rc == 0 and "FINE FROM HERE" in out, (path, out)
    Handler.odd = False
    try:  # the server sees exactly these addresses
        for path in ("/caf\u00e9", "/a b?q=\u00e9 1", "/caf%C3%A9", "/to-odd"):
            assert "404" in run(BASE + path)[1], path
    finally:
        Handler.odd = True


def test_what_is_no_address_stops_before_a_request():
    for bad in ("http://[x", "http://exa mple.com/", "http://a..example/", "http://x.example:99999/", "http://x.example:abc/"):
        rc, out, err = run(bad)
        assert rc == 2 and not out and "is not a web address" in err, (bad, out, err)


def test_a_public_site_is_not_followed_into_a_private_network():
    real, asked = socket.getaddrinfo, []

    def lookup(host, port, *a, **k):
        asked.append(host)
        ip = "93.184.215.14" if host == "shop.example" else host
        return [(socket.AF_INET, socket.SOCK_STREAM, 6, "", (ip, port))]
    connect = C.connect
    try:
        socket.getaddrinfo = lookup
        C.connect = lambda found, timeout: socket.create_connection(("127.0.0.1", SERVER.server_port), timeout=timeout)
        for path in ("/to-meta", "/to-file"):
            rc, out, _ = run("http://shop.example" + path)
            assert rc == 1 and "THE REDIRECTS: it leads to" in out, (path, out)
        assert [x for x in asked if x != "127.0.0.1"] == ["shop.example", "169.254.169.254", "shop.example"], asked
    finally:
        socket.getaddrinfo, C.connect = real, connect
    assert run(BASE + "/to-self", "--text", "Sign in")[0] == 0, "who starts on the own machine may stay there"
