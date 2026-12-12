"""Render an animated SVG at several time points into one contact sheet, for checking.

Usage: python3 tools/preview_anim.py figures/fig5_x.svg out.png 0 2 4 6
"""
import sys, asyncio, os
sys.path.insert(0, os.path.dirname(__file__))
from anim_common import seek


async def main(svgp, out, times):
    from playwright.async_api import async_playwright
    svg = open(svgp).read()
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1400, 'height': 900})
        import re
        def uniq(svg, k):
            ids = set(re.findall(r'id="([^"]+)"', svg))
            for i in ids:
                svg = svg.replace(f'id="{i}"', f'id="{i}_{k}"').replace(f'url(#{i})', f'url(#{i}_{k})').replace(f'href="#{i}"', f'href="#{i}_{k}"')
            return svg
        cells = ''.join(f'<div style="display:inline-block;margin:4px;border:1px solid #ccc;width:640px">'
                        f'<div style="font:12px sans-serif">t={t}s</div>{uniq(svg, k).replace("<svg ", "<svg style=\'width:640px;height:auto\' ", 1)}</div>'
                        for k, t in enumerate(times))
        await pg.set_content(f'<html><body style="margin:0;width:1320px">{cells}</body></html>')
        errs = []
        pg.on('console', lambda m: errs.append(m.text))
        await seek(pg, 0)
        # seek each svg separately
        await pg.evaluate('''(ts)=>{
          const svgs=[...document.querySelectorAll('body > div > svg')];
          svgs.forEach((s,i)=>{ s.pauseAnimations(); s.setCurrentTime(ts[i]);
            for (const a of s.getAnimations({subtree:true})) { a.pause(); a.currentTime=ts[i]*1000; } });
        }''', times)
        await pg.wait_for_timeout(200)
        await pg.screenshot(path=out, full_page=True)
        await b.close()

asyncio.run(main(sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3:]]))
print('ok')
