"""Albatroz-de-sobrancelha-negra (Thalassarche melanophris) — modelo, rig e animações
procedurais em Blender (bpy). Ave voltada para +Y (Blender) => -Z no glTF/Three.js.
Uso: python albatroz.py <saida.glb> [preview.png]
"""
import sys, math, bpy
import bmesh
from mathutils import Vector, Matrix, Euler, Quaternion

OUT = sys.argv[1]
PREV = sys.argv[2] if len(sys.argv) > 2 else None

bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
scn.render.fps = 24

# ---------------------------------------------------------------- paleta
DARK = (0.055, 0.057, 0.065)      # dorso / face superior das asas (preto-acinzentado)
DARK2 = (0.085, 0.082, 0.085)
WHITE = (0.86, 0.86, 0.84)
GREY = (0.30, 0.31, 0.33)         # leve sombreado da cabeça/pescoço
BILL = (0.93, 0.56, 0.12)          # bico amarelo-alaranjado
BILLTIP = (0.78, 0.25, 0.22)       # ponta rosada/avermelhada
FEET = (0.62, 0.55, 0.58)
EYE = (0.01, 0.01, 0.012)

def lerp(a, b, t): return a + (b - a) * t
def smooth(e0, e1, x):
    t = max(0.0, min(1.0, (x - e0) / (e1 - e0))); return t * t * (3 - 2 * t)
def mix(c1, c2, t): return tuple(lerp(c1[i], c2[i], t) for i in range(3))

# ---------------------------------------------------------------- malha manual (verts, faces, cores, pesos)
V, F, COL, W = [], [], [], []   # W: dict bone->peso por vértice

def add_vert(p, col, w):
    V.append(Vector(p)); COL.append(col); W.append(w); return len(V) - 1

# ---------------- CORPO (lofting de seções elípticas ao longo do eixo Y)
# (y, largura x, altura z, centro z)
SECS = [
    (-0.56, 0.010, 0.006, 0.010),
    (-0.50, 0.050, 0.014, 0.012),   # cauda curta
    (-0.42, 0.075, 0.035, 0.010),
    (-0.30, 0.110, 0.080, 0.000),
    (-0.15, 0.140, 0.120, -0.005),
    (0.00, 0.155, 0.135, 0.000),
    (0.14, 0.140, 0.125, 0.010),
    (0.26, 0.100, 0.095, 0.035),    # peito -> pescoço
    (0.35, 0.072, 0.075, 0.060),
    (0.42, 0.068, 0.072, 0.075),    # cabeça
    (0.49, 0.072, 0.074, 0.080),
    (0.55, 0.058, 0.060, 0.078),
    (0.595, 0.034, 0.038, 0.068),
    (0.615, 0.012, 0.016, 0.060),
]
NR = 28
rings = []
for (y, rx, rz, cz) in SECS:
    ring = []
    for j in range(NR):
        a = 2 * math.pi * j / NR
        x, z = math.cos(a) * rx, math.sin(a) * rz
        # barriga um pouco mais cheia, dorso mais achatado
        if z < 0: z *= 1.10
        p = (x, y, cz + z)
        nz = math.sin(a)
        # --- cor
        c = WHITE
        if -0.32 < y < 0.20 and nz > 0.35:                   # manto escuro entre as asas
            c = mix(WHITE, DARK2, smooth(0.35, 0.6, nz))
        if y < -0.40:                                        # cauda cinza-escura
            c = mix(c, DARK, smooth(-0.40, -0.46, -y * -1) if False else smooth(0.40, 0.47, -y))
        if 0.30 < y < 0.58 and nz > 0.55:                    # leve cinza no alto da cabeça
            c = mix(c, GREY, 0.18)
        # sobrancelha negra: faixa na lateral da cabeça, passando pelo olho
        if 0.43 < y < 0.60 and abs(x) > rx * 0.35 and -0.05 < nz < 0.75:
            t = 1 - abs((y - 0.515) / 0.085)
            c = mix(c, DARK, max(0.0, min(1.0, t * 2.2)) * smooth(-0.05, 0.12, nz) * (1 - smooth(0.55, 0.75, nz)))
        # --- pesos
        w = {}
        if y > 0.30: w = {"cabeca": smooth(0.30, 0.40, y), "pescoco": 1 - smooth(0.30, 0.40, y)}
        elif y > 0.18: w = {"pescoco": smooth(0.18, 0.30, y), "corpo": 1 - smooth(0.18, 0.30, y)}
        elif y < -0.36: w = {"cauda": smooth(-0.36, -0.46, y) if False else smooth(0.36, 0.46, -y), "corpo": 1 - smooth(0.36, 0.46, -y)}
        else: w = {"corpo": 1.0}
        ring.append(add_vert(p, c, w))
    rings.append(ring)
