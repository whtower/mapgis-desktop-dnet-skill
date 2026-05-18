# MapGIS.GeoMap.EditUtility

- Assembly: `03-MapGIS.GeoMap`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoMap.EditUtility命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoMap.EditUtility`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.EditUtility/0-MapGIS.GeoMap.EditUtility%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `09cce237069ef8da69fd356270afefe551e4926c629e47ac4b31f550e3ea1c96`

# MapGIS.GeoMap.EditUtility 命名空间

地图编辑命名空间

| 类 | 说明 |
| --- | --- |
| EditXORDraw | 方便交互过程中画异或空间形态 |
| GisEnvironment | CGisEnvironment 每个视图有一份 |
| GisMath | 关系计算等方法 |

| 枚举 | 说明 |
| --- | --- |
| EditAlignMode | 匹配模式 |
| EditDrawMode | 拖拽模式 |
| MirrorMode | 镜像模式 |
| SmoothMode | 光滑模式 |

## EditDefParam类

- Kind: `class`
- API name: `EditDefParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.EditUtility/1-EditDefParam%E7%B1%BB.htm
- Content checksum: `f95d1a80e28bf7138d86b441d29ff98f44f181faf4952e682213f9500d5f2b5f`

## EditDefParam 类

编辑缺省参数

### 构造函数

构造函数： public EditDefParam();

构造函数： public EditDefParam(EditDefParam edtParam);

| 参数 | 描述 |
| --- | --- |
| edtParam | 无 |

### 属性

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| bFlashShowCross | bool | 可读写，是否显示十字定位 |
| BufferRadius | double | 可读写， Buffer 分析半径 |
| CleanRadius | double | 可读写，结点 / 裁剪搜索半径 |
| FirstFlashClr | int | 可读写，第一个闪烁颜色 |
| FocusMode | short | 可读写，元素焦点模式： 0- 闪烁 ( 红 \ 蓝交替 ) ， 1- 高亮 |
| HilightColor | int | 可读写，高亮显示颜色 |
| HilightPenw | double | 可读写，高亮显示笔宽 |
| Paralldis | double | 可读写，平行线距离 |
| RealTimeInputAttr | bool | 可读写，即时输入属性 |
| ReduceRate | double | 可读写，抽稀半径 |
| RegSplitRadius | double | 可读写，区分裂精度 |
| Res | string | 可读写，保留 |
| SecondFlashClr | int | 可读写，第二个闪烁颜色 |
| SelectRadius | int | 可读写，选择半径 |
| SmoothRadius | double | 可读写，插密光滑半径 |
| TopoErrorSize | int | 可读写，拓扑差错个数 |
| XorColor | int | 可读写，或橡皮线颜色 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | EditDefParam | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## EditXORDraw类

- Kind: `class`
- API name: `EditXORDraw`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.EditUtility/1-EditXORDraw%E7%B1%BB.htm
- Content checksum: `40a1f817403d4cbf0f64a5d44b7d8413b5537b216461fd36ac2f884e2f131407`

## EditXORDraw 类

方便交互过程中画异或空间形态

构造函数： public EditXORDraw(Display display);

| 参数 | 描述 |
| --- | --- |
| display | 绘制对象 |

构造函数： public EditXORDraw(Display display, double penw, int color, short penMode, UnitMode unitMode);

