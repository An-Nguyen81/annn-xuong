"""Nhan vat 3D Ga Nu Na Town (Blender bpy, mien phi) – phong cach do choi nhua mem kieu Cocomelon/Pinkfong:
mat to den bong co 2 dom sang, ma hong, hinh khoi tron, vat lieu nhua bong nhe, anh sang mem.
Moi ham tao nhan vat tra ve 1 Empty 'goc' (di chuyen/xoay ca nhan vat) + dict cac bo phan de diem hoat:
  'than' (nhun/squash), 'dau' (lac/nghieng), 'mat' (chop), 'mieng' (khau hinh hat), 'tay_t','tay_p' (vay), 'chan_t','chan_p'.
"""
import bpy, math
from mathutils import Vector

# ---------------------------------------------------------------- vat lieu

def vl(ten, mau, rough=.35, coat=.4, sss=0.0, emit=None):
    m = bpy.data.materials.get(ten) or bpy.data.materials.new(ten)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*mau, 1)
    b.inputs['Roughness'].default_value = rough
    if 'Coat Weight' in b.inputs:
        b.inputs['Coat Weight'].default_value = coat
        b.inputs['Coat Roughness'].default_value = .15
    if sss and 'Subsurface Weight' in b.inputs:
        b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Radius'].default_value = (1, .4, .3)
        b.inputs['Subsurface Scale'].default_value = .05
    if emit and 'Emission Color' in b.inputs:
        b.inputs['Emission Color'].default_value = (*emit, 1)
        b.inputs['Emission Strength'].default_value = 1.5
    return m


def hex2(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x ** 2.2 for x in c)  # sRGB -> linear


def cau(ten, r, pos, scale=(1, 1, 1), mat=None, cha=None, sub=2):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=pos, segments=48, ring_count=24)
    o = bpy.context.object; o.name = ten; o.scale = scale
    bpy.ops.object.shade_smooth()
    if mat: o.data.materials.append(mat)
    if cha: o.parent = cha
    return o


def non(ten, r1, r2, h, pos, rot=(0, 0, 0), mat=None, cha=None):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=h, location=pos, rotation=rot, vertices=48)
    o = bpy.context.object; o.name = ten
    bpy.ops.object.shade_smooth()
    m = o.modifiers.new('bev', 'BEVEL'); m.width = min(r1, h) * .25; m.segments = 4
    if mat: o.data.materials.append(mat)
    if cha: o.parent = cha
    return o


def rong(ten, pos, cha=None):
    bpy.ops.object.empty_add(type='PLAIN_AXES', location=pos)
    o = bpy.context.object; o.name = ten
    if cha: o.parent = cha
    return o


def mat_to(ten, x, y, z, r, cha, huong=(0, -1, 0)):
    """Mat kieu Cocomelon: tron to, den bong, 2 dom sang (to + nho)."""
    g = rong(ten, (x, y, z), cha)
    den = vl('mat_den', hex2('#1d1a24'), rough=.08, coat=1)
    trang = vl('mat_sang', (1, 1, 1), rough=.2, emit=(1, 1, 1))
    cau(ten + '_con', r, (0, 0, 0), (1, .55, 1.15), den, g)
    cau(ten + '_s1', r * .33, (r * .32, -r * .5, r * .38), (1, .5, 1), trang, g)
    cau(ten + '_s2', r * .14, (-r * .3, -r * .52, -r * .32), (1, .5, 1), trang, g)
    return g


def ma_hong(x, y, z, r, cha):
    return cau('ma', r, (x, y, z), (1, .35, .62), vl('ma', hex2('#ff8fb1'), rough=.6, coat=0), cha)


def mieng(ten, x, y, z, w, cha):
    """Mieng cuoi hinh banh – scale Z de 'hat' (mo/dong)."""
    g = rong(ten, (x, y, z), cha)
    cau(ten + '_trong', w, (0, 0, 0), (1, .35, .55), vl('mieng', hex2('#7a1f2b'), rough=.5, coat=0), g)
    cau(ten + '_luoi', w * .55, (0, -w * .05, -w * .22), (1, .3, .45), vl('luoi', hex2('#ff6f8e'), rough=.5, coat=0), g)
    return g

# ---------------------------------------------------------------- 4 nhan vat

