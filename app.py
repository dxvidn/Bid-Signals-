import os, re, html
from urllib.parse import quote
from wsgiref.simple_server import make_server

def app(environ, start_response):
    path=environ.get('PATH_INFO','/')
    if path=='/health':
        status,body='200 OK','ok'
    elif path=='/':
        email=os.getenv('BIDSIGNAL_CONTACT_EMAIL','').strip()
        valid=bool(re.fullmatch(r'[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+',email))
        cta='<a class="btn" href="mailto:'+html.escape(quote(email,safe='@'))+'?subject=BidSignal%20sample%20request&amp;body=Company%3A%0AService%20capabilities%3A%0A">Request a free sample →</a>' if valid else '<p>Sample requests opening soon.</p>'
        body=PAGE.replace('<!--CTA-->',cta)
        status='200 OK'
    else:
        status,body='404 Not Found','Not found'
    data=body.encode('utf-8')
    start_response(status,[('Content-Type','text/html; charset=utf-8'),('Content-Length',str(len(data))),('X-Content-Type-Options','nosniff')])
    return [data]

PAGE="""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>BidSignal US | Federal sales intelligence</title><style>
*{box-sizing:border-box}body{margin:0;background:#f5f7f5;color:#142b30;font:16px/1.6 system-ui,sans-serif}main,nav{max-width:1080px;margin:auto;padding:0 24px}nav{padding-top:24px;padding-bottom:24px;border-bottom:1px solid #dce3e1;font-size:23px;font-weight:800}nav span,.tag{color:#527b27}.hero{padding:70px 0 48px;max-width:810px}.tag{font-size:12px;font-weight:800;letter-spacing:1.5px;text-transform:uppercase}h1{font-size:clamp(42px,7vw,75px);line-height:1.04;letter-spacing:-.06em;margin:16px 0 24px}h2{font-size:32px;line-height:1.2;margin:10px 0}p{color:#52636a}.hero p{font-size:20px}.btn{display:inline-block;background:#142b30;color:white;padding:14px 22px;border-radius:8px;text-decoration:none;font-weight:700}.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}article{background:white;border:1px solid #dce3e1;border-radius:12px;padding:24px}article h3{line-height:1.3}article a{color:#345d25}.offer{background:#e8eedf;padding:32px;border-radius:16px;margin:40px 0}.price{font-size:42px;font-weight:800}footer{font-size:13px;color:#52636a;border-top:1px solid #dce3e1;padding:24px 0 40px}@media(max-width:680px){.grid{grid-template-columns:1fr}.hero{padding-top:40px}}
</style></head><body><nav>BidSignal <span>US</span></nav><main><section class="hero"><div class="tag">Federal sales intelligence / Calibration &amp; metrology</div><h1>Find your next federal customer before the bid closes.</h1><p>Relevant federal opportunities, incumbent intelligence and potential recompetes — researched for American calibration and testing companies.</p><!--CTA--><p style="font-size:13px">Founding pilot · No card required · Independent, not a government service</p></section><section><div class="tag">Illustrative research</div><h2>See what we look for.</h2><p>Examples located December 9, 2026. Not a live feed. Verify all dates, eligibility and status with official sources.</p><div class="grid"><article><div class="tag">Quote request example</div><h3>ROTALIGN equipment calibration and repair</h3><p>US Navy · Reported quote deadline December 14, 2026.</p><p>Verify accreditation scope and OEM repair capabilities.</p><a href="https://sam.gov/workspace/contract/opp/1a4f5301b9dd42b991e35a52d72dc557/view">Official record ↗</a></article><article><div class="tag">Potential recompete example</div><h3>Gage lab calibration services</h3><p>US Army · Reported award end date April 30, 2027.</p><p>Verify contract options, scope and procurement forecast. Not a confirmed solicitation.</p><a href="https://www.usaspending.gov/award/CONT_AWD_W519TC26PA102_9700_-NONE-_-NONE-">Official record ↗</a></article></div></section><section class="offer"><div class="tag">Founding customer pilot</div><h2>Get a report built around your capabilities.</h2><div class="price">$49 <small style="font-size:16px">USD / month proposed</small></div><p>Request a free sample first. No payment or subscription is collected yet. Email us only information you are comfortable sharing for pilot follow-up.</p><!--CTA--></section><footer>BidSignal US · Independent pilot. Award end dates are research signals, not confirmed future procurements. No guarantee of eligibility, award or revenue.</footer></main></body></html>"""

if __name__=='__main__':
    with make_server('127.0.0.1',int(os.getenv('PORT','8000')),app) as server:
        server.serve_forever()
