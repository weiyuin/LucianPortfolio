import math
import GvVisionAssembly
from ScImageShow import ScImageShow

pA = GvVisionAssembly.sc2Vector(305.4, 360.8)
pB = GvVisionAssembly.sc2Vector(500.0, 400.0)
pC = GvVisionAssembly.sc2Vector(894.6, 360.8)


def tinh_goc(dinh, diem1, diem2):
    ux = diem1.GetX() - dinh.GetX()
    uy = diem1.GetY() - dinh.GetY()
    vx = diem2.GetX() - dinh.GetX()
    vy = diem2.GetY() - dinh.GetY()

    tich_co_huong = ux * vy - uy * vx
    tich_vo_huong = ux * vx + uy * vy
    goc_rad = math.atan2(abs(tich_co_huong), tich_vo_huong)
    return math.degrees(goc_rad)


# Tinh goc
goc_A = tinh_goc(pA, pB, pC)#BAC
goc_B = tinh_goc(pB, pA, pC)#ABC
goc_C = tinh_goc(pC, pA, pB)#ACB
goc_AOB = 2 * goc_C
goc_BOC = 2 * goc_A
goc_cung = goc_AOB + goc_BOC


# Ban kinh theo dinh ly sin: R = AC / (2 * sin B)
canh_AC = pA.Distance(pC)
R = canh_AC / (2 * math.sin(math.radians(goc_B)))


# Tim tam O: O nam tren trung truc cua AC, cach trung diem M mot doan R * cos(B)
xM = (pA.GetX() + pC.GetX()) / 2
yM = (pA.GetY() + pC.GetY()) / 2

# vector phap tuyen don vi cua AC
nx = -(pC.GetY() - pA.GetY()) / canh_AC
ny = (pC.GetX() - pA.GetX()) / canh_AC

# quay phap tuyen ve phia diem B
if nx * (pB.GetX() - xM) + ny * (pB.GetY() - yM) < 0:
    nx = -nx
    ny = -ny

# B nhon -> O cung phia B, B tu -> cos(B) < 0 nen O nam phia ben kia
h = R * math.cos(math.radians(goc_B))
xO = xM + h * nx
yO = yM + h * ny
pO = GvVisionAssembly.sc2Vector(xO, yO)


guiArray = GvVisionAssembly.GcScriptGuiArray()
ScImageShow.ImagechowCrossVec(ScImageShow, guiArray, pA, [0, 255, 0], 2)
ScImageShow.ImagechowCrossVec(ScImageShow, guiArray, pB, [0, 255, 0], 2)
ScImageShow.ImagechowCrossVec(ScImageShow, guiArray, pC, [0, 255, 0], 2)
ScImageShow.ImageShowTextXY(ScImageShow, guiArray, pA.GetX() + 15, pA.GetY() - 50, "A", [0, 255, 0], 40)
ScImageShow.ImageShowTextXY(ScImageShow, guiArray, pB.GetX() + 15, pB.GetY() - 50, "B", [0, 255, 0], 40)
ScImageShow.ImageShowTextXY(ScImageShow, guiArray, pC.GetX() + 15, pC.GetY() - 50, "C", [0, 255, 0], 40)
ScImageShow.ImageShowLineSegVec(ScImageShow, guiArray, pA, pB, [255, 255, 0], 1)
ScImageShow.ImageShowLineSegVec(ScImageShow, guiArray, pB, pC, [255, 255, 0], 1)

duong_tron = GvVisionAssembly.scCircle(pO, R)
ScImageShow.ImageShowWholeCircle(ScImageShow, guiArray, duong_tron, [0, 160, 255], 2)
ScImageShow.ImagechowCrossVec(ScImageShow, guiArray, pO, [0, 160, 255], 2)
ScImageShow.ImageShowTextXY(ScImageShow, guiArray, pO.GetX() + 15, pO.GetY() + 15, "O", [0, 160, 255], 40)
ScImageShow.ImageShowLineSegVec(ScImageShow, guiArray, pO, pA, [0, 160, 255], 1)
ScImageShow.ImageShowLineSegVec(ScImageShow, guiArray, pO, pB, [0, 160, 255], 1)
ScImageShow.ImageShowLineSegVec(ScImageShow, guiArray, pO, pC, [0, 160, 255], 1)

GvGuiDataAgent.SetGraphicDisplay("View-1", guiArray)
