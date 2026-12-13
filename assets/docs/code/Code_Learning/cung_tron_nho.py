import math
from ScImageShow import ScImageShow
def ArcPoints(toolP1, toolP2, toolCenter, toolCircle, dR=20, count=25, guiArray=None):
    p1 = GvTool.GetToolData(toolP1)
    p2 = GvTool.GetToolData(toolP2)
    center = GvTool.GetToolData(toolCenter)
    circle = GvTool.GetToolData(toolCircle)
    Rnew = circle.GetRadius() + dR
    cx = center.GetX()
    cy = center.GetY()
    # 交点相对圆心的角度
    a1 = math.atan2(p1.GetY()-cy, p1.GetX()-cx)
    a2 = math.atan2(p2.GetY()-cy, p2.GetX()-cx)
    # 归一化到(-pi, pi]
    sweep = a2 - a1
    while sweep > math.pi:
        sweep -= 2*math.pi
    while sweep <= -math.pi:
        sweep += 2*math.pi
    points = GvVisionAssembly.sc2VectorVec()
    for i in range(count):
        theta = a1 + sweep*i/(count-1)
        pt = GvVisionAssembly.sc2Vector(cx + math.cos(theta)*Rnew, cy + math.sin(theta)*Rnew)
        points.append(pt)
        ScImageShow.ImagechowCrossVec(ScImageShow, guiArray, pt, [0, 255, 0], 1)#显示十字交点
    return points

guiArray = GvVisionAssembly.GcScriptGuiArray()
#区域1
point_Area1 = ArcPoints("多圆多线查找工具_011.交点_004","多圆多线查找工具_011.交点_006","多圆多线查找工具_011.圆_003.圆心","多圆多线查找工具_011.圆_003.圆结果", 20, 25, guiArray)
#区域2
point_Area2 = ArcPoints("多圆多线查找工具_013.交点_004","多圆多线查找工具_013.交点_007","多圆多线查找工具_013.圆_003.圆心","多圆多线查找工具_013.圆_003.圆结果", 20, 25, guiArray)
#区域3
point_Area3 = ArcPoints("多圆多线查找工具_015.交点_004","多圆多线查找工具_015.交点_007","多圆多线查找工具_015.圆_003.圆心","多圆多线查找工具_015.圆_003.圆结果", 20, 25, guiArray)
#区域2
point_Area4 = ArcPoints("多圆多线查找工具_017.交点_004","多圆多线查找工具_017.交点_007","多圆多线查找工具_017.圆_003.圆心","多圆多线查找工具_017.圆_003.圆结果", 20, 25, guiArray)
AllPoint = GvVisionAssembly.sc2VectorVec()
AllPoint = GvVisionAssembly.sc2VectorVec()
for pts in [point_Area1, point_Area2, point_Area3, point_Area4]:
    AllPoint.extend(pts)
print(len(AllPoint))
GvTool.SetToolData("激光位置计算工具_022.图像坐标数组",AllPoint)
GvGuiDataAgent.SetGraphicDisplay("View-2", guiArray)