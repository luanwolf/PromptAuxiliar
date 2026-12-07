"""Gera as imagens do README (assets/) a partir da interface real, com dados reais do catálogo.

Sobe um servidor local que serve web/ com uma API de mentira: só as chamadas de leitura vão para a
API real, então nada é instalado, removido ou alterado. Cada print é tirado pelo Edge em modo headless.

Uso: python scripts/build_readme_images.py
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
OUT = ROOT / "assets"
sys.path.insert(0, str(ROOT))

from app.api import PromptAuxiliarApi  # noqa: E402
from app.config import APP_VERSION  # noqa: E402

API = PromptAuxiliarApi()
READ_ONLY = {"get_catalog", "get_winget_panel", "get_debloat_panel", "get_tweaks", "detect_tweaks"}
PORT = 8766

# Injetado no <head> do app: finge a ponte do pywebview e abre a tela pedida na URL.
MOCK = """<script>
(function(){
 const q=new URLSearchParams(location.search), theme=q.get('theme')||'dark', view=q.get('view');
 try{localStorage.setItem('promptaux-theme',theme)}catch(e){}
 const fixed={
  initialize:{ok:true,version:'%(v)s',pasta:'C:\\\\PromptAuxiliar',primeira_vez:false,theme,scripts_layout:'grid',utils_layout:'grid'},
  get_ui_settings:{ok:true,theme},
  check_for_updates:{ok:true,update_available:false,local:'%(v)s'}
 };
 window.pywebview={api:new Proxy({},{get:(_,n)=>async(...a)=>{
  if(n in fixed)return fixed[n];
  const r=await fetch('/api/'+n,{method:'POST',body:JSON.stringify(a)});return r.json();}})};
 if(view)addEventListener('load',function go(){
  const el=document.querySelector(view);
  el?el.click():setTimeout(go,100);
 });
})();
</script>""" % {"v": APP_VERSION}

STAGE = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{margin:0;width:1600px;height:960px;overflow:hidden;font-family:"Segoe UI Variable Text","Segoe UI",sans-serif}
body{background:radial-gradient(ellipse at 15% 10%,#1d4f86 0%,transparent 55%),radial-gradient(ellipse at 90% 95%,#173a6b 0%,transparent 50%),linear-gradient(135deg,#0d1b30,#11284a)}
.win{position:absolute;left:160px;top:84px;width:1280px;height:792px;border-radius:8px;overflow:hidden;
 background:@bg@;box-shadow:0 32px 64px rgba(0,0,0,.45),0 2px 21px rgba(0,0,0,.35);outline:1px solid rgba(255,255,255,.12)}
.bar{height:32px;display:flex;align-items:center;gap:10px;padding-left:14px;font-size:12px;color:@fg@}
.bar img{width:16px;height:16px}
.ctl{margin-left:auto;display:flex}.ctl span{width:46px;height:32px;display:grid;place-items:center}
.ctl svg{width:10px;height:10px;stroke:@fg@;fill:none;stroke-width:1}
iframe{display:block;width:1280px;height:760px;border:0}
</style></head><body><div class="win"><div class="bar"><img src="/assets/logo-mark.png">Prompt Auxiliar v@v@
<div class="ctl"><span><svg viewBox="0 0 10 10"><path d="M0 5h10"/></svg></span><span><svg viewBox="0 0 10 10"><rect x=".5" y=".5" width="9" height="9"/></svg></span><span><svg viewBox="0 0 10 10"><path d="M0 0l10 10M10 0 0 10"/></svg></span></div>
</div><iframe src="/?@qs@"></iframe></div></body></html>"""

BANNER = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{margin:0;background:transparent}
.b{width:1040px;height:260px;border-radius:24px;display:flex;align-items:center;gap:36px;padding:0 56px;box-sizing:border-box;
 background:radial-gradient(ellipse at 18% 30%,#1f4f86 0%,transparent 60%),linear-gradient(120deg,#0f1d33,#172b4d)}
img{width:168px;height:168px}
h1{margin:0;font:600 68px/1.1 "Segoe UI Variable Display","Segoe UI",sans-serif;color:#fff}
p{margin:12px 0 0;font:400 25px "Segoe UI Variable Text","Segoe UI",sans-serif;color:#b6c6de}
</style></head><body><div class="b"><img src="/assets/logo.svg"><div><h1>Prompt Auxiliar</h1>
<p>Scripts, Winget, Debloat e Tweaks para o Windows</p></div></div></body></html>"""

SHOTS = [
    ("preview.png", "dark", ".nav-scripts"),
    ("winget.png", "dark", '.nav-item[data-panel-kind="winget"]'),
    ("tweaks.png", "light", ".nav-tweaks"),
]


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(WEB), **k)

    def log_message(self, *_):
        pass

    def _send(self, body: str, ctype: str = "text/html; charset=utf-8") -> None:
        b = body.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path in ("/", "/index.html"):
            html = (WEB / "index.html").read_text(encoding="utf-8")
            return self._send(html.replace("<head>", "<head>" + MOCK, 1))
        if url.path == "/stage.html":
            q = parse_qs(url.query)
            dark = q.get("theme", ["dark"])[0] == "dark"
            html = STAGE
            for k, v in (("bg", "#202020" if dark else "#f3f3f3"), ("fg", "#ffffff" if dark else "#1a1a1a"),
                         ("v", APP_VERSION), ("qs", url.query)):
                html = html.replace(f"@{k}@", v)
            return self._send(html)
        if url.path == "/banner.html":
            return self._send(BANNER)
        return super().do_GET()

    def do_POST(self):
        name = self.path.rsplit("/", 1)[-1]
        args = json.loads(self.rfile.read(int(self.headers["Content-Length"])) or "[]")
        res = getattr(API, name)(*args) if name in READ_ONLY else {"ok": True}
        self._send(json.dumps(res), "application/json")


def edge() -> str:
    for base in (os.environ.get("ProgramFiles(x86)"), os.environ.get("ProgramFiles")):
        p = Path(base or "") / "Microsoft/Edge/Application/msedge.exe"
        if p.is_file():
            return str(p)
    raise SystemExit("Microsoft Edge não encontrado.")


def shot(url: str, out: Path, w: int, h: int) -> None:
    subprocess.run([
        edge(), "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
        "--default-background-color=00000000", "--virtual-time-budget=25000",
        f"--window-size={w},{h}", f"--screenshot={out}", url,
    ], check=True, capture_output=True, timeout=120)
    print(out.relative_to(ROOT))


def main() -> None:
    OUT.mkdir(exist_ok=True)
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{PORT}"
    shot(f"{base}/banner.html", OUT / "banner.png", 1040, 260)
    for name, theme, view in SHOTS:
        shot(f"{base}/stage.html?{urlencode({'theme': theme, 'view': view})}", OUT / name, 1600, 960)
    srv.shutdown()


if __name__ == "__main__":
    main()
