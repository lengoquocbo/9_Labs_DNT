"""Run built Flutter web labs locally and capture their real UI with Edge."""
import functools
import json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
import threading
import time
import sys
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'reports' / 'screenshots'
OUT.mkdir(parents=True, exist_ok=True)
(ROOT / 'reports' / 'logs').mkdir(parents=True, exist_ok=True)

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

def capture():
    results = []
    servers = []
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='msedge', headless=True)
        for n, lab in enumerate(sorted(ROOT.glob('lab*')), 1):
            if not lab.is_dir():
                continue
            if len(sys.argv) > 1 and str(n) not in sys.argv[1:]:
                continue
            build = lab / 'build' / 'web'
            deadline = time.monotonic() + 300
            while not (build / 'index.html').exists() and time.monotonic() < deadline:
                time.sleep(2)
            if not (build / 'index.html').exists():
                results.append({'lab': lab.name, 'status': 'build missing'})
                continue
            server = ThreadingHTTPServer(('127.0.0.1', 8800+n), functools.partial(QuietHandler, directory=str(build)))
            threading.Thread(target=server.serve_forever, daemon=True).start()
            servers.append(server)
            context = browser.new_context(viewport={'width': 430, 'height': 932}, device_scale_factor=2, timezone_id='Asia/Bangkok')
            page = context.new_page()
            # Use the renderer bundled by Flutter instead of downloading it
            # again from the CDN, which can intermittently reset connections.
            def renderer_asset(route):
                url = route.request.url
                asset = build / 'canvaskit'
                if '/chromium/' in url:
                    asset = asset / 'chromium'
                asset = asset / Path(urlparse(url).path).name
                if asset.is_file():
                    route.fulfill(path=str(asset))
                else:
                    route.continue_()
            page.route('https://www.gstatic.com/flutter-canvaskit/**', renderer_asset)
            errors = []
            console_errors = []
            api = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.on('console', lambda m: console_errors.append(m.text) if m.type == 'error' else None)
            page.on('response', lambda r: api.append(r.status) if 'api.openweathermap.org' in r.url else None)
            page.goto(f'http://127.0.0.1:{8800+n}', wait_until='load')
            try:
                page.wait_for_selector('flutter-view', timeout=60000)
            except Exception:
                page.screenshot(path=str(OUT / f'lab{n:02d}_failed.png'))
                print(lab.name, 'initialization failed:', errors, console_errors, flush=True)
                results.append({'lab': lab.name, 'status': 'initialization failed', 'errors': errors, 'console': console_errors})
                context.close()
                continue
            page.wait_for_timeout(7000 if n != 9 else 15000)
            page.screenshot(path=str(OUT / f'lab{n:02d}_main.png'))
            if n in (3, 4):
                page.mouse.click(130, 470)
                page.wait_for_timeout(500)
                page.screenshot(path=str(OUT / f'lab{n:02d}_after_tap.png'))
            elif n == 5:
                for y in (65, 200, 330, 460, 600, 730, 865):
                    page.mouse.click(200, y)
                    page.wait_for_timeout(200)
            elif n == 6:
                page.mouse.click(200, 860)
                page.wait_for_timeout(400)
                page.screenshot(path=str(OUT / 'lab06_answer.png'))
                for _ in range(3):
                    page.mouse.click(200, 730)
                    page.wait_for_timeout(300)
                page.screenshot(path=str(OUT / 'lab06_completed.png'))
            elif n == 7:
                page.mouse.click(200, 825)
                page.wait_for_timeout(500)
                page.screenshot(path=str(OUT / 'lab07_branch.png'))
                page.mouse.click(200, 825)
                page.wait_for_timeout(500)
                page.screenshot(path=str(OUT / 'lab07_ending.png'))
            elif n == 8:
                page.mouse.move(105, 508)
                page.mouse.down()
                page.mouse.move(325, 508, steps=25)
                page.mouse.up()
                page.wait_for_timeout(3000)
                page.screenshot(path=str(OUT / 'lab08_result.png'))
            results.append({'lab': lab.name, 'status': 'captured', 'api_statuses': api, 'page_errors': errors, 'console_errors': console_errors})
            print(lab.name, 'captured', 'API:', api, 'errors:', len(errors), flush=True)
            context.close()
        browser.close()
    for server in servers:
        server.shutdown()
    log_name = 'runtime' + ('-' + '-'.join(sys.argv[1:]) if len(sys.argv) > 1 else '') + '.json'
    (ROOT / 'reports' / 'logs' / log_name).write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding='utf-8')

if __name__ == '__main__':
    capture()
