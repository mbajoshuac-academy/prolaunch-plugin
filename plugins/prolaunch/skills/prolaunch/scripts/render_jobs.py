"""Turn Prolaunch's exported HTML creatives into PNGs.

  python render_jobs.py path/to/out/_render/jobs.json

jobs.json lists {"html": "out/...render.html", "png": "out/....png", "width": W, "height": H}, with paths relative to
the folder that holds out/. Needs Python Playwright with Chromium; says so if it's missing.
"""
import json
import os
import sys


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    man = os.path.abspath(sys.argv[1])
    root = os.path.dirname(os.path.dirname(os.path.dirname(man)))  # folder that holds out/
    with open(man, encoding="utf-8") as f:
        jobs = json.load(f)
    try:
        from playwright.sync_api import sync_playwright
    except Exception:
        print("no browser: install with  pip install playwright && playwright install chromium")
        return 1
    made = 0
    with sync_playwright() as pw:
        try:
            b = pw.chromium.launch()
        except Exception as e:
            print(f"no browser: {str(e).splitlines()[0][:160]}")
            return 1
        for j in jobs:
            src = os.path.join(root, j["html"])
            dst = os.path.join(root, j["png"])
            if not os.path.exists(src):
                print(f"missing: {j['html']}")
                continue
            w, h = int(j["width"]), int(j["height"])
            page = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            with open(src, encoding="utf-8") as f:
                page.set_content(f.read(), wait_until="load")
            try:
                page.evaluate("document.fonts && document.fonts.ready")
                page.evaluate("window.__fit && window.__fit()")
            except Exception:
                pass
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            page.screenshot(path=dst, clip={"x": 0, "y": 0, "width": w, "height": h})
            page.close()
            print("made:", j["png"])
            made += 1
        b.close()
    print(f"{made} of {len(jobs)} image(s) made")
    return 0


if __name__ == "__main__":
    sys.exit(main())
