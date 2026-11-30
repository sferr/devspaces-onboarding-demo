#!/usr/bin/env python3
"""Zero-dependency OpenShift Dev Spaces developer onboarding demo service."""

from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import html
import json
import os
import platform
import socket

# ---------------------------------------------------------------------------
# DEMO EDIT POINT:
# During the live onboarding demo, edit WELCOME_BANNER or DEVELOPER_NAME,
# save the file, restart the dev task, and refresh the preview URL.
# ---------------------------------------------------------------------------
DEVELOPER_NAME = os.getenv("DEVELOPER_NAME", "New Developer")
WELCOME_BANNER = os.getenv(
    "WELCOME_BANNER",
    "Zero-setup cloud workspace provisioned straight from Git!",
)
PORT = int(os.getenv("PORT", "8080"))


def build_info() -> dict[str, str]:
    """Collect runtime telemetry for the dashboard and JSON API endpoints."""
    return {
        "service": "devspaces-onboarding-demo",
        "status": "ok",
        "developer": DEVELOPER_NAME,
        "banner": WELCOME_BANNER,
        "hostname": socket.gethostname(),
        "architecture": platform.machine(),
        "python_version": platform.python_version(),
        "workspace_id": os.getenv("DEVWORKSPACE_ID", "local-or-preview"),
        "workspace_namespace": os.getenv("DEVWORKSPACE_NAMESPACE", "local"),
        "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }


def render_dashboard(info: dict[str, str]) -> str:
    """Render the interactive HTML onboarding dashboard."""
    dev_esc = html.escape(info["developer"])
    banner_esc = html.escape(info["banner"])
    host_esc = html.escape(info["hostname"])
    arch_esc = html.escape(info["architecture"])
    py_esc = html.escape(info["python_version"])
    ws_id_esc = html.escape(info["workspace_id"])
    ws_ns_esc = html.escape(info["workspace_namespace"])
    ts_esc = html.escape(info["timestamp_utc"])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>OpenShift Dev Spaces — Onboarding Demo</title>
  <style>
    :root {{
      --bg: #0b1020;
      --card: #131b31;
      --border: #243052;
      --text: #e6ecf8;
      --muted: #9aa7c7;
      --accent: #ee0000;
      --ok: #22c55e;
      --code-bg: #090d1a;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: radial-gradient(circle at top right, #1b1f3b, var(--bg) 55%);
      color: var(--text);
      min-height: 100vh;
      padding: 2rem 1.25rem;
    }}
    .container {{ max-width: 920px; margin: 0 auto; }}
    .badge {{
      display: inline-flex; align-items: center; gap: 0.5rem;
      background: rgba(238, 0, 0, 0.14); border: 1px solid rgba(238, 0, 0, 0.4);
      color: #ff8080; padding: 0.35rem 0.85rem; border-radius: 999px;
      font-size: 0.85rem; font-weight: 600;
    }}
    .dot {{ width: 8px; height: 8px; border-radius: 50%; background: var(--ok); display: inline-block; }}
    h1 {{ font-size: 2.1rem; margin: 1rem 0 0.5rem; line-height: 1.2; }}
    .subtitle {{ color: var(--muted); font-size: 1.05rem; margin-bottom: 1.75rem; }}
    .grid {{
      display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 1rem; margin-bottom: 1.25rem;
    }}
    .card {{
      background: var(--card); border: 1px solid var(--border);
      border-radius: 12px; padding: 1.25rem;
    }}
    .card h2 {{ margin: 0 0 0.85rem; font-size: 1.05rem; color: #c7d4f4; }}
    .kv {{ display: flex; justify-content: space-between; gap: 0.75rem; padding: 0.42rem 0; border-bottom: 1px solid rgba(255,255,255,0.06); font-size: 0.92rem; }}
    .kv:last-child {{ border-bottom: none; }}
    .k {{ color: var(--muted); }}
    .v {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; text-align: right; word-break: break-all; }}
    ol {{ margin: 0; padding-left: 1.25rem; color: var(--muted); line-height: 1.7; }}
    ol strong {{ color: var(--text); }}
    .actions {{ display: flex; flex-wrap: wrap; gap: 0.75rem; align-items: center; margin-top: 1rem; }}
    button {{
      background: var(--accent); color: #fff; border: none; border-radius: 8px;
      padding: 0.65rem 1.1rem; font-weight: 600; cursor: pointer; font-size: 0.92rem;
    }}
    button:hover {{ filter: brightness(1.1); }}
    pre {{
      background: var(--code-bg); border: 1px solid var(--border);
      border-radius: 8px; padding: 0.85rem; overflow-x: auto;
      font-size: 0.85rem; color: #a7f3d0; margin: 0.85rem 0 0;
    }}
  </style>
</head>
<body>
  <div class="container">
    <span class="badge"><span class="dot"></span> Red Hat OpenShift Dev Spaces • Ready</span>
    <h1>Welcome, {dev_esc}!</h1>
    <p class="subtitle">{banner_esc}</p>

    <div class="grid">
      <div class="card">
        <h2>Live Workspace Runtime</h2>
        <div class="kv"><span class="k">Pod / Host</span><span class="v">{host_esc}</span></div>
        <div class="kv"><span class="k">Architecture</span><span class="v">{arch_esc}</span></div>
        <div class="kv"><span class="k">Python</span><span class="v">{py_esc}</span></div>
        <div class="kv"><span class="k">DevWorkspace ID</span><span class="v">{ws_id_esc}</span></div>
        <div class="kv"><span class="k">Namespace</span><span class="v">{ws_ns_esc}</span></div>
        <div class="kv"><span class="k">Rendered (UTC)</span><span class="v">{ts_esc}</span></div>
      </div>

      <div class="card">
        <h2>5-Minute Onboarding Flow</h2>
        <ol>
          <li><strong>Click Repo Link:</strong> Dev Spaces reads <code>devfile.yaml</code>.</li>
          <li><strong>Auto-Provision:</strong> Cloud IDE &amp; CLI tools boot in seconds.</li>
          <li><strong>Run &amp; Preview:</strong> Launch task <em>1. Run Dev Server</em>.</li>
          <li><strong>Live Edit:</strong> Change <code>WELCOME_BANNER</code> in <code>app.py</code>.</li>
          <li><strong>Test &amp; Ship:</strong> Run unit tests &amp; <code>oc</code> deploy.</li>
        </ol>
      </div>
    </div>

    <div class="card">
      <h2>Live API Verification</h2>
      <div class="actions">
        <button onclick="checkHealth()">Ping /api/health</button>
        <a href="/api/info" style="color:#93c5fd;font-size:0.92rem;">Open /api/info JSON</a>
      </div>
      <pre id="api-output">Click "Ping /api/health" to verify live backend responses from this workspace.</pre>
    </div>
  </div>
  <script>
    async function checkHealth() {{
      const out = document.getElementById("api-output");
      out.textContent = "Querying /api/health ...";
      try {{
        const res = await fetch("/api/health");
        const data = await res.json();
        out.textContent = JSON.stringify(data, null, 2);
      }} catch (err) {{
        out.textContent = "Error: " + err;
      }}
    }}
  </script>
</body>
</html>
"""


class OnboardingHandler(BaseHTTPRequestHandler):
    """HTTP request handler serving dashboard HTML and JSON health/info endpoints."""

    def _send(self, code: int, content_type: str, body: str) -> None:
        payload = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self) -> None:  # noqa: N802
        info = build_info()
        if self.path == "/" or self.path.startswith("/?"):
            self._send(200, "text/html; charset=utf-8", render_dashboard(info))
        elif self.path == "/api/health":
            health = {
                "status": "ok",
                "service": info["service"],
                "developer": info["developer"],
                "architecture": info["architecture"],
            }
            self._send(200, "application/json; charset=utf-8", json.dumps(health, indent=2))
        elif self.path == "/api/info":
            self._send(200, "application/json; charset=utf-8", json.dumps(info, indent=2))
        else:
            self._send(404, "application/json; charset=utf-8", json.dumps({"error": "not_found"}))

    def log_message(self, fmt: str, *args: object) -> None:
        print(f"[{datetime.now(timezone.utc).strftime('%H:%M:%S')}] {self.address_string()} - {fmt % args}", flush=True)


def run_server(host: str = "0.0.0.0", port: int = PORT) -> None:
    server = ThreadingHTTPServer((host, port), OnboardingHandler)
    print(f"Onboarding demo listening on http://{host}:{port} (arch={platform.machine()})", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    run_server()