def ga_na(pos=(0, 0, 0), s=1.0):
    """GA NA – ga con vang tron nhu qua bong, mo cam, chom long tren dau, trong lac do."""
    goc = rong('GaNa', pos); goc.scale = (s, s, s)
    vang = vl('ga_vang', hex2('#FFD23A'), rough=.45, coat=.35, sss=.15)
    cam = vl('ga_cam', hex2('#FF9B2E'), rough=.4, coat=.5)
    than = rong('GaNa_than', (0, 0, 0), goc)
    cau('GaNa_bung', 1.0, (0, 0, 1.0), (1, .95, 1.0), vang, than)
    dau = rong('GaNa_dau', (0, 0, 1.15), than)
    for i, (dx, dz, rr) in enumerate(((0, .95, .2), (.14, .9, .15), (-.14, .9, .15))):
        cau(f'GaNa_chom{i}', rr, (dx, 0, dz), (.7, .7, 1.3), vang, dau)
    mt = mat_to('GaNa_matT', -.34, -.82, .12, .2, dau); mp = mat_to('GaNa_matP', .34, -.82, .12, .2, dau)
    non('GaNa_mo', .17, .0, .26, (0, -.98, -.08), (math.radians(90), 0, 0), cam, dau)
    ma_hong(-.62, -.72, -.12, .14, dau); ma_hong(.62, -.72, -.12, .14, dau)
    mi = mieng('GaNa_mieng', 0, -.93, -.27, .11, dau)
    tt = rong('GaNa_tayT', (-.92, 0, 1.05), than); tp = rong('GaNa_tayP', (.92, 0, 1.05), than)
    cau('GaNa_canhT', .32, (-.12, 0, -.05), (.55, .5, 1), vang, tt)
    cau('GaNa_canhP', .32, (.12, 0, -.05), (.55, .5, 1), vang, tp)
    trong = rong('GaNa_trong', (.32, -.1, -.25), tp)
    bpy.ops.mesh.primitive_torus_add(major_radius=.28, minor_radius=.07, location=(0, 0, 0), rotation=(math.radians(90), 0, 0))
    o = bpy.context.object; o.parent = trong; o.data.materials.append(vl('trong_do', hex2('#E83B3B'), coat=.8)); bpy.ops.object.shade_smooth()
    for k in range(6):
        a = k * math.pi / 3
        cau(f'GaNa_xeng{k}', .07, (math.cos(a) * .28, 0, math.sin(a) * .28), (1, .4, 1), vl('xeng', (.8, .8, .82), rough=.15, coat=1), trong)
    ct = rong('GaNa_chanT', (-.32, -.1, .08), goc); cp = rong('GaNa_chanP', (.32, -.1, .08), goc)
    cau('GaNa_bcT', .2, (0, -.12, 0), (1, 1.4, .45), cam, ct); cau('GaNa_bcP', .2, (0, -.12, 0), (1, 1.4, .45), cam, cp)
    return goc, dict(than=than, dau=dau, mat=[mt, mp], mieng=mi, tay_t=tt, tay_p=tp, chan_t=ct, chan_p=cp, cao=2.2)