for r in range(len(rings) - 1):
    for j in range(NR):
        a, b = rings[r][j], rings[r][(j + 1) % NR]
        c, d = rings[r + 1][(j + 1) % NR], rings[r + 1][j]
        F.append((a, b, c, d))
# tampas
tail_c = add_vert((0, -0.565, 0.010), DARK, {"cauda": 1})
for j in range(NR): F.append((rings[0][(j + 1) % NR], rings[0][j], tail_c))
nose_c = add_vert((0, 0.62, 0.060), WHITE, {"cabeca": 1})
for j in range(NR): F.append((rings[-1][j], rings[-1][(j + 1) % NR], nose_c))

# ---------------- BICO (seções; levemente curvo e com gancho na ponta)
BSEC = [(0.590, 0.024, 0.030, 0.062), (0.64, 0.019, 0.026, 0.056), (0.70, 0.015, 0.021, 0.050),
        (0.75, 0.012, 0.017, 0.045), (0.79, 0.010, 0.014, 0.040), (0.815, 0.008, 0.012, 0.034), (0.828, 0.004, 0.007, 0.024)]
NB = 14
brings = []
for (y, rx, rz, cz) in BSEC:
    ring = []
    for j in range(NB):
        a = 2 * math.pi * j / NB
        x, z = math.cos(a) * rx, math.sin(a) * rz
        z = z * (1.15 if z > 0 else 0.85)
        c = mix(BILL, BILLTIP, smooth(0.765, 0.81, y))
        if z < -0.004 and y < 0.75: c = mix(c, (0.80, 0.50, 0.20), 0.35)   # mandíbula
        ring.append(add_vert((x, y, cz + z), c, {"cabeca": 1}))
    brings.append(ring)
for r in range(len(brings) - 1):
    for j in range(NB):
        F.append((brings[r][j], brings[r][(j + 1) % NB], brings[r + 1][(j + 1) % NB], brings[r + 1][j]))
btip = add_vert((0, 0.836, 0.012), BILLTIP, {"cabeca": 1})
for j in range(NB): F.append((brings[-1][j], brings[-1][(j + 1) % NB], btip))

# ---------------- OLHOS (pequenas esferas escuras)
def sphere(center, r, col, w, seg=10, ring=7, scale=(1, 1, 1)):
    idx = []
    top = add_vert((center[0], center[1], center[2] + r * scale[2]), col, w)
    for i in range(1, ring):
        th = math.pi * i / ring
        row = []
        for j in range(seg):
            ph = 2 * math.pi * j / seg
            row.append(add_vert((center[0] + r * scale[0] * math.sin(th) * math.cos(ph),
                                 center[1] + r * scale[1] * math.sin(th) * math.sin(ph),
                                 center[2] + r * scale[2] * math.cos(th)), col, w))
        idx.append(row)
    bot = add_vert((center[0], center[1], center[2] - r * scale[2]), col, w)
    for j in range(seg): F.append((top, idx[0][j], idx[0][(j + 1) % seg]))
    for i in range(len(idx) - 1):
        for j in range(seg):
            F.append((idx[i][j], idx[i + 1][j], idx[i + 1][(j + 1) % seg], idx[i][(j + 1) % seg]))
    for j in range(seg): F.append((bot, idx[-1][(j + 1) % seg], idx[-1][j]))
for s in (-1, 1):
    sphere((s * 0.056, 0.515, 0.098), 0.0115, EYE, {"cabeca": 1})

# ---------------- PÉS (recolhidos para trás, sob a cauda)
for s in (-1, 1):
    sphere((s * 0.035, -0.47, -0.035), 0.05, FEET, {"cauda": 1}, seg=8, ring=5, scale=(0.32, 1.0, 0.18))

# ---------------- ASAS (perfil aerodinâmico, 3 segmentos, primárias recortadas)
SHOULDER_X = 0.105
SPAN = 1.15                     # meia-envergadura -> 2,30 m total
NS, NC = 34, 9                  # estações em envergadura / corda

