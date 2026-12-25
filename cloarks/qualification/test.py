import rag,io,json,time,threading
from PIL import Image,ImageDraw
from urllib.request import urlopen
from urllib.error import HTTPError
server=rag.ThreadingHTTPServer(('127.0.0.1',0),rag.Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
url='http://127.0.0.1:%d/rag/A.json'%server.server_port
def fake(path):
    if path=='/stream/A':
        return json.dumps(dict(source_seq=n,arrival_s=t))
    im=Image.new('RGB',(140,90))
    for x,color in zip((20,60,100),('red','orange','lime')):
        ImageDraw.Draw(im).ellipse((x+n,30,x+n+10,40),fill=color)
    buf=io.BytesIO()
    im.save(buf,'JPEG',quality=95)
    return buf.getvalue()
rag.read=fake
for n in range(1,5):
    t=time.monotonic()
    rag.sample()
    rag.sample()
    try:
        frames=json.load(urlopen(url))['frames']
        assert n>=3 and [f['seq'] for f in frames]==[n-2,n-1,n]
        assert all(all(f['candidates'].values()) for f in frames)
    except HTTPError as e:
        assert n<3 and e.code==503
time.sleep(4.1)
try:
    urlopen(url)
    raise AssertionError()
except HTTPError as e:
    assert e.code==503
print('PASS')