def bobo(pos=(0, 0, 0), s=1.0):
    """BOBO – voi con xanh, tai hong to, voi ngan nhu ken trumpet."""
    goc = rong('BoBo', pos); goc.scale = (s, s, s)
    xanh = vl('voi_xanh', hex2('#6BB8FF'), rough=.45, coat=.35, sss=.1)
    hong = vl('voi_hong', hex2('#FFB3CF'), rough=.55, coat=.2)
    vang = vl('ken_vang', hex2('#FFD23A'), rough=.2, coat=1)
    than = rong('BoBo_than', (0, 0, 0), goc)
    cau('BoBo_bung', .78, (0, 0, .85), (1, .9, 1.05), xanh, than)
    dau = rong('BoBo_dau', (0, 0, 1.75), than)
    cau('BoBo_dauc', .78, (0, 0, 0), (1.05, .95, .95), xanh, dau)
    for sx in (-1, 1):
        cau(f'BoBo_tai{sx}', .55, (sx * .82, .05, .05), (.35, .9, 1), xanh, dau)
        cau(f'BoBo_taih{sx}', .42, (sx * .8, -.05, .05), (.25, .7, .8), hong, dau)
    mt = mat_to('BoBo_matT', -.28, -.66, .12, .17, dau); mp = mat_to('BoBo_matP', .28, -.66, .12, .17, dau)
    voi = rong('BoBo_voi', (0, -.72, -.12), dau)
    non('BoBo_voi1', .17, .13, .45, (0, -.15, -.12), (math.radians(65), 0, 0), xanh, voi)
    cau('BoBo_voiDau', .13, (0, -.36, -.02), (1, 1, 1), xanh, voi)  # dau voi cong len, khong con giong num vu
    ma_hong(-.52, -.55, -.12, .11, dau); ma_hong(.52, -.55, -.12, .11, dau)
    mi = mieng('BoBo_mieng', 0, -.68, -.4, .09, dau)
    tt = rong('BoBo_tayT', (-.74, 0, 1.0), than); tp = rong('BoBo_tayP', (.74, 0, 1.0), than)
    cau('BoBo_tT', .2, (-.05, 0, -.25), (.8, .8, 1.5), xanh, tt); cau('BoBo_tP', .2, (.05, 0, -.25), (.8, .8, 1.5), xanh, tp)
    ct = rong('BoBo_chanT', (-.35, 0, .2), goc); cp = rong('BoBo_chanP', (.35, 0, .2), goc)
    cau('BoBo_cT', .25, (0, 0, 0), (1, 1, .9), xanh, ct); cau('BoBo_cP', .25, (0, 0, 0), (1, 1, .9), xanh, cp)
    return goc, dict(than=than, dau=dau, mat=[mt, mp], mieng=mi, tay_t=tt, tay_p=tp, chan_t=ct, chan_p=cp, cao=2.6)


def may(pos=(0, 0, 0), s=1.0):
    """MAY – cuu con long nhu dam may trang kem, mat hong, dan ukulele hong."""
    goc = rong('May', pos); goc.scale = (s, s, s)
    kem = vl('long_kem', hex2('#FFF4E2'), rough=.85, coat=0, sss=.2)
    hong = vl('mat_cuu', hex2('#FF9EC7'), rough=.5, coat=.3)
    than = rong('May_than', (0, 0, 0), goc)
    import random
    rnd = random.Random(3)
    for k in range(14):  # bong may
        a = rnd.random() * 6.28; z = .45 + rnd.random() * .55
        cau(f'May_long{k}', .38 + rnd.random() * .12, (math.cos(a) * .55, abs(math.sin(a)) * .4, z), (1, 1, 1), kem, than)  # long phia sau/than, khong che mat
    dau = rong('May_dau', (0, -.55, 1.7), than)
    cau('May_mat', .5, (0, 0, 0), (1, .85, .95), hong, dau)
    for k in range(5):
        cau(f'May_toc{k}', .2, ((k - 2) * .17, .05, .45), (1, 1, 1), kem, dau)
    for sx in (-1, 1):
        cau(f'May_tai{sx}', .18, (sx * .52, .05, .12), (1.4, .5, .6), hong, dau)
    mt = mat_to('May_matT', -.2, -.4, .08, .13, dau); mp = mat_to('May_matP', .2, -.4, .08, .13, dau)
    mi = mieng('May_mieng', 0, -.44, -.2, .08, dau)
    tt = rong('May_tayT', (-.75, -.1, 1.0), than); tp = rong('May_tayP', (.75, -.1, 1.0), than)
    cau('May_tT', .14, (0, 0, -.2), (1, 1, 1.4), hong, tt); cau('May_tP', .14, (0, 0, -.2), (1, 1, 1.4), hong, tp)
    uku = rong('May_uku', (.1, -.5, -.25), tp)
    cau('May_ukuThan', .28, (0, 0, 0), (1, .35, 1.15), vl('uku', hex2('#FF6FA8'), coat=.8), uku)
    ct = rong('May_chanT', (-.3, 0, .15), goc); cp = rong('May_chanP', (.3, 0, .15), goc)
    cau('May_cT', .15, (0, 0, 0), (1, 1, 1), hong, ct); cau('May_cP', .15, (0, 0, 0), (1, 1, 1), hong, cp)
    return goc, dict(than=than, dau=dau, mat=[mt, mp], mieng=mi, tay_t=tt, tay_p=tp, chan_t=ct, chan_p=cp, cao=2.3)


