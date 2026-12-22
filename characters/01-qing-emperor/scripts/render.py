"""blender -b qing_emperor.blend --python scripts/render.py -- OUTDIR SCALE SAMPLES view [view...]"""
import bpy,sys,time
a=sys.argv[sys.argv.index('--')+1:]; S=bpy.context.scene; S.render.resolution_percentage=int(float(a[1])*100); S.cycles.samples=int(a[2]); S.render.image_settings.file_format='PNG'
import os; a[0]=os.path.abspath(a[0])
for v in a[3:]:
    S.camera=bpy.data.objects['Cam_'+v]; r=(900,1350) if v in('front','back','left','right','threequarter') else (1100,1100); S.render.resolution_x,S.render.resolution_y=r
    t=time.time(); S.render.filepath=f'{a[0]}/{v}.png'; bpy.ops.render.render(write_still=True); print('RENDERED',v,round(time.time()-t,1))