| 参数 | 描述 |
| --- | --- |
| display | 绘制对象 |
| penw | 笔宽 |
| color | 颜色 |
| penMode | 模式 |
| unitMode | 坐标单位类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Begin() | int 成功返回大于 0 ，失败返回小于等于 0 | 重载，开始 | 无 |
| Begin(IntPtr wndDC) | int 成功返回大于 0 ，失败返回小于等于 0 | 重载，开始 | wndDC ：窗口句柄 |
| Begin( IntPtr wndDC, DrawMethod drawMethod ) | int 成功返回大于 0 ，失败返回小于等于 0 | 重载，开始 | wndDC ：窗口句柄 drawMethod ：绘制模式 |
| Dispose() | void | 销毁对象 | 无 |
| DrawArc( Dot center, double r, double ang1, double ang2, bool isMirror ) | bool 成功 / 失败， true/false | 绘制异或三点弧 | center ：中心点对象 r ：弧段半径 ang1 ：弧段起始角 ang2 ：弧段终止角 isMirror ： |
| DrawArrorwOnLine( Dot dot1, Dot dot2, double arrowSize ) | bool 成功 / 失败， true/false | 在给定的两点上绘制箭头 | dot1 ：起始点对象 dot2 ：结束点对象 arrowSize ：设置箭头的大小 |
| DrawBezier( Dots dotBuf, double rad, bool isMirror ) | bool 成功 / 失败， true/false | 绘制异或 Bzier | dotBuf ：控制点列表 rad ：光滑半径 isMirror ： |
| DrawCircle( Dot center, double rad, bool isMirror ) | bool 成功 / 失败， true/false | 绘制异或圆 | center ：中心点 rad ：圆半径 isMirror ： |
| DrawCircleFill( Dot dot, double rad, bool isMirror ) | bool 成功 / 失败， true/false | 原点镜像中心点 | dot ：点对象 rad ：圆半径 isMirror ： |
| DrawCross( Dot dot, double rad, bool isMirror ) | bool 成功 / 失败， true/false | 绘制异或十字叉 | dot ：交叉中心点 rad ：半径 isMirror ： |
| DrawDoubleLine( Dots dotBuf, double dLen, bool isMirror ) | bool 成功 / 失败， true/false | 绘制异或双线 | dotBuf ：组成线的点集 dLen ：与镜像点的距离 isMirror ： |
| static DrawElem( Display pDiplay, MapLayer layer, long oid, EditDrawMode drawMode ) | bool 成功 / 失败， true/false | 重载，绘制某一个图元 | pDiplay ：自定义绘图对象 layer ：图层对象 oid ：图层中对象的 OID drawMode ： |
| static DrawElem( Display pDiplay, MapLayer layer, long oid, EditDrawMode drawMode, bool bNeedBeginEnd ) | bool 成功 / 失败， true/false | 重载，绘制某一个图元 | pDiplay ：自定义绘图对象 layer ：图层对象 oid ：图层中对象的 OID drawMode ： bNeedBeginEnd ： |
| DrawEllipse( Dot center, double a, double b, double ang, bool isMirror ) | bool 成功 / 失败， true/false | 绘制异或椭圆 | center ：椭圆圆心的坐标点对象 a ：椭圆长半轴的长度 b ：椭圆短半轴的长度 ang ：椭圆长轴倾角 isMirror ： |
| DrawLine( Dot dot1, Dot dot2, bool isMirror ) | bool 成功 / 失败， true/false | 重载，绘制异或线段 | dot1 ：起始点对象 dot2 ：结束点对象 isMirror ： |
| DrawLine( Dots dots, LinInfo lineInfo, int color, bool isMirror ) | bool 成功 / 失败， true/false | 重载，绘制异或线段 | dots ：组成线段的点集 lineInfo ：线图形信息对象 color ：颜色 isMirror ： |
| DrawParallelogram( Dot firstDot, Dot secDot, Dot moveDot, bool isMirror ) | bool 成功 / 失败， true/false | 绘制异或平行四边形 | firstDot ：第一点 secDot ：第二点 moveDot ：移动点 isMirror ： |
| DrawPoint( Dot dot, PntInfo pntInfo, int color, bool isMirror ) | bool 成功 / 失败， true/false | 绘制异或点符号 | dot ：点对象 pntInfo ：点图形信息对象 color ：颜色 isMirror ： |
| DrawPolyPolyLine( Dots dotBuf, bool isMirror ) | bool 成功 / 失败， true/false | 绘制异或折线 | dotBuf ：组成线的点集 isMirror |
| DrawRect( Rect rc, bool isMirror ) | bool 成功 / 失败， true/false | 绘制异或矩形 | rc ：矩形对象 isMirror |
| DrawReg( GeoPolygon polygon, RegInfo regInfo, int color, bool isMirror ) | bool 成功 / 失败， true/false | 绘制异或区 | polygon ：几何多边形 regInfo ：区图形信息对象 color ：颜色 isMirror ： |
| static DrawSelectSet( Display diplay, SelectSet selectset, EditDrawMode drawMode ) | bool 成功 / 失败， true/false | 重载，绘制某一个选择集 | diplay ：自定义绘图对象 selectset ：选择集对象 drawMode ：拖拽模式 |
| static DrawSelectSet( Display diplay, SelectSet selectset, EditDrawMode drawMode, bool bNeedBeginEnd ) | bool 成功 / 失败， true/false | 重载，绘制某一个选择集 | diplay ：自定义绘图对象 selectset ：选择集对象 drawMode ： bNeedBeginEnd ： |
| DrawSelectSet( double offsetX, double offsetY, SelectSet selectset, bool isProjTrans, SRefData srs, bool isMirror ) | int 成功返回大于 0 ，失败返回小于等于 0 | 重载，绘制某一个选择集 | offsetX ： x 偏移 offsetY ： y 偏移 selectset ：选择集 isProjTrans ：是否动态投影 srs ：参考系 isMirror ： |
| DrawText( Dot dot, string str, TextAnnInfo annInfo, bool isMirror ) | bool 成功 / 失败， true/false | 绘制文本注记 | dot ：点对象 str ：注记内容 annInfo ：文本注记参数信息 isMirror ： |
| DrawZoomHandle( Rect rc, double rad ) | bool 成功 / 失败， true/false | 绘制缩放矩形上的 4 个顶点 ,4 个线上中点的异或矩形 | rc ：矩形对象 rad ：容差值 |
| EndAndBlt() | int 成功返回大于 0 ，失败返回小于等于 0 | 结束并贴图 | 无 |
| EndNoBlt() | int 成功返回大于 0 ，失败返回小于等于 0 | 结束但不贴图 | 无 |
| GetMirrorMode() | MirrorMode 返回镜像模式 | 镜像类型 | 无 |
| HighDisplayDotArray( Dots dotBuf, double radius, bool isMirror ) | bool 成功 / 失败， true/false | 高亮所有的折点 | dotBuf ：折点数组 radius ：半径 isMirror ： |
| RotateSelectSet( double dCenterX, double dCenterY, double dAngle, SelectSet selectset, bool bProjTrans, SRefData srs ) | int 成功返回大于 0 ，失败返回小于等于 0 | 旋转选择集 | dCenterX ：中心点 x dCenterY ：中心点 y dAngle ：角度 selectset ：选择集 bProjTrans ：是否投影转换 srs ：参考系 |
| SetBrush( int backColor, int patternNo, double patternHeight, int foreColor, float patternAng ) | bool 成功 / 失败， true/false | 设置画刷 | backColor ：背景色 patternNo ：图案号 patternHeight ：图案高 foreColor ：图案颜色 patternAng ：图案角度 |
| SetNotXORPenMode() | short | 设置异或画笔类型 | 无 |
| SetOriginPnt( Dot dot ) | bool 成功 / 失败， true/false | 原点镜像中心点 | dot ：点对象 |
| SetPen( double penw, int color ) | bool 成功 / 失败， true/false | 设置画笔 | penw ：笔宽 color ：笔颜色号 |
| SetPenMode( short mode ) | short | 设置画笔类型 | mode ：笔模式 |
| SetSymmetryLine( Dot dot1, Dot dot2 ) | bool 成功 / 失败， true/false | 对称轴镜像中轴线 | dot1 ：原点 dot2 ：镜像点 |
| SetUnitMode( UnitMode mode ) | bool 成功 / 失败， true/false | 设置合并方式 | mode ：坐标单位类型 |
| ZoomSelectSet( double dCenterX, double dCenterY, double dZoomScaleX, double dZoomScaleY, SelectSet selectset, bool bProjTrans, SRefData srs ) | int 成功返回大于 0 ，失败返回小于等于 0 | 缩放选择集 | dCenterX ：缩放中心点 x dCenterY ：缩放中心点 y dZoomScaleX ： x 方向缩放比例 dZoomScaleY ： y 方向缩放比例 selectset ：选择集 bProjTrans ：是否动态投影 srs ：参考系 |

## GisEnvironment类

- Kind: `class`
- API name: `GisEnvironment`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.EditUtility/1-GisEnvironment%E7%B1%BB.htm
- Content checksum: `cf29e567b995a053ac3cf0cdc1ef2af811708f9f8023a423490bfbc957e24bd2`

## GisEnvironment 类

CGisEnvironment 每个视图有一份

### 构造函数

构造函数： public GisEnvironment();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetDefGeomInfo( GeomInfo geomInfo, Record record ) | bool 成功 / 失败， true/false | 获得默认几何信息 (geomInfo 需用户 new, 不能为空 ;record 可以为空 ) | geomInfo ：几何图形信息对象，不能为空 record ：记录集，可为空 |
| GetDefObjInfo( ref GeomInfo pntInfo, ref Record record ) | bool 成功 / 失败， true/false | 获得几何信息 ( 建议使用 GetDefGeomInfo 接口 ) | pntInfo ：几何图形信息对象 record ：属性记录 |
| GetEditParam( ref EditDefParam editParam ) | bool 成功 / 失败， true/false | 获取编辑的参数 | editParam ：编辑缺省参数 |
| GetSnapParam( ref SnapDefParam snapParam ) | bool 成功 / 失败， true/false | 获取捕获的参数 | snapParam ：捕获参数定义对象 |
| GetViewParam( ref ViewDefParam viewParam ) | bool 成功 / 失败， true/false | 获取窗口参数 | viewParam ：显示缺省参数 |
| LoadFromFile( string filePath ) | bool 成功 / 失败， true/false | 从文件加载 | filePath ：文件路径 |
| SaveToFile( string filePath ) | bool 成功 / 失败， true/false | 保存到文件 | filePath ：文件路径 |
| SetDefObjInfo( GeomInfo pntInfo, Record record ) | bool 成功 / 失败， true/false | 设置点参数 | pntInfo ：点图形参数 record ：属性记录 |
| SetEditParam( EditDefParam editParam ) | bool 成功 / 失败， true/false | 设置编辑的参数 | editParam ：编辑缺省参数 |
| SetSnapParam( SnapDefParam snapParam ) | bool 成功 / 失败， true/false | 设置捕获的参数 | snapParam ：捕获参数 |
| SetViewParam( ViewDefParam viewParam ) | bool 成功 / 失败， true/false | 设置窗口参数 | viewParam ：显示缺省参数 |

## GisMath类

- Kind: `class`
- API name: `GisMath`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.EditUtility/1-GisMath%E7%B1%BB.htm
- Content checksum: `fc62d5ae1716920d82b1e99a839ac08ebdaabfb60caebf4478079ee09b5b9cae`

## GisMath 类

关系计算等方法类