def bip(pos=(0, 0, 0), s=1.0):
    """RO-BO BIP – robot hop nhac xanh bac ha, ang-ten den do, phim dan tren bung, mat man hinh."""
    goc = rong('Bip', pos); goc.scale = (s, s, s)
    bh = vl('bip_bacha', hex2('#7CF5D2'), rough=.25, coat=.8)
    bac = vl('bip_bac', (.75, .78, .82), rough=.2, coat=1)
    than = rong('Bip_than', (0, 0, 0), goc)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, .85)); o = bpy.context.object; o.scale = (1.1, .8, .9); o.parent = than
    o.modifiers.new('b', 'BEVEL').width = .18; o.modifiers['b'].segments = 6; o.data.materials.append(bac); bpy.ops.object.shade_smooth()
    for k, c in enumerate(('#FF5A5A', '#FFD23A', '#6BB8FF', '#7CF5D2', '#FF9EC7')):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(-.4 + k * .2, -.41, .8)); p = bpy.context.object
        p.scale = (.16, .05, .42); p.parent = than; p.data.materials.append(vl(f'phim{k}', hex2(c), coat=.8))
        p.modifiers.new('b', 'BEVEL').width = .03
    dau = rong('Bip_dau', (0, 0, 1.75), than)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0)); o = bpy.context.object; o.scale = (1.3, .9, .9); o.parent = dau
    o.modifiers.new('b', 'BEVEL').width = .25; o.modifiers['b'].segments = 6; o.data.materials.append(bh); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -.42, 0)); o = bpy.context.object; o.scale = (1.0, .05, .6); o.parent = dau
    o.modifiers.new('b', 'BEVEL').width = .12; o.data.materials.append(vl('man_hinh', hex2('#1e2d3c'), rough=.1, coat=1))
    sang = vl('mat_led', hex2('#7CF5D2'), emit=hex2('#7CF5D2'))
    mt = rong('Bip_matT', (-.25, -.47, .05), dau); mp = rong('Bip_matP', (.25, -.47, .05), dau)
    cau('Bip_ledT', .11, (0, 0, 0), (1, .3, 1.3), sang, mt); cau('Bip_ledP', .11, (0, 0, 0), (1, .3, 1.3), sang, mp)
    mi = rong('Bip_mieng', (0, -.47, -.17), dau)
    cau('Bip_miengled', .14, (0, 0, 0), (1.3, .3, .35), sang, mi)
    non('Bip_angten', .03, .03, .45, (0, 0, .62), mat=bac, cha=dau)
    cau('Bip_dendo', .1, (0, 0, .88), mat=vl('den_do', hex2('#FF5A5A'), emit=hex2('#FF5A5A')), cha=dau)
    tt = rong('Bip_tayT', (-.7, 0, 1.0), than); tp = rong('Bip_tayP', (.7, 0, 1.0), than)
    cau('Bip_tT', .14, (0, 0, -.22), (1, 1, 1.6), bac, tt); cau('Bip_tP', .14, (0, 0, -.22), (1, 1, 1.6), bac, tp)
    ct = rong('Bip_chanT', (-.32, 0, .2), goc); cp = rong('Bip_chanP', (.32, 0, .2), goc)
    cau('Bip_cT', .2, (0, 0, 0), (1, 1.2, .8), bh, ct); cau('Bip_cP', .2, (0, 0, 0), (1, 1.2, .8), bh, cp)
    return goc, dict(than=than, dau=dau, mat=[mt, mp], mieng=mi, tay_t=tt, tay_p=tp, chan_t=ct, chan_p=cp, cao=2.6)


NV = {'tini': ga_na, 'bobo': bobo, 'may': may, 'bip': bip}

# ---------------------------------------------------------------- canh + den + may quay

