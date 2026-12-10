import json, os
from playwright.sync_api import sync_playwright

BASE = "https://asd1230320-design.github.io/life-spec-lab/"
PAGES = ["", "posts/cordless-driver.html", "posts/dehumidifier.html", "posts/car-vacuum.html", "about.html"]
EV = "work/mal/evidence/coupang-channel-2026-12-10"
os.makedirs(EV, exist_ok=True)
res = {"pages": [], "shots": []}

with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h, tag in [(1280, 900, "1280"), (375, 812, "375")]:
        ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1 if w > 500 else 2)
        for path in PAGES:
            pg = ctx.new_page()
            cons, errs, fails = [], [], []
            pg.on("console", lambda m: cons.append((m.type, m.text)) if m.type in ("error", "warning") else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("requestfailed", lambda r: fails.append(r.url))
            r = pg.goto(BASE + path, wait_until="networkidle")
            data = pg.evaluate("""() => {
              const de = document.documentElement, vw = window.innerWidth, over = [];
              document.querySelectorAll('body *').forEach(el => {
                const cs = getComputedStyle(el);
                if (cs.position === 'fixed' || el.classList.contains('skip-link')) return;
                const b = el.getBoundingClientRect();
                if ((b.width || b.height) && (b.right > vw + 1 || b.left < -1)) {
                  if (el.closest('.table-wrap') && el.tagName !== 'DIV') return;
                  over.push(el.tagName + '.' + String(el.className).slice(0,40));
                }
              });
              return {sw: de.scrollWidth, iw: vw, over: over.slice(0,8),
                      disc: document.body.innerText.includes('이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.'),
                      ph: document.querySelectorAll('.btn.is-placeholder').length};
            }""")
            res["pages"].append({"path": path or "/", "vp": f"{w}x{h}", "status": r.status,
                                 "console": cons, "errors": errs, "failed": fails, **data})
            pg.close()
        ctx.close()

    # 표 첫 열 고정 확인 (모바일에서 오른쪽으로 스크롤)
    ctx = b.new_context(viewport={"width": 375, "height": 812}, device_scale_factor=2)
    pg = ctx.new_page()
    pg.goto(BASE + "posts/cordless-driver.html", wait_until="networkidle")
    pg.locator(".table-wrap").first.scroll_into_view_if_needed()
    pg.evaluate("() => { const w=document.querySelector('.table-wrap'); w.scrollLeft = 200; }")
    pg.wait_for_timeout(300)
    pg.screenshot(path="browser/lsl3-375-table-scrolled.png")
    pg.evaluate("() => { const w=document.querySelector('.table-wrap'); w.scrollLeft = 0; window.scrollTo(0,0); }")
    pg.wait_for_timeout(200)
    pg.screenshot(path="browser/lsl3-375-article-top.png")
    ctx.close()

    # 쿠팡 채널 등록용 증빙 스크린샷
    ctx = b.new_context(viewport={"width": 1280, "height": 900}, device_scale_factor=1)
    pg = ctx.new_page()
    pg.goto(BASE + "posts/cordless-driver.html", wait_until="networkidle")
    pg.screenshot(path=f"{EV}/01-article-top-1280.png")
    pg.locator(".disclosure").scroll_into_view_if_needed()
    pg.wait_for_timeout(300)
    pg.screenshot(path=f"{EV}/02-disclosure-1280.png")
    pg.locator(".buy-list").scroll_into_view_if_needed()
    pg.wait_for_timeout(300)
    pg.screenshot(path=f"{EV}/03-buy-buttons-placeholder-1280.png")
    pg.screenshot(path=f"{EV}/04-article-full-1280.png", full_page=True)
    pg.goto(BASE, wait_until="networkidle")
    pg.screenshot(path=f"{EV}/05-home-1280.png")
    res["shots"] = sorted(os.listdir(EV))

    # 없는 주소 → 404 확인
    r = pg.goto(BASE + "no-such-page-test-123.html", wait_until="domcontentloaded")
    res["unknown_path"] = {"status": r.status, "has_404_text": "페이지를 찾을 수 없습니다" in (r.text() or "")}
    ctx.close()
    b.close()

print(json.dumps(res, ensure_ascii=False, indent=1))
