# -*- coding: utf-8 -*-
# =============================================================================
# Đề 4 (tự chọn) – Đối vị mở rộng – SVS 2026
# YC1: dựng kết quả hiệu chuẩn ảo   YC2: đối vị căn tâm
# YC3: hiển thị vị trí mới của vật thể trên ảnh mục tiêu
# YC4: khoảng cách lớn nhất/nhỏ nhất giữa 2 nhóm đường cong (lọc 20% hai đầu)
#
# Quy ước đề: X: 0.0068 mm/px, Y: 0.0069 mm/px; X+ sang TRÁI, Y+ xuống DƯỚI,
#             R+ theo chiều kim đồng hồ (CW); X ⟂ Y; tâm ảnh = tâm xoay.
#
# Phần TOÁN (img_to_plat, rot_cw, calc_center_align, apply_align,
# point_to_curve, trim_min_max) chỉ dùng float/tuple -> test được ngoài VA.
# Phần VA (build_virtual_calib, draw_*) dùng API có trong VA_API_*.txt /
# ScImageShow.py. Cách khai báo biến vào/ra của tool script: CHƯA CÓ TRONG
# TÀI LIỆU dự án -> thay các tên ở mục "GLUE" bằng biến thật của bạn.
# =============================================================================
import math
from ScImageShow import ScImageShow
 
KX = 0.0068   # mm/pixel theo X ảnh
KY = 0.0069   # mm/pixel theo Y ảnh
 
 
# ---------------------------------------------------------------------------
# YC1 – Mô hình hiệu chuẩn ảo (ảnh <-> nền tảng), gốc nền tảng = tâm ảnh
#   u tăng sang phải  -> X nền tảng giảm (X+ sang trái)  => X = -(u-u0)*KX
#   v tăng xuống dưới -> Y nền tảng tăng (Y+ xuống dưới) => Y =  (v-v0)*KY
# ---------------------------------------------------------------------------
def img_to_plat(u, v, u0, v0):
    return (-(u - u0) * KX, (v - v0) * KY)
 
 
def plat_to_img(x, y, u0, v0):
    return (u0 - x / KX, v0 + y / KY)
 
 
def build_virtual_calib(imgW, imgH):
    """Tạo GeneralCalibResult ảo để nối vào 通用对位计算工具. 
    Tên property lấy từ VA_API_Calib_Platform.txt. Ý nghĩa/kiểu dữ liệu từng field CHƯA CÓ TRONG TÀI LIỆU -> phải kiểm chứng (xem verify_calib)."""
    u0, v0 = imgW / 2.0, imgH / 2.0
    calib = GvVisionAssembly.GeneralCalibResult()
    matrix1 = GvVisionAssembly.sc2Matrix()
    matrix1.SetElement(0,0,KX)
    matrix1.SetElement(0,1,0.0)
    matrix1.SetElement(1,0,0.0)
    matrix1.SetElement(1,1,KY)
    print(dir(calib.Matrix))
    calib.dImagePixelRadioX = KX
    calib.dImagePixelRadioY = KY
    calib.dAnglePlatformShear = 0.0          # X ⟂ Y
    calib.dAngleImageInPlatform = 0.0        # Giả định: ảnh không xoay so với trục máy
    calib.coordPosImage = GvVisionAssembly.GcCoordPos(u0, v0, 0.0)      # Giả định: tâm xoay trên ảnh
    calib.coordPosPlatform = GvVisionAssembly.GcCoordPos(0.0, 0.0, 0.0) # Giả định: gốc nền tảng
    calib.Matrix = matrix1
    # Ma trận chéo nên thứ tự phần tử sc2Matrix(a,b,c,d) không ảnh hưởng.
    # MapPoint(p) = M*p + T  =>  T = (KX*u0, -KY*v0)
    # calib.matrixImageToPlatform = GvVisionAssembly.sc2XformLinear(GvVisionAssembly.sc2Vector(KX * u0, -KY * v0))
    GvTool.SetToolData("通用对位计算工具_010.对象标定结果",calib)
    GvTool.SetToolData("通用对位计算工具_010.目标标定结果",calib)
    return calib, u0, v0
build_virtual_calib(2448,2048)

