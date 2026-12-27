"""Restore illustrated regions locally from an owner-supplied copy. Requires PyMuPDF."""
from pathlib import Path
import hashlib,json,sys,shutil
import fitz
root=Path(__file__).resolve().parent
source=Path(sys.argv[1]).resolve()
if hashlib.sha256(source.read_bytes()).hexdigest()!='94e99f6c00ab2fbe2d5e23380091563bfadd016c0ac560f3dff5d4a696934354':
    sys.exit('Different manual revision. Verify the regions before changing the source digest.')
doc=fitz.open(source)
(root/'clips').mkdir(exist_ok=True)
for item in json.loads((root/'atlas.json').read_text()):
    page=doc[item['page']-1]
    box=fitz.Rect(item['rect']) & page.rect
    z=min(7,1550/max(box.width,box.height))
    page.get_pixmap(matrix=fitz.Matrix(z,z),clip=box).save(str(root/item['image']))
for i,page in enumerate(doc,1):
    page.get_pixmap(matrix=fitz.Matrix(1.35,1.35)).save(str(root/f'sheet{i}.png'))
if source!=root/'manual.pdf':shutil.copyfile(source,root/'manual.pdf')
(root/'local.js').write_text('window.hasManual=true;')
print('Illustrations ready. Reload the atlas.')
