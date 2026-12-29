# render.py <camera index> <out.png> <width> <samples> [exposure]
import bpy, sys, os
a=sys.argv[sys.argv.index('--')+1:]; i,out,W,N=int(a[0]),a[1],int(a[2]),int(a[3]); ex=float(a[4]) if len(a)>4 else 0
sc=bpy.context.scene; cams=sorted([o for o in bpy.data.objects if o.type=='CAMERA'],key=lambda o:o.name); sc.camera=cams[i]
sc.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices()
for d in pr.devices: d.use=d.type=='METAL'
c=sc.cycles; c.device='GPU'; c.samples=N; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=8; c.diffuse_bounces=4; c.glossy_bounces=4; c.transparent_max_bounces=16; c.sample_clamp_indirect=6; c.caustics_reflective=False; c.caustics_refractive=False
sc.render.resolution_x=W; sc.render.resolution_y=round(W*.625); sc.render.resolution_percentage=100; sc.render.use_persistent_data=False
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=ex
sc.render.image_settings.file_format='PNG'; sc.render.filepath=out; bpy.ops.render.render(write_still=True)