def verify_calib(calib, u0, v0):
    """Tâm ảnh phải ra (0,0); tâm+100px theo u phải ra (-0.68, 0);
    tâm+100px theo v phải ra (0, +0.69)."""
    xf = calib.matrixImageToPlatform
    for du, dv in ((0, 0), (100, 0), (0, 100)):
        p = xf.MapPoint(GvVisionAssembly.sc2Vector(u0 + du, v0 + dv))
        ex, ey = img_to_plat(u0 + du, v0 + dv, u0, v0)
        print("img(+%d,+%d) -> VA(%.4f, %.4f)  ky vong(%.4f, %.4f)"
              % (du, dv, p.GetX(), p.GetY(), ex, ey))
 
 
# ---------------------------------------------------------------------------
# YC2 – Đối vị căn tâm (XYD, θ đặt trên XY, tâm xoay = gốc nền tảng)
#   Vị trí mới: P' = R_cw(D) * P + (X, Y)
#   Căn tâm:    R_cw(D)*Co + T = Ct  =>  T = Ct - R_cw(D)*Co
# Trong hệ X+trái / Y+xuống, xoay CW một góc D là:
#   X' =  cosD*X + sinD*Y ;  Y' = -sinD*X + cosD*Y
# ---------------------------------------------------------------------------
def rot_cw(x, y, d_deg):
    r = math.radians(d_deg)
    c, s = math.cos(r), math.sin(r)
    return (c * x + s * y, -s * x + c * y)
 
 
def calc_center_align(ct, co, d_deg):
    """ct, co: tâm mục tiêu / vật thể (mm, hệ nền tảng). d_deg = θt - θo (CW+).
    Trả về (AlignX, AlignY, AlignD) để đối chiếu với output của tool."""
    rx, ry = rot_cw(co[0], co[1], d_deg)
    return (ct[0] - rx, ct[1] - ry, d_deg)
 
 
def apply_align(p, ax, ay, ad):
    rx, ry = rot_cw(p[0], p[1], ad)
    return (rx + ax, ry + ay)
 
 
# ---------------------------------------------------------------------------
# YC4 – Khoảng cách điểm -> đường cong (tính bằng mm trong hệ nền tảng,
# vì KX != KY nên KHÔNG được lấy khoảng cách pixel nhân 1 hệ số).
# Tự viết point->segment vì scPolyline.NearestPoint chưa được tài liệu nói rõ
# là chiếu lên đoạn hay lấy đỉnh gần nhất.
# ---------------------------------------------------------------------------
def _nearest_on_seg(p, a, b):
    vx, vy = b[0] - a[0], b[1] - a[1]
    L2 = vx * vx + vy * vy
    t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / L2))
    return (a[0] + t * vx, a[1] + t * vy)
 
 
def point_to_curve(p, curve):
    """curve: list điểm (mm) theo thứ tự dọc đường cong (đường hở)."""
    best = None
    for i in range(len(curve) - 1):
        q = _nearest_on_seg(p, curve[i], curve[i + 1])
        d = math.hypot(p[0] - q[0], p[1] - q[1])
        if best is None or d < best[0]:
            best = (d, p, q)
    return best
 
 
def trim_min_max(items, ratio=0.2):
    """items: list (d, p, q). Bỏ 20% nhỏ nhất + 20% lớn nhất, trả (min, max)."""
    s = sorted(items, key=lambda t: t[0])
    k = int(len(s) * ratio)
    kept = s[k:len(s) - k]
    if not kept:
        raise ValueError("Qua it diem de loc 20%% (n=%d)" % len(s))
    return kept[0], kept[-1]
 
 
# ---------------------------------------------------------------------------
# Hiển thị (ScImageShow.py). Lưu ý: ImagechowCrossSc2Vec Add cùng 1 object
# guiCross nhiều lần nên có thể chỉ hiện 1 dấu -> vẽ từng điểm bằng
# ImagechowCrossVec. ImageShowPolyline luôn khép kín -> đường cong hở vẽ
# bằng ImageShowLineSegVec từng đoạn.
# ---------------------------------------------------------------------------
 
 
def _v(p):
    return GvVisionAssembly.sc2Vector(p[0], p[1])
 
 
def draw_curve(show, gui, pts_img, color, w=2):
    for i in range(len(pts_img) - 1):
        ScImageShow.ImageShowLineSegVec(ScImageShow,gui, _v(pts_img[i]), _v(pts_img[i + 1]), color, w)
 
 
def draw_cross(ScImageShow, gui, p_img, color, w=2):
    ScImageShow.ImagechowCrossVec(ScImageShow,gui, _v(p_img), color, w)
 
 
def vec_to_list(vec):
    """sc2VectorVec -> list tuple (float)."""
    return [(vec[i].GetX(), vec[i].GetY()) for i in range(len(vec))]
