import math
from ScImageShow import ScImageShow
# Ma tran phan chieu 1 diem qua 1 duong thang
# [ cos2α   sin2α ]
# [ sin2α  −cos2α ]
def reflect_point(P, A, alpha_deg):
    t = math.radians(2 * alpha_deg)
    c, s = math.cos(t), math.sin(t)
    d = P - A
    return GvVisionAssembly.sc2Vector(A.GetX() + c*d.GetX() + s*d.GetY(),A.GetY() + s*d.GetX() - c*d.GetY())

pA = GvVisionAssembly.sc2Vector(1000, 250)
O = GvVisionAssembly.sc2Vector(500, 400)
line = GvVisionAssembly.scLine(O)
print(line.GetRotation().ToDouble())
pB = reflect_point(pA, O, math.degrees(line.GetRotation().ToDouble()))

guiArray = GvVisionAssembly.GcScriptGuiArray()
ScImageShow.ImagechowCrossVec(ScImageShow, guiArray, pA, [0, 255, 0], 2)
ScImageShow.ImagechowCrossVec(ScImageShow, guiArray, pB, [0, 255, 0], 2)
ScImageShow.ImagechowCrossVec(ScImageShow, guiArray, O, [0, 255, 0], 2)
ScImageShow.ImageShowLine(ScImageShow,guiArray,line,[0, 255, 0],1)#显示直线
ScImageShow.ImageShowTextXY(ScImageShow, guiArray, pA.GetX() + 15, pA.GetY() - 50, "A", [0, 255, 0], 140)
ScImageShow.ImageShowTextXY(ScImageShow, guiArray, pB.GetX() + 15, pB.GetY() - 50, "B", [0, 255, 0], 140)
ScImageShow.ImageShowTextXY(ScImageShow, guiArray, O.GetX() + 15, O.GetY() - 50, "O", [0, 255, 0], 140)
GvGuiDataAgent.SetGraphicDisplay("View-2", guiArray)