#!/usr/bin/env python3
"""
phd-outreach-agent — local cockpit server.

A tiny, dependency-free local web app (Python stdlib only). It does NOT contain any AI and
needs NO API key. It lets you drag in materials, then presses the pipeline's buttons for
you by shelling out to the `claude` CLI in headless mode — which runs on your Pro/Max
login. If the `claude` binary can't be found, every "Run" degrades gracefully to showing
the exact slash command to paste into an interactive Claude Code session.

Usage:
    python3 server.py                 # http://127.0.0.1:8765
    PORT=9000 python3 server.py       # custom port
    ALLOW_ALL=1 python3 server.py     # let headless runs fetch URLs / write files without
                                      # per-tool prompts (adds --dangerously-skip-permissions)
    CLAUDE_BIN=/path/to/claude python3 server.py   # point at the CLI explicitly

Bind is 127.0.0.1 only — this never listens on the network.
"""
import base64
import json
import os
import re
import shutil
import subprocess
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
WEB_DIR = os.path.join(REPO_ROOT, "web")
PORT = int(os.environ.get("PORT", "8765"))
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")

# --- how headless `claude` is invoked ---------------------------------------
if os.environ.get("ALLOW_ALL"):
    CLAUDE_FLAGS = ["--dangerously-skip-permissions"]
else:
    CLAUDE_FLAGS = ["--permission-mode", "acceptEdits"]

# stage -> (slash command builder, artifact to show when done)
STAGES = {
    "profile-me":     (lambda s: "/profile-me",               "memory/applicant_profile.md"),
    "intake":         (lambda s: f"/intake {s}",              "memory/advisors/{slug}/sources/index.md"),
    "extract":        (lambda s: f"/extract {s}",             "memory/advisors/{slug}/profile_card.json"),
    "fit":            (lambda s: f"/fit {s}",                 "memory/advisors/{slug}/fit_report.md"),
    "draft":          (lambda s: f"/draft {s}",               "memory/advisors/{slug}/drafts/draft_v1.md"),
    "verify":         (lambda s: f"/verify {s}",              "memory/advisors/{slug}/drafts/draft_v2.md"),
    "interview-prep": (lambda s: f"/interview-prep {s}",      "memory/advisors/{slug}/interview_prep.md"),
}

# in-memory registry of background runs
RUNS = {}
RUNS_LOCK = threading.Lock()


def find_claude():
    """Locate the claude CLI, or return None."""
    candidates = [
        os.environ.get("CLAUDE_BIN"),
        shutil.which("claude"),
        os.path.expanduser("~/.claude/local/claude"),
        os.path.expanduser("~/.local/bin/claude"),
        "/usr/local/bin/claude",
        "/opt/homebrew/bin/claude",
    ]
    for c in candidates:
        if c and os.path.exists(c) and os.access(c, os.X_OK):
            return c
    # last resort: ask a login shell (picks up nvm / shell-managed installs)
    for shell in ("zsh", "bash"):
        sh = shutil.which(shell)
        if not sh:
            continue
        try:
            out = subprocess.run([sh, "-lic", "command -v claude"],
                                 capture_output=True, text=True, timeout=10)
            p = out.stdout.strip().splitlines()[-1] if out.stdout.strip() else ""
            if p and os.path.exists(p):
                return p
        except Exception:
            pass
    return None


def safe_slug(slug):
    return bool(slug) and bool(SLUG_RE.match(slug))


def safe_filename(name):
    name = os.path.basename(name or "").strip()
    name = re.sub(r"[^A-Za-z0-9._ -]", "_", name)
    return name or f"file-{int(time.time())}"


def inputs_dir(side, slug):
    if side == "applicant":
        return os.path.join(REPO_ROOT, "inputs", "applicant")
    return os.path.join(REPO_ROOT, "inputs", slug)


def read_artifact(rel_path):
    path = os.path.join(REPO_ROOT, rel_path)
    if not os.path.exists(path):
        return None
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read()
    except Exception as e:
        return f"(could not read {rel_path}: {e})"


