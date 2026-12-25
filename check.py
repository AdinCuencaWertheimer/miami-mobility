import sys,json
from pathlib import Path
sys.path.insert(0,str(Path.cwd()))
from src.build import forecast
from playwright.sync_api import sync_playwright

data=json.loads(Path('data/profiles.json').read_text())
for a in data.values():
    s=a['monthly']
    for i in range(12,24):
        assert forecast(s,i)==forecast(s[:i]+[999]*12,i)
    assert sum(map(len,a['hours']))==168
with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome')
    for width in [1370,390]:
        p=browser.new_page(viewport={'width':width,'height':1000})
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(Path('Miami Mobility.html').resolve().as_uri())
        assert '39 min' in p.locator('#result').inner_text()
        assert p.locator('#week button').count()==168
        assert p.evaluate('document.body.scrollWidth<=innerWidth')
        if width>500:
            p.screenshot(path='research/preview.png',full_page=True)
        p.click('#metro')
        assert '34 min' in p.locator('#result').inner_text()
        p.click('#w0_8')
        assert p.input_value('#hour')=='8'
        p.fill('#miles','15')
        p.press('#miles','Tab')
        p.select_option('#flex','1')
        p.click('#b12')
        p.select_option('#month','6')
        assert '41.5%' in p.locator('#forecast').inner_text()
        p.select_option('#rank','3')
        assert 'IVES' in p.locator('#stats').inner_text()
        p.locator('#rainbars button').first.click()
        assert 'January 2024' in p.locator('#rainread').inner_text()
        assert p.locator('#models tr').count()==5
        assert not errors,errors
        print(width,'passed')
    browser.close()

