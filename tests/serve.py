"""Serves the built site on :8080 and answers partial (Range) requests, so audio can jump ahead. Used by tests/tour-music.js; Cloudflare does not do this, see tools/tts/pieces.py."""
import http.server,os,re
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a): super().__init__(*a,directory=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','dist-web','techquest-site'))
    def log_message(s,*a): pass
    def do_GET(s):
        r=s.headers.get('Range'); p=s.translate_path(s.path)
        if r and os.path.isfile(p):
            n=os.path.getsize(p); a,b=re.match(r'bytes=(\d+)-(\d*)',r).groups(); a=int(a); b=int(b) if b else n-1
            s.send_response(206); s.send_header('Content-Type',s.guess_type(p)); s.send_header('Accept-Ranges','bytes'); s.send_header('Content-Range',f'bytes {a}-{b}/{n}'); s.send_header('Content-Length',str(b-a+1)); s.end_headers()
            try:
                with open(p,'rb') as f: f.seek(a); s.wfile.write(f.read(b-a+1))
            except OSError: pass
        else:
            try: super().do_GET()
            except OSError: pass
http.server.ThreadingHTTPServer(('127.0.0.1',8080),H).serve_forever()