def canh_san(mau_troi='#BFE6FF', mua=False):
    """San choi ngoai troi: co xanh, doi tron, may bong, hang rao go – mau tuoi, nen don gian."""
    w = bpy.context.scene.world or bpy.data.worlds.new('W'); bpy.context.scene.world = w
    w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (*hex2(mau_troi), 1)
    w.node_tree.nodes['Background'].inputs[1].default_value = 1.0
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, 0)); bpy.context.object.data.materials.append(vl('co', hex2('#8ED98B'), rough=.9, coat=0))
    for i, (x, y, r, c) in enumerate(((-9, 18, 9, '#7CCB7A'), (8, 22, 12, '#A6E39B'), (0, 30, 14, '#8ED98B'))):
        cau(f'doi{i}', r, (x, y, -r * .55), (1.4, 1, 1), vl(f'doi{i}', hex2(c), rough=.9, coat=0))
    for i, (x, y, z) in enumerate(((-6, 14, 7), (5, 16, 8.5), (12, 18, 6))):
        g = rong(f'may{i}', (x, y, z))
        for k, (dx, dz, r) in enumerate(((0, 0, 1.2), (1.2, -.2, .9), (-1.1, -.3, .85), (.4, .6, .8))):
            cau(f'may{i}_{k}', r, (dx, 0, dz), (1, .7, 1), vl('may_trang', (1, 1, 1), rough=.9, coat=0, emit=(.25, .25, .27)), g)
    go = vl('go', hex2('#E8A86B'), rough=.7, coat=.1)
    for k in range(-8, 9):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(k * .9, 7, .55)); o = bpy.context.object; o.scale = (.22, .12, 1.1)
        o.modifiers.new('b', 'BEVEL').width = .05; o.data.materials.append(go)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 7.05, .8)); o = bpy.context.object; o.scale = (16, .1, .15); o.data.materials.append(go)
    if mua:
        for i, (x, y) in enumerate(((-2.5, -1), (2.8, -.5), (0, 1.5))):
            cau(f'vung{i}', 1.1, (x, y, .01), (1.3, 1, .02), vl('nuoc', hex2('#7FC3F0'), rough=.05, coat=1))


def den_va_may(cam_pos=(0, -9, 2.2), nhin=(0, 0, 1.5), lens=40):
    bpy.ops.object.light_add(type='SUN', location=(4, -6, 10)); s = bpy.context.object; s.data.energy = 3.2
    s.rotation_euler = (math.radians(50), 0, math.radians(30)); s.data.angle = math.radians(12)
    bpy.ops.object.light_add(type='AREA', location=(-5, -6, 5)); a = bpy.context.object; a.data.energy = 900; a.data.size = 6
    a.rotation_euler = (math.radians(60), 0, math.radians(-40))
    bpy.ops.object.camera_add(location=cam_pos); c = bpy.context.object; c.data.lens = lens
    bpy.ops.object.empty_add(location=nhin); dich = bpy.context.object; dich.name = 'dich_may'
    t = c.constraints.new('TRACK_TO'); t.target = dich; t.track_axis = 'TRACK_NEGATIVE_Z'; t.up_axis = 'UP_Y'
    bpy.context.scene.camera = c
    return c, dich


def cai_render(w=1280, h=720, mau=48, eng='CYCLES'):
    sc = bpy.context.scene
    sc.render.engine = eng
    if eng == 'CYCLES':
        sc.cycles.samples = mau; sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'
        sc.cycles.max_bounces = 4
    sc.render.resolution_x, sc.render.resolution_y = w, h
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
    sc.render.film_transparent = False


# ---------------------------------------------------------------- BOI CANH THEO CHU DE BAI (hoc Cocomelon: bai danh rang -> phong tam, bai ngu -> phong ngu ...)
def _nhom(ham):
    """Chay ham dung canh, tra ve danh sach object moi tao (de bat/tat theo doan)."""
    cu = set(bpy.data.objects)
    ham()
    return [o for o in bpy.data.objects if o not in cu]


def hop(ten, pos, sc, mat, bev=.08, cha=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=pos); o = bpy.context.object; o.name = ten; o.scale = sc
    m = o.modifiers.new('b', 'BEVEL'); m.width = bev; m.segments = 4
    o.data.materials.append(mat); bpy.ops.object.shade_smooth()
    if cha: o.parent = cha
    return o


def tru(ten, r, h, pos, rot=(0, 0, 0), mat=None, cha=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=pos, rotation=rot, vertices=32)
    o = bpy.context.object; o.name = ten
    m = o.modifiers.new('b', 'BEVEL'); m.width = min(r, h) * .3; m.segments = 3
    if mat: o.data.materials.append(mat)
    bpy.ops.object.shade_smooth()
    if cha: o.parent = cha
    return o


def _tuong(mau_tuong, mau_san, ke=None):
    hop('tuong', (0, 3.2, 3), (18, .2, 7), vl('tuong_' + mau_tuong, hex2(mau_tuong), rough=.8, coat=0), .02)
    hop('nen', (0, -2, .01), (18, 11, .02), vl('san_' + mau_san, hex2(mau_san), rough=.6, coat=.2), .01)
    if ke:  # gach o vuong / soc tuong
        for i in range(-8, 9):
            hop(f'ke{i}', (i, 3.08, 3), (.04, .02, 7), vl('ke', hex2(ke), rough=.8, coat=0), .005)
        for j in range(7):
            hop(f'keN{j}', (0, 3.08, .5 + j), (18, .02, .04), vl('ke', hex2(ke), rough=.8, coat=0), .005)


