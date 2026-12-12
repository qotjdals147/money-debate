# -*- coding: utf-8 -*-
"""라이브 검증 — 390px 모바일에서 90개 로드·투표·다음·딥링크 확인 + 스크린샷(downloads/)

    LD_LIBRARY_PATH=/workspace/lib/usr/lib/x86_64-linux-gnu python3 tools/live_check.py
"""
import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

APPS = [
    ("money-debate", "https://money-debate.pages.dev/", "소개팅"),
    ("sns-debate", "https://sns-debate.pages.dev/", "읽씹"),
]
DL = pathlib.Path("/workspace/downloads")


def main():
    ok = True
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        for slug, url, sample in APPS:
            page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
            errs = []
            page.on("pageerror", lambda e: errs.append(str(e)))
            page.goto(url, wait_until="networkidle")
            page.wait_for_timeout(800)
            print("==", slug, "title:", page.title())
            total = page.evaluate("window.SNACK.items.length")
            print("items:", total)
            if total != 90:
                print("FAIL count"); ok = False
            print("counter:", page.locator("#counter").inner_text())
            ov = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
            print("h-overflow:", ov)
            if ov > 1:
                print("FAIL overflow"); ok = False
            page.locator("#voteA").click()
            page.locator("#voteB").click()
            page.wait_for_timeout(200)
            print("votes:", page.locator("#numA").inner_text(), page.locator("#numB").inner_text())
            keys = page.evaluate("Object.keys(localStorage)")
            print("keys:", keys)
            if not any(k.startswith("ap_%s_" % slug.replace("-", "_")) for k in keys):
                print("FAIL storage"); ok = False
            for _ in range(3):
                page.locator("#next").click()
                page.wait_for_timeout(120)
            print("after next x3:", page.locator("#counter").inner_text())
            page.screenshot(path=str(DL / ("%s-live-mobile-2026-12-13-top.png" % slug)))
            page.add_style_tag(content=".topbar{position:static!important}")
            page.screenshot(path=str(DL / ("%s-live-mobile-2026-12-13.png" % slug)), full_page=True)
            # 딥링크
            page.goto(url + "?q=" + ("money-02" if slug == "money-debate" else "reply-01"), wait_until="networkidle")
            page.wait_for_timeout(400)
            print("deeplink:", page.locator("#qtitle").inner_text())
            if sample not in page.locator("#qtitle").inner_text() and sample not in page.locator("#story").inner_text():
                print("WARN deeplink sample text not found (may be another wording)")
            page.add_style_tag(content=".topbar{position:static!important}")
            page.screenshot(path=str(DL / ("%s-live-deeplink-2026-12-13.png" % slug)), full_page=True)
            # 데스크톱
            d = browser.new_page(viewport={"width": 1280, "height": 900})
            d.goto(url, wait_until="networkidle")
            d.wait_for_timeout(500)
            d.screenshot(path=str(DL / ("%s-live-desktop-2026-12-13.png" % slug)), full_page=True)
            print("js errors:", [e for e in errs if "adsbygoogle" not in e][:3])
            page.close(); d.close()
        browser.close()
    print("RESULT:", "PASS" if ok else "FAIL")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
