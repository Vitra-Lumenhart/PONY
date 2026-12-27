import unittest,threading,time,json,urllib.request,urllib.error,subprocess,re
from pathlib import Path
import head,install
class Tests(unittest.TestCase):
    def test_sound_driver(self):
        from unittest.mock import patch
        import tempfile,os
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/'sound_direction.py'
            f.write_text('class SoundDirection: pass')
            with patch.dict(os.environ,SOUND_DRIVER=str(f)),patch.object(Path,'exists',return_value=True):
                self.assertEqual(head.sound()[1],'listening')
    def test_echo(self):
        self.assertEqual(head.echo([-1,59,60]),59.5)
        self.assertIsNone(head.echo([10,28,60]))
        self.assertIsNone(head.echo([-1,-1,None]))
        self.assertEqual([head.sector(n) for n in (12,0,-20)],['left','center','right'])
    def test_api(self):
        server=head.ThreadingHTTPServer(('127.0.0.1',0),head.Handler)
        threading.Thread(target=server.serve_forever,daemon=True).start()
        def get(path):
            with urllib.request.urlopen('http://127.0.0.1:%s/'%server.server_port+path) as r:return r.read()
        try:
            head.snapshot={'time':time.time()-10}
            with self.assertRaises(urllib.error.HTTPError):get('v1/head')
            head.snapshot={'time':time.time(),'cm':59.2}
            self.assertTrue(json.loads(get('v1/head?t=1'))['live'])
            self.assertIn(b'echoStrip',get('perspective'))
            self.assertIn(b'Acoustic bench',get('acoustic'))
        finally:server.shutdown();server.server_close()
    def test_patch(self):
        s="""NAV=()
POV=Path('/tmp')
class Gateway:
    def do_GET(self):
        try:
            ## White Fang POV
            pass
        finally:pass"""
        a=install.patch(s,'<article>skin</article>')
        self.assertEqual(a,install.patch(*a))
        self.assertIn('skin',a[1])
    def test_js(self):
        for f in ('strip.html','acoustic.html'):
            js=Path(f).read_text().split('<script>')[1].split('</script>')[0]
            subprocess.run(['node','--check'],input=js,text=True,check=True)
        code=js[js.index('function lag'):js.index('function levels')]
        test="""const N=1024,tau=Math.PI*2,rate=48000,xy=[[0,1],[Math.sqrt(.75),-.5],[-Math.sqrt(.75),-.5]];
        let angle=0;const $=id=>({value:id==='angle'?angle:12});
        for(angle=0;angle<360;angle+=5){
            const r=solve(synthetic(),.12,rate);
            if(!r || Math.abs((r.deg-angle+540)%360-180)>5)throw Error(angle);
        }
        if(solve(xy.map(()=>new Float32Array(N)),.12,rate))throw Error('silent');
        """
        subprocess.run(['node'],input=code+test,text=True,check=True)
if __name__=='__main__':unittest.main()