构造函数： public GisMath();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static ArcsCrossComPos( Dots arca, Dots arcb, Dot startDot, Dot endDot ) | CrossStruct [] | 重载 . 获取两条折线在指定范围内的交点数和交点 | arca ：折线 a 的点序列 arcb ：折线 b 的点序列 startDot ：指定范围点 1 endDot ：指定范围点 2 |
| static ArcsCrossComPos( Dots arca, Dots arcb, ref CrossStruct [] cross, Dot startDot, Dot endDot ) | short 交点数 | 重载 . 得到两条折线在指定范围内的交点数和交点 | arca ：折线 a 的点序列 arcb ：折线 b 的点序列 cross ：交点数组 startDot ：指定范围点 1 endDot ：指定范围点 2 |
| static ArcSelfCross( Dots bufIn, ref CrossStruct [] cross ) | int 成功返回交叉点个数，失败返回小于 0 | 自相交检查 | bufIn ：弧段的点序列 cross ：交叉数组 |
| static AreaOfTriangle( double x1, double y1, double x2, double y2, double x3, double y3 ) | double 成功返回三角形的面积，失败返回小于等于 0 | 已知三角形三个点，求三角形的面积 | x1 ：第一个点的横坐标 y1 ：第一个点的纵坐标 x2 ：第二个点的横坐标 y2 ：第二个点的纵坐标 x3 ：第三个点的横坐标 y3 ：第三个点的纵坐标 |
| static CaculateRealDis( SRefData sourceSRS, Dots xy ) | double 成功返回椭球的实际长度，失败返回小于等于 0 | 计算椭球上的实际长度 | sourceSRS ：空间参考系对象 xy ：构成椭球的多点对象 |
| static CaculateRrjArea( SRefData sourceSRS, SRefData targetSRS, Dots xy ) | double 成功返回投影平面面积，失败返回小于等于 0 | 计算投影平面面积 | sourceSRS ：源空间参考系 targetSRS ：目标空间参考系 xy ：二维点数组 |
| static CaculateRrjDis( SRefData sourceSRS, SRefData targetSRS, Dots xy ) | double 成功返回投影长度，失败返回小于等于 0 | 计算投影长度 | sourceSRS ：源空间参考系 targetSRS ：目标空间参考系 xy ：二维点数组 |
| static CaculateTMDis( Dots xy ) | double 成功返回图面距离，失败返回小于等于 0 | 计算线段的长度，以图面单位为单位。 | xy ：构成区的多点对象 |
| static Cal_2PIAngle( Dot xy0, Dot xy1 ) | double 成功返回直线角度，失败返回小于 0 | 重载 . 计算直线角度 (0 到 2PI) | xy0 ：起点 xy1 ：终点 |
| static Cal_2PIAngle( double x0, double y0, double x1, double y1 ) | double 成功返回直线角度，失败返回小于 0 | 重载 . 计算直线角度 (0 到 2PI) | x0 ：线起点 x y0 ：线起点 y x1 ：线终点 x y1 ：线终点 y |
| static CalArcParam( Dot dot0, Dot dot1, Dot dot2, out Dot center, out double startAngle, out double endAngle, out double radius, out bool clockWise ) | bool 成功 / 失败， true/false | 计算 3 点外接圆 ( 弧 ) 的中心、半径、起始角和终止角（ 0 到 2PI ） | dot0 ：构成圆的第一个点坐标 dot1 ：构成圆的第二个点坐标 dot2 ：构成圆的第三个点坐标 center ：【 out 】圆点中心坐标 startAngle ：【 out 】起始角度 endAngle ：【 out 】终止角度 radius ：【 out 】半径长度 clockWise ：【 out 】 true/ 顺时针方向 ,false/ 逆时针方向 |
| static CalASegmentParam( Dot dot0, Dot dot1, SegmentParam segm ) | bool 成功 / 失败， true/false | 计算一条直线的方程表达式 (y=kx+b) | dot0 ：第一个点坐标 dot1 ：第二个点坐标 segm ：分割线参数结构对象 |
| static CalcOneCRealArea( Dots xy, SRefData srcSref ) | double 成功则返回椭球面积，失败返回小于等于 0 | 计算椭球面积（ mapIn 必须是经纬度的参考系） | xy ：构成椭球的多点对象 srcSref ：坐标的原始参照系，一般为投影类型的。 |
| static CalcPolygenArea( Dots [] xy ) | double 成功则返回面积，失败返回小于等于 0 | 计算区的面积 | xy ：构成区的离散点集 |
| static CalcPolyLineLength( Dots [] xy ) | double 成功则返回长度，失败返回小于等于 0 | 计算多线的长度 | xy ：构成多线的离散点集 |
| static CalcRealArea ( Dots [] xy, SRefData srcSRef ) | double 成功则返回实地面积，失败返回小于等于 0 | 计算区的实地面积 | xy ：构成区的多点数组对象 srcSRef ：原始的投影坐标系参数 |
| static CalcRealLength( Dots [] xy, SRefData srcSRef ) | double 成功则返回实地长度，失败返回小于等于 0 | 计算实地长度 说明： 1 、一般用于计算线的实地长度，区的实地周长； 2 、该方法的参数一般是球面坐标系。 | xy ：多点数组对象 srcSRef ：原始数据的空间坐标系，一般为投影类型，如果 |
| static CalculateOneArea( Dots xy ) | double 成功则返回区的面积，失败返回小于等于 0 | 计算图面面积 | xy ：构成区的多点对象 |
| static CalDeuceAngleParam( Dot dot0, Dot dot1, Dot dot2, out double[] lineParam ) | bool true/ 则 A 、 B 、 C 依次存放在 pLineParam 里面；失败 /false | 计算直线的角平分线方程表达式（ (AX+BY+C=0) ， A 、 B 、 C 依次存放在 pLineParam 里面） | dot0 ：第一个点坐标 dot1 ：第二个点坐标 dot2 ：第三个点坐标 lineParam ：【 out 】 double 数组 |
| static CalInscribeCircleParam( Dot dot0, Dot dot1, Dot dot2, out Dot center, out double radius ) | bool 成功 / 失败， true/false | 计算三点内接圆的中心、半径 | dot0 ：构成圆的第一个点坐标 dot1 ：构成圆的第二个点坐标 dot2 ：构成圆的第三个点坐标 center ：圆中心坐标 radius ：圆半径长度 |
| static CalTwoSegmentIntersectionFromDots( Dot dot0, Dot dot1, Dot dot2, Dot dot3, out Dot interSect ) | short 返回值： 1-- 成功； 0-- 两条直线平行； -1-- 直线段 (ddDot0==ddDot1, 为同一点 ) 或直线段 (ddDot2==ddDot3, 为同一点 ) ； -2-- 两条直线重合； -3-- 其他错误。 | 计算两条直线的交点 | dot0 ：构成第一条直线的点坐标 dot1 ：构成第一条直线的点坐标 dot2 ：构成第二条直线的点坐标 dot3 ：构成第二条直线的点坐标 interSect ：两条直线的交点坐标 |
| static CalTwoSegmentIntersectionFromDots2( Dot dot0, Dot dot1, Dot dot2, Dot dot3, out Dot interSect ) | int 相交返回大于 0 ，否则返回小于等于 0 | 计算线段是否与直线相交 | dot0 ：构成线段的起始点坐标 dot1 ：构成线段的终止点坐标 dot2 ：构成直线的点坐标 dot3 ：构成直线的点坐标 interSect ：线段与直线的交点坐标 |
| static CalTwoSegmentIntersectionFromParam( SegmentParam segm0, SegmentParam segm1, out Dot interSect ) | short 返回值： 1-- 成功； 0- 两条直线平行； -2-- 两条直线重合； -3 --other errors 。 | 计算两条直线的交点 | segm0 ：第一条直线参数结构对象 segm1 ：第二条直线参数结构对象 interSect ：两条直线的交点 |
| static ComputeAngle( Dot dot1, Dot dot2, out double ang2 ) | void | 计算两点之间的弧度 (0~2*PI) 之间 | dot1 ：第一个点 dot2 ：第二个点 ang2 ：角度 |
| static ConfirmPntOnLine( Dots3D dot3DBuff, Dot inDot, int Radius, out Dot outDot, out uint dotIndex ) | bool | 判断点是否在折线上 | dot3Dbuff ：折线的多点对象 inDot ：判断点 Radius ：判断半径 outDot ：【输出】点 dotIndex ：【输出】点索引 |
| static DeleteRepCoordinate( Dots dots ) | int 成功返回大于 0 ，失败返回小于等于 0 | 删除重叠坐标点 | dots ：二维多点对象 |
| static DisOfPt2Arc( double centerX, double centerY, double radius, double beginAngle, double endAngle, double ptX, double ptY ) | double 成功，返回点到圆弧的最短距离；失败，返回小于等于 0 | 计算指定点到圆弧上的最短距离 | centerX ：圆弧所在圆的中心点的横坐标 centerY ：圆弧所在圆的中心点的纵坐标 radius ：圆弧所在圆的半径 beginAngle ：开始角度 endAngle ：结束角度 ptX ：指定点的横坐标 ptY ：指定点的纵坐标 |
| static DisOfPt2Line( double lineX1, double lineY1, double lineX2, double lineY2, double X3, double Y3 ) | double 成功，返回点到直线的距离；失败，返回小于等于 0 | 计算点到直线的距离 | lineX1 ：构成直线第一个点的横坐标 lineY1 ：构成直线第一个点的纵坐标 lineX2 ：构成直线第二个点的横坐标 lineY2 ：构成直线第二个点的纵坐标 X3 ：指定点的横坐标 Y3 ：指定点的纵坐标 |
| static DisOfPt2Segment( double lineX1, double lineY1, double lineX2, double lineY2, double X3, double Y3 ) | double 成功，返回点到直线的最短距离；失败，返回小于等于 0 | 计算指定点到直线上的最短距离 | lineX1 ：构成直线第一个点的横坐标 lineY1 ：构成直线第一个点的纵坐标 lineX2 ：构成直线第二个点的横坐标 lineY2 ：构成直线第二个点的纵坐标 X3 ：指定点的横坐标 Y3 ：指定点的纵坐标 |
| static DisperseArc( double step, Dot center, double radius, double beginAngle, double endAngle, bool clockWise ) | Dots 成功返回离散点集，失败返回 null | 离散弧段 | step ：步长 center ：中心点 radius ：半径 beginAngle ：起始角度 endAngle ：终止角度 clockWise ： true/ 顺时针方向 ,false/ 逆时针方向 |
| static DisperseEllipse( double step, Dot center, double axisa, double axisb, double angle ) | Dots 成功返回离散点集，失败返回 null | 离散椭圆 | step ：步长 center ：中心点 axisa ：椭圆长轴半径 axisb ：椭圆短轴半径 angle ：角度 |
| static DistanceOf2Pnt( double x1, double y1, double x2, double y2 ) | double 成功，返回 2 点之间的距离；失败，返回小于等于 0 | 计算两点之间的距离 | x1 ：第一个点的 X 坐标 y1 ：第一个点的 Y 坐标 x2 ：第二个点的 X 坐标 y2 ：第二个点的 Y 坐标 |
| static EnLongCrossCom( Dot lineStartDot, Dot lineEndDot, Dot line2StartDot, Dot line2EndDot, out Dot crossPose ) | int 成功返回大于 0 ，失败返回小于等于 0 | 计算线交点 | lineStartDot ：线 1 起点 lineEndDot ：线 1 终点 line2StartDot ：线 2 起点 line2EndDot ：线 2 终点 crossPose ：【输出】交点 |
| static GetAVectDot( Dot lineDot0, Dot lineDot1, Dot dot, out Dot aVectDot ) | short 成功返回大于 0 ，失败返回小于等于 0 | 计算垂足点 | lineDot0 ：直线上点 0 lineDot1 ：直线上点 1 dot ：点 aVectDot ：返回垂足点 |
| static GetCrossDote2( ref Dot pose, Dot lineStartDot, Dot lineEndDot ) | int 成功返回大于 0 ，失败返回小于等于 0 | 获取直线交点 | pose ：返回交点坐标 lineStartDot ：线起点 lineEndDot ：线终点 |
| static GetDegreeToMeterVal( SRefData srs ) | double 成功返回转换值，失败返回小于等于 0 | 获取“一度等于多少米”的值（参照系应该为地理坐标系，源参照系也可以不设置） | srs ：地理坐标参考系对象 |
| static GetDotByDistance( double dotX1, double dotY1, double dotX2, double dotY2, double dis, ref double outX, ref double outY ) | bool 成功 / 失败， true/false | 求距离第一点 dis 的坐标值 | dotX1 dotY1 dotX2 dotY2 dis outX outY |
| static GetPntOrAnnRange( MapLayer layer, long id, Transformation trans, ref Rect rect, ref GeoPolygon polygon ) | int 成功，返回大于 0 ；失败返回小于等于 0 | 获取点或注记的范围 | layer ：图层对象 id ：点或者注记对象的 ID trans ：坐标转换对象 rect ：矩形对象 polygon ：几何多边形对象 |
| static GetSymmetryDot( Dot dot, Dot center ) | Dot 成功，返回该点的中心对称点；失败，返回 null | 计算指定点的中心对称点 | dot ：原始点 center ：中心点 |
| static IsNearer( double dis1, double dis2 ) | bool 若 1<2, 返回 true; 否则返回 false | 计算两个距离中第一个值是否小于第二个值 | dis1 ：距离 1 dis2 ：距离 2 |
| static IsNodeInRect( Dot3D in3dDot, Rect inRect ) | bool true/false ，位于矩形内部 / 外部 | 判断点是否在矩形内 说明：点位于矩形内部或矩形边线上均会返回 true 。 | in3dDot ：三维点对象 inRect ：矩形对象 |
| static IsPntOnSegment( Dot coord, Dot s1, Dot s2, double dEps ) | bool 若点在线段上，则返回 true ；否则返回 false | 判断点是否在线段上 | coord ：指定点 s1 ：构成线段的起始点 s2 ：构成线段的结束点 dEps ：容差值 |
| static IsPtAboveLine( double dLineFirstX, double dLineFirstY, double dLineSecondX, double dLineSecondY, double dPointX, double dPointY ) | bool 若在直线上方，则返回 true ；否则返回 false | 判断一点在直线上方 ( 注： " 上方 " 的定义为 Y 值较大的为上；当直线为竖直时， X 值较大的为 " 上方 ") | dLineFirstX ：构成直线的第一个点的横坐标 dLineFirstY ：构成直线的第一个点的纵坐标 dLineSecondX ：构成直线的第二个点的横坐标 dLineSecondY ：构成直线的第二个点的纵坐标 dPointX ：指定点的横坐标 dPointY ：指定点的纵坐标 |
| static IsRectIntersect( Rect rect1, Rect rect2 ) | bool true/false ，相交 / 不相交 | 重载 . 判断两个矩形是否相交 说明：亦可以理解为，判断两个矩形是否重叠。 | rect1 ：矩形对象一 rect2 ：矩形对象二 |
| static IsRectIntersect( double minX1, double maxX1, double minY1, double maxY1, double minX2, double maxX2, double minY2, double maxY2 ) | bool true/false ，相交 / 不相交 | 重载 . 判断两个矩形是否相交 | minX1 ：矩形一最小 X 坐标 maxX1 ：矩形一最大 X 坐标 minY1 ：矩形一最小 Y 坐标 maxY1 ：矩形一最大 Y 坐标 minX2 ：矩形二最小 X 坐标 maxX2 ：矩形二最大 X 坐标 minY2 ：矩形二最小 Y 坐标 maxY2 ：矩形二最大 Y 坐标 |
| static IsRegInReg( GeoPolygon regBig, GeoPolygon regSmall, double tolerance ) | bool true/false 在区内 / 其他情况 | 判断区 regSmall 是否在区 regBig 中 | regBig ：条件区 regSmall ：待判断的区 tolerance ：容差 |
| static LineCrossCom( double line1X1, double line1Y1, double line1X2, double line1Y2, double line2X1, double line2Y1, double line2X2, double line2Y2, ref double x3, ref double y3 ) | bool 若两条线段相交，则返回 true ；否则返回 false | 计算两条线段的交点 | line1X1 ：线段 1 的起始点横坐标 line1Y1 ：线段 1 的起始点纵坐标 line1X2 ：线段 1 的结束点横坐标 line1Y2 ：线段 1 的结束点纵坐标 line2X1 ：线段 2 的起始点横坐标 line2Y1 ：线段 2 的起始点纵坐标 line2X2 ：线段 2 的结束点横坐标 line2Y2 ：线段 2 的结束点纵坐标 x3 ：【输出】交点横坐标 y3 ：【输出】交点纵坐标 |
| static LinePassBox( Dot lineStartDot, Dot lineEndDot, Dot line2StartDot, Dot line2EndDot ) | int 返回值：大于 0/ 小于等于 0 ，穿过 / 没有穿过 | 判断线段 1 是否穿过线段 2 的外包矩形 | lineStartDot ：线段 1 的起始点 lineEndDot ：线段 1 的结束点 line2StartDot ：线段 2 的起始点 line2EndDot ：线段 2 的结束点 |
| static LineRoot( double x1, double x2, double t ) | double |  | x1 x2 t |
| static LinesNearSegment( Dots fdata, Dot lineStartDot, Dot lineEndDot ) | int 成功返回点个数 | 计算直线与线段相交的点个数 | fdata ：线段的二维点数组 lineStartDot ：构成直线点 1 lineEndDot ：构成直线点 2 |
| static LinesSegmentsNumbs( Dots fdata, Dot lineStartDot, Dot lineEndDot, out int segment ) | int 返回线段 a 与折线 1 的交点个数 | 计算线段与折线的交点个数 | fdata ：折线 1 lineStartDot ：线段 a 的起始点 lineEndDot ：线段 a 的终点 segment ：线段 a 与折线 1 相交的线段集合中与线段 a 的中点距离最小的线段在折线 1 中的索引 |
| static MidPntInLine( double X1, double Y1, double X2, double Y2 ) | Dot 成功则返回线的中点的点对象，失败返回 null | 计算一条线段的中点坐标 | X1 ：线的起始点 X 坐标 Y1 ：线的起始点 Y 坐标 X2 ：线的终止点 X 坐标 Y2 ：线的终止点 Y 坐标 |
| static MinDisOfPt2BrokenLine( double dx, double dy, Dots3D dot3DBuff, out int lIndex ) | double 返回最小距离值 | 计算点到折线的最小距离 | dx ：指定点的 X 坐标 dy ：指定点的 Y 坐标 dot3Dbuff ：构成折线的多点对象 lIndex ：【输出】到指定点最短距离的点在折线多点对象中的索引值 |
| static NearToPos( Dots linebuf1, Dots linebuf2, Rect box, short head, out CrossStruct cross ) | short | 靠近线处理 | linebuf1 linebuf2 box head cross |
| static ParallelLine( Dots inDots, out Dots outDots, double dist, bool isDire ) | int 成功，返回大于 0 ；失败，返回小于等于 0 | 构造平行线 | inDots ：线的二维点数组 outDots ：【输出】该线平行线的二维点数组 dist ：两条线之间的距离 isDire ：是否设置方向 |
| static RotateDot( ref double dotX, ref double dotY, double centerX, double centerY, double angle ) | bool 成功返回 true, 失败返回 false | 计算点旋转后的位置 | dotX ：指定点的 X 坐标 dotY ：指定点的 Y 坐标 centerX ：中心点的 X 坐标 centerY ：中心点的 Y 坐标 angle ：角度 |
| static SetDegreeToMeterVal( double dvalue, bool IsWriteToXML ) | bool 成功 / 失败， true/false | 设置“一度等于多少米”的值 | dvalue ：转换值 IsWriteToXML ：是否写入配置文件 |
| static SmoothLine( Dots dots, double radius, SmoothMode smoothType ) | Dots 返回光滑处理后的多点对象 | 光滑线 | dots ：线的多点对象 radius ：插值半径 smoothType ：光滑模式 |
| static StandardAngleToTwoPI( double inAngle, out double outAngle ) | bool 成功 / 失败， true/false | 将弧度规格到 0-2*PI 间 | inAngle ：源弧度 outAngle ：规格后的弧度 |
| static StringRange ( double x, double y, double h, double w, string str, string pFontName, double ang, double sp, sbyte pl, ref Rect frc ) | int 成功返回大于 0 ，失败返回小于等于 0 | 重载 . 计算字符串范围 | x ：字符串位置点 X 坐标 y ：字符串位置点 X 坐标 h ：字符串的高度 w ：字符串的宽度 str ：字符串的文本内容 pFontName ：字符串字体名称 ang ：字符串的角度 sp ：间隔值 pl ： frc ：【输出】字符串的范围 |
| static StringRange( double x, double y, double h, double w, string str, double ang, double sp, sbyte pl, ref Rect frc, short zt, short zx, Guid guid, FontLibrary fontLibrary ) | int 成功返回大于 0 ，失败返回小于等于 0 | 重载 . 计算字符串范围 | x ：字符串位置点的 X 坐标 y ：字符串位置点的 X 坐标 h ：字符串的高度 w ：字符串的宽度 str ：字符串的文本内容 ang ：字符串的角度 sp 间隔值 pl frc 【输出】字符串的范围 zt zx guid 系统库的 GUID fontLibrary 字体库对象 |
| static SubgrRange( double x, double y, PntInfo info, ref Rect frc, Guid guid ) | int 成功返回大于 0 的值，失败返回小于等于 0 | 计算子图范围 | x ：子图位置 X y ：子图位置 Y info ：子图图形信息 frc ：【输出】外包范围 guid ：系统库 GUID |
| static VerticalPtInLine( double lineX1, double lineY1, double lineX2, double lineY2, double x3, double y3 ) | bool 若落在线段上，则返回 true; 否则返回 false | 计算指定点的垂足是否落在指定线段上 | lineX1 ：线段 1 起始点的 X 坐标 lineY1 ：段 1 起始点的 Y 坐标 lineX2 ：线段 1 结束点的 X 坐标 lineY2 ：线段 1 结束点的 Y 坐标 x3 ：指定点的 X 坐标 y3 ：指定点的 Y 坐标 |
| static ZoomDot( ref double dotX, ref double dotY, double centerX, double centerY, double scaleX, double scaleY ) | bool 成功 / 失败， true/false | 计算点缩放后的位置 | dotX ：指定点的 X 坐标 dotY ：指定点的 Y 坐标 centerX ：中心点的 X 坐标 centerY ：中心点的 Y 坐标 scaleX ： x 缩放比 scaleY ： y 缩放比 |

