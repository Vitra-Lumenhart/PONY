# White Fang ATLATL R001
from pathlib import Path as _Path
from urllib.parse import urlsplit as _split
import re as _re
_atlas_root=_Path(__ATLAS_ROOT__)
_atlas_row=(_atlas_root/'row.inc').read_bytes()
_atlas_send=H.send
_atlas_get=H.do_GET
def _poster_send(self,data,typ,*args,**kwargs):
    if 'html' in typ and isinstance(data,bytes) and b'class="wf-atlas"' not in data:
        match=_re.search(rb'<header\b[^>]*\bwf-nav\b[^>]*>.*?</header>',data,_re.S)
        if match:
            pos=match.end()-len(b'</header>')
            data=data[:pos]+_atlas_row+data[pos:]
    return _atlas_send(self,data,typ,*args,**kwargs)
def _poster_get(self):
    match=_re.fullmatch(r'/atlatl/((?:0[1-9]|1[0-2])\.html)',_split(self.path).path)
    if not match:return _atlas_get(self)
    if not _re.fullmatch(r'(127\.0\.0\.1|localhost)(:\d+)?',self.headers.get('Host','')):
        return self.send_error(403)
    return self.send((_atlas_root/match[1]).read_bytes(),'text/html; charset=utf-8')
H.send=_poster_send
H.do_GET=_poster_get
