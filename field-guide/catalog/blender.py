"""Open this script from disk in Blender and Run Script for a non-destructive lookup panel."""
import bpy,json,pathlib,urllib.parse
root=pathlib.Path(__file__).resolve().parent
data=json.loads((root/'catalog.json').read_text())
bindings={r['object']:r for r in data['objects']}
def lookup(o):
 if not o:return None
 r=bindings.get(o.name)
 if r and o.parent_bone==r['bone']:return r
def render_item(layout,k):
 item=data['parts'][k]
 layout.label(text=k+'  /  '+item['name'])
 layout.label(text=item['group']+'  ·  '+item['kind'])
 if item['interface'].strip():layout.label(text=item['interface'])
 layout.operator('wm.url_open',text='Part record').url=(root/'index.html').as_uri()+'#'+urllib.parse.quote(k)
 if (root.parent/'atlas/index.html').exists():
  layout.operator('wm.url_open',text='Assembly drawing').url=(root.parent/'atlas/index.html').as_uri()+'#'+item['atlas'][0]
 for q in item['faq']+item['context']:
  layout.operator('wm.url_open',text=q+' · '+data['diagnostics'][q]['title']).url=data['diagnostics'][q]['source']
 for p in item['posters']:
  layout.operator('wm.url_open',text=p+' '+data['posters'][p]['title']).url=data['posters'][p]['directive']
class WF_PT_register(bpy.types.Panel):
 bl_idname='WF_PT_register'
 bl_label='PiDog parts'
 bl_space_type='VIEW_3D'
 bl_region_type='UI'
 bl_category='White Fang'
 def draw(self,context):
  box=self.layout
  box.operator('wm.url_open',text='Browse master register').url=(root/'index.html').as_uri()
  o=context.active_object
  if o is None:return
  r=lookup(o)
  if not r:
   box.label(text='No exact object and parent-bone match')
   return
  box.label(text='Reference match · '+r['status'])
  render_item(box,r['part'])
def register():
 old=getattr(bpy.types,'WF_PT_register',None)
 if old:bpy.utils.unregister_class(old)
 bpy.utils.register_class(WF_PT_register)
def unregister():bpy.utils.unregister_class(WF_PT_register)
if __name__=='__main__':register()
