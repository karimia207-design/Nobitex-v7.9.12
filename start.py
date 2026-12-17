"""Local read-only launcher. Python 3.9+, no packages or credentials."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from urllib.request import urlopen, Request
from urllib.error import HTTPError
import re

WEB = Path(__file__).resolve().parent / 'web'
PUBLIC = {
    'nobitex': ('https://apiv2.nobitex.ir', re.compile(
        r'/market/(?:stats\?dstCurrency=usdt|udf/history\?symbol=[A-Z0-9]{1,24}USDT&resolution=(?:5|15|60|240|D|1D|1440)&(?:countback=500|from=\d{1,11})&to=\d{1,11})')),
    'coingecko': ('https://api.coingecko.com', re.compile(
        r'/api/v3/coins/markets\?vs_currency=usd&order=market_cap_desc&per_page=150&page=1&sparkline=false')),
}

class Local(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB), **kwargs)

    def do_GET(self):
        if self.headers.get('Host') not in ('127.0.0.1:8765', 'localhost:8765'):
            return self.send_error(403)
        url = urlsplit(self.path)
        if url.path != '/api/exchange':
            return super().do_GET()
        query = parse_qs(url.query)
        service = PUBLIC.get(query.get('source', [''])[0])
        path = query.get('path', [''])[0]
        if not service or not service[1].fullmatch(path):
            return self.send_error(400, 'Only public market data supported')
        try:
            with urlopen(Request(service[0]+path, headers={'Accept':'application/json'}), timeout=10) as res:
                data = res.read(8000001)
                if len(data)>8000000:
                    return self.send_error(502)
        except HTTPError as e:
            self.send_response(e.code)
            if e.code==429:
                self.send_header('Retry-After','60')
            self.end_headers()
            return
        except OSError:
            return self.send_error(502, 'Upstream unavailable')
        self.send_response(200)
        self.send_header('Content-Type','application/json')
        self.send_header('Cache-Control','no-store')
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__=='__main__':
    with ThreadingHTTPServer(('127.0.0.1',8765),Local) as server:
        print('http://127.0.0.1:8765/  -  Ctrl+C to stop',flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