def planform(s):
    """s: 0..1 ao longo da meia-asa. Retorna (bordo de ataque y, corda, espessura relativa, z)"""
    x = s
    # bordo de ataque: avança no punho (~0.55) e varre para trás até a ponta
    le = 0.085 + 0.035 * smooth(0.0, 0.55, x) - 0.20 * smooth(0.55, 1.0, x) ** 1.4
    chord = lerp(0.30, 0.205, smooth(0.0, 0.5, x))
    chord = chord * (1 - 0.72 * smooth(0.62, 1.0, x) ** 1.15)
    chord = max(chord, 0.022)
    # primárias: recorte serrilhado no bordo de fuga da mão
    if x > 0.66:
        k = (x - 0.66) / 0.34 * 9.0
        chord *= 1 - 0.07 * (0.5 + 0.5 * math.cos(2 * math.pi * k)) * smooth(0.66, 0.75, x)
    th = lerp(0.13, 0.05, smooth(0.0, 1.0, x))
    z = 0.012 * math.sin(math.pi * x)       # leve diedro/curvatura
    return le, chord, th, z

def wing_weights(s, side):
    sfx = "_D" if side > 0 else "_E"
    # junções: cotovelo ~0.40, punho ~0.66
    a = smooth(0.34, 0.46, s); b = smooth(0.60, 0.72, s)
    w = {"asa1" + sfx: (1 - a), "asa2" + sfx: a * (1 - b), "asa3" + sfx: b}
    if s < 0.08:  # raiz presa ao corpo
        t = s / 0.08; w = {k: v * t for k, v in w.items()}; w["corpo"] = 1 - t
    return w

def build_wing(side):
    loops = []
    for i in range(NS + 1):
        s = (i / NS) ** 0.92
        le, ch, th, zc = planform(s)
        x = side * (SHOULDER_X + s * (SPAN - SHOULDER_X))
        loop = []
        # superior (bordo de ataque -> fuga) e inferior (fuga -> ataque)
        us = [0.5 * (1 - math.cos(math.pi * k / NC)) for k in range(NC + 1)]
        pts = []
        for u in us:            # superior
            t = th * ch * (2.6 * math.sqrt(max(u, 1e-6)) * (1 - u) ** 1.3)
            pts.append((u, zc + t * 0.95, True))
        for u in reversed(us[1:-1]):   # inferior
            t = th * ch * (0.9 * math.sqrt(max(u, 1e-6)) * (1 - u) ** 1.8)
            pts.append((u, zc - t * 0.55, False))
        for (u, z, top) in pts:
            y = le - u * ch
            if top:
                c = mix(DARK, DARK2, 0.25 + 0.25 * math.sin(i * 0.9) * smooth(0.6, 1.0, s))   # variação sutil nas primárias
                if u > 0.82 and s < 0.62: c = mix(c, (0.13, 0.13, 0.14), 0.5)
            else:
                # face inferior: centro branco, borda de ataque larga escura e borda de fuga escura
                lead = 1 - smooth(0.18, 0.38 + 0.10 * s, u)
                trail = smooth(0.86, 0.97, u)
                tip = smooth(0.70, 0.88, s)
                d = max(lead, trail, tip)
                c = mix(WHITE, DARK, d)
            loop.append(add_vert((x, y, z), c, wing_weights(s, side)))
        loops.append(loop)
    n = len(loops[0])
    for i in range(NS):
        for j in range(n):
            a, b = loops[i][j], loops[i][(j + 1) % n]
            c, d = loops[i + 1][(j + 1) % n], loops[i + 1][j]
            F.append((a, b, c, d) if side > 0 else (a, d, c, b))
    # tampa da ponta
    tip_c = add_vert(tuple(sum((V[k] for k in loops[-1]), Vector()) / n), DARK, wing_weights(1.0, side))
    for j in range(n):
        a, b = loops[-1][j], loops[-1][(j + 1) % n]
        F.append((a, b, tip_c) if side > 0 else (b, a, tip_c))

build_wing(+1)
build_wing(-1)

# ---------------------------------------------------------------- objeto Blender
me = bpy.data.meshes.new("Albatroz")
me.from_pydata([tuple(v) for v in V], [], F)
me.update(calc_edges=True)
bm = bmesh.new(); bm.from_mesh(me)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bm.to_mesh(me); bm.free()
obj = bpy.data.objects.new("Albatroz", me)
scn.collection.objects.link(obj)
for p in me.polygons: p.use_smooth = True

col_attr = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
for i, c in enumerate(COL):
    col_attr.data[i].color = (c[0], c[1], c[2], 1.0)