### 示例

#### CalcRealArea 方法示例

| C# |
| --- |
| using MapGIS.GeoMap.EditUtility; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.SpatialRef; using MapGIS.GeoDataBase; // 构建多点对象 Dot dot1 = new Dot(114.250, 30.63); Dot dot2 = new Dot(114.375, 30.63); Dot dot3 = new Dot(114.375, 30.68); Dot dot4 = new Dot(114.250, 30.68); Dots dots = new Dots(); dots.Append(dot1); dots.Append(dot2); dots.Append(dot3); dots.Append(dot4); Dots[] dotsList = new Dots[1]; dotsList[0] = dots; // 设置投影前后空间参照系 SRefData srefDataIn = new SRefData(); SRefData srefDataOut = new SRefData(); Server srv = new Server(); srv.Connect( "mapgislocal" , "" , "" ); DataBase db = srv.OpenGDB( " 平台基础示例数据 " ); // 高斯大地坐标系 _ 北京 54_38 带 3_ 北 int sridIn = 53; // 地理坐标系 ( 北京 )_ 度 int sridOut = 2; SpatialRefMng refMng = new SpatialRefMng(db); srefDataIn = refMng.Get(sridIn); srefDataOut = refMng.Get(sridOut); // 计算实地面积 double area = GisMath.CalcRealArea(dotsList, srefDataIn, ref srefDataOut); MessageBox.Show(area.ToString()); db.Close(); srv.DisConnect(); |