def canh_phong_tam():
    trang = vl('su_trang', hex2('#FFFFFF'), rough=.15, coat=1)
    _tuong('#BFE9FF', '#E7F7FF', '#A6DCF5')
    # bon rua + voi + guong + coc ban chai + khan + bong xa phong tren tuong
    hop('bon_rua', (0, 2.6, 1.2), (2.4, .9, .35), trang, .15)
    tru('chan_bon', .25, 1.1, (0, 2.7, .55), mat=trang)
    tru('voi', .07, .5, (0, 2.95, 1.55), mat=vl('inox', (.8, .82, .85), rough=.1, coat=1))
    hop('guong_vien', (0, 3.05, 3.0), (2.2, .08, 1.8), vl('vien_hong', hex2('#FF9EC7'), coat=.8), .3)
    hop('guong', (0, 3.0, 3.0), (1.9, .05, 1.5), vl('kinh', hex2('#DDF4FF'), rough=.02, coat=1), .25)
    tru('coc', .18, .38, (-.9, 2.55, 1.58), mat=vl('coc_vang', hex2('#FFD23A'), coat=.8))
    for k, c in enumerate(('#FF5A5A', '#6BB8FF', '#7CF5D2')):
        tru(f'cb{k}', .03, .55, (-.95 + k * .06, 2.55, 1.85), (0, (k - 1) * .25, 0), vl(f'cbm{k}', hex2(c), coat=.8))
    for k, (x, c) in enumerate(((-6, '#FFB3CF'), (-4.8, '#7CF5D2'), (5, '#FFD23A'))):
        hop(f'khan{k}', (x, 3.0, 2.6), (.9, .08, 1.4), vl(f'khan{k}', hex2(c), rough=.9, coat=0), .1)
    bb = vl('bong_xp', hex2('#E8F8FF'), rough=0, coat=1)
    for k, (x, z, r) in enumerate(((-3, 4.5, .35), (-2.4, 5.2, .22), (3.2, 4.8, .3), (4, 5.6, .2), (2.6, 5.9, .15))):
        cau(f'bongtuong{k}', r, (x, 3.0, z), mat=bb)
    # tham tam tron truoc mat
    cau('tham', 2.2, (0, -.3, .02), (1.6, .9, .01), vl('tham', hex2('#FFD8E6'), rough=.9, coat=0))


def canh_phong_ngu():
    _tuong('#C9B8FF', '#F2E2C4')
    hop('cua_so', (3.5, 3.05, 3.6), (2.6, .05, 2.2), vl('troi_dem', hex2('#2A2F6B'), rough=.5, coat=0, emit=hex2('#2A2F6B')), .2)
    cau('trang', .45, (4.2, 2.98, 4.1), (1, .2, 1), vl('trang_sang', hex2('#FFF2A8'), emit=hex2('#FFF2A8')))
    for k, (x, z) in enumerate(((2.8, 4.3), (3.2, 3.0), (4.6, 3.1), (2.5, 2.9), (3.8, 4.5))):
        cau(f'sao{k}', .08, (x, 2.98, z), mat=vl('sao', hex2('#FFFFFF'), emit=hex2('#FFFFFF')))
    hop('giuong', (-3.6, 2.2, .45), (3.4, 1.8, .7), vl('giuong', hex2('#8FD3FF'), rough=.7, coat=.1), .25)
    hop('chan', (-3.6, 2.0, .9), (3.3, 1.6, .25), vl('chan_hong', hex2('#FFB3CF'), rough=.9, coat=0), .12)
    cau('goi', .45, (-4.6, 2.6, 1.1), (1.3, .7, .45), vl('goi', hex2('#FFFFFF'), rough=.9, coat=0))
    tru('den_ngu', .35, .5, (0, 2.8, 1.6), mat=vl('den_ngu', hex2('#FFE08A'), emit=hex2('#FFE08A')))
    hop('tu_dau', (0, 2.8, .65), (.9, .7, 1.3), vl('go', hex2('#E8A86B'), rough=.7, coat=.1))


