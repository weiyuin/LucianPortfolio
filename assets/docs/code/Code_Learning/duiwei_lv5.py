from ScImageShow import ScImageShow
import math

KX = 0.0068
KY = 0.0069

objVec = GvTool.GetToolData("对象曲线_007.全部探测点")
objPoint = GvTool.GetToolData("对象点线_004.中点_009")
objLine = GvTool.GetToolData("对象点线_004.线_001.直线结果")
tarVec = GvTool.GetToolData("目标曲线_009.全部探测点")
tarPoint = GvTool.GetToolData("目标点线_006.中点_009")
tarLine = GvTool.GetToolData("目标点线_006.线_001.直线结果")
a1 = objLine.GetRotation().ToDouble()
a2 = tarLine.GetRotation().ToDouble()
objAng = math.degrees(math.atan2(math.sin(a1) * KY, math.cos(a1) * KX))
tarAng = math.degrees(math.atan2(math.sin(a2) * KY, math.cos(a2) * KX))
dAng = tarAng - objAng
while dAng > 90: dAng -= 180
while dAng <= -90: dAng += 180
c = math.cos(math.radians(dAng))
s = math.sin(math.radians(dAng))
print(dAng)

ox, oy = objPoint.GetX() * KX, objPoint.GetY() * KY
tx, ty = tarPoint.GetX() * KX, tarPoint.GetY() * KY
objVec_new = GvVisionAssembly.sc2VectorVec()
for objP in objVec:
    dx = objP.GetX() * KX - ox
    dy = objP.GetY() * KY - oy
    X = (tx + dx * c - dy * s) / KX
    Y = (ty + dx * s + dy * c) / KY
    objVec_new.append(GvVisionAssembly.sc2Vector(X, Y))
objPoint_New = GvVisionAssembly.sc2Vector(tarPoint.GetX(), tarPoint.GetY())

guiArray = GvVisionAssembly.GcScriptGuiArray()
for p in objVec_new:
    ScImageShow.ImagechowCrossVec(ScImageShow, guiArray, p, [255, 0, 0], 1)
for p in tarVec:
    ScImageShow.ImagechowCrossVec(ScImageShow, guiArray, p, [0, 255, 0], 1)
ScImageShow.ImagechowCrossVec(ScImageShow, guiArray, objPoint_New, [255, 0, 0], 2)
GvGuiDataAgent.SetGraphicDisplay("View-4", guiArray)