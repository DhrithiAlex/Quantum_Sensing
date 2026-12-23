"""Chromium smoke test for the file opened directly (not ChatGPT's HTML preview)."""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    page=browser.new_page(viewport={'width':1360,'height':920},accept_downloads=True)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto((ROOT/'demo/standalone.html').as_uri())
    assert page.locator('#observed').inner_text()=='9.00000'
    assert page.locator('#ideal').inner_text()=='36.0000'
    page.locator('#V').fill('0.2');assert page.locator('#export').is_disabled()
    page.locator('#run').click();assert page.locator('#observed').inner_text()=='1.44000'
    assert page.locator('#run').is_enabled()
    with page.expect_download() as dl:page.locator('#export').click()
    data=json.loads(Path(dl.value.path()).read_text());assert abs(data['observed']-1.44)<1e-12 and len(data['counts'])==4 and len(data['curve'])==241
    page.locator('#V').fill('2');page.locator('#run').click();assert page.locator('#export').is_disabled();assert not page.locator('#V').evaluate('(el)=>el.validity.valid')
    page.locator('#reset').click();assert page.locator('#observed').inner_text()=='9.00000'
    page.locator('#V').fill('0');page.locator('#run').click();assert page.locator('#observed').inner_text()=='0.00000'
    for width in (390,768,1360):
        page.set_viewport_size({'width':width,'height':920});assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
    assert not errors,errors
    browser.close();print('PASS: standalone Chromium, run, parameter changes, invalid input, reset, export and responsive layout')