mat = bpy.data.materials.new("Plumagem")
mat.use_nodes = True
nt = mat.node_tree
bsdf = nt.nodes.get("Principled BSDF")
vc = nt.nodes.new("ShaderNodeVertexColor"); vc.layer_name = "Col"
nt.links.new(vc.outputs["Color"], bsdf.inputs["Base Color"])
bsdf.inputs["Roughness"].default_value = 0.78
me.materials.append(mat)

# ---------------------------------------------------------------- armature
arm_data = bpy.data.armatures.new("RigAlbatroz")
arm = bpy.data.objects.new("RigAlbatroz", arm_data)
scn.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="EDIT")
eb = arm_data.edit_bones
def bone(name, h, t, parent=None, roll=0.0):
    b = eb.new(name); b.head = h; b.tail = t; b.roll = roll
    if parent: b.parent = eb[parent]; b.use_connect = False
    return b
bone("corpo", (0, -0.30, 0.0), (0, 0.20, 0.0))
bone("pescoco", (0, 0.20, 0.02), (0, 0.36, 0.065), "corpo")
bone("cabeca", (0, 0.36, 0.065), (0, 0.58, 0.075), "pescoco")
bone("cauda", (0, -0.30, 0.0), (0, -0.56, 0.01), "corpo")
for side, sfx in ((1, "_D"), (-1, "_E")):
    x0, x1, x2, x3 = SHOULDER_X, SHOULDER_X + 0.34 * (SPAN - SHOULDER_X), SHOULDER_X + 0.66 * (SPAN - SHOULDER_X), SPAN
    bone("asa1" + sfx, (side * x0, 0.10, 0.01), (side * x1, 0.11, 0.015), "corpo")
    bone("asa2" + sfx, (side * x1, 0.11, 0.015), (side * x2, 0.115, 0.012), "asa1" + sfx)
    bone("asa3" + sfx, (side * x2, 0.115, 0.012), (side * x3, -0.10, 0.0), "asa2" + sfx)
bpy.ops.object.mode_set(mode="OBJECT")

# pesos
for bname in [b.name for b in arm_data.bones]:
    obj.vertex_groups.new(name=bname)
for i, w in enumerate(W):
    tot = sum(w.values()) or 1.0
    for k, v in w.items():
        if v > 1e-4: obj.vertex_groups[k].add([i], v / tot, "REPLACE")
obj.parent = arm
mod = obj.modifiers.new("Armature", "ARMATURE"); mod.object = arm

# ---------------------------------------------------------------- animações
pb = arm.pose.bones
for p in pb: p.rotation_mode = "QUATERNION"
REST = {b.name: b.matrix_local.to_3x3() for b in arm_data.bones}

def set_rot(name, rot_world):
    """rotação dada em eixos do mundo (Blender), relativa à pose de repouso do pai"""
    B = REST[name]
    pb[name].rotation_quaternion = (B.inverted() @ rot_world @ B).to_quaternion()

def R(axis, ang): return Matrix.Rotation(ang, 3, axis)
Y, Z, X = "Y", "Z", "X"

def wing_pose(side, up1, up2, up3, sweep1=0.0, sweep2=0.0, sweep3=0.0, twist3=0.0):
    sfx = "_D" if side > 0 else "_E"
    s = 1 if side > 0 else -1
    # para a asa direita (x>0), subir = rotação negativa em Y; varrer p/ trás = negativa em Z
    set_rot("asa1" + sfx, R(Y, -s * up1) @ R(Z, -s * sweep1))
    set_rot("asa2" + sfx, R(Y, -s * up2) @ R(Z, -s * sweep2))
    set_rot("asa3" + sfx, R(Y, -s * up3) @ R(Z, -s * sweep3) @ R(X, twist3))

def key_all(frame):
    for p in pb:
        p.keyframe_insert("rotation_quaternion", frame=frame)
        p.keyframe_insert("location", frame=frame)

def make_action(name, frames, fn):
    arm.animation_data_create()
    act = bpy.data.actions.new(name)
    arm.animation_data.action = act
    for f in range(frames + 1):
        t = f / frames
        for p in pb:
            p.rotation_quaternion = Quaternion(); p.location = (0, 0, 0)
        fn(t)
        key_all(f)
    # interpolação linear evita "pausas" no loop
    try:
        for fc in act.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    except AttributeError:
        pass
    act.use_fake_user = True
    tr = arm.animation_data.nla_tracks.new(); tr.name = name
    tr.strips.new(name, 0, act)
    arm.animation_data.action = None
    return act

TAU = 2 * math.pi

