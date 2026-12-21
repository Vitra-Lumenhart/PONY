"""Generate numeric gait data from pinned, separately obtained SunFounder GPL-2.0 SDK.
Only execute reviewed pure math AST nodes after SHA-256 checks; never import pidog.
"""
import ast,hashlib,json,math,sys
from pathlib import Path
REV="cee4bff0874641143c1dad101a40ba88897a4c20"
HASH={"walk.py":"66ac426132dd4a766fe2b78b9a5ac2cded2aaa7d4bc99c07e041cc19cd44669b",
      "pidog.py":"2d4a49bfd95077dd3555d1d7119c32f6324b65833f29896000c6caf528a7d83a",
      "actions.py":"48548e1d8e89686d320f4defc27f36193177f0e5dd99735aed4c5ad4b6dac467"}
def extract(root):
    t={}
    for n,h in HASH.items():
        b=(root/n).read_bytes()
        if hashlib.sha256(b).hexdigest()!=h: raise ValueError("Incorrect pinned source: "+n)
        t[n]=ast.parse(b)
    def klass(name,file):return next(x for x in t[file].body if isinstance(x,ast.ClassDef) and x.name==name)
    walk=klass("Walk","walk.py"); p=klass("Pidog","pidog.py"); a=klass("ActionDict","actions.py")
    leg_defs=[x for x in p.body if isinstance(x,ast.Assign) and any(isinstance(y,ast.Name) and y.id in ("LEG","FOOT") for y in x.targets)]
    leg_defs += [x for x in p.body if isinstance(x,ast.FunctionDef) and x.name in ("coord2polar","legs_angle_calculation")]
    p.body=leg_defs;p.bases=[];p.keywords=[];p.decorator_list=[]
    a.body=[x for x in a.body if isinstance(x,ast.FunctionDef) and x.name=="forward"];a.bases=[];a.keywords=[];a.decorator_list=[]
    env={k:getattr(math,k) for k in ("sin","cos","pi","sqrt","acos","atan2")}
    exec(compile(ast.fix_missing_locations(ast.Module(body=[walk,p,a],type_ignores=[])),"reviewed_pinned_math","exec"),env)
    W=env["Walk"];coords=W(W.FORWARD,W.STRAIGHT).get_coords()
    angles,part=env["ActionDict"]().forward
    assert part=="legs" and len(coords)==len(angles)==49
    return {"source_commit":REV,"source_hashes":HASH,"source_license":"GPL-2.0 (upstream source, not redistributed here)",
            "order":["front_left","front_right","back_left","back_right"],
            "sdk_pins":[2,3,7,8,0,1,10,11],"nominal_leg_mm":[42,76],"sdk_default_speed_percent":50,
            "nominal_max_dps":428,"samples":[{"coords_sdk_mm":c,"servo_deg":d} for c,d in zip(coords,angles)]}
if __name__=="__main__":
    Path(sys.argv[2]).write_text(json.dumps(extract(Path(sys.argv[1])),indent=2)+"\n")