def run(imgW, imgH,
        tgtCenter, objCenter,     # sc2Vector, tọa độ ảnh
        thetaT, thetaO,           # góc (độ) từ định vị hình học
        tgtCurveVec, objCurveVec, # sc2VectorVec, điểm đường cong (tọa độ ảnh)
        toolX=None, toolY=None, toolD=None):  # output 通用对位计算工具 (nếu có)
    u0, v0 = imgW / 2.0, imgH / 2.0
 
    # 1) ảnh -> nền tảng (mm)
    ct = img_to_plat(tgtCenter.GetX(), tgtCenter.GetY(), u0, v0)
    co = img_to_plat(objCenter.GetX(), objCenter.GetY(), u0, v0)
    tgt_curve = [img_to_plat(u, v, u0, v0) for (u, v) in vec_to_list(tgtCurveVec)]
    obj_curve = [img_to_plat(u, v, u0, v0) for (u, v) in vec_to_list(objCurveVec)]
 
    # 2) độ lệch đối vị: ưu tiên output của tool, tự tính để đối chiếu
    dD = thetaT - thetaO          # Giả định: góc định vị là CW+ trên màn hình
    myX, myY, myD = calc_center_align(ct, co, dD)
    ax, ay, ad = (toolX, toolY, toolD) if toolX is not None else (myX, myY, myD)
    print("Align tu tinh : X=%.4f Y=%.4f D=%.4f" % (myX, myY, myD))
    print("Align dang dung: X=%.4f Y=%.4f D=%.4f" % (ax, ay, ad))
 
    # Kiểm chứng: tâm vật thể sau đối vị phải trùng tâm mục tiêu
    co_new = apply_align(co, ax, ay, ad)
    err = math.hypot(co_new[0] - ct[0], co_new[1] - ct[1])
    print("Sai lech tam sau doi vi = %.5f mm (yeu cau ~0)" % err)
    obj_new = [apply_align(p, ax, ay, ad) for p in obj_curve]
    gui = GvVisionAssembly.GcScriptGuiArray()
    draw_curve(ScImageShow, gui, vec_to_list(objCurveVec), [0,0,255])
    draw_cross(ScImageShow, gui, (objCenter.GetX(), objCenter.GetY()), [0,0,255])#对象对位前
    draw_curve(ScImageShow, gui, vec_to_list(tgtCurveVec), [0,255,0]) #目标
    draw_cross(ScImageShow, gui, (tgtCenter.GetX(), tgtCenter.GetY()), [0,255,0])
    draw_curve(ScImageShow, gui, [plat_to_img(x, y, u0, v0) for (x, y) in obj_new], [255,0,0])#对象对位后
    draw_cross(ScImageShow, gui, plat_to_img(co_new[0], co_new[1], u0, v0), [255,0,0])
    items = [point_to_curve(p, tgt_curve) for p in obj_new]
    dmin, dmax = trim_min_max(items, 0.2)
    for d, p, q in (dmin, dmax):
        ScImageShow.ImageShowLineSegVec(ScImageShow,gui, _v(plat_to_img(p[0], p[1], u0, v0)),_v(plat_to_img(q[0], q[1], u0, v0)), [255,0,0], 2)
    msg = u"最大最小距离:%.4f %.4f" % (dmax[0], dmin[0])
    ScImageShow.ImageShowTextXY(ScImageShow,gui, 50, 50, msg, [0,255,0], 60)
    GvGuiDataAgent.SetGraphicDisplay("View-1", gui)
    return ax, ay, ad, dmax[0], dmin[0], gui
Objcenter = GvTool.GetToolData("对象点线_004.中点_009")
thetaObj = GvTool.GetToolData("对象点线_004.线_001.角度")
thetaTarget = GvTool.GetToolData("目标点线_006.线_001.角度")
Targetcenter = GvTool.GetToolData("目标点线_006.中点_009")
tgtVec = GvTool.GetToolData("目标曲线_009.全部探测点")
objVec = GvTool.GetToolData("对象曲线_007.全部探测点")
X1 = GvTool.GetToolData("通用对位计算工具_010.对位计算结果X")
Y1 = GvTool.GetToolData("通用对位计算工具_010.对位计算结果Y")
D1 = GvTool.GetToolData("通用对位计算工具_010.对位计算结果D")

run(2448,2048,Targetcenter,Objcenter,thetaTarget,thetaObj,tgtVec,objVec,X1,Y1,D1)