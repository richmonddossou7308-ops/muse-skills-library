import NatronEngine, os
outdir = '~/workspace/tools/design-motion/proofs-anim3d/natron-frames'
if not os.path.isdir(outdir):
    os.makedirs(outdir)
radial = app.createNode('net.sf.openfx.Radial')
radial.setScriptName('Radial1')
# custom format 1280x720
try:
    radial.getParam('NatronParamFormatChoice').setValue(0)  # custom?
except Exception as e:
    print('format choice', e)
for name, vals in [('NatronParamFormatSize', (1280, 720)), ('size', (500.0, 500.0)), ('bottomLeft', (390.0, 110.0))]:
    p = radial.getParam(name)
    if p:
        for i, v in enumerate(vals):
            try: p.setValue(v, i)
            except Exception as e: print(name, e)
for name, vals in [('color0', (1.0, 0.55, 0.1, 1.0)), ('color1', (0.05, 0.1, 0.45, 1.0))]:
    p = radial.getParam(name)
    if p:
        for i, v in enumerate(vals):
            try: p.setValue(v, i)
            except Exception as e: print(name, e)
tr = app.createNode('net.sf.openfx.TransformPlugin')
tr.setScriptName('Transform1')
tr.connectInput(0, radial)
tp = tr.getParam('translate')
if tp:
    tp.setValueAtTime(-250.0, 1, 0); tp.setValueAtTime(0.0, 1, 1)
    tp.setValueAtTime(250.0, 12, 0); tp.setValueAtTime(0.0, 12, 1)
writer = app.createWriter(os.path.join(outdir, 'natron-###.png'))
writer.setScriptName('Writer1')
writer.connectInput(0, tr)
app.render(writer, 1, 12)
print('NATRON_RENDER_DONE')
