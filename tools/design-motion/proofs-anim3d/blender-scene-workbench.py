import bpy, math, os, time
t0 = time.time()
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
# Render settings: Cycles CPU, few samples, 720p
scene.render.engine = 'BLENDER_WORKBENCH'
scene.cycles.device = 'CPU'
scene.cycles.samples = 32
scene.cycles.use_denoising = True
scene.render.resolution_x = 1280
scene.render.resolution_y = 720
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'blender-workbench-720p.png')
scene.render.filepath = out
# World
world = bpy.data.worlds.new('World'); scene.world = world
world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (0.02, 0.03, 0.10, 1)
world.node_tree.nodes['Background'].inputs[1].default_value = 0.6

def mat(name, color, metallic=0.0, roughness=0.35):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bsdf = m.node_tree.nodes['Principled BSDF']
    bsdf.inputs['Base Color'].default_value = (*color, 1)
    bsdf.inputs['Metallic'].default_value = metallic
    bsdf.inputs['Roughness'].default_value = roughness
    return m

gold = mat('Gold', (1.0, 0.62, 0.08), metallic=0.9, roughness=0.25)
pink = mat('Pink', (0.95, 0.18, 0.55), roughness=0.3)
cyan = mat('Cyan', (0.05, 0.65, 0.95), roughness=0.3)
floor_m = mat('Floor', (0.05, 0.05, 0.12), roughness=0.15)

# Floor
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, -1.2))
bpy.context.object.data.materials.append(floor_m)
# 3D text
bpy.ops.object.text_add(location=(0, 0, 0.2), rotation=(math.radians(90), 0, 0))
txt = bpy.context.object
txt.data.body = '[prénom]'
txt.data.align_x = 'CENTER'; txt.data.align_y = 'CENTER'
txt.data.extrude = 0.28; txt.data.bevel_depth = 0.03; txt.data.size = 1.6
txt.data.materials.append(gold)
# Torus + spheres
bpy.ops.mesh.primitive_torus_add(major_radius=2.6, minor_radius=0.14, location=(0, -0.4, 0.4), rotation=(math.radians(75), 0, math.radians(15)))
bpy.context.object.data.materials.append(pink)
for x, m in [(-3.4, cyan), (3.4, pink)]:
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.55, location=(x, -0.6, 0.6))
    bpy.context.object.data.materials.append(m)
    bpy.ops.object.shade_smooth()
# Lights
for loc, energy, color in [((4, -6, 6), 900, (1, 0.9, 0.8)), ((-5, -4, 4), 500, (0.6, 0.8, 1)), ((0, 3, 5), 400, (1, 0.6, 0.9))]:
    ld = bpy.data.lights.new('L', 'POINT'); ld.energy = energy; ld.color = color
    lo = bpy.data.objects.new('L', ld); lo.location = loc
    scene.collection.objects.link(lo)
# Camera
cd = bpy.data.cameras.new('Cam'); cd.lens = 42
cam = bpy.data.objects.new('Cam', cd); cam.location = (0, -10.5, 1.6)
cam.rotation_euler = (math.radians(84), 0, 0)
scene.collection.objects.link(cam); scene.camera = cam

bpy.ops.render.render(write_still=True)
print(f'RENDER_DONE {out} {os.path.getsize(out)} bytes in {time.time()-t0:.1f}s')
