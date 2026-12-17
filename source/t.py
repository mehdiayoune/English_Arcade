from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':800});err=[];g.on('pageerror',lambda e:err.append(str(e)))
    g.goto('file:///mnt/user-data/outputs/english_arcade.html')
    for i in range(5): g.click(f'nav button >> nth={i}')
    g.click('nav button >> nth=0');g.wait_for_timeout(1500);g.screenshot(path='site.png');print(err);b.close()