说明：

1 、 mapOut 一般是球面坐标系， mapIn 为平面坐标系；

2 、示例中的涉及的空间参照系参照，若存在于平台提供的默认空间参照系中，即可采用示例中的方法获取对应的空间参照系，若平台中没有，则通过设置 SRefData 对象的属性即可。

#### StringRange 方法示例

| C# |
| --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GeoObjects.Info; using MapGIS.GeoDataBase; using MapGIS.GeoMap.EditUtility; // 定义变量 Server svr = null ; DataBase db = null ; IVectorCls vecCls = null ; Rect rect = null ; sbyte be = new sbyte (); // 变量初始化 svr = new Server(); // 连接数据源、打开数据库 svr.Connect( "MapGISLocal" , "" , "" ); db = svr.OpenGDB( "DevelopDB" ); vecCls = db.GetXClass(XClsType.ACls) as IVectorCls; vecCls.Open( "R_Dsmt1.wt" , 0); // 获取 OID=1 对象的图形信息 TextAnnInfo info = vecCls.GetInfo(1) as TextAnnInfo; TextAnno textAnno = vecCls.GetGeometry(1) as TextAnno; // 控制点坐标 Dot dot = textAnno.AnchorDot; // 字符串内容 string str = textAnno.Text; // 获取字符串的范围 int rtn = GisMath.StringRange(dot.X, dot.Y, info.Height, info.Width, str, info.Ifnt.ToString(), info.Angle, info.Space, be, ref rect); if (rtn > 0) MessageBox.Show( " 取闭包矩形成功 " ); else MessageBox.Show( " 取闭包矩形失败 " ); return ; |