def canh_bep():
    _tuong('#FFE3C2', '#FFF6E8', '#F9CF9F')
    hop('ban', (0, 1.9, .75), (7, 1.4, .12), vl('ban_go', hex2('#E8A86B'), rough=.6, coat=.2), .05)
    for x in (-3.2, 3.2):
        tru(f'chan_ban{x}', .1, .75, (x, 1.9, .37), mat=vl('ban_go', hex2('#E8A86B')))
    for k, (x, c) in enumerate(((-2.4, '#FF5A5A'), (-.8, '#FFD23A'), (.8, '#7CCB7A'), (2.4, '#FF9A3A'))):
        tru(f'dia{k}', .45, .06, (x, 1.8, .85), mat=vl('dia', hex2('#FFFFFF'), coat=1))
        cau(f'qua{k}', .22, (x, 1.8, 1.05), mat=vl(f'qua{k}', hex2(c), coat=.8))
    hop('tu_bep', (0, 3.0, 3.6), (8, .4, 1.6), vl('tu_bep', hex2('#8FD3FF'), coat=.3), .1)


CANH = {'san': None, 'phong_tam': canh_phong_tam, 'phong_ngu': canh_phong_ngu, 'bep': canh_bep}
TU_CANH = {
    'phong_tam': r'răng|bàn chải|đánh răng|tắm|rửa|xà phòng|teeth|tooth|brush|bath|wash|soap|bubble|bọt',
    'phong_ngu': r'ngủ|giường|chúc ngủ|đêm|mơ|sleep|bed|night|dream|lullaby|goodnight',
    'bep': r'\băn\b|cơm|rau|trái cây|bữa|uống|\beat\b|yum|food|veggie|fruit|lunch|dinner|breakfast|drink',
}


def chon_canh(loi):
    import re
    dem = {k: len(re.findall(rx, loi, re.I)) for k, rx in TU_CANH.items()}
    k = max(dem, key=dem.get)
    return k if dem[k] >= 2 else 'san'


# ---------------------------------------------------------------- DO VAT CAM TAY (hien dung luc loi nhac toi)
def do_vat(p, ten_nv):
    """Gan vao tay phai cua nhan vat: ban chai, thia; bong xa phong quanh 2 tay. Tra ve dict ten -> [objects]."""
    tp, tt = p['tay_p'], p['tay_t']
    d = {}
    # ban chai o dau tay (tay duoc keo dai x1.8 khi chai -> dat o -.47, sau khi keo = -.85), can huong vao giua mat
    g = rong(ten_nv + '_banchai', (0, 0, -.47), tp); g.scale = (1, 1, 1 / 1.8)
    tru(ten_nv + '_bc_can', .05, .75, (-.25, 0, 0), (0, math.radians(90), 0), vl('bc_can', hex2('#6BB8FF'), coat=.9), g)
    hop(ten_nv + '_bc_long', (-.6, 0, .09), (.18, .1, .12), vl('bc_long', (1, 1, 1), rough=.6, coat=0), .02, g)
    cau(ten_nv + '_kem', .07, (-.6, 0, .17), (1.4, .8, .6), vl('kem_danh_rang', hex2('#A8F0FF'), rough=.3, coat=.5), g)
    d['ban_chai'] = [g] + list(g.children)
    g2 = rong(ten_nv + '_thia', (0, 0, -.47), tp); g2.scale = (1, 1, 1 / 1.8)
    tru(ten_nv + '_thia_can', .04, .55, (-.2, 0, 0), (0, math.radians(90), 0), vl('inox', (.8, .82, .85), rough=.1, coat=1), g2)
    cau(ten_nv + '_thia_mui', .13, (-.5, 0, 0), (1.2, .9, .35), vl('inox', (.8, .82, .85)), g2)
    d['thia'] = [g2] + list(g2.children)
    bb = vl('bong_xp', hex2('#E8F8FF'), rough=0, coat=1)
    bong = []
    for k, (x, y, z, r) in enumerate(((-.1, -.15, -.45, .12), (.1, -.2, -.55, .09), (0, -.1, -.35, .07))):
        bong += [cau(f'{ten_nv}_bongP{k}', r, (x, y, z), mat=bb, cha=tp), cau(f'{ten_nv}_bongT{k}', r, (-x, y, z), mat=bb, cha=tt)]
    d['bong'] = bong
    return d


def hien(objs, co):
    for o in objs:
        o.hide_render = not co