def run_stage(run_id, stage, slug):
    """Background worker: run one pipeline stage via headless claude."""
    builder, artifact_tmpl = STAGES[stage]
    slash = builder(slug)
    artifact_rel = artifact_tmpl.format(slug=slug)
    claude = find_claude()

    if not claude:
        with RUNS_LOCK:
            RUNS[run_id].update(
                status="manual",
                command=slash,
                output=("The `claude` CLI was not found, so this server can't run the "
                        "stage for you. Open an interactive Claude Code session in this "
                        "repo and paste the command below, then click “Refresh "
                        "result” here to view the artifact it writes."),
                artifact_rel=artifact_rel,
            )
        return

    cmd = [claude, "-p", slash] + CLAUDE_FLAGS
    with RUNS_LOCK:
        RUNS[run_id].update(status="running", command=" ".join(cmd))
    try:
        proc = subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True,
                              text=True, timeout=1800)
        output = (proc.stdout or "") + (("\n[stderr]\n" + proc.stderr) if proc.stderr else "")
        output = output[-20000:]
        artifact = read_artifact(artifact_rel)
        with RUNS_LOCK:
            RUNS[run_id].update(
                status="done" if proc.returncode == 0 else "error",
                returncode=proc.returncode,
                output=output.strip() or "(no output captured)",
                artifact_rel=artifact_rel,
                artifact=artifact,
            )
    except subprocess.TimeoutExpired:
        with RUNS_LOCK:
            RUNS[run_id].update(status="error", output="Timed out after 30 minutes.")
    except Exception as e:
        with RUNS_LOCK:
            RUNS[run_id].update(status="error", output=f"Run failed: {e}")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):  # quieter console
        pass

    # -- helpers --
    def _send(self, code, body, ctype="application/json"):
        if isinstance(body, (dict, list)):
            body = json.dumps(body).encode("utf-8")
        elif isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _json_body(self):
        length = int(self.headers.get("Content-Length", "0") or "0")
        if length == 0:
            return {}
        return json.loads(self.rfile.read(length).decode("utf-8"))

    # -- routes --
    def do_GET(self):
        parsed = urlparse(self.path)
        route = parsed.path
        q = parse_qs(parsed.query)

        if route in ("/", "/index.html"):
            html = read_artifact("web/index.html")
            if html is None:
                return self._send(500, "web/index.html missing", "text/plain")
            return self._send(200, html, "text/html; charset=utf-8")

        if route == "/api/health":
            claude = find_claude()
            return self._send(200, {
                "claude": bool(claude),
                "claude_path": claude or "",
                "flags": CLAUDE_FLAGS,
                "allow_all": bool(os.environ.get("ALLOW_ALL")),
            })

        if route == "/api/status":
            slug = (q.get("slug") or [""])[0]
            if not safe_slug(slug):
                return self._send(400, {"error": "bad slug"})
            def exists(p):
                return os.path.exists(os.path.join(REPO_ROOT, p.format(slug=slug)))
            return self._send(200, {
                "applicant_profile": exists("memory/applicant_profile.md"),
                "sources": exists("memory/advisors/{slug}/sources/index.md"),
                "profile_card": exists("memory/advisors/{slug}/profile_card.json"),
                "fit_report": exists("memory/advisors/{slug}/fit_report.md"),
                "draft_v1": exists("memory/advisors/{slug}/drafts/draft_v1.md"),
                "draft_v2": exists("memory/advisors/{slug}/drafts/draft_v2.md"),
                "interview_prep": exists("memory/advisors/{slug}/interview_prep.md"),
            })

        if route == "/api/artifact":
            rel = (q.get("path") or [""])[0]
            # only allow reads inside memory/ (the pipeline's outputs)
            if not rel.startswith("memory/") or ".." in rel:
                return self._send(400, {"error": "path not allowed"})
            text = read_artifact(rel)
            if text is None:
                return self._send(404, {"error": "not found", "path": rel})
            return self._send(200, {"path": rel, "text": text})

        if route == "/api/run-status":
            run_id = (q.get("id") or [""])[0]
            with RUNS_LOCK:
                data = RUNS.get(run_id)
            if not data:
                return self._send(404, {"error": "unknown run"})
            return self._send(200, data)

        return self._send(404, {"error": "not found"})

    def do_POST(self):
        route = urlparse(self.path).path
        try:
            body = self._json_body()
        except Exception as e:
            return self._send(400, {"error": f"bad json: {e}"})

        if route == "/api/upload":
            side = body.get("side")
            slug = body.get("slug", "")
            if side not in ("applicant", "advisor"):
                return self._send(400, {"error": "side must be applicant|advisor"})
            if side == "advisor" and not safe_slug(slug):
                return self._send(400, {"error": "advisor upload needs a valid slug"})
            dest = inputs_dir(side, slug)
            os.makedirs(dest, exist_ok=True)
            written = []

            for f in body.get("files", []):
                name = safe_filename(f.get("name"))
                b64 = f.get("b64", "")
                if "," in b64 and b64.strip().startswith("data:"):
                    b64 = b64.split(",", 1)[1]
                try:
                    raw = base64.b64decode(b64)
                except Exception:
                    continue
                with open(os.path.join(dest, name), "wb") as out:
                    out.write(raw)
                written.append(name)

            urls = [u.strip() for u in body.get("urls", []) if u.strip()]
            if urls:
                with open(os.path.join(dest, "urls.txt"), "a", encoding="utf-8") as out:
                    for u in urls:
                        out.write(u + "\n")
                written.append(f"urls.txt (+{len(urls)})")

            notes = (body.get("notes") or "").strip()
            if notes:
                nname = f"notes-{time.strftime('%Y%m%d-%H%M%S')}.md"
                with open(os.path.join(dest, nname), "w", encoding="utf-8") as out:
                    out.write(notes + "\n")
                written.append(nname)

            return self._send(200, {"ok": True, "dest": os.path.relpath(dest, REPO_ROOT),
                                    "written": written})

        if route == "/api/run":
            stage = body.get("stage")
            slug = body.get("slug", "")
            if stage not in STAGES:
                return self._send(400, {"error": f"unknown stage {stage}"})
            if stage != "profile-me" and not safe_slug(slug):
                return self._send(400, {"error": "valid slug required"})
            run_id = f"{stage}-{slug or 'me'}-{int(time.time()*1000)}"
            with RUNS_LOCK:
                RUNS[run_id] = {"status": "starting", "stage": stage, "slug": slug}
            threading.Thread(target=run_stage, args=(run_id, stage, slug),
                             daemon=True).start()
            return self._send(200, {"run_id": run_id})

        return self._send(404, {"error": "not found"})


def main():
    claude = find_claude()
    print("=" * 64)
    print("  phd-outreach-agent cockpit")
    print(f"  http://127.0.0.1:{PORT}")
    print(f"  claude CLI: {claude or 'NOT FOUND (runs will show copy-paste commands)'}")
    print(f"  headless flags: {' '.join(CLAUDE_FLAGS)}")
    if not os.environ.get("ALLOW_ALL"):
        print("  tip: for auto-fetch + unattended runs, start with  ALLOW_ALL=1 python3 server.py")
    print("=" * 64)
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()


if __name__ == "__main__":
    main()
