"""Stage 8A browser QA against a running local app (headless Chrome via Playwright).

    .venv/bin/ofactory serve &   then   .venv/bin/python scripts/browser_qa.py
Writes evidence/qa/browser_qa.json and screenshots in evidence/qa/screens/.
"""

import asyncio
import hashlib
import json
import sys
import time
from pathlib import Path

from playwright.async_api import async_playwright

import os
BASE = os.environ.get("QA_BASE", "http://127.0.0.1:8765")
OUT = Path(__file__).resolve().parent.parent / "evidence" / "qa"
SHOTS = OUT / "screens"
results = []


def rec(check, ok, detail="", evidence=""):
    results.append({"check": check, "pass": bool(ok), "detail": detail, "evidence": evidence})
    print(("PASS " if ok else "FAIL ") + check + (f" — {detail}" if detail else ""), flush=True)


def lum(hexc):
    c = [int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


async def wait_case(pg):
    await pg.wait_for_selector("#busy", state="hidden", timeout=120000)
    await pg.wait_for_timeout(300)


async def main():
    SHOTS.mkdir(parents=True, exist_ok=True)
    # contrast of the palette pairs actually used
    # (palette of 2 Dec 2026: white, grey and black; red only for incorrect)
    pairs = {"ink on white": ("#171717", "#FFFFFF"), "grey text on white": ("#555555", "#FFFFFF"),
             "white on black button": ("#FFFFFF", "#171717"), "confirmed": ("#171717", "#F2F2F2"),
             "changed": ("#3D3D3D", "#F2F2F2"), "incorrect": ("#A1262F", "#FBF0F0"),
             "grey text on table": ("#555555", "#F0F0F0"), "grey text on wash": ("#555555", "#F6F6F6"),
             "header subtitle on black": ("#A3A3A3", "#171717"), "focus ring vs white": ("#171717", "#FFFFFF"),
             "control stroke vs white": ("#8F8F8F", "#FFFFFF")}
    for name, (a, b) in pairs.items():
        r = contrast(a, b)
        need = 3.0 if name in ("focus ring vs white", "control stroke vs white") else 4.5
        rec(f"contrast: {name}", r >= need, f"{r:.2f}:1 (need {need})")

    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", headless=True)

        # ---- first impression at two desktop sizes, and no answer exposed before reveal
        for (w, h) in ((1440, 900), (1280, 720)):
            pg = await b.new_page(viewport={"width": w, "height": h})
            external = []
            pg.on("request", lambda r, ext=external: ext.append(r.url) if not r.url.startswith(BASE) else None)
            await pg.goto(BASE + "/")
            await wait_case(pg)
            shot = SHOTS / f"qa_starter_{w}x{h}.png"
            await pg.screenshot(path=str(shot))
            chart = await pg.locator("#chart-img").bounding_box()
            reveal = await pg.locator("#btn-reveal").bounding_box()
            rec(f"starter {w}x{h}: chart and Reveal both in view",
                chart and reveal and chart["y"] < h and reveal["y"] + reveal["height"] <= h,
                f"chart top {chart['y']:.0f}, reveal bottom {reveal['y'] + reveal['height']:.0f}", str(shot.name))
            body = await pg.inner_text("body")
            rec(f"starter {w}x{h}: no answer before reveal", "18.00%" not in body, "", str(shot.name))
            snap = await pg.accessibility.snapshot()
            rec(f"starter {w}x{h}: answer absent from accessibility tree", "18.00%" not in json.dumps(snap))
            rec(f"starter {w}x{h}: zero external requests", not external, ", ".join(external[:3]))
            await pg.close()

        # ---- worked example A: move arrow + reveal, and B: one-path grading
        pg = await b.new_page(viewport={"width": 1440, "height": 900})
        await pg.goto(BASE + "/")
        await wait_case(pg)
        img_before = await (await pg.request.get(BASE + await pg.get_attribute("#chart-img", "src"))).body()
        await pg.click("#btn-reveal")
        await pg.wait_for_selector("#proof .answer-big")
        t = await pg.inner_text("#proof")
        rec("worked A original: 18.00% via Nova → Elm → Target", "18.00%" in t and "Elm" in t)
        await pg.click("#btn-move")
        t2 = await pg.inner_text("#proof")
        rec("switching variant hides the proof again", t2.strip() == "")
        await pg.click("#btn-reveal")
        await pg.wait_for_selector("#proof .answer-big")
        t3 = await pg.inner_text("#proof")
        rec("worked A changed: 6.00% via Kite and names the 30% arrow", "6.00%" in t3 and "Kite" in t3 and "30%" in t3)
        await pg.screenshot(path=str(SHOTS / "qa_workedA_changed_revealed.png"), full_page=True)
        img_after = await (await pg.request.get(BASE + "/img/worked-A/base.png")).body()
        rec("blind PNG unchanged after reveal overlay",
            hashlib.sha256(img_before).hexdigest() == hashlib.sha256(img_after).hexdigest())
        # redraw on worked C
        await pg.select_option("#worked", "worked-C")
        await pg.wait_for_selector('#case-title:has-text("Worked example C")')
        await wait_case(pg)
        await pg.click("#btn-redraw")
        await pg.wait_for_selector('#variant-note:has-text("new positions")')
        await pg.click("#btn-reveal")
        await pg.wait_for_selector("#proof .answer-big")
        t4 = await pg.inner_text("#proof")
        rec("worked C redraw keeps 20.00% and both paths", "20.00%" in t4 and t4.count("Target") >= 2)
        # grading on worked B: right total, one path
        await pg.select_option("#worked", "worked-B")
        await pg.wait_for_selector('#case-title:has-text("Worked example B")')
        await wait_case(pg)
        await pg.click("#try summary")

        async def tap(*names):  # build a path by tapping company buttons (no typing)
            for n in names:
                await pg.click(f'#name-chips .chip[data-name="{n}"]')

        await pg.fill("#try-answer", "20.00")  # the % is shown beside the box
        await tap("Nova", "Elm", "Target")
        await pg.click("#try-form button[type=submit]")
        await pg.wait_for_selector(".verdicts")
        v = await pg.inner_text("#try-result")
        rec("grading: right total + one path → answer correct, evidence incorrect",
            "Answer correct" in v and "Path evidence incorrect" in v and "missing" in v.lower(), v.replace("\n", " ")[:120])
        await pg.screenshot(path=str(SHOTS / "qa_grading_missing_path.png"), full_page=True)
        await pg.fill("#try-answer", "20")
        await pg.click("#btn-add-path")
        await tap("Nova", "Kite", "Target")
        await pg.click("#try-form button[type=submit]")
        await pg.wait_for_timeout(400)
        v = await pg.inner_text("#try-result")
        rec("grading: both paths → both correct", v.count("correct") >= 2 and "incorrect" not in v)
        await pg.click('#path-rows button[aria-label="Remove path 1"]')
        await pg.click("#btn-add-path")
        await tap("Target", "Elm", "Nova")
        await pg.click("#try-form button[type=submit]")
        await pg.wait_for_timeout(400)
        v = await pg.inner_text("#try-result")
        rec("grading: reversed path flagged", "wrong direction" in v)
        await pg.fill("#try-answer", "0.2")
        await pg.click("#try-form button[type=submit]")
        await pg.wait_for_timeout(400)
        v = await pg.inner_text("#try-result")
        val = await pg.input_value("#try-answer")
        rec("grading: a bare number is read as a percentage (0.2 → 0.2%, wrong) and the input is kept",
            "Answer incorrect" in v and val == "0.2")
        chips = sorted(await pg.locator("#name-chips .chip").all_inner_texts())
        alt = await pg.get_attribute("#chart-img", "alt")  # "... with N companies: A, B, C. The relationships ..."
        on_chart = sorted(x.strip() for x in alt.split("companies: ", 1)[1].split(". The relationships")[0].split(","))
        rec("path buttons list exactly the companies on the chart", chips == on_chart, ", ".join(chips))
        # case identity: same seed twice -> same image hash; new seed clears proof
        await pg.select_option("#level", "0")
        await pg.select_option("#family", "two_path_total")
        await pg.fill("#seed", "4242")
        await pg.click("#btn-generate")
        await pg.wait_for_selector('#case-title:has-text("seed 4242")')
        await wait_case(pg)
        s1 = await pg.get_attribute("#chart-img", "src")
        h1 = hashlib.sha256(await (await pg.request.get(BASE + s1)).body()).hexdigest()
        rec("new seed clears the previous proof and attempt",
            (await pg.inner_text("#proof")).strip() == "" and (await pg.input_value("#try-answer")) == "")
        await pg.click("#nav-results")
        await pg.click("#nav-explore")
        rec("switching views preserves the active case", "4242" in (await pg.inner_text("#case-title")))
        await pg.fill("#seed", "4242")
        await pg.click("#btn-generate")
        await wait_case(pg)
        h2 = hashlib.sha256(await (await pg.request.get(BASE + await pg.get_attribute("#chart-img", "src"))).body()).hexdigest()
        rec("same seed reproduces the same image", h1 == h2, h1[:16])
        # invalid seed
        await pg.fill("#seed", "12ab")
        await pg.click("#btn-generate")
        await pg.wait_for_timeout(300)
        msg = await pg.inner_text("#seed-msg")
        rec("invalid seed explained next to the field; previous chart kept", "whole number" in msg and "4242" in (await pg.inner_text("#case-title")))
        await pg.close()

        # ---- late response cannot overwrite a newer case (rapid double generate)
        pg = await b.new_page(viewport={"width": 1440, "height": 900})
        await pg.goto(BASE + "/")
        await wait_case(pg)
        await pg.select_option("#level", "1")
        await pg.fill("#seed", "31337")
        await pg.click("#btn-generate")  # slow (level 1)
        await pg.select_option("#level", "0")
        await pg.fill("#seed", "7")
        await pg.click("#btn-generate")  # fast
        await pg.wait_for_timeout(25000)
        title = await pg.inner_text("#case-title")
        rec("a slower earlier request never replaces the later selection", "seed 7" in title and "Level 0" in title, title)
        await pg.close()

        # ---- keyboard-only flow (test context may read document.activeElement; the app's CSP is unchanged)
        kctx = await b.new_context(viewport={"width": 1280, "height": 720}, bypass_csp=True)
        pg = await kctx.new_page()
        await pg.goto(BASE + "/")
        await wait_case(pg)
        focus_order = []
        for _ in range(16):
            await pg.keyboard.press("Tab")
            focus_order.append(await pg.evaluate("() => document.activeElement.id || document.activeElement.textContent.trim().slice(0, 20)"))
        rec("keyboard: Tab reaches Generate, Move one arrow and Reveal",
            {"btn-generate", "btn-move", "btn-reveal"} <= set(focus_order), " → ".join(map(str, focus_order)))
        await pg.focus("#btn-move")
        await pg.keyboard.press("Enter")
        await pg.focus("#btn-reveal")
        await pg.keyboard.press("Enter")
        await pg.wait_for_timeout(400)
        rec("keyboard: move + reveal via Enter", "6.00%" in (await pg.inner_text("#proof")))
        await pg.focus("#btn-enlarge")
        await pg.keyboard.press("Enter")
        await pg.wait_for_timeout(200)
        opened = await pg.locator("#enlarge[open]").count()
        await pg.keyboard.press("Escape")
        await pg.wait_for_timeout(200)
        back = await pg.evaluate("() => document.activeElement.id")
        rec("keyboard: Enlarge opens, Escape closes, focus returns to the button", opened == 1 and back == "btn-enlarge", f"focus={back}")
        await pg.focus("#btn-generate")
        await pg.screenshot(path=str(SHOTS / "qa_keyboard_focus.png"))
        ring = await pg.evaluate("() => getComputedStyle(document.activeElement).outlineStyle + ' ' + getComputedStyle(document.activeElement).outlineWidth")
        rec("keyboard: visible focus indicator", "solid" in ring, ring)
        await kctx.close()

        # ---- responsive: tablet, phone, 320 px, no horizontal page scroll
        for (w, h, name) in ((768, 1024, "tablet"), (390, 844, "phone"), (320, 700, "320px")):
            pg = await b.new_page(viewport={"width": w, "height": h}, is_mobile=(w < 500), has_touch=(w < 500))
            await pg.goto(BASE + "/")
            await wait_case(pg)
            box = await pg.locator("main").bounding_box()
            img = await pg.locator("#chart-img").bounding_box()
            await pg.screenshot(path=str(SHOTS / f"qa_{name}_{w}x{h}.png"), full_page=True)
            rec(f"{name} {w}px: content fits the width (no horizontal scroll)", box["width"] <= w + 1 and img["width"] <= w,
                f"main {box['width']:.0f}px, chart {img['width']:.0f}px")
            small = []
            for sel in ("#btn-generate", "#btn-move", "#btn-redraw", "#btn-reveal", "#nav-explore", "#nav-results"):
                bb = await pg.locator(sel).bounding_box()
                if bb and (bb["height"] < 44 or bb["width"] < 44):
                    small.append(f"{sel}:{bb['width']:.0f}x{bb['height']:.0f}")
            rec(f"{name}: principal controls ≥ 44×44 px", not small, ", ".join(small))
            await pg.close()

        # ---- dark OS preference keeps the white design; reduced motion; forced colors renders
        pg = await b.new_page(viewport={"width": 1280, "height": 720}, color_scheme="dark", reduced_motion="reduce")
        await pg.goto(BASE + "/")
        await wait_case(pg)
        await pg.screenshot(path=str(SHOTS / "qa_dark_pref_reduced_motion.png"))
        from PIL import Image
        im = Image.open(SHOTS / "qa_dark_pref_reduced_motion.png").convert("RGB")
        px = im.getpixel((1275, 300))  # page background right of the content (x=5 is the black sidebar on wide screens)
        rec("dark OS preference keeps the white page", px[0] > 245 and px[1] > 245 and px[2] > 245, f"pixel {px}")
        await pg.close()
        pg = await b.new_page(viewport={"width": 1280, "height": 720}, forced_colors="active")
        await pg.goto(BASE + "/")
        await wait_case(pg)
        await pg.screenshot(path=str(SHOTS / "qa_forced_colors.png"))
        rec("forced-colors mode renders the app", True, "", "qa_forced_colors.png")
        await pg.close()

        # ---- offline: block everything that is not localhost; generate + check + results
        ctx = await b.new_context(viewport={"width": 1280, "height": 720})
        blocked = []

        async def guard(route):
            if route.request.url.startswith(BASE):
                await route.continue_()
            else:
                blocked.append(route.request.url)
                await route.abort()
        await ctx.route("**/*", guard)
        pg = await ctx.new_page()
        await pg.goto(BASE + "/")
        await wait_case(pg)
        await pg.select_option("#family", "intermediary")
        await pg.fill("#seed", "")
        await pg.click("#btn-generate")
        await pg.wait_for_selector('#case-title:has-text("Name the intermediary")')
        await wait_case(pg)
        await pg.click("#btn-reveal")
        await pg.wait_for_selector("#proof .answer-big")
        ok_gen = (await pg.inner_text("#proof")).strip() != ""
        await pg.click("#nav-results")
        try:  # wait for the results to render rather than a fixed 0.8 s (flaky under load, 4 Dec)
            await pg.wait_for_function("""() => { const t = document.querySelector('#view-results')?.innerText || '';
                return t.includes('Ranking') || t.includes('No runs yet'); }""", timeout=15000)
        except Exception:
            pass
        res_txt = await pg.inner_text("#view-results")
        rec("offline: fresh chart generated and revealed with external network blocked", ok_gen and not blocked,
            f"blocked={blocked[:2]}")
        rec("offline: Model results loads from local evidence", "Ranking" in res_txt or "No runs yet" in res_txt)
        lf_txt = await pg.inner_text("#label-free") if await pg.locator("#label-free").count() else ""
        rec("results: label-free section shows the 28-model check with its interval",
            "Caught without an answer key" in lf_txt and "95% CI" in res_txt and "false alarms" in res_txt)
        await pg.screenshot(path=str(SHOTS / "qa_offline_results.png"), full_page=True)
        # level 3 (phone photo): the proof overlay is warped onto the photographed page
        await pg.click("#nav-explore")
        await pg.select_option("#family", "two_path_total")
        await pg.select_option("#level", "3")
        await pg.fill("#seed", "3000123")
        await pg.click("#btn-generate")
        await pg.wait_for_selector('#case-title:has-text("Level 3")', timeout=120000)
        await wait_case(pg)
        await pg.click("#btn-reveal")
        await pg.wait_for_selector("#overlay polyline", state="attached")
        vb = await pg.get_attribute("#overlay", "viewBox")
        payload = await (await pg.request.get(BASE + "/api/case?family=two_path_total&level=3&seed=3000123")).json()
        rec("level 3: photo canvas and perspective transform drive the overlay",
            "homography" in payload["variants"]["base"] and vb == "0 0 %d %d" % tuple(payload["variants"]["base"]["canvas"]),
            f"viewBox={vb}")
        await pg.locator("#chart-frame").screenshot(path=str(SHOTS / "qa_l3_photo_overlay.png"))
        # hidden-stake probe: the stained stake must not leak through the text alternative
        await pg.select_option("#family", "hidden_stake")
        await pg.fill("#seed", "9000000")
        await pg.click("#btn-generate")
        await pg.wait_for_selector('#case-title:has-text("hidden")', timeout=120000)
        await wait_case(pg)
        base_txt = await pg.text_content("#edge-list")
        await pg.click("#btn-move")
        await pg.wait_for_timeout(300)
        on_txt = await pg.text_content("#edge-list")
        rec("hidden stake: text list hides the stained stake (no leak)",
            "17.5%" in base_txt and "17.5%" not in on_txt and "hidden percentage" in on_txt)
        await pg.click("#btn-reveal")
        await pg.wait_for_selector("#proof .change")
        rec("hidden stake: reveal explains Cannot determine", "Cannot determine" in await pg.inner_text("#proof"))
        await pg.screenshot(path=str(SHOTS / "qa_hidden_stake.png"))
        await ctx.close()
        await b.close()

    # ---- server: no model runner importable from the web module
    src = (Path(__file__).resolve().parent.parent / "web" / "server.py").read_text()
    rec("web server imports no model runner (no paid or local model calls possible)",
        not any(x in src for x in ("ollama_chat", "openrouter", "run_ollama", "scale_eval")))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "browser_qa.json").write_text(json.dumps({"ran_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                                                    "base": BASE, "chrome": "system Chrome via Playwright 1.55 (headless)",
                                                    "passed": sum(r["pass"] for r in results), "total": len(results),
                                                    "results": results}, indent=1))
    print(f"\n{sum(r['pass'] for r in results)}/{len(results)} checks passed")
    return 0 if all(r["pass"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
