# out/penthouse.glb, and with '-- open' out/penthouse-open.glb without the roof: plain PBR model in metres, y up as glTF asks, cameras named, the first one inside the living room
import bpy,os,sys,tempfile
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T=tempfile.mkdtemp()
sc=bpy.context.scene
LIM={'walnut.jpg':2048,'walnut_floor.jpg':2048,'marble.jpg':2048,'city.jpg':2048}
for im in list(bpy.data.images):
    if im.source!='FILE': continue
    n=os.path.basename(im.filepath); L=LIM.get(n,1024); m=max(im.size)
    if m>L: im.scale(max(1,round(im.size[0]*L/m)),max(1,round(im.size[1]*L/m)))
    im.file_format='JPEG'; p=os.path.join(T,n); im.save(filepath=p,quality=86); im.filepath=p; im.reload()
# simple materials: colour or picture, roughness, metal, glow. The fine Cycles bump stays in the .blend
for m in bpy.data.materials:
    if not m.use_nodes: continue
    b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
    if b:
        for l in list(b.inputs['Emission Color'].links): m.node_tree.links.remove(l)
        if m.name=='flame': m.node_tree.links.new(b.outputs[0],next(q for q in m.node_tree.nodes if q.type=='OUTPUT_MATERIAL').inputs[0])
        for l in list(b.inputs['Normal'].links): m.node_tree.links.remove(l)
        b.inputs['Sheen Weight'].default_value=0
g=bpy.data.materials
for n,a,c in(('glass',.12,(.55,.68,.76)),('guard',.16,(.72,.82,.80))):
    m=g[n]; m.node_tree.nodes.clear(); N=m.node_tree.nodes; o=N.new('ShaderNodeOutputMaterial'); b=N.new('ShaderNodeBsdfPrincipled'); m.node_tree.links.new(b.outputs[0],o.inputs[0]); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Alpha'].default_value=a; b.inputs['Roughness'].default_value=.03; m.blend_method='BLEND'
for m in(g['city'],): m.use_backface_culling=False
for o in list(sc.objects):
    if o.type=='LIGHT' and o.data.type=='AREA': bpy.data.objects.remove(o)
# viewers bring their own light, and the city would make the home a dot: both stay in the .blend
OPEN='open' in sys.argv
for o in list(sc.objects):
    c=o.users_collection[0].name if o.users_collection else ''
    if o.type=='LIGHT' or c=='city' or (OPEN and c=='roof'): bpy.data.objects.remove(o)
# one object per material and collection keeps the file fast to open and still easy to pick apart
import collections; G=collections.defaultdict(list)
for o in list(sc.objects):
    if o.type!='MESH': continue
    for md in o.modifiers:
        if md.type=='SUBSURF': md.levels=1
    G[(o.users_collection[0].name,o.data.materials[0].name if o.data.materials else '')].append(o)
bpy.ops.object.select_all(action='DESELECT')
for (c,m),os_ in G.items():
    for o in os_: o.select_set(True)
    bpy.context.view_layer.objects.active=os_[0]; bpy.ops.object.convert(target='MESH')
    if len(os_)>1: bpy.ops.object.join()
    a=bpy.context.view_layer.objects.active; a.name=f'{c} - {m}'; a.data.name=a.name; bpy.ops.object.select_all(action='DESELECT')
print('MESHES',len(G),'TRIS',sum(len(p.vertices)-2 for o in sc.objects if o.type=='MESH' for p in o.data.polygons))
bpy.ops.export_scene.gltf(filepath=W+('/out/penthouse-open.glb' if OPEN else '/out/penthouse.glb'),export_format='GLB',export_cameras=True,export_lights=False,export_image_format='JPEG',export_jpeg_quality=86,export_yup=True,export_apply=False,export_animations=False)
