"""ModernGL headless shader render test (standalone EGL/OSMesa)."""
import os, struct, zlib
OUT = os.path.dirname(os.path.abspath(__file__))
import moderngl
print("moderngl", moderngl.__version__)
ctx = None; errors = []
for backend in ("egl", "osmesa", None):
    try:
        ctx = moderngl.create_standalone_context(backend=backend) if backend else moderngl.create_standalone_context()
        print("context OK backend=", backend, ctx.info.get("GL_RENDERER"), ctx.info.get("GL_VERSION"))
        break
    except Exception as e:
        errors.append(f"{backend}: {type(e).__name__}: {e}")
        print("context FAIL", errors[-1])
if ctx is None:
    raise SystemExit("NO_GL_CONTEXT " + " | ".join(errors))
W, H = 1280, 720
prog = ctx.program(
    vertex_shader="""
        #version 330
        in vec2 in_pos; out vec2 uv;
        void main(){ uv = in_pos*0.5+0.5; gl_Position = vec4(in_pos,0.0,1.0); }
    """,
    fragment_shader="""
        #version 330
        in vec2 uv; out vec4 frag;
        void main(){
            vec2 p = uv*2.0-1.0; p.x *= 1280.0/720.0;
            float r = length(p);
            vec3 col = 0.5+0.5*cos(6.2831*(r*1.5+vec3(0.0,0.33,0.67)));
            col *= smoothstep(1.4,0.2,r);
            frag = vec4(col,1.0);
        }
    """)
import array
vbo = ctx.buffer(array.array('f', [-1,-1, 1,-1, -1,1, 1,1]).tobytes())
vao = ctx.vertex_array(prog, [(vbo, '2f', 'in_pos')])
fbo = ctx.simple_framebuffer((W, H))
fbo.use(); ctx.clear(0,0,0,1); vao.render(moderngl.TRIANGLE_STRIP); ctx.finish()
data = fbo.read(components=3)
print("framebuffer bytes", len(data))
from PIL import Image
img = Image.frombytes("RGB", (W, H), data).transpose(Image.FLIP_TOP_BOTTOM)
path = os.path.join(OUT, "moderngl-shader-1280x720.png")
img.save(path)
print("PNG:", path, img.size, os.path.getsize(path), "bytes")