## EditAlignMode枚举

- Kind: `enum`
- API name: `EditAlignMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.EditUtility/4-EditAlignMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `dce041c9e05c65bac79ff72c8ea8134dc23956527c6728213254268b76796a79`

## EditAlignMode 枚举

匹配模式

### 成员

| 成员 | 说明 |
| --- | --- |
| Bottom | 下对齐 |
| Left | 左对齐 |
| Right | 右对齐 |
| Up | 上对齐 |

## EditDrawMode枚举

- Kind: `enum`
- API name: `EditDrawMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.EditUtility/4-EditDrawMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `23f70e4946a4682ed5eb88b35e3c8a69811b0c1f343b27514d4c5756c9eb1148`

## EditDrawMode 枚举

拖拽模式

### 成员

| 成员 | 说明 |
| --- | --- |
| Default | 默认 |
| Erase | 擦除 |

## MirrorMode枚举

- Kind: `enum`
- API name: `MirrorMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.EditUtility/4-MirrorMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `104bb47a573a96e4a7ba81235179fea54bd759933611259cab28bee038e53585`

## MirrorMode 枚举

镜像模式

### 成员

| 成员 | 说明 |
| --- | --- |
| MirrorNull | 空镜像 |
| Origin | 圆点镜像 |
| Symmetry | 对称轴镜像 |

## SmoothMode枚举

- Kind: `enum`
- API name: `SmoothMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.EditUtility/4-SmoothMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `6c9174ff2dcefc941cd89de4ded71550ed2a6990e46d58f95e1186dd9b75529c`

## SmoothMode 枚举

光滑模式

### 成员

| 成员 | 说明 |
| --- | --- |
| ThreeB | 3 次 B 样条插值 |
| ThreeBeizer | 3 次 Beizer 样条插值 |
| ThreeSmooth | 用三次样条函数光滑曲线 |
| TwoSmooth | 用二次样条函数光滑曲线 |