def anim_planar(t):           # planeio dinâmico: asas abertas, pontas flexionando com o ar
    a = TAU * t
    for side in (1, -1):
        wing_pose(side, 0.04 + 0.03 * math.sin(a), -0.03 + 0.02 * math.sin(a - 0.6),
                  0.06 * math.sin(a - 1.1) - 0.02, twist3=0.04 * math.sin(a))
    set_rot("cabeca", R(Z, 0.18 * math.sin(a)) @ R(X, 0.05 * math.sin(2 * a)))
    set_rot("pescoco", R(Z, 0.06 * math.sin(a - 0.4)))
    set_rot("cauda", R(Z, -0.10 * math.sin(a)) @ R(X, 0.04 * math.sin(2 * a)))
    pb["corpo"].location = (0, 0, 0)

def anim_bater(t):            # batida de asas: onda do ombro até a ponta
    a = TAU * t
    for side in (1, -1):
        wing_pose(side, 0.12 + 0.62 * math.sin(a), 0.05 + 0.40 * math.sin(a - 0.55),
                  0.04 + 0.42 * math.sin(a - 1.05),
                  sweep1=0.10 * (0.5 - 0.5 * math.cos(a)), sweep2=-0.15 * (0.5 - 0.5 * math.cos(a)),
                  twist3=-0.22 * math.cos(a - 0.6))
    set_rot("cabeca", R(X, -0.05 * math.sin(a + 1.2)))
    set_rot("cauda", R(X, 0.10 * math.sin(a + 0.8)))
    set_rot("corpo", R(X, 0.04 * math.sin(a + 1.5)))

def anim_mergulho(t):         # asas recolhidas para o mergulho / velocidade
    a = TAU * t
    for side in (1, -1):
        wing_pose(side, 0.10, -0.12, 0.05 + 0.03 * math.sin(a),
                  sweep1=0.55, sweep2=-1.05, sweep3=0.65 + 0.03 * math.sin(a))
    set_rot("cabeca", R(X, -0.12))
    set_rot("cauda", R(X, 0.05) @ R(Z, 0.05 * math.sin(a)))

make_action("Planar", 48, anim_planar)
make_action("Bater", 20, anim_bater)
make_action("Mergulho", 24, anim_mergulho)

# ---------------------------------------------------------------- exportar GLB
bpy.ops.object.select_all(action="DESELECT")
obj.select_set(True); arm.select_set(True)
kw = dict(filepath=OUT, export_format="GLB", use_selection=True, export_apply=False,
          export_animations=True, export_skins=True, export_yup=True,
          export_animation_mode="NLA_TRACKS", export_optimize_animation_size=True)
try:
    bpy.ops.export_scene.gltf(**kw, export_vertex_color="MATERIAL")
except TypeError:
    bpy.ops.export_scene.gltf(**kw)
print("OK", OUT, "verts", len(V), "faces", len(F))

# ---------------------------------------------------------------- prévia (Cycles CPU)
if PREV:
    pose_t = 0.30
    arm.animation_data.action = bpy.data.actions["Bater"]
    for tr in arm.animation_data.nla_tracks: tr.mute = True
    scn.frame_set(int(20 * pose_t))
    world = bpy.data.worlds.new("W"); scn.world = world; world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.62, 0.78, 0.92, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.9
    sun = bpy.data.objects.new("Sol", bpy.data.lights.new("Sol", "SUN"))
    sun.data.energy = 3.2; sun.rotation_euler = Euler((math.radians(40), math.radians(15), math.radians(30)))
    scn.collection.objects.link(sun)
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    cam.data.lens = 50
    scn.collection.objects.link(cam); scn.camera = cam
    cam.location = (2.6, 2.3, 1.35)
    d = Vector((0, 0.05, 0.05)) - cam.location
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    scn.render.engine = "CYCLES"
    scn.cycles.device = "CPU"; scn.cycles.samples = 48
    scn.render.resolution_x, scn.render.resolution_y = 800, 600
    scn.view_settings.view_transform = "Standard"
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.55
    sun.data.energy = 4.0
    shots = [("Bater", 6, (2.6, 2.3, 1.35)), ("Planar", 0, (0.9, -2.6, 2.6)), ("Planar", 0, (1.9, 1.5, -0.55))]
    import os
    for i, (an, fr, loc) in enumerate(shots):
        arm.animation_data.action = bpy.data.actions[an]
        scn.frame_set(fr)
        cam.location = loc
        d = Vector((0, 0.05, 0.0)) - cam.location
        cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        scn.render.filepath = PREV.replace(".png", f"_{i}.png")
        bpy.ops.render.render(write_still=True)
    print("preview ok")
