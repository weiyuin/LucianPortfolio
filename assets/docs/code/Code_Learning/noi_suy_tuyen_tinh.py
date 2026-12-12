from ScImageShow import ScImageShow

guiArray=GvVisionAssembly.GcScriptGuiArray()

# 4个角点
pLT=GvTool.GetToolData("坐标系_016.左上_005")
pRT=GvTool.GetToolData("坐标系_016.右上_008")
pRB=GvTool.GetToolData("坐标系_016.右下_006")
pLB=GvTool.GetToolData("坐标系_016.左下_007")

# 按上、右、下、左顺序定义4条边
edges=[[pLT,pRT],[pRT,pRB],[pRB,pLB],[pLB,pLT]]

# 存储4条边生成的80个点
points=GvVisionAssembly.sc2VectorVec()

count=20   #每条边生成20个点
delta=40.0 #距离

for edge in edges:
    p1=edge[0]
    p2=edge[1]
    x1=p1.GetX()
    y1=p1.GetY()
    x2=p2.GetX()
    y2=p2.GetY()
    # 中点
    X_zhongdian=(x1+x2)/2
    Y_zhongdian=(y1+y2)/2
    dx=x2-x1
    dy=y2-y1
    dis=GvVisionAssembly.DistancePoint2Point(p1,p2).distance
    ux=dx/dis
    uy=dy/dis
    #中点为基准
    span=delta*(count-1)
    for i in range(count):
        offset=-span/2.0+i*delta
        x=X_zhongdian+ux*offset
        y=Y_zhongdian+uy*offset
        points.append(GvVisionAssembly.sc2Vector(x,y))
# 显示
for i in range(len(points)):
    ScImageShow.ImagechowCrossVec(ScImageShow,guiArray,points[i],clrLineColor=[0,255,0],nLineWidth=2)
GvGuiDataAgent.SetGraphicDisplay("引导临时显示视图",guiArray)
GvGuiDataAgent.SetGraphicDisplay("生产",guiArray)
# 输出图像坐标数组
GvTool.SetToolData("激光位置计算_80点外_027.图像坐标数组",points)