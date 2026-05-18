# MapGIS.GeoObjects.Geometry

- Assembly: `01-MapGIS.GeoObjects`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoObjects.Geometry命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoObjects.Geometry`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/0-MapGIS.GeoObjects.Geometry%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `ab0f0b73128470f908d61a837ff9999c09863780d8e28db34cebfd926c71954b`

# MapGIS.GeoObjects.Geometry 命名空间

几何实体信息，提供几何对象如多边形、椭圆、折线、注记、矩形、曲线等几何实体的定义及操作功能。

| 类 | 说明 |
| --- | --- |
| ArcAnno | 几何弧形注记对象 |
| CircleAnno | 几何圆形注记对象 |
| Dot | 双精度型二维单点类型 |
| Dot3D | 双精度型三维单点类型 |
| Dot3L | 长整形型三维单点类型 |
| Dots | 双精度型二维多点集类型 |
| Dots3D | 双精度型三维多点集类型 |
| GeoAnno | 几何注记对象 |
| GeoArc | 几何弧段对象 |
| GeoArc3 | 几何三点弧对象 |
| GeoBezier | 几何 Bezier 曲线对象 |
| GeoCir | 几何圆对象 |
| GeoCir3 | 几何三点圆对象 |
| GeoEllipse | 几何椭圆对象 |
| GeoLines | 几何多线对象 |
| GeoPoint | 几何点对象 |
| GeoPoints | 几何多点对象 |
| GeoPolygon | 几何多边形对象 |
| GeoPolygons | 几何多多边形对象 |
| GeoRect | 几何矩形对象，通过对角点 ( 左下和右上 ) ＋角度方式来表示该矩形 |
| GeoRect1 | 几何矩形对象，通过左下角点＋长度宽度＋角度方式来表示该矩形 |
| GeoSpline | 几何样条曲线对象 |
| GeoVarLine | 几何折线对象 |
| HtmlAnno | Html 注记对象 |
| ImageAnno | 图像注记对象 |
| ObjectID | 对象 ID |
| ObjectIDs | 对象 ID 列表 |
| Rect | 矩形对象类型 |
| TextAnno | Text 注记对象 |

| 接口 | 说明 |
| --- | --- |
| IGeoLine | 继承接口 IGeometry, 几何线对象 |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

## ArcAnno类

- Kind: `class`
- API name: `ArcAnno`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-ArcAnno%E7%B1%BB.htm
- Content checksum: `e8475e8cc37ddcbc7c69dbbfc4729ea6c0a421680cb43bbe465c5f5bdc50e0c7`

## ArcAnno 类

几何弧形注记对象

| 父类 | 描述 |
| --- | --- |
| GeoAnno | 几何注记对象 |

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public ArcAnno();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnchorDot | Dot | 可读写，控制点坐标 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| AnnInfo | AnnInfo | 可读写，注记信息 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| AnnType | AnnType | 只读，重写 . 注记类型 |
| BeginAngle | float | 可读写，起始角度 |
| Color | int | 可读写，颜色号 |
| Dimension | GeometryDimension | 只读，维数 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| EndAngle | float | 可读写，结束角度 |
| IsEmpty | bool | 只读，重写 . 是否为空 |
| Length | int | 只读，返回数据长度 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| PenW | float | 可读写，线宽 |
| Radiu | double | 可读写，半径值 |
| Text | string | 可读写，文本内容 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| Type | GeometryType | 只读，返回几何对象类型 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空 | 获取几何的边界 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回缓冲区的几何多边形信息，失败返回空 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回缓冲区的几何多边形信息，失败返回空 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | lDis ：左边半径 rDis ：右边半径 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空 | 重写 . 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 说明：请参考 GeoArc 类的 Contains 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空 | 计算几何对象的凸闭包 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空 | 计算两个几何对象的差集 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 说明：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、单线、单区 ) |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值 | 计算两个几何对象间的距离 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 重写 . 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点 ) |
| GetAnnInfo () | AnnInfo 成功返回注记参数对象，否则返回空 | 获取注记参数信息 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、多点 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | b ：二进制字节流数组 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何镜像操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何偏移操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | offsetx ： X 方向偏移量 offsety ： Y 方向偏移量 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断，判断在一定容差范围内两几何对象是否覆盖 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何缩放操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | rc ：缩放范围 |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何旋转操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | dot ：几何点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| SetAnnInfo( AnnInfo newVal ) | 无 | 设置注记参数信息 | newVal ：注记参数对象 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空 | 求简化操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空 | 计算两个几何对象的的对称差 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、多点 ) |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单线、单区 ) |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空 | 重载 . 重写 . 投影变换 | srsSref ：源参考系 desSref ：目的参考系 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空 | 计算两个几何对象的并集 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、多点 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单线、单区 ) |

### 示例

#### ArcAnno 类示例

| C# |  |
| --- | --- |
| using MapGIS.GISControl; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; using MapGIS.GeoObjects.Att; using MapGIS.GeoMap; using MapGIS.GeoDataBase; // 地图视图控件 MapControl mapControl = new MapControl(); // 地图文档对象 Document doc = new Document(); // 图层基类 MapLayer layer = null ; // 注记类对象 AnnotationCls annCls = new AnnotationCls(); mapControl.Dock = DockStyle.Fill; this .splitContainer1.Panel2.Controls.Add(mapControl); doc.Open( @"C:\MapGIS 10\Sample\ 地图文档 .mapx" ); mapControl.ActiveMap = doc.GetMaps().GetMap(0); if (annCls != null ) { ArcAnno arcAnn = new ArcAnno(); ArcAnnInfo arcAnnInfo = new ArcAnnInfo(); Record rcd = new Record(); arcAnnInfo.BeginAngle = 0; arcAnnInfo.EndAngle = 120; arcAnnInfo.Color = 6; arcAnnInfo.PenWidth = 8; arcAnnInfo.Radius = 100; Dot dot = new Dot(-200, 200); arcAnn.AnchorDot = dot; arcAnn.SetAnnInfo(arcAnnInfo); long oid = annCls.Append(arcAnn, rcd, arcAnnInfo); mapCtrl.Restore(); } |  |

#### GetAnnInfo 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; ArcAnnInfo arcann = null ; // 几何弧注记参数 ArcAnno arcAnno = new ArcAnno(); arcAnno.AnchorDot = new Dot(10,10); // 控制点坐标 arcAnno.Color = 6; // 边线颜色 arcAnno.PenW = 2; // 线宽 arcAnno.Radiu = 10; // 半径 arcAnno.BeginAngle = 0; // 几何弧起始角度 arcAnno.EndAngle = 180; // 几何弧终止角度 arcAnno.Text = " 几何弧注记 " ; arcann = arcAnno.GetAnnInfo() as ArcAnnInfo; // 获取注记参数信息 |  |

## CircleAnno类

- Kind: `class`
- API name: `CircleAnno`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-CircleAnno%E7%B1%BB.htm
- Content checksum: `3cf640c42b399eb8a83bcf1d55d19b79ef462fdea0276a63b8e36da5bb130950`

## CircleAnno 类

几何圆形注记对象

| 父类 | 描述 |
| --- | --- |
| GeoAnno | 几何注记对象 |

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public CircleAnno();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnchorDot | Dot | 可读写，控制点坐标 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| AnnInfo | AnnInfo | 可读写，注记信息 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| AnnType | AnnType | 只读，重写 . 注记类型 |
| Color | int | 可读写，边线颜色号 |
| Dimension | GeometryDimension | 只读，维数 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| FillColor | int | 可读写，填充颜色号 |
| IsEmpty | bool | 只读，重写 . 是否为空 |
| IsFilled | bool | 可读写，是否填充 |
| Length | int | 只读，返回数据长度 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| PenW | float | 可读写，线宽 |
| Radiu | double | 可读写，半径值 |
| Text | string | 可读写，文本内容 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| Type | GeometryType | 只读，返回几何对象类型 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空 | 获取几何的边界 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回缓冲区的几何多边形信息，失败返回空 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回缓冲区的几何多边形信息，失败返回空 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | lDis ：左边半径 rDis ：右边半径 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空 | 重写 . 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空 | 计算几何对象的凸闭包 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空 | 计算两个几何对象的差集 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 说明：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、单线、单区 ) |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值 | 计算两个几何对象间的距离 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 重写 . 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点 ) |
| GetAnnInfo () | AnnInfo 成功返回注记参数对象，否则返回空 | 获取注记参数信息 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、多点 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | b ：二进制字节流数组 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何镜像操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何偏移操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | offsetx ： X 方向偏移量 offsety ： Y 方向偏移量 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断，判断在一定容差范围内两几何对象是否覆盖 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何缩放操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | rc ：缩放范围 |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何旋转操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | dot ：几何点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| SetAnnInfo( AnnInfo newVal ) | 无 | 设置注记参数信息 | newVal ：注记参数对象 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空 | 求简化操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空 | 计算两个几何对象的的对称差 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、多点 ) |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单线、单区 ) |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空 | 重载 . 重写 . 投影变换 | srsSref ：源参考系 desSref ：目的参考系 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空 | 计算两个几何对象的并集 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、多点 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单线、单区 ) |

### 示例

#### CircleAnno 类示例

| C# |  |
| --- | --- |
| using MapGIS.GISControl; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; using MapGIS.GeoObjects.Att; using MapGIS.GeoMap; using MapGIS.GeoDataBase; // 地图视图控件 MapControl mapControl = new MapControl(); // 地图文档对象 Document doc = new Document(); // 图层基类 MapLayer layer = null ; // 注记类对象 AnnotationCls annCls = new AnnotationCls(); mapControl.Dock = DockStyle.Fill; this .splitContainer1.Panel2.Controls.Add(mapControl); doc.Open( @"C:\MapGIS 10\Sample\ 地图文档 .mapx" ); mapControl.ActiveMap = doc.GetMaps().GetMap(0); if (annCls != null ) { CircleAnno circlrAnn = new CircleAnno(); CircleAnnInfo circleAnnInfo = new CircleAnnInfo(); Record rcd = new Record(); circleAnnInfo.Color = 6; circleAnnInfo.PenWidth = 8; circleAnnInfo.Radius = 200; Dot dot = new Dot(-1200, 1200); circlrAnn.AnchorDot = dot; circlrAnn.IsFilled = false ; circlrAnn.SetAnnInfo(circleAnnInfo); long oid = annCls.Append(circlrAnn, rcd, circleAnnInfo); mapCtrl.Restore(); } |  |

#### GetAnnInfo 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; CircleAnnInfo cirAnnInfo = null ; // 几何圆形注记参数 CircleAnno cirAnno = new CircleAnno(); cirAnno.AnchorDot = new Dot(10, 10); // 控制点坐标 cirAnno.Color = 6; // 边线颜色 cirAnno.FillColor = 6; // 填充色 cirAnno.Radiu = 10; // 半径 cirAnno.PenW = 2; // 线宽 cirAnno.IsFilled = true ; // 允许填充 cirAnnInfo = cirAnno.GetAnnInfo() as CircleAnnInfo; // 获取几何圆形注记参数信息 |  |

## Dot3D类

- Kind: `class`
- API name: `Dot3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-Dot3D%E7%B1%BB.htm
- Content checksum: `9be3274a05c79075eb6ff68c1b4cb3d0aea211fe4d3c509fdb515784adaa3c59`

## Dot3D 类

双精度型三维单点类型

构造函数： public Dot3D();

构造函数： public Dot3D(double x,double y,double z); ( 说明：构造 Dot3D 类型对象时，可初始传入 X 、 Y 、 Z 坐标值 )

| 参数 | 描述 |
| --- | --- |
| x | X 坐标 |
| y | Y 坐标 |
| z | Z 坐标 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| X | double | 可读写， X 坐标值 |
| Y | double | 可读写， Y 坐标值 |
| Z | double | 可读写， Z 坐标值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | Dot3D 成功返回一个新的 Dot3D 对象，失败返回空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 读取二进制字节流 | b ：二进制字节流数组 |
| Save() | Byte[] 成功返回二进制字节流数组 | 保存为二进制字节流数组 | 无 |
| ToString() | string 成功返回字符串 | 转为字符串 | 无 |

## Dot3L类

- Kind: `class`
- API name: `Dot3L`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-Dot3L%E7%B1%BB.htm
- Content checksum: `aa962295f0b9b4520988e4538014dc7a4e288c79c0eac4d5bcc897b83b80d6cd`

## Dot3L 类

长整形型三维单点类型

构造函数： public Dot3L();

构造函数： public Dot3L(double x,double y,double z); ( 说明：构造 Dot3L 类型对象时，可初始传入 X 、 Y 、 Z 坐标值 )

| 参数 | 描述 |
| --- | --- |
| x | X 坐标 |
| y | Y 坐标 |
| z | Z 坐标 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| X | int | 可读写， X 坐标值 |
| Y | int | 可读写， Y 坐标值 |
| Z | int | 可读写， Z 坐标值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | Dot3L 成功返回一个新的 Dot3L 对象，失败返回空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| Save() | Byte[] 成功返回二进制字节流数组 | 保存为二进制字节流数组 | 无 |
| ToString() | string 成功返回字符串 | 转为字符串 | 无 |

## Dots3D类

- Kind: `class`
- API name: `Dots3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-Dots3D%E7%B1%BB.htm
- Content checksum: `e0b859936255255853a3f958b53bef002943778912b459b68c13d59067caa372`

## Dots3D 类

双精度型三维多点集类型

构造函数： public Dots3D();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，点集所包含的单点个数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append( Dots3D dots ) | int 成功返回 1 ，失败返回 0 | 重载 . 添加三维点集，添加三维多点到点集中 | dots ：三维点集 |
| Append( double x, double y, double z ) | int 成功则返回当前新添加点的序号，失败返回 -1 | 重载 . 添加三维点集，添加三维单点到点集中 | x ：三维单点 X 坐标 y ：三维单点 Y 坐标 z ：三维单点 Z 坐标 |
| Append( Dot3D dot ) | int 成功则返回当前新添加点的序号，失败返回 -1 | 重载 . 添加三维点集，添加三维单点到点集中 | dot ：三维单点 |
| Append( Dot3D [] dots ) | int 成功则返回当前新添加点的序号，失败返回 -1 | 重载 . 添加三维单点数组到点集中 | dots: 三维单点数组 |
| Clear() | bool 成功返回 true ，失败返回 false | 清空点集 | 无 |
| Clone() | Dots3D 成功返回新的 Dots3D 对象，失败返回空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetItem( int index ) | Dot3D 成功返回一个 Dot3D 对象，失败返回空 | 获取指定单点 | index ：单点的序号 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 读取二进制字节流 | b ：二进制字节流数组 |
| Remove( int index ) | bool 成功返回 true ，失败返回 false | 删除指定的单点 | index ：单点序号 |
| Save() | Byte[] 成功返回二进制字节流数组 | 保存为二进制字节流数组 | 无 |
| SetItem( int index, Dot3D dot ) | 无 | 设置指定单点 | index ：单点序号 dot ：双精度型三维单点类型对象 |

## Dots类

- Kind: `class`
- API name: `Dots`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-Dots%E7%B1%BB.htm
- Content checksum: `4a061ec37f4251c84466ec054f48356b07f1e136a72c0f6aca333b9a17c4eb67`

## Dots 类

双精度型二维多点集类型

构造函数： public Dots();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，点集所包含点的个数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append( Dots dots ) | int 成功返回 1 ，失败返回 0 | 重载 . 添加二维多点到点集中 | dots ：二维点集 |
| Append( double x, double y ) | int 成功则返回当前新添加点的序号，失败返回 -1 | 重载 . 添加二维单点到点集中 | x ：二维单点 X 坐标 y ：二维单点 Y 坐标 |
| Append( Dot dot ) | int 成功则返回当前新添加点的序号，失败返回 -1 | 重载 . 添加二维单点到点集中 | dot ：二维单点 |
| Append( Dot [] dots ) | int 成功则返回当前新添加点的序号，失败返回 -1 | 重载 . 添加二维单点数组到点集中 | dots: 二维单点数组 |
| Clear() | bool 成功返回 true ，失败返回 false | 清空点集 | 无 |
| Clone() | Dots 成功返回新的 Dots 对象，失败返回空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetItem( int index ) | Dot 成功返回一个 Dot 对象，失败返回空 | 获取指定点 | index ：单点的序号 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 读取二进制字节流 | b ：二进制字节流数组 |
| Remove( int index ) | bool 成功返回 true ，失败返回 false | 删除指定的点 | index ：单点序号 |
| Save() | Byte[] 成功返回二进制字节流数组 | 保存为二进制字节流数组 | 无 |
| SetItem( int index, Dot dot ) | 无 | 设置指定单点 | index ：单点序号 dot ：双精度型二维单点类型对象 |

## Dot类

- Kind: `class`
- API name: `Dot`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-Dot%E7%B1%BB.htm
- Content checksum: `63e32eaf36f4470ddaa41f7349fdad1fafd64ad1ce034f6dd884350f59b30226`

## Dot 类

双精度型二维单点类型

构造函数： public Dot();

构造函数： public Dot(double x,double y);

( 说明：构造 Dot 类型对象时，可初始传入 X 、 Y 坐标值 )

| 参数 | 描述 |
| --- | --- |
| x | X 坐标 |
| y | Y 坐标 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| X | double | 可读写， X 坐标值 |
| Y | double | 可读写， Y 坐标值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | Dot 成功返回一个新的 Dot 对象，失败返回空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 读取二进制字节流 | b ：二进制字节流数组 |
| Save() | Byte[] 成功返回二进制字节流数组 | 保存为二进制字节流数组 | 无 |
| ToString() | string 成功返回字符串 | 转为字符串 | 无 |

## GeoAnno类

- Kind: `class`
- API name: `GeoAnno`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-GeoAnno%E7%B1%BB.htm
- Content checksum: `e6e2e31600c14baa48919ebf489b031af34e4d58644f0f3f753d5c228b336609`

## GeoAnno 类

几何注记对象

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public GeoAnno();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnchorDot | Dot | 可读写，控制点坐标 |
| AnnInfo | AnnInfo | 可读写，注记参数信息 |
| AnnType | AnnType | 只读，注记类型 |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Text | string | 可读写，文本内容 |
| Type | GeometryType | 只读，返回几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空 | 获取几何的边界信息 | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回缓冲区的几何多边形信息，失败返回空 | 重载 . 计算缓冲区，计算左右型缓冲区 ( 目前只支持双边等半径 ) | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回缓冲区的几何多边形信息，失败返回空 | 重载 . 计算缓冲区，计算左右型缓冲区 ( 目前只支持双边等半径 ) | lDis ：左边半径 rDis ：右边半径 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空 | 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系 | geom ：目标几何对象 tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断 ( 无意义 ) | geom ：目标几何对象 |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空 | 计算几何对象的凸闭包 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象 | geom ：目标几何对象 tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断 ( 无意义 ) | geom ：目标几何对象 |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空 | 计算两个几何对象的差集 说明：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 | geom ：目标几何对象 tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| Dispose() | 无 | 销毁对象 | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值 | 计算两个几何对象间的距离 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 | geom ：目标几何对象 ( 单点 ) |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 | geom ：目标几何对象 ( 单点、多点 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 ( 无意义 ) | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何镜像操作 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何偏移操作 | offsetx ： X 方向偏移量 offsety ： Y 方向偏移量 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断，判断在一定容差范围内两几何对象是否覆盖 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断 ( 无意义 ) | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何缩放操作 | rc ：缩放范围 |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何旋转操作 | dot ：几何点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空 | 求简化操作 | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空 | 计算两个几何对象的的对称差 | geom ：目标几何对象 ( 单点、多点 ) |
| ToGeoJSON() | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 | geom ：目标几何对象 ( 单线、单区 ) |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空 | 重载 . 重写 . 投影变换 | srsSref ：源参考系 desSref ：目的参考系 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空 | 计算两个几何对象的并集 | geom ：目标几何对象 ( 单点、多点 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 | geom ：目标几何对象 ( 单线、单区 ) |

## GeoArc3类

- Kind: `class`
- API name: `GeoArc3`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-GeoArc3%E7%B1%BB.htm
- Content checksum: `19f9b29ba23e347dd3c72487993d35dbea9452e841c4553ea3558a0396bae71d`

## GeoArc3 类

几何三点弧对象（请参考 GeoArc 类的相关方法说明及示例）

| 接口 | 描述 |
| --- | --- |
| IGeoLine | 继承接口 IGeometry ，几何线对象 |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public GeoArc3();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Type | GeometryType | 只读，返回几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空，可根据几何类型强转为相应的几何对象 | 获取几何的边界信息 说明：线求边界的结果为多点，是由线的首尾结点组成。若线的首尾点相同，则返回空。 | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 根据左右缓冲半径，计算缓冲区，可设置结果几何的边角类型 | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) | lDis ：左边半径 rDis ：右边半径 |
| CalLength( SRefData srsdate ) | double 成功返回线的长度 | 重载 . 根据空间参考系信息，计算线的实际长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | srsdate ：空间参考系对象 |
| CalLength( ) | double 成功返回线的平面长度 | 重载 . 计算线的平面长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | 无 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系，不支持 IGeoLine 类型间的判断 示例：请参考 GeoArc 类的 Contains(IGeometry,Double) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，不支持 IGeoLine 类型间的判断 示例：请参考 GeoArc 类的 Contains(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算几何对象的凸闭包，主要用于创建三角网时使用 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的差集。不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| DisperseToDots( double dStep ) | bool 成功返回 true ，失败返回 false | 根据步长，离散化几何线对象 | dStep ：步长 |
| Dispose() | 无 | 销毁对象 | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值，失败返回空 | 计算两个几何对象间的距离 示例：请参考 GeoArc 类的 Distance 方法示例 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象 ( 单线 ) |
| Get2Dots() | Dots 成功返回二维点集对象，失败返回空 | 获取离散化后的二维点集 | 无 |
| Get3Dots() | Dots3D 成功返回三维点集对象，失败返回空 | 获取离散化后的三维点集 | 无 |
| GetBegin() | Dot 成功返回二维点对象，失败返回空 | 获取起点坐标 | 无 |
| GetCenter() | Dot 成功则返回圆心坐标点，失败返回空 | 获取圆心坐标 | 无 |
| GetEnd() | Dot 成功返回二维点对象，失败返回空 | 获取结束点坐标 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 示例：请参考 GeoArc 类的 Intersection 方法示例代码 | geom ：目标几何对象 ( 单线、多线 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| LoadWKB( byte[] b ) | bool 成功返回 true ，失败返回 false | 用 WKB 二进制字节流初始化 | b ：二进制字节流数组 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 几何镜像操作 示例：请参考 GeoArc 类的 Mirror 方法示例代码 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何偏移操作（该偏移的参考坐标系是设备坐标系，即客户区左下角为原点， X 轴正方向朝右， Y 轴正方向朝上。若偏移参数 offsetx 取正值 5 ，则表示向 X 正向平移 5 个像素。） 示例：请参考 GeoArc 类下的 Offset 方法示例代码 | offsetx ： X 方向偏移量，单位像素 offsety ： Y 方向偏移量，单位像素 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），判断在一定容差范围内两几何对象是否覆盖，该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何缩放操作 示例：请参考 GeoVarLine 类的 Resize 方法示例代码 | rc ：缩放范围，单位像素（ rc 即是将该几何对象放大或缩小到该矩形范围） |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何旋转操作 示例：请参考 GeoArc 类的 Rotate 方法示例代码 | dot ：旋转中心点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| SaveWKB() | Byte[] 成功则返回 WKB 二进制字节流数组，失败则返回空 | 保存为 WKB 二进制字节流 | 无 |
| Set( Dot begin, Dot center, Dot end ) | bool 成功返回 true ，失败返回 false | 初始化几何三点弧对象 示例：请参考 GeoArc 类的 Set 方法示例代码 | begin ：起始点 center ：中间点 end ：结束点 |
| SetBegin( Dot newVal ) | 无 | 设置起点坐标 | newVal ：起始坐标点 |
| SetCenter( Dot newVal ) | 无 | 设置中间点坐标 | newVal ：中间点坐标点 |
| SetEnd( Dot newVal ) | 无 | 设置结束点坐标 | newVal ：结束坐标点 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 求简化操作 | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的的对称差，该方法只适用于 GeoPolygon 、 GeoPolygons 等类 （对称差：不属于 A 几何和 B 几何相交的区域以外的区域，即剔除相交的区后的区域） | geom ：目标几何对象 ( 单线、多线 ) |
| ToGeoJSON() | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
| TwoSidesLinBuffer( double leftDist, double rightDist, int endCapStyle ) | IGeometry 成功返回几何多边形对象（ GeoPolygon ），失败返回空 | 双边缓冲 | leftDist ：左边半径 rightDist ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的并集 | geom ：目标几何对象 ( 单线、多线 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 | geom ：目标几何对象 ( 单线、单区 ) |

## GeoArc类

- Kind: `class`
- API name: `GeoArc`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-GeoArc%E7%B1%BB.htm
- Content checksum: `4ff97d583b538a70b4fdc62fbfa0a1f6cdf2133fcfab7afc3f47cfbf49c6bb2d`

## GeoArc 类

几何弧段对象

| 接口 | 描述 |
| --- | --- |
| IGeoLine | 继承接口 IGeometry ，几何线对象 |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public GeoArc();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Angle0 | double | 可读写，起始角度 |
| Angle1 | double | 可读写，终止角度 |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回内存空间大小 |
| Radius | double | 可读写，半径 |
| Type | GeometryType | 只读，返回几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空，可根据几何类型强转为相应的几何对象 | 获取几何的边界信息 说明：线求边界的结果为多点，是由线的首尾结点组成。若线的首尾点相同，则返回空。 | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区，可设置缓冲结果图形为圆角、垂角、平角等多种类型 | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer ( double lDis, double rDis ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) | lDis ：左边半径 rDis ：右边半径 |
| CalLength ( SRefData srsdate ) | double 成功返回线的长度 | 重载 . 根据空间参考系信息，计算线的实际长度 | srsdate ：空间参考系对象 |
| CalLength( ) | double 成功返回线的平面长度 | 重载 . 计算线的平面长度 说明：请参考 CalLength(SRefData) 方法示例 | 无 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空 | 复制 | 无 |
| Contains ( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系，不支持 IGeoLine 类型间的判断 | geom ：目标几何对象 ( 单点、单线 ) tolerance ：容差半径 |
| Contains ( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，不支持 IGeoLine 类型间的判断 | geom ：目标几何对象 ( 单点、单线 ) |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空 | 计算几何对象的凸闭包，主要用于创建三角网时使用 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 | geom ：目标几何对象 ( 单线、单区 ) tolerance ：容差半径 |
| Crosses ( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 | geom ：目标几何对象 ( 单线、单区 ) |
| Difference ( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的差集。不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 | geom ：目标几何对象 ( 单点、单线、单区 ) tolerance ：容差半径 |
| Disjoint ( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| DisperseToDots( double dStep ) | bool 成功返回 true ，失败返回 false | 根据步长，离散化几何线对象 | dStep ：步长 |
| Dispose() | 无 | 销毁对象 | 无 |
| Distance ( DistanceType type, IGeometry geom ) | double 成功返回距离值，失败返回空 | 计算两个几何对象间的距离 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象 tolerance ：容差半径 |
| Equals ( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象 ( 单线 ) |
| Get2Dots() | Dots 成功返回二维点集对象，失败返回空 | 获取离散化后的二维点集 | 无 |
| Get3Dots() | Dots3D 成功返回三维点集对象，失败返回空 | 获取离散化后的三维点集 | 无 |
| GetCenter() | Dot 成功则返回圆心坐标点，失败返回空 | 获取圆心坐标 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection ( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 | geom ：目标几何对象 ( 单线、多线 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects ( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 | geom ：目标几何对象 |
| IsInRect ( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| LoadWKB( byte[] b ) | bool 成功返回 true ，失败返回 false | 用 WKB 二进制字节流初始化 | b ：二进制字节流数组 |
| Mirror ( Dot dot1, Dot dot2 ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 几何镜像操作 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset ( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何偏移操作 | offsetx ： X 方向偏移量，单位像素 offsety ： Y 方向偏移量，单位像素 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），判断在一定容差范围内两几何对象是否覆盖，该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何缩放操作 | rc ：缩放范围，单位像素 |
| Rotate ( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何旋转操作 | dot ：旋转中心点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| SaveWKB() | Byte[] 成功则返回 WKB 二进制字节流数组，失败则返回空 | 保存为 WKB 二进制字节流 | 无 |
| Set ( Dot center, double rad, double beginang, double endang ) | bool 成功返回 true ，失败返回 false | 初始化几何弧段对象 | center ：圆心坐标点 rad ：半径 beginang ：起始角度，从水平线到圆心与起始点的连线之间的夹角（逆时针方向） endang ：结束角度，从水平线到圆心与结束点的连线之间的夹角（逆时针方向） |
| SetCenter( Dot newVal ) | 无 | 设置圆心坐标 | newVal ：圆心坐标点 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 求简化操作 | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的的对称差 （对称差：不属于 A 几何和 B 几何相交的区域以外的区域，即剔除相交的区后的区域） | geom ：目标几何对象 ( 单线、多线 ) |
| ToGeoJSON() | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 | srsSref ：源参考系 desSref ：目的参考系 |
| TwoSidesLinBuffer( double leftDist, double rightDist, int endCapStyle ) | IGeometry 成功返回几何多边形对象（ GeoPolygon ），失败返回空 | 双边缓冲 | leftDist ：左边半径 rightDist ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的并集 | geom ：目标几何对象 ( 单线、多线 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 | geom ：目标几何对象 tolerance ：容差半径 |
| Within ( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 | geom ：目标几何对象 ( 单线、单区 ) |

### 示例

#### Buffer(Double,Double) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.GeoObjects.Geometry; // 定义弧段对象 GeoArc arc = new GeoArc(); // 定义缓冲结果 IGeometry geom = null ; // 定义左右缓冲区半径 double lDis = 0.5f; double rDis = 0.5f; // 初始化弧段对象 arc.Set( new Dot(100, 100), 130, 45, 90); // 离散化 arc.DisperseToDots(2); // 计算左右缓冲区 geom = arc.Buffer(lDis, rDis); if (geom != null ) { MessageBox.Show( " 计算左右缓冲区成功 " ); } else { MessageBox.Show( " 缓冲失败 " ); } return ; |  |

备注： 对该几何弧段进行缓冲区分析，左 / 右半径值单位与当前几何坐标一致，若分析成功，得到 GeoPolygon 类型对象。

#### CalLength(SRefData) 方法示例

示例说明：构造一个几何弧段，并计算该弧段在 “ 北京 54_ 度 ” 坐标系下的实地长度。

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.SpatialRef; using MapGIS.GeoDataBase; /* * 构建几何弧段 */ GeoArc arc = new GeoArc(); // 初始化弧段对象 arc.Set( new Dot(100, 100), 100, 10, 85); // 离散化 arc.DisperseToDots(2); /* * 通过空间参照系管理对象 * 获取空间参照系 * 此处是北京 54 坐标系 _ 度 */ Server srv = new Server(); bool rtn = srv.Connect( "mapgislocal" , "" , "" ); if (!rtn) { MessageBox.Show( " 数据源连接失败 " ); return ; } DataBase db = srv.OpenGDB( "sample" ); SRefData srefData = new SRefData(); SpatialRefMng srefMng = new SpatialRefMng(db); // 北京 54_ 度 srefData = srefMng.Get(2); // 实地长度 ( 单位米 ) double lth = arc.CalLength(srefData); |  |

#### Contains(IGeometry,Double) 方法示例

示例说明：构造一个几何弧段，并取几何弧段的第一个点创建一个点对象，判断几何弧段与这个点对象的包含关系。

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; // 构造 A 圆弧 GeoArc arcA = new GeoArc(); // 初始化弧段对象 arcA.Set( new Dot(150, 150), 100, 0, 180); // 离散化 arcA.DisperseToDots(2); // 获取弧段 A 的第一个三维点对象 Dot3D dt=arcA.Get3Dots().GetItem(0); // 创建几何点 B 对象 GeoPoint geopnt = new GeoPoint(dt); // 验证弧段 A 与几何点 B 否是包含关系 bool ctns = arcA.Contains(geopnt, 0.0001); |  |

#### Contains(IGeometry) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; // 构造 A 圆 GeoArc arcA = new GeoArc(); // 初始化弧段对象 arcA.Set( new Dot(150, 150), 100, 0, 360); // 离散化 arcA.DisperseToDots(2); GeoPolygon polygonA = new GeoPolygon(); GeoLines linesA = new GeoLines(); linesA.Append(arcA); polygonA.Append(linesA); // 构建 B 圆 GeoArc arcB = new GeoArc(); // 初始化弧段对象 arcB.Set( new Dot(150, 150), 50, 0, 360); // 离散化 arcB.DisperseToDots(2); GeoPolygon polygonB = new GeoPolygon(); GeoLines linesB = new GeoLines(); linesB.Append(arcB); polygonB.Append(linesB); // 为便于直观，特绘制二圆 // 绘制 A 圆 disp.Begin(); disp.SetBrush(6, 0, 0, 0, 0); disp.MoveTo( new Dot(150, 150)); disp.PolyGon(polygonA); disp.End(); // 绘制 B 圆 disp.Begin(); disp.SetBrush(3, 0, 0, 0, 0); disp.MoveTo( new Dot(150, 150)); disp.PolyGon(polygonB); disp.End(); // 验证 A 圆是否包含 B 圆 —— 此处应包含 // 而反之则不存在包含关系 bool ctns = polygonA.Contains(polygonB); MessageBox.Show(ctns.ToString()); |  |

#### Crosses(IGeometry) 方法示例

示例说明：构造一个几何弧段，一个多边形，判断几何弧段是否穿过多边形。

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; // 构建矩形 GeoPolygon polygon = new GeoPolygon(); GeoVarLine varLine = new GeoVarLine(); // 构建折线对象（矩形） varLine.Append( new Dot(100, 100)); varLine.Append( new Dot(200, 100)); varLine.Append( new Dot(200, 200)); varLine.Append( new Dot(100, 200)); varLine.Append( new Dot(100, 100)); GeoLines lines = new GeoLines(); lines.Append(varLine); polygon.Append(lines); // 绘制该矩形 disp.Begin(); disp.SetBrush(6, 0, 0, 0, 0); disp.PolyPolyLine(lines); disp.PolyGon(polygon); // 绘制多边形 disp.End(); // 构建弧段 GeoArc arc = new GeoArc(); // 初始化弧段对象 arc.Set( new Dot(100, 100), 130, 45, 90); // 离散化 arc.DisperseToDots(2); // 开始绘制 disp.Begin(); disp.SetPen(1, 6); disp.MoveTo( new Dot(100, 100)); // 绘制弧段 disp.Arc(arc); disp.End(); // 判断穿过关系 bool cross = arc.Crosses(polygon); |  |

#### Difference 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; // 构建 A 圆弧 GeoArc arcA = new GeoArc(); // 初始化弧段对象 arcA.Set( new Dot(150, 60), 80, 0, 360); // 离散化 arcA.DisperseToDots(2); // 绘制 A 圆弧 disp.Begin(); disp.MoveTo( new Dot(150, 60)); disp.Arc(arcA); disp.End(); // 构建 B 圆 GeoArc arcB = new GeoArc(); // 初始化弧段对象 arcB.Set( new Dot(152, 152), 80, 0, 360); // 离散化 arcB.DisperseToDots(2); GeoPolygon polygon = new GeoPolygon(); GeoLines linesB = new GeoLines(); linesB.Append(arcB); polygon.Append(linesB); // 绘制 B 圆 disp.Begin(); disp.SetBrush(3, 0, 0, 0, 0); disp.MoveTo( new Dot(152, 152)); disp.PolyGon(polygon); disp.End(); // 计算圆弧 A 与圆 B 的差集 GeoLines rltLine = arcA.Difference(polygon) as GeoLines; // 绘制结果几何 disp.Begin(); disp.MoveTo( new Dot(100, 100)); disp.PolyPolyLine(rltLine); disp.End(); |  |

#### Disjoint(IGeometry) 方法示例

示例说明：构造两个圆弧，判断两圆弧的相离关系。

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; disp = mapControl1.Display; // 构造 A 圆 GeoArc arcA = new GeoArc(); // 初始化弧段对象 arcA.Set( new Dot(150, 150), 50, 0, 360); // 离散化 arcA.DisperseToDots(2); // 构建 B 圆 GeoArc arcB = new GeoArc(); // 初始化弧段对象 arcB.Set( new Dot(50, 50), 50, 0, 360); // 离散化 arcB.DisperseToDots(2); // 为便于直观，特绘制二圆 // 绘制 A 圆 disp.Begin(); disp.MoveTo( new Dot(150, 150)); disp.Arc(arcA); disp.End(); // 绘制 B 圆 disp.Begin(); disp.MoveTo( new Dot(50, 50)); disp.Arc(arcB); disp.End(); // 验证相离关系 bool ctns = arcA.Disjoint(arcB); MessageBox.Show(ctns.ToString()); |  |

备注： 如图： ， GeoArc 类型的弧段 A 和 B （只是二者的起终止角度均是 0 到 360 ），二者相互之间的拓扑关系即是相离关系。

#### Distance 方法示例

示例说明：计算两个圆弧最近点间的距离。

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; // 构造 A 圆 GeoArc arcA = new GeoArc(); // 初始化弧段对象 arcA.Set( new Dot(150, 150), 50, 0, 360); // 离散化 arcA.DisperseToDots(2); // 构建 B 圆 GeoArc arcB = new GeoArc(); // 初始化弧段对象 arcB.Set( new Dot(50, 50), 50, 0, 360); // 离散化 arcB.DisperseToDots(2); // 绘制 A 圆 disp.Begin(); disp.MoveTo( new Dot(150, 150)); disp.Arc(arcA); disp.End(); // 绘制 B 圆 disp.Begin(); disp.MoveTo( new Dot(50, 50)); disp.Arc(arcB); disp.End(); // 距离计算 double distence = arcA.Distance(DistanceType.Min, arcB); |  |

#### Equals(IGeometry) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.GeoObjects.Geometry; // 定义多边形对象 GeoPolygon polygon = null ; // 定义弧段对象 GeoArc arc = new GeoArc(); // 初始化对象 arc.Set( new Dot(100, 100), 130, 45, 90); polygon = new GeoPolygon(); GeoVarLine varLine = new GeoVarLine(); // 离散化 arc.DisperseToDots(2); // 构建折线对象（矩形） varLine.Append( new Dot(100, 100)); varLine.Append( new Dot(200, 100)); varLine.Append( new Dot(200, 200)); varLine.Append( new Dot(100, 200)); varLine.Append( new Dot(100, 100)); GeoLines lines = new GeoLines(); lines.Append(varLine); polygon.Append(lines); // 判断 2 个几何对象是否相等 bool IsEqual = arc.Equals(polygon); MessageBox.Show(IsEqual.ToString()); return ; |  |

#### Intersection 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; // 构造 A 圆 GeoArc arcA = new GeoArc(); // 初始化弧段对象 arcA.Set( new Dot(150, 150), 100, 0, 360); // 离散化 arcA.DisperseToDots(2); // 构建 B 圆 GeoArc arcB = new GeoArc(); // 初始化弧段对象 arcB.Set( new Dot(50, 50), 100, 0, 360); // 离散化 arcB.DisperseToDots(2); // 绘制 A 圆 disp.Begin(); disp.MoveTo( new Dot(150, 150)); disp.Arc(arcA); disp.End(); // 相交判断 bool ctns = arcA.Intersects(arcB); // 相交信息 IGeometry geometry = arcA.Intersection(arcB); |  |

#### Intersects(IGeometry) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; disp = mapControl1.Display; // 构造 A 圆 GeoArc arcA = new GeoArc(); // 初始化弧段对象 arcA.Set( new Dot(150, 150), 50, 0, 360); // 离散化 arcA.DisperseToDots(2); // 构建 B 圆 GeoArc arcB = new GeoArc(); // 初始化弧段对象 arcB.Set( new Dot(50, 50), 50, 0, 360); // 离散化 arcB.DisperseToDots(2); // 为便于直观，特绘制二圆 // 绘制 A 圆 disp.Begin(); disp.MoveTo( new Dot(150, 150)); disp.Arc(arcA); disp.End(); // 绘制 B 圆 disp.Begin(); disp.MoveTo( new Dot(50, 50)); disp.Arc(arcB); disp.End(); // 验证相交关系 bool ctns = arcA.Intersects(arcB); MessageBox.Show(ctns.ToString()); |  |

备注： 如图： ， GeoArc 类型的弧段 A 和 B （只是二者的起终止角度均是 0 到 360 ），二者相互之间的拓扑关系即是相交关系。

#### IsInRect 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; // 构造 A 圆 GeoArc arcA = new GeoArc(); // 矩形 Rect rect = new Rect(30, 30, 280, 280); // 初始化弧段对象 arcA.Set( new Dot(150, 150), 100, 0, 360); // 离散化 arcA.DisperseToDots(2); // 是否在矩形范围判断 bool flag = arcA.IsInRect(rect, null ); MessageBox.Show(flag.ToString()); return ; |  |

#### Mirror 方法示例

示例说明：构建一个半圆弧，基于某一标准线，计算出该圆弧镜像后的几何对象，并绘制到视图中。

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; // 构造 A 半圆弧 GeoArc arcA = new GeoArc(); // 初始化弧段对象 arcA.Set( new Dot(150, 150), 50, 0, 180); // 离散化 arcA.DisperseToDots(2); // 构建镜像结果圆弧 B GeoArc arcB = null ; arcB = (GeoArc)arcA.Mirror( new Dot(100, 50), new Dot(200, 50)); // 构建参照线 GeoVarLine varLine = new GeoVarLine(); varLine.Append( new Dot(100, 50)); varLine.Append( new Dot(200, 50)); GeoLines lines = new GeoLines(); lines.Append(varLine); // 绘制参照线段 disp.Begin(); disp.PolyPolyLine(lines); disp.End(); // 绘制 A 半圆弧 disp.Begin(); disp.MoveTo( new Dot(150, 150)); disp.SetPen(3, 5); disp.Arc(arcA); disp.End(); // 绘制镜像后的 B 半圆弧 disp.Begin(); Dot center = arcB.GetCenter(); disp.MoveTo(center); disp.SetPen(1,6); disp.Arc(arcB); disp.End(); |  |

#### Offset 方法示例

示例说明：构建圆弧 A ，将该圆弧 A 按照一定的偏移量偏移后得到圆弧 B 。

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; // 构造 A 圆 GeoArc arcA = new GeoArc(); // 初始化弧段对象 arcA.Set( new Dot(150, 150), 50, 0, 360); // 离散化 arcA.DisperseToDots(2); // 绘制圆 A disp.Begin(); disp.SetPen(3, 5); disp.MoveTo(arcA.GetCenter()); disp.Arc(arcA); disp.End(); // 构造圆 B GeoArc arcB = null ; arcB = (GeoArc)arcA.Offset(150,150); // 由圆 A 偏移构造圆 B // 绘制圆 B Dot center = arcB.GetCenter(); // 获取圆 B 中心点 disp.Begin(); disp.MoveTo(center); disp.SetPen(1,6); disp.Arc(arcB); disp.End(); |  |

备注： 该偏移的参考坐标系是设备坐标系，即客户区左下角为原点， X 轴正方向朝右， Y 轴正方向朝上。若偏移参数 offsetx 取正值 5 ，则表示向 X 正向平移 5 个像素。

#### Rotate 方法示例

示例说明：构建一个弧段 A ，按照中心点（ 50 ， 50 ），旋转角度 180 度，旋转，获取旋转后的结果几何弧段 B 。

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; GeoArc arcA = new GeoArc(); GeoArc arcB = null ; // 初始化弧段对象 arcA.Set( new Dot(100, 100), 100, 0, 60); // 离散化 arcA.DisperseToDots(2); // 几何旋转 arcB = (GeoArc)arcA.Rotate( new Dot(50, 50), 180); // 开始绘制 disp.Begin(); disp.MoveTo( new Dot(100, 100)); // 绘制弧段 disp.SetPen(2, 5); disp.Arc(arcA); disp.End(); // 绘制旋转结果几何弧段 B disp.Begin(); disp.MoveTo(arcB.GetCenter()); disp.SetPen(2, 6); disp.Arc(arcB); disp.End(); |  |

#### Set 方法示例

示例说明：在 MapControl 中绘制一个圆心半径弧。

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; disp = mapControl1.Display; GeoArc arc = new GeoArc(); // 初始化弧段对象 arc.Set( new Dot(100, 100), 100, 10, 85); // 离散化（必须） arc.DisperseToDots(2); // 开始绘制 disp.Begin(); disp.MoveTo( new Dot(100, 100)); // 绘制弧段 disp.Arc(arc); disp.End(); |  |

#### Within(IGeometry) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; // 构造 A 圆 GeoArc arcA = new GeoArc(); // 初始化弧段对象 arcA.Set( new Dot(150, 150), 100, 0, 360); // 离散化 arcA.DisperseToDots(2); GeoPolygon polygonA = new GeoPolygon(); GeoLines linesA = new GeoLines(); linesA.Append(arcA); polygonA.Append(linesA); // 构建 B 圆 GeoArc arcB = new GeoArc(); // 初始化弧段对象 arcB.Set( new Dot(150, 150), 50, 0, 360); // 离散化 arcB.DisperseToDots(2); GeoPolygon polygonB = new GeoPolygon(); GeoLines linesB = new GeoLines(); linesB.Append(arcB); polygonB.Append(linesB); // 为便于直观，特绘制二圆 // 绘制 A 圆 disp.Begin(); disp.SetBrush(6, 0, 0, 0, 0); disp.MoveTo( new Dot(150, 150)); disp.PolyGon(polygonA); disp.End(); // 绘制 B 圆 disp.Begin(); disp.SetBrush(3, 0, 0, 0, 0); disp.MoveTo( new Dot(150, 150)); disp.PolyGon(polygonB); disp.End(); // 验证 A 圆是否包含 B 圆 —— 此处应被包含 // 而反之则不存在包含关系 bool ctns = polygonA.Within(polygonB); MessageBox.Show(ctns.ToString()); |  |

## GeoBezier类

- Kind: `class`
- API name: `GeoBezier`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-GeoBezier%E7%B1%BB.htm
- Content checksum: `2e8fe27ad5f33beb8aba4ead4668a9064744ae9c756d91e8d6a23c652b0ed41d`

## GeoBezier 类

几何 Bezier 曲线对象（请参考 GeoArc 类的相关方法说明及示例）

| 接口 | 描述 |
| --- | --- |
| IGeoLine | 继承接口 IGeometry ，几何线对象 |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public GeoBezier();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Type | GeometryType | 只读，返回几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空，可根据几何类型强转为相应的几何对象 | 获取几何的边界信息 说明：线求边界的结果为多点，是由线的首尾结点组成。若线的首尾点相同，则返回空。 | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 根据左右缓冲半径，计算缓冲区，可设置结果几何的边角类型 | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) | lDis ：左边半径 rDis ：右边半径 |
| CalLength( SRefData srsdate ) | double 成功返回线的长度 | 重载 . 根据空间参考系信息，计算线的实际长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | srsdate ：空间参考系对象 |
| CalLength( ) | double 成功返回线的平面长度 | 重载 . 计算线的平面长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | 无 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系，不支持 IGeoLine 类型间的判断 示例：请参考 GeoArc 类的 Contains(IGeometry,Double) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，不支持 IGeoLine 类型间的判断 示例：请参考 GeoArc 类的 Contains(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算几何对象的凸闭包，主要用于创建三角网时使用 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的差集。不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| DisperseToDots( double dStep ) | bool 成功返回 true ，失败返回 false | 根据步长，离散化几何线对象 | dStep ：步长 |
| Dispose() | 无 | 销毁对象 | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值，失败返回空 | 计算两个几何对象间的距离 示例：请参考 GeoArc 类的 Distance 方法示例 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象 ( 单线 ) |
| Get2Dots() | Dots 成功返回二维点集对象，失败返回空 | 获取离散化后的二维点集 | 无 |
| Get3Dots() | Dots3D 成功返回三维点集对象，失败返回空 | 获取离散化后的三维点集 | 无 |
| GetBegin() | Dot 成功返回二维点对象，失败返回空 | 获取起点坐标 | 无 |
| GetCtrl0() | Dot 成功则返回控制点一的坐标点，失败返回空 | 获取控制点一的坐标 | 无 |
| GetCtrl1() | Dot 成功则返回控制点二的坐标点，失败返回空 | 获取控制点二的坐标 | 无 |
| GetEnd() | Dot 成功返回二维点对象，失败返回空 | 获取结束点坐标 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 示例：请参考 GeoArc 类的 Intersection 方法示例代码 | geom ：目标几何对象 ( 单线、多线 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| LoadWKB( byte[] b ) | bool 成功返回 true ，失败返回 false | 用 WKB 二进制字节流初始化 | b ：二进制字节流数组 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 几何镜像操作 示例：请参考 GeoArc 类的 Mirror 方法示例代码 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何偏移操作（该偏移的参考坐标系是设备坐标系，即客户区左下角为原点， X 轴正方向朝右， Y 轴正方向朝上。若偏移参数 offsetx 取正值 5 ，则表示向 X 正向平移 5 个像素。） 示例：请参考 GeoArc 类下的 Offset 方法示例代码 | offsetx ： X 方向偏移量，单位像素 offsety ： Y 方向偏移量，单位像素 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），判断在一定容差范围内两几何对象是否覆盖，该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何缩放操作 示例：请参考 GeoVarLine 类的 Resize 方法示例代码 | rc ：缩放范围，单位像素（ rc 即是将该几何对象放大或缩小到该矩形范围） |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何旋转操作 示例：请参考 GeoArc 类的 Rotate 方法示例代码 | dot ：旋转中心点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| SaveWKB() | Byte[] 成功则返回 WKB 二进制字节流数组，失败则返回空 | 保存为 WKB 二进制字节流 | 无 |
| Set( Dot begin, Dot ctrl0, Dot ctrl1, Dot end ) | bool 成功返回 true ，失败返回 false | 初始化 几何 Bezier 曲线对象 示例：请参考 GeoArc 类的 Set 方法示例代码 | begin ：起始点坐标 ctrl0 ：控制点一坐标 ctrl1 ：控制点二坐标 end ：结束点坐标 |
| SetBegin( Dot newVal ) | 无 | 设置起点坐标 | newVal ：起始坐标点 |
| SetCtrl0( Dot newVal ) | 无 | 设置控制点一坐标 | newVal ：第一个坐标控制点 |
| SetCtrl1( Dot newVal ) | 无 | 设置控制点二坐标 | newVal ：第二个坐标控制点 |
| SetEnd( Dot newVal ) | 无 | 设置结束点坐标 | newVal ：结束坐标点 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 求简化操作 | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的的对称差，该方法只适用于 GeoPolygon 、 GeoPolygons 等类 （对称差：不属于 A 几何和 B 几何相交的区域以外的区域，即剔除相交的区后的区域） | geom ：目标几何对象 ( 单线、多线 ) |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
| TwoSidesLinBuffer( double leftDist, double rightDist, int endCapStyle ) | IGeometry 成功返回几何多边形对象（ GeoPolygon ），失败返回空 | 双边缓冲 | leftDist ：左边半径 rightDist ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的并集 | geom ：目标几何对象 ( 单线、多线 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 | geom ：目标几何对象 ( 单线、单区 ) |

## GeoCir3类

- Kind: `class`
- API name: `GeoCir3`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-GeoCir3%E7%B1%BB.htm
- Content checksum: `5c57624f7d24a0f0051e3701392baf4d96c62fcdae66b1389bf333eee8d22678`

## GeoCir3 类

几何三点圆对象（请参考 GeoArc 类的相关方法说明及示例）

| 接口 | 描述 |
| --- | --- |
| IGeoLine | 继承接口 IGeometry ，几何线对象 |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public GeoCir3();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Type | GeometryType | 只读，返回几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空，可根据几何类型强转为相应的几何对象 | 获取几何的边界信息 说明：线求边界的结果为多点，是由线的首尾结点组成。若线的首尾点相同，则返回空。 | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 根据左右缓冲半径，计算缓冲区，可设置结果几何的边角类型 | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) | lDis ：左边半径 rDis ：右边半径 |
| CalLength( SRefData srsdate ) | double 成功返回线的长度 | 重载 . 根据空间参考系信息，计算线的实际长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | srsdate ：空间参考系对象 |
| CalLength( ) | double 成功返回线的平面长度 | 重载 . 计算线的平面长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | 无 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系，不支持 IGeoLine 类型间的判断 示例：请参考 GeoArc 类的 Contains(IGeometry,Double) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，不支持 IGeoLine 类型间的判断 示例：请参考 GeoArc 类的 Contains(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算几何对象的凸闭包，主要用于创建三角网时使用 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的差集。不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| DisperseToDots( double dStep ) | bool 成功返回 true ，失败返回 false | 根据步长，离散化几何线对象 | dStep ：步长 |
| Dispose() | 无 | 销毁对象 | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值，失败返回空 | 计算两个几何对象间的距离 示例：请参考 GeoArc 类的 Distance 方法示例 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象 ( 单线 ) |
| Get2Dots() | Dots 成功返回二维点集对象，失败返回空 | 获取离散化后的二维点集 | 无 |
| Get3Dots() | Dots3D 成功返回三维点集对象，失败返回空 | 获取离散化后的三维点集 | 无 |
| GetDot0() | Dot 成功则返回二维点对象，失败则返回空 | 获取点一坐标 | 无 |
| GetDot1() | Dot 成功则返回二维点对象，失败则返回空 | 获取点二坐标 | 无 |
| GetDot2() | Dot 成功则返回二维点对象，失败则返回空 | 获取点三坐标 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 示例：请参考 GeoArc 类的 Intersection 方法示例代码 | geom ：目标几何对象 ( 单线、多线 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| LoadWKB( byte[] b ) | bool 成功返回 true ，失败返回 false | 用 WKB 二进制字节流初始化 | b ：二进制字节流数组 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 几何镜像操作 示例：请参考 GeoArc 类的 Mirror 方法示例代码 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何偏移操作（该偏移的参考坐标系是设备坐标系，即客户区左下角为原点， X 轴正方向朝右， Y 轴正方向朝上。若偏移参数 offsetx 取正值 5 ，则表示向 X 正向平移 5 个像素。） 示例：请参考 GeoArc 类下的 Offset 方法示例代码 | offsetx ： X 方向偏移量，单位像素 offsety ： Y 方向偏移量，单位像素 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），判断在一定容差范围内两几何对象是否覆盖，该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何缩放操作 示例：请参考 GeoVarLine 类的 Resize 方法示例代码 | rc ：缩放范围，单位像素（ rc 即是将该几何对象放大或缩小到该矩形范围） |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何旋转操作 示例：请参考 GeoArc 类的 Rotate 方法示例代码 | dot ：旋转中心点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| SaveWKB() | Byte[] 成功则返回 WKB 二进制字节流数组，失败则返回空 | 保存为 WKB 二进制字节流 | 无 |
| Set( Dot dot0, Dot dot1, Dot dot2 ) | bool 成功返回 true ，失败返回 false | 初始化几何三点圆对象 示例：请参考 GeoArc 类的 Set 方法示例代码 | dot0 ：一号点坐标 dot1 ：二号点坐标 dot2 ：三号点坐标 |
| SetDot0( Dot newVal ) | 无 | 设置点一坐标 | newVal ：一号点坐标 |
| SetDot1( Dot newVal ) | 无 | 设置点二坐标 | newVal ：二号点坐标 |
| SetDot2( Dot newVal ) | 无 | 设置点三坐标 | newVal ：三号点坐标 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 求简化操作 | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的的对称差，该方法只适用于 GeoPolygon 、 GeoPolygons 等类 （对称差：不属于 A 几何和 B 几何相交的区域以外的区域，即剔除相交的区后的区域） | geom ：目标几何对象 ( 单线、多线 ) |
| ToGeoJSON() | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
| TwoSidesLinBuffer( double leftDist, double rightDist, int endCapStyle ) | IGeometry 成功返回几何多边形对象（ GeoPolygon ），失败返回空 | 双边缓冲 | leftDist ：左边半径 rightDist ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的并集 | geom ：目标几何对象 ( 单线、多线 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 | geom ：目标几何对象 ( 单线、单区 ) |

## GeoCir类

- Kind: `class`
- API name: `GeoCir`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-GeoCir%E7%B1%BB.htm
- Content checksum: `8ceef8827bfd57fbb7ef03e41a4e81863460a619e2c15adefe107b1ed737e1fc`

## GeoCir 类

几何圆对象（请参考 GeoArc 类的相关方法说明及示例）

| 接口 | 描述 |
| --- | --- |
| IGeoLine | 继承接口 IGeometry ，几何线对象 |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public GeoCir();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Radius | double | 可读写，半径 |
| Type | GeometryType | 只读，返回几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空，可根据几何类型强转为相应的几何对象 | 获取几何的边界信息 说明：线求边界的结果为多点，是由线的首尾结点组成。若线的首尾点相同，则返回空。 | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 根据左右缓冲半径，计算缓冲区，可设置结果几何的边角类型 | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) | lDis ：左边半径 rDis ：右边半径 |
| CalLength( SRefData srsdate ) | double 成功返回线的长度 | 重载 . 根据空间参考系信息，计算线的实际长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | srsdate ：空间参考系对象 |
| CalLength( ) | double 成功返回线的平面长度 | 重载 . 计算线的平面长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | 无 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系，不支持 IGeoLine 类型间的判断 示例：请参考 GeoArc 类的 Contains(IGeometry,Double) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，不支持 IGeoLine 类型间的判断 示例：请参考 GeoArc 类的 Contains(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算几何对象的凸闭包，主要用于创建三角网时使用 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的差集。不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| DisperseToDots( double dStep ) | bool 成功返回 true ，失败返回 false | 根据步长，离散化几何线对象 | dStep ：步长 |
| Dispose() | 无 | 销毁对象 | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值，失败返回空 | 计算两个几何对象间的距离 示例：请参考 GeoArc 类的 Distance 方法示例 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象 ( 单线 ) |
| Get2Dots() | Dots 成功返回二维点集对象，失败返回空 | 获取离散化后的二维点集 | 无 |
| Get3Dots() | Dots3D 成功返回三维点集对象，失败返回空 | 获取离散化后的三维点集 | 无 |
| GetCenter() | Dot 成功则返回二维圆心点，失败则返回空 | 获取圆心坐标 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 示例：请参考 GeoArc 类的 Intersection 方法示例代码 | geom ：目标几何对象 ( 单线、多线 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| LoadWKB( byte[] b ) | bool 成功返回 true ，失败返回 false | 用 WKB 二进制字节流初始化 | b ：二进制字节流数组 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 几何镜像操作 示例：请参考 GeoArc 类的 Mirror 方法示例代码 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何偏移操作（该偏移的参考坐标系是设备坐标系，即客户区左下角为原点， X 轴正方向朝右， Y 轴正方向朝上。若偏移参数 offsetx 取正值 5 ，则表示向 X 正向平移 5 个像素。） 示例：请参考 GeoArc 类下的 Offset 方法示例代码 | offsetx ： X 方向偏移量，单位像素 offsety ： Y 方向偏移量，单位像素 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），判断在一定容差范围内两几何对象是否覆盖，该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何缩放操作 示例：请参考 GeoVarLine 类的 Resize 方法示例代码 | rc ：缩放范围，单位像素（ rc 即是将该几何对象放大或缩小到该矩形范围） |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何旋转操作 示例：请参考 GeoArc 类的 Rotate 方法示例代码 | dot ：旋转中心点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| SaveWKB() | Byte[] 成功则返回 WKB 二进制字节流数组，失败则返回空 | 保存为 WKB 二进制字节流 | 无 |
| Set( Dot center, double rad ) | bool 成功返回 true ，失败返回 false | 初始化 几何 圆 对象 示例：请参考 GeoArc 类的 Set 方法示例代码 | center ：中间点 rad ：半径 |
| SetCenter( Dot newVal ) | 无 | 设置圆心坐标 | newVal ：圆心坐标点 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 求简化操作 | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的的对称差，该方法只适用于 GeoPolygon 、 GeoPolygons 等类 （对称差：不属于 A 几何和 B 几何相交的区域以外的区域，即剔除相交的区后的区域） | geom ：目标几何对象 ( 单线、多线 ) |
| ToGeoJSON() | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
| TwoSidesLinBuffer( double leftDist, double rightDist, int endCapStyle ) | IGeometry 成功返回几何多边形对象（ GeoPolygon ），失败返回空 | 双边缓冲 | leftDist ：左边半径 rightDist ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的并集 | geom ：目标几何对象 ( 单线、多线 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 | geom ：目标几何对象 ( 单线、单区 ) |

## GeoEllipse类

- Kind: `class`
- API name: `GeoEllipse`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-GeoEllipse%E7%B1%BB.htm
- Content checksum: `8cd93ae61178a3a8de17898ce61cb3ef3437a9abeeabcd24a17aea57cc8fbb09`

## GeoEllipse 类

几何椭圆对象（请参考 GeoArc 类的相关方法说明及示例）

| 接口 | 描述 |
| --- | --- |
| IGeoLine | 继承接口 IGeometry ，几何线对象 |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public GeoEllipse();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Angle | double | 可读写，角度 |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Ra | double | 可读写，长轴半径 |
| Rb | double | 可读写，短轴半径 |
| Type | GeometryType | 只读，返回几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空，可根据几何类型强转为相应的几何对象 | 获取几何的边界信息 说明：线求边界的结果为多点，是由线的首尾结点组成。若线的首尾点相同，则返回空。 | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 根据左右缓冲半径，计算缓冲区，可设置结果几何的边角类型 | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) | lDis ：左边半径 rDis ：右边半径 |
| CalLength( SRefData srsdate ) | double 成功返回线的长度 | 重载 . 根据空间参考系信息，计算线的实际长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | srsdate ：空间参考系对象 |
| CalLength( ) | double 成功返回线的平面长度 | 重载 . 计算线的平面长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | 无 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系，不支持 IGeoLine 类型间的判断 示例：请参考 GeoArc 类的 Contains(IGeometry,Double) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，不支持 IGeoLine 类型间的判断 示例：请参考 GeoArc 类的 Contains(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算几何对象的凸闭包，主要用于创建三角网时使用 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的差集。不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| DisperseToDots( double dStep ) | bool 成功返回 true ，失败返回 false | 根据步长，离散化几何线对象 | dStep ：步长 |
| Dispose() | 无 | 销毁对象 | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值，失败返回空 | 计算两个几何对象间的距离 示例：请参考 GeoArc 类的 Distance 方法示例 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象 ( 单线 ) |
| Get2Dots() | Dots 成功返回二维点集对象，失败返回空 | 获取离散化后的二维点集 | 无 |
| Get3Dots() | Dots3D 成功返回三维点集对象，失败返回空 | 获取离散化后的三维点集 | 无 |
| GetCenter() | Dot 成功则返回二维点对象，失败则返回空 | 获得圆心坐标 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 示例：请参考 GeoArc 类的 Intersection 方法示例代码 | geom ：目标几何对象 ( 单线、多线 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| LoadWKB( byte[] b ) | bool 成功返回 true ，失败返回 false | 用 WKB 二进制字节流初始化 | b ：二进制字节流数组 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 几何镜像操作 示例：请参考 GeoArc 类的 Mirror 方法示例代码 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何偏移操作（该偏移的参考坐标系是设备坐标系，即客户区左下角为原点， X 轴正方向朝右， Y 轴正方向朝上。若偏移参数 offsetx 取正值 5 ，则表示向 X 正向平移 5 个像素。） 示例：请参考 GeoArc 类下的 Offset 方法示例代码 | offsetx ： X 方向偏移量，单位像素 offsety ： Y 方向偏移量，单位像素 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），判断在一定容差范围内两几何对象是否覆盖，该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何缩放操作 示例：请参考 GeoVarLine 类的 Resize 方法示例代码 | rc ：缩放范围，单位像素（ rc 即是将该几何对象放大或缩小到该矩形范围） |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何旋转操作 示例：请参考 GeoArc 类的 Rotate 方法示例代码 | dot ：旋转中心点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| SaveWKB() | Byte[] 成功则返回 WKB 二进制字节流数组，失败则返回空 | 保存为 WKB 二进制字节流 | 无 |
| Set( Dot center, double ra, double rb, double ang ) | bool 成功返回 true ，失败返回 false | 初始化 几何椭圆 对象 示例：请参考 GeoArc 类的 Set 方法示例代码 | center ：圆心 ra ：长轴 rb ：短轴 ang ：角度 |
| SetCenter( Dot newVal ) | 无 | 设置圆心坐标 | newVal ：圆心坐标 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 求简化操作 | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的的对称差，该方法只适用于 GeoPolygon 、 GeoPolygons 等类 （对称差：不属于 A 几何和 B 几何相交的区域以外的区域，即剔除相交的区后的区域） | geom ：目标几何对象 ( 单线、多线 ) |
| ToGeoJSON() | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
| TwoSidesLinBuffer( double leftDist, double rightDist, int endCapStyle ) | IGeometry 成功返回几何多边形对象（ GeoPolygon ），失败返回空 | 双边缓冲 | leftDist ：左边半径 rightDist ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的并集 | geom ：目标几何对象 ( 单线、多线 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 | geom ：目标几何对象 ( 单线、单区 ) |

## GeoLines类

- Kind: `class`
- API name: `GeoLines`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-GeoLines%E7%B1%BB.htm
- Content checksum: `365f121772bd60aaa6627f92305376ee19f6349ee1bbc4c753934eb4f639ed65`

## GeoLines 类

几何多线对象（请参考 GeoArc 类的相关方法说明及示例）

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public GeoLines();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，返回线数 |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Item(int index) | IGeoLine | 只读，获取指定下标的线对象 |
| Length | int | 只读，返回数据长度 |
| Type | GeometryType | 只读，返回几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append( IGeoLine line ) | int 成功返回线序号，失败返回空 | 添加线 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例 | line ：几何线对象 |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空，可根据几何类型强转为相应的几何对象 | 获取几何的边界信息 说明：多线求边界的结果为多点，结果为构成多线的每条单线的首尾结点构成的多点。 | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 根据左右缓冲半径，计算缓冲区，可设置结果几何的边角类型 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 |
| CalLength( SRefData srsdate ) | double 成功返回线的长度 | 重载 . 根据空间参考系信息，计算线的实际长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | srsdate ：空间参考系对象 |
| CalLength( ) | double 成功返回线的平面长度 | 重载 . 计算线的平面长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | 无 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系 示例：请参考 GeoArc 类的 Contains(IGeometry,Double) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断 ( 不支持，暂未实现 GeoLines 的此方法 ) 示例：请参考 GeoArc 类的 Contains(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算几何对象的凸闭包 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) |
| Delete( int index ) | bool 成功返回 true ，失败返回 false | 删除线 | index ：序号 |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的差集 示例：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 ( 不支持，暂未实现 GeoLines 的此方法 ) 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| DisperseToDots( double dStep ) | bool 成功返回 true ，失败返回 false | 根据步长，离散化几何线对象 | dStep ：步长 |
| Dispose() | 无 | 销毁对象 | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值，失败返回空 | 计算两个几何对象间的距离 示例：请参考 GeoArc 类的 Distance 方法示例 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 ( 不支持，暂未实现 GeoLines 的此方法 ) | geom ：目标几何对象 |
| GetLineType( int index ) | GeometryType 成功则返回几何类型，失败返回空 | 取指定下标线对象类型 | index ：序号 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 示例：请参考 GeoArc 类的 Intersection 方法示例代码 | geom ：目标几何对象 ( 单线、多线 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 ( 不支持，暂未实现 GeoLines 的此方法 ) | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| LoadWKB( byte[] b ) | bool 成功返回 true ，失败返回 false | 用 WKB 二进制字节流初始化 | b ：二进制字节流数组 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 几何镜像操作 示例：请参考 GeoArc 类的 Mirror 方法示例代码 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何偏移操作（该偏移的参考坐标系是设备坐标系，即客户区左下角为原点， X 轴正方向朝右， Y 轴正方向朝上。若偏移参数 offsetx 取正值 5 ，则表示向 X 正向平移 5 个像素。） 示例：请参考 GeoArc 类下的 Offset 方法示例代码 | offsetx ： X 方向偏移量，单位像素 offsety ： Y 方向偏移量，单位像素 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），判断在一定容差范围内两几何对象是否覆盖，该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断 ( 不支持，暂未实现 GeoLines 的此方法 ) | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何缩放操作 示例：请参考 GeoVarLine 类的 Resize 方法示例代码 | rc ：缩放范围，单位像素（ rc 即是将该几何对象放大或缩小到该矩形范围） |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何旋转操作 ( 目前仅支持二维多线 ) 示例：请参考 GeoArc 类的 Rotate 方法示例代码 | dot ：旋转中心点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| SaveWKB() | Byte[] 成功则返回 WKB 二进制字节流数组，失败则返回空 | 保存为 WKB 二进制字节流 | 无 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 求简化操作 | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的的对称差，该方法只适用于 GeoPolygon 、 GeoPolygons 等类 （对称差：不属于 A 几何和 B 几何相交的区域以外的区域，即剔除相交的区后的区域） | geom ：目标几何对象 ( 单线、多线 ) |
| ToGeoJSON() | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 ( 不支持，暂未实现 GeoLines 的此方法 ) | geom ：目标几何对象 ( 单点、单线、单区 ) |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
| TwoSidesLinBuffer( double leftDist, double rightDist, int endCapStyle ) | IGeometry 成功返回几何多边形对象（ GeoPolygon ），失败返回空 | 双边缓冲 | leftDist ：左边半径 rightDist ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的并集 | geom ：目标几何对象 ( 单线、多线 ) |
| Update( int index, IGeoLine line ) | bool 成功返回 true ，失败返回 false | 更新线 | index ：序号 line ：几何线对象 |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 ( 不支持，暂未实现 GeoLines 的此方法 ) | geom ：目标几何对象 |

## GeoPoints类

- Kind: `class`
- API name: `GeoPoints`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-GeoPoints%E7%B1%BB.htm
- Content checksum: `f0fe9d5721698f32901db1c3b3aa4a90f095d2772c7cc679b6ff652bd69d4f7e`

## GeoPoints 类

几何多点对象（请参考 GeoArc 类的相关方法说明及示例）

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public GeoPoints();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，返回点数 |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Type | GeometryType | 只读，返回几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append ( Dot3D dot ) | int 成功返回点序号，失败返回空 | 添加点 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例 | dot ：三维点对象 |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空，可根据几何类型强转为相应的几何对象 | 获取几何的边界信息（无意义） | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 根据左右缓冲半径，计算缓冲区，可设置结果几何的边角类型 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系 示例：请参考 GeoArc 类的 Contains(IGeometry,Double) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断 ( 无意义 ) | geom ：目标几何对象 ( 单点、单线 ) |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算几何对象的凸闭包，主要用于构建三角网 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断（无意义） | geom ：目标几何对象 |
| Delete( int index ) | bool 成功返回 true ，失败返回 false | 删除点 | index ：点序号 |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的差集，不支持 IGeoLine 类型间， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 ( 不支持，暂未实现 GeoPoints 的此方法 ) | geom ：目标几何对象 ( 单点、单线、单区 ) |
| Dispose() | 无 | 销毁对象 | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值，失败返回空 | 计算两个几何对象间的距离 示例：请参考 GeoArc 类的 Distance 方法示例 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 ( 不支持，暂未实现 GeoPoints 的此方法 ) | geom ：目标几何对象 |
| GetDots() | Dots3D 成功返回三维点对象，失败返回空 | 获取坐标点集 | 无 |
| GetItem( int index ) | Dots3D 成功返回三维点对象，失败返回空 | 获取对应序号的三维点对象 | index ：点序号 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 示例：请参考 GeoArc 类的 Intersection 方法示例代码 | geom ：目标几何对象 ( 单点、多点 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 ( 无意义 ) | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| LoadWKB( byte[] b ) | bool 成功返回 true ，失败返回 false | 用 WKB 二进制字节流初始化 | b ：二进制字节流数组 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 几何镜像操作 示例：请参考 GeoPoint 类的 Mirror 方法示例代码 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何偏移操作（该偏移的参考坐标系是设备坐标系，即客户区左下角为原点， X 轴正方向朝右， Y 轴正方向朝上。若偏移参数 offsetx 取正值 5 ，则表示向 X 正向平移 5 个像素。） 示例：请参考 GeoPoint 类的 Offset 方法示例代码 | offsetx ： X 方向偏移量，单位像素 offsety ： Y 方向偏移量，单位像素 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），判断在一定容差范围内两几何对象是否覆盖，该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断 ( 无意义 ) | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何缩放操作 示例：请参考 GeoVarLine 类的 Resize 方法示例代码 | rc ：缩放范围，单位像素（ rc 即是将该几何对象放大或缩小到该矩形范围） |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何旋转操作 示例：请参考 GeoArc 类的 Rotate 方法示例代码 | dot ：旋转中心点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| SaveWKB() | Byte[] 成功则返回 WKB 二进制字节流数组，失败则返回空 | 保存为 WKB 二进制字节流 | 无 |
| SetDots( Dots3D dots ) | 无 | 设置坐标点集 | dots ：三维点坐标 |
| SetItem( int index, Dot3D dot ) | 无 | 设置点子集 | index ：点序号 dot ：三维点 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 求简化操作 | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的的对称差，该方法只适用于 GeoPolygon 、 GeoPolygons 等类 （对称差：不属于 A 几何和 B 几何相交的区域以外的区域，即剔除相交的区后的区域） | geom ：目标几何对象 ( 单点、多点 ) |
| ToGeoJSON() | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 ( 不支持，暂未实现 GeoPoints 的此方法 ) | geom ：目标几何对象 |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
| TwoSidesLinBuffer( double leftDist, double rightDist, int endCapStyle ) | IGeometry 成功返回几何多边形对象（ GeoPolygon ），失败返回空 | 双边缓冲（无意义） | leftDist ：左边半径 rightDist ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的并集 | geom ：目标几何对象 ( 单点、多点 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 ( 不支持，暂未实现 GeoPoints 的此方法 ) | geom ：目标几何对象 |

### 示例

#### Append 方法

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; private void 树木 ToolStripMenuItem_Click( object sender, EventArgs e) { Server svr = new Server(); svr.Connect( "mapgislocal" , "" , "" ); DataBase db = svr.OpenGDB( " 三维测试 " ); // 创建点简单要素类 SFeatureCls fcls3D = new SFeatureCls(db); fcls3D.Create( "TreeModel017" , GeomType.Pnt, 0, 0, null ); #region 添加一个树 // 设置点图形信息对象 PntInfo3D pnt3DInfo = new PntInfo3D(); pnt3DInfo.LibID = 0; pnt3DInfo.SymID = 10000017; pnt3DInfo.TransparentColor = 255; pnt3DInfo.ScaleX = 60; pnt3DInfo.ScaleY = 60; pnt3DInfo.ScaleZ = 60; int color = 6; long lrtn = 0; for ( int y = 50; y < 1000; y += 50) { // 判断条件 --- 不能栽在路中间 if (y > 390 && y < 610) { continue ; } // 定义 2 维的点图形信息对象，将 3 维点图形信息指针赋值给 2 维 pnt3DInfo.FillColor = color++; PntInfo pntInfo = new PntInfo(pnt3DInfo.Handle); // 设置左边树的位置 GeoPoints leftPoints = new GeoPoints(); Dot3D leftDot = new Dot3D(380, y, 20); leftPoints.Append(leftDot); // 添加左边树模型 lrtn = fcls3D.Append(leftPoints, null , pntInfo); // 设置右边树的位置 GeoPoints rightPoints = new GeoPoints(); Dot3D rightDot = new Dot3D(620, y, 20); rightPoints.Append(rightDot); // 添加右边树模型 lrtn = fcls3D.Append(rightPoints, null , pntInfo); } if (lrtn > 0) { MessageBox.Show( " 创建树木成功 " ); ShowLayer(fcls3D, this .sceneCtrl); } else { MessageBox.Show( " 创建树木失败 " ); } #endregion } |  |

备注： 此处代码介绍了 GeoPoints 的 Append 方法的使用，完整示例参考 LandScapModel.

## GeoPoint类

- Kind: `class`
- API name: `GeoPoint`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-GeoPoint%E7%B1%BB.htm
- Content checksum: `d901a7956dbb7cb46d6869d880a36553267736b8bf2ed57c1b0cb0a930c9197b`

## GeoPoint 类

几何点对象（请参考 GeoArc 类的相关方法说明及示例）

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public GeoPoint();

构造函数： public GeoPoint(Dot3D dot);

| 参数 | 描述 |
| --- | --- |
| dot | 三维点对象 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Type | GeometryType | 只读，返回几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空，可根据几何类型强转为相应的几何对象 | 获取几何的边界信息（无意义） | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 根据左右缓冲半径，计算缓冲区，可设置结果几何的边角类型 | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) | lDis ：左边半径 rDis ：右边半径 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系，不支持 GeoPoint 类型间的判断 示例：请参考 GeoArc 类的 Contains(IGeometry,Double) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断 ( 无意义 ) 示例：请参考 GeoArc 类的 Contains(IGeometry) 方法示例代码 | geom ：目标几何对象 |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算几何对象的凸闭包，主要用于构建三角网 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，不支持 IGeoLine 类型， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的差集，不支持 IGeoLine 类型间， GeoPoint 、 GeoAnno 等类型的判断 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 ( 不支持，暂未实现 GeoLines 的此方法 ) 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| Dispose() | 无 | 销毁对象 | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值，失败返回空 | 计算两个几何对象间的距离 示例：请参考 GeoArc 类的 Distance 方法示例 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 | geom ：目标几何对象（单点） |
| Get() | Dot3D 成功返回三维点对象，失败返回空 | 获取点坐标 示例：请参考 GeoPoint 类的 Mirror 方法示例代码 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 示例：请参考 GeoArc 类的 Intersection 方法示例代码 | geom ：目标几何对象 ( 单点、多点 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断（无意义） | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| LoadWKB( byte[] b ) | bool 成功返回 true ，失败返回 false | 用 WKB 二进制字节流初始化 | b ：二进制字节流数组 |
| Mirror ( Dot dot1, Dot dot2 ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 几何镜像操作 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset ( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何偏移操作（该偏移的参考坐标系是设备坐标系，即客户区左下角为原点， X 轴正方向朝右， Y 轴正方向朝上。若偏移参数 offsetx 取正值 5 ，则表示向 X 正向平移 5 个像素。） | offsetx ： X 方向偏移量，单位像素 offsety ： Y 方向偏移量，单位像素 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），判断在一定容差范围内两几何对象是否覆盖，该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断 ( 无意义 ) | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何缩放操作 示例：请参考 GeoVarLine 类的 Resize 方法示例代码 | rc ：缩放范围，单位像素（ rc 即是将该几何对象放大或缩小到该矩形范围） |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何旋转操作 示例：请参考 GeoArc 类的 Rotate 方法示例代码 | dot ：旋转中心点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| SaveWKB() | Byte[] 成功则返回 WKB 二进制字节流数组，失败则返回空 | 保存为 WKB 二进制字节流 | 无 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 求简化操作 | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的的对称差，该方法只适用于 GeoPolygon 、 GeoPolygons 等类 （对称差：不属于 A 几何和 B 几何相交的区域以外的区域，即剔除相交的区后的区域） | geom ：目标几何对象 ( 单点、多点 ) |
| ToGeoJSON() | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 ( 不支持，暂未实现 GeoLines 的此方法 ) | geom ：目标几何对象 ( 单线、单区 ) |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
| TwoSidesLinBuffer( double leftDist, double rightDist, int endCapStyle ) | IGeometry 成功返回几何多边形对象（ GeoPolygon ），失败返回空 | 双边缓冲（无意义） | leftDist ：左边半径 rightDist ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的并集 | geom ：目标几何对象 ( 单点、多点 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 | geom ：目标几何对象（单线、单区） |

### 示例

#### Mirror 方法示例

示例说明：构造 A 点对象，基于某一线段镜像，得到镜像后的新 B 点对象。

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; GeoPoint pointA = new GeoPoint( new Dot3D(150,150,0)); // 构造 A 点对象 GeoPoint pointB = null ; pointB = (GeoPoint)pointA.Mirror( new Dot(100, 100), new Dot(200, 100)); // 镜像点 Dot3D dot3d = pointB.Get(); // 获取点坐标 // 绘制 A 点对象 disp.Begin(); disp.SetBrush(6,0,0,0,0); disp.Point( new Dot(150,150),2,6); disp.End(); // 绘制镜像结果点 B 对象 disp.Begin(); disp.SetBrush(6, 0, 0, 0, 0); disp.Point( new Dot(dot3d.X, dot3d.Y), 2, 6); disp.End(); |  |

#### Offset 方法示例

示例说明：构造点 A ，像 X 和 Y 各偏移 50 像素，得到点 B 。

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; GeoPoint pointA = new GeoPoint( new Dot3D(150, 150, 0)); GeoPoint pointB = null ; pointB = (GeoPoint)pointA.Offset(50,50); // 点偏移 Dot3D dot3d = pointB.Get(); // 绘制 A 点对象 disp.Begin(); disp.SetBrush(6, 0, 0, 0, 0); disp.Point( new Dot(150, 150), 2, 6); disp.End(); // 绘制镜像结果点 B 对象 disp.Begin(); disp.SetBrush(6, 0, 0, 0, 0); disp.Point( new Dot(dot3d.X, dot3d.Y), 2, 6); disp.End(); |  |

## GeoPolygons类

- Kind: `class`
- API name: `GeoPolygons`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-GeoPolygons%E7%B1%BB.htm
- Content checksum: `534c7157a7d07802ac17480537430de89701dc9f387a040d2df7d7b3520cde43`

## GeoPolygons 类

几何多多边形对象（请参考 GeoArc 类的相关方法说明及示例）

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public GeoPolygons();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，返回多边形个数 |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| this(int index) | GeoPolygon | 只读，根据下标取多边形对象 |
| Length | int | 只读，返回数据长度 |
| Type | GeometryType | 只读，返回几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append( GeoPolygon poly ) | int 成功返回序号，失败返回空 | 添加多边形 示例：请参考 GeoPolygon 类的 Intersection 方法示例代码 | poly ：几何多边形对象 |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空，可根据几何类型强转为相应的几何对象 | 获取几何的边界 说明：区求边界的结果为线，返回结果为多线 GeoLines 的情况只有两种，一是区是 GeoPolygons 类型 ( 此处可能是单区 ) ，二是区是带洞区 | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 根据左右缓冲半径，计算缓冲区，可设置结果几何的边角类型 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系 示例：请参考 GeoArc 类的 Contains(IGeometry,Double) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断 ( 不支持，暂未实现 GeoPolygons 的此方法 ) | geom ：目标几何对象 ( 单点、单线 ) |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算几何对象的凸闭包 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断 ( 不支持，暂未实现 GeoPolygons 的此方法 ) | geom ：目标几何对象 |
| Delete( int index ) | bool 成功返回 true ，失败返回 false | 删除多边形 | index ：序号 |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的差集，不支持 IGeoLine 类型间， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoPolygon 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 ( 不支持，暂未实现 GeoPolygons 的此方法 ) | geom ：目标几何对象 |
| Dispose() | 无 | 销毁对象 | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值，失败返回空 | 计算两个几何对象间的距离 示例：请参考 GeoArc 类的 Distance 方法示例 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 ( 不支持，暂未实现 GeoPolygons 的此方法 ) | geom ：目标几何对象 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 示例：请参考 GeoPolygon 类的 Intersection 方法示例代码 | geom ：目标几何对象 ( 单区、多区 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 ( 不支持，暂未实现 GeoPolygons 的此方法 ) | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 示例：请参考 GeoPolygon 类的 IsInRect 方法示例代码 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 示例：请参考 GeoPolygon 类的 IsInRect 方法示例代码 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| LoadWKB( byte[] b ) | bool 成功返回 true ，失败返回 false | 用 WKB 二进制字节流初始化 | b ：二进制字节流数组 |
| Merge() | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 合并 说明： （ 1 ）原则上该函数用来处理没有拓扑错误的相邻区的合并操作，结果合并成一个区。 （ 2 ）对于重叠区 ( 拓扑非法 ) 的合并操作也是支持的，但不建议使用。 （ 3 ）举例说明：情况一：当前多边形有 4 个子多边形，其中 1 号和 2 号相邻 ( 第一组 ) ， 3 号和 4 号相邻 ( 第二组 ) ，但这两组之间相离。那么 1 号和 2 号融合成一个区， 3 号和 4 号融合成一个区。在结果中存的就是融合后新生成的这两个区。情况二：传入 4 个区，其中 1 号和 2 号相邻， 2 号和 3 号相邻， 3 号和 4 号相邻，及这四个区连成一片，那么进行合并操作后，这四个区就融合成一个区，在结果中存的就是融合后新生成的这个区。 （ 4 ）不支持容差。 | 无 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 几何镜像操作 示例：请参考 GeoPolygon 类的 Mirror 方法示例代码 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何偏移操作（该偏移的参考坐标系是设备坐标系，即客户区左下角为原点， X 轴正方向朝右， Y 轴正方向朝上。若偏移参数 offsetx 取正值 5 ，则表示向 X 正向平移 5 个像素。） 示例：请参考 GeoArc 类下的 Offset 方法示例代码 | offsetx ： X 方向偏移量，单位像素 offsety ： Y 方向偏移量，单位像素 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），判断在一定容差范围内两几何对象是否覆盖，该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 示例：请参考 GeoPolygon 类的 Overlaps(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断 ( 不支持，暂未实现 GeoPolygons 的此方法 ) | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何缩放操作 示例：请参考 GeoVarLine 类的 Resize 方法示例代码 | rc ：缩放范围，单位像素（ rc 即是将该几何对象放大或缩小到该矩形范围） |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何旋转操作 ( 目前仅支持二维多区 ) 示例：请参考 GeoPolygon 类的 Rotate 方法示例代码 | dot ：旋转中心点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| SaveWKB() | Byte[] 成功则返回 WKB 二进制字节流数组，失败则返回空 | 保存为 WKB 二进制字节流 | 无 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 求简化操作 | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的的对称差，该方法只适用于 GeoPolygon 、 GeoPolygons 等类 （对称差：不属于 A 几何和 B 几何相交的区域以外的区域，即剔除相交的区后的区域） | geom ：目标几何对象 ( 单区、多区 ) |
| ToGeoJSON() | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 示例：请参考 GeoPolygon 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 ( 不支持，暂未实现 GeoPolygons 的此方法 ) | geom ：目标几何对象 |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
| TwoSidesLinBuffer( double leftDist, double rightDist, int endCapStyle ) | IGeometry 成功返回几何多边形对象（ GeoPolygon ），失败返回空 | 双边缓冲（无意义） | leftDist ：左边半径 rightDist ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的并集 | geom ：目标几何对象 ( 单区、多区 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 ( 不支持，暂未实现 GeoPolygons 的此方法 ) | geom ：目标几何对象 |

## GeoPolygon类

- Kind: `class`
- API name: `GeoPolygon`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-GeoPolygon%E7%B1%BB.htm
- Content checksum: `b063390022526b6847569401696f042e9ef6d52a5edf1b033174cc71f4ee54ce`

## GeoPolygon 类

几何多边形对象（请参考 GeoArc 类的相关方法说明及示例）

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public GeoPolygon();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CircleNum | int | 只读，返回圈数 |
| Dimension | GeometryDimension | 只读，维数 |
| Dots | Dots3D [] | 可读写，获取 / 设置坐标点集 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Type | GeometryType | 只读，返回几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append( GeoLines lines ) | int 成功返回序号，失败返回空 | 添加线 示例：请参考 GeoPolygon 类的 Intersection 方法示例代码 | lines ：几何多线对象 ( 一个 lines 是一个封闭的线圈，若构造带洞区，需 Append 多次 ) |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空，可根据几何类型强转为相应的几何对象 | 获取几何的边界 说明：区求边界的结果为线，返回结果为多线 GeoLines 的情况只有两种，一是区是 GeoPolygons 类型 ( 此处可能是单区 ) ，二是区是带洞区 | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 根据左右缓冲半径，计算缓冲区，可设置结果几何的边角类型 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 |
| CaculateLabel() | Dot 成功返回二维点，失败返回空 | 计算标签坐标 | 无 |
| CalArea ( SRefData sRef ) | double 成功则返回面积，失败则返回空 | 重载 . 根据空间参考信息，计算实地面积 | sRef ：几何 ( 即源数据 ) 空间参考系对象 |
| CalArea() | double 成功则返回面积，失败则返回空 | 重载 . 计算面积 | 无 |
| CalPerimeter( SRefData sRef ) | double 成功则返回周长，失败则返回空 | 重载 . 根据空间参考信息，计算实地周长 | sRef ：空间参考系对象 |
| CalPerimeter() | double 成功则返回周长，失败则返回空 | 重载 . 计算周长 | 无 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系 示例：请参考 GeoArc 类的 Contains(IGeometry,Double) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) tolerance ：容差半径 |
| Contains ( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断 | geom ：目标几何对象 ( 单点、单线 ) |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算几何对象的凸闭包，主要用于构建三角网 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象（二者之间的位置穿过关系是相互的，即 A 穿过 B ，则 B 穿过 A ） 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断（二者之间的位置穿过关系是相互的，即 A 穿过 B ，则 B 穿过 A ） 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象（单区） |
| Delete( int index ) | bool 成功返回 true ，失败返回 false | 删除线 | index ：线序号 |
| Difference ( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的差集，不支持 IGeoLine 类型间， GeoPoint 、 GeoAnno 等类型的判断 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| Dispose() | 无 | 销毁对象 | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值，失败返回空 | 计算两个几何对象间的距离 示例：请参考 GeoArc 类的 Distance 方法示例 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 说明：判断区 - 区时，只需两者边界完全重合就返回 true | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 说明：判断区 - 区时，只需两者边界完全重合就返回 true | geom ：目标几何对象 |
| Get( int index ) | GeoLines 成功则返回几何多线对象，失败则返回空 | 获取多线 示例：请参考 GeoPolygon 类的 Intersection 方法示例代码 | index ：序号 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection ( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 | geom ：目标几何对象 ( 单区、多区 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 |
| IsInRect ( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 示例：请参考 GeoPolygon 类的 IsInRect 方法示例代码 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| LoadWKB( byte[] b ) | bool 成功返回 true ，失败返回 false | 用 WKB 二进制字节流初始化 | b ：二进制字节流数组 |
| Mirror ( Dot dot1, Dot dot2 ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 几何镜像操作 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何偏移操作（该偏移的参考坐标系是设备坐标系，即客户区左下角为原点， X 轴正方向朝右， Y 轴正方向朝上。若偏移参数 offsetx 取正值 5 ，则表示向 X 正向平移 5 个像素。） 示例：请参考 GeoArc 类下的 Offset 方法示例代码 | offsetx ： X 方向偏移量，单位像素 offsety ： Y 方向偏移量，单位像素 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），判断在一定容差范围内两几何对象是否覆盖，该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 示例：请参考 GeoPolygon 类的 Overlaps(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps ( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间） | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何缩放操作 示例：请参考 GeoVarLine 类的 Resize 方法示例代码 | rc ：缩放范围，单位像素（ rc 即是将该几何对象放大或缩小到该矩形范围） |
| Rotate ( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何旋转操作（目前仅支持二维区） | dot ：旋转中心点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| SaveWKB() | Byte[] 成功则返回 WKB 二进制字节流数组，失败则返回空 | 保存为 WKB 二进制字节流 | 无 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 求简化操作 | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的的对称差，该方法只适用于 GeoPolygon 、 GeoPolygons 等类 （对称差：不属于 A 几何和 B 几何相交的区域以外的区域，即剔除相交的区后的区域） | geom ：目标几何对象 ( 单区、多区 ) |
| ToGeoJSON() | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 示例：请参考 GeoPolygon 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches ( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 | geom ：目标几何对象（单点、单线、单区） |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
| TwoSidesLinBuffer( double leftDist, double rightDist, int endCapStyle ) | IGeometry 成功返回几何多边形对象（ GeoPolygon ），失败返回空 | 双边缓冲（无意义） | leftDist ：左边半径 rightDist ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的并集 | geom ：目标几何对象 ( 单区、多区 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 ( 不支持，暂未实现 GeoPoints 的此方法 ) | geom ：目标几何对象（单区） |

### 示例

#### CalArea(SRefData) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects; using MapGIS.GeoObjects.Geometry; // 实例化简单要素类 SFeatureCls sfcls = new SFeatureCls(); // 根据简单要素类 URL 打开要素类 if (sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /sfcls/ 省级行政区 " )) { // 获取要素类中 OID 为 1 的几何要素 GeoPolygon polygon = sfcls.GetGeometry(1) as GeoPolygon; // 获取要素类的空间参考系 ID int SRID = sfcls.SrID; // 打开数据库 DataBase DB = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (DB != null ) { // 获取数据库中空间参考系管理对象 SpatialRefMng srefMng = new SpatialRefMng(DB); // 根据空间参考系 ID 获取空间参考系对象 SRefData srefdate = srefMng.Get(SRID); // 计算实地面积 double area = polygon.CalArea(srefdate); MessageBox.Show( "OID 为 1 的要素实地面积为 " + area.ToString()+ " 平方米 " ); // 关闭数据库 DB.Close(); } // 关闭要素类 sfcls.Close(); } else { MessageBox.Show( " 要素类打开失败！ " ); } |  |

#### Contains(IGeometry) 方法示例

示例功能：两个同心圆 A 和 B （均由 GeoArc 构成）， A 的半径大于 B ，判断 A 是否包含 B 。

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; // 构造 A 圆 GeoArc arcA = new GeoArc(); // 初始化弧段对象 arcA.Set( new Dot(150, 150), 100, 0, 360); // 离散化 arcA.DisperseToDots(2); GeoPolygon polygonA = new GeoPolygon(); GeoLines linesA = new GeoLines(); linesA.Append(arcA); polygonA.Append(linesA); // 构建 B 圆 GeoArc arcB = new GeoArc(); // 初始化弧段对象 arcB.Set( new Dot(150, 150), 50, 0, 360); // 离散化 arcB.DisperseToDots(2); GeoPolygon polygonB = new GeoPolygon(); GeoLines linesB = new GeoLines(); linesB.Append(arcB); polygonB.Append(linesB); // 为便于直观，特绘制二圆 // 绘制 A 圆 disp.Begin(); disp.SetBrush(6, 0, 0, 0, 0); disp.MoveTo( new Dot(150, 150)); disp.PolyGon(polygonA); disp.End(); // 绘制 B 圆 disp.Begin(); disp.SetBrush(3, 0, 0, 0, 0); disp.MoveTo( new Dot(150, 150)); disp.PolyGon(polygonB); disp.End(); // 验证 A 圆是否包含 B 圆 —— 此处应包含 // 而反之则不存在包含关系 bool ctns = polygonA.Contains(polygonB); MessageBox.Show(ctns.ToString()); |  |

#### Difference 方法示例

示例说明：多边形 A 减多边形 B 得到多边形 C

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; // 构造 A 圆 GeoArc arcA = new GeoArc(); // 初始化弧段对象 arcA.Set( new Dot(150, 150), 100, 0, 360); // 离散化 arcA.DisperseToDots(2); GeoPolygon polygonA = new GeoPolygon(); GeoLines linesA = new GeoLines(); linesA.Append(arcA); polygonA.Append(linesA); // 构建 B 圆 GeoArc arcB = new GeoArc(); // 初始化弧段对象 arcB.Set( new Dot(100, 100), 100, 0, 360); // 离散化 arcB.DisperseToDots(2); GeoPolygon polygonB = new GeoPolygon(); GeoLines linesB = new GeoLines(); linesB.Append(arcB); polygonB.Append(linesB); // 为便于直观，特绘制二圆 // 绘制 A 圆 disp.Begin(); disp.SetBrush(6, 0, 0, 0, 0); disp.MoveTo( new Dot(150, 150)); disp.PolyGon(polygonA); disp.End(); // 绘制 B 圆 disp.Begin(); disp.SetBrush(3, 0, 0, 0, 0); disp.MoveTo( new Dot(100, 100)); disp.PolyGon(polygonB); disp.End(); // 差集 GeoPolygon polygonC = (GeoPolygon)polygonA.Difference(polygonB); |  |

备注： 当前对象减参数 geom 得到差集。

#### Intersection 方法示例

示例说明：多边形 A 与多边形 B 相交区域为多边形 C

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; // 构造 A 圆 GeoArc arcA = new GeoArc(); // 初始化弧段对象 arcA.Set( new Dot(150, 150), 100, 0, 360); // 离散化 arcA.DisperseToDots(2); GeoPolygon polygonA = new GeoPolygon(); GeoLines linesA = new GeoLines(); linesA.Append(arcA); polygonA.Append(linesA); // 构建 B 圆 GeoArc arcB = new GeoArc(); // 初始化弧段对象 arcB.Set( new Dot(100, 100), 100, 0, 360); // 离散化 arcB.DisperseToDots(2); GeoPolygon polygonB = new GeoPolygon(); GeoLines linesB = new GeoLines(); linesB.Append(arcB); polygonB.Append(linesB); // 为便于直观，特绘制二圆 // 绘制 A 圆 disp.Begin(); disp.SetBrush(6, 0, 0, 0, 0); disp.MoveTo( new Dot(150, 150)); disp.PolyGon(polygonA); disp.End(); // 绘制 B 圆 disp.Begin(); disp.SetBrush(3, 0, 0, 0, 0); disp.MoveTo( new Dot(100, 100)); disp.PolyGon(polygonB); disp.End(); GeoPolygon polygonC = (GeoPolygon)polygonA.Intersection(polygonB); // 交集 // 获取多边形边线 GeoLines lines = (GeoLines)polygonC.Get(0); // 绘制边线 disp.Begin(); disp.PolyPolyLine(lines); disp.End(); // 绘制 C 圆 disp.Begin(); disp.SetBrush(9, 0, 0, 0, 0); disp.PolyGon(polygonC); disp.End(); |  |

备注： 交集为两多边形相交区域。

#### IsInRect 方法示例

示例说明：判断多边形 A 是否在矩形范围内

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; // 构造 A 圆 GeoArc arcA = new GeoArc(); // 矩形 Rect rect = new Rect(30, 30, 280, 280); // 初始化弧段对象 arcA.Set( new Dot(150, 150), 100, 0, 360); // 离散化 arcA.DisperseToDots(2); GeoPolygon polygonA = new GeoPolygon(); GeoLines linesA = new GeoLines(); linesA.Append(arcA); polygonA.Append(linesA); // 为便于直观，绘制 A 圆 disp.Begin(); disp.SetBrush(6, 0, 0, 0, 0); disp.MoveTo( new Dot(150, 150)); disp.PolyGon(polygonA); disp.End(); // 绘制矩形 disp.Begin(); disp.Rect(rect); disp.End(); // 是否在矩形范围判断 bool flag = polygonA.IsInRect(rect, null ); MessageBox.Show(flag.ToString()); |  |

#### Mirror 方法示例

示例说明：多边形 A ，基于标准线段镜像，得到多边形 B

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; // 构造 A 圆 GeoArc arcA = new GeoArc(); // 初始化弧段对象 arcA.Set( new Dot(150, 150), 50, 0, 360); // 离散化 arcA.DisperseToDots(2); GeoPolygon polygonA = new GeoPolygon(); GeoLines linesA = new GeoLines(); linesA.Append(arcA); polygonA.Append(linesA); // 为便于直观，特绘制二圆 // 绘制 A 圆 disp.Begin(); disp.SetBrush(6, 0, 0, 0, 0); disp.MoveTo( new Dot(150, 150)); disp.PolyGon(polygonA); disp.End(); // 起点 Dot dot1 = new Dot(220,50); // 终点 Dot dot2 = new Dot(220,250); disp.Begin(); disp.MoveTo(dot1); disp.LineTo(dot2); disp.End(); GeoPolygon polygonB = (GeoPolygon)polygonA.Mirror(dot1, dot2); // 镜像 // 绘制 B 圆 disp.Begin(); disp.SetBrush(5, 0, 0, 0, 0); disp.PolyGon(polygonB); disp.End(); |  |

#### Overlaps(IGeometry) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; // 构造 A 圆 GeoArc arcA = new GeoArc(); // 初始化弧段对象 arcA.Set( new Dot(150, 150), 100, 0, 360); // 离散化 arcA.DisperseToDots(2); GeoPolygon polygonA = new GeoPolygon(); GeoLines linesA = new GeoLines(); linesA.Append(arcA); polygonA.Append(linesA); // 构建 B 圆 GeoArc arcB = new GeoArc(); // 初始化弧段对象 arcB.Set( new Dot(100, 100), 100, 0, 360); // 离散化 arcB.DisperseToDots(2); GeoPolygon polygonB = new GeoPolygon(); GeoLines linesB = new GeoLines(); linesB.Append(arcB); polygonB.Append(linesB); // 为便于直观，特绘制二圆 // 绘制 A 圆 disp.Begin(); disp.SetBrush(6, 0, 0, 0, 0); disp.MoveTo( new Dot(150, 150)); disp.PolyGon(polygonA); disp.End(); // 绘制 B 圆 disp.Begin(); disp.SetBrush(3, 0, 0, 0, 0); disp.MoveTo( new Dot(100, 100)); disp.PolyGon(polygonB); disp.End(); // 验证 A 圆是否覆盖 B 圆（相互的） bool ctns = polygonA.Overlaps(polygonB); MessageBox.Show(ctns.ToString()); |  |

备注： 如图 ， GeoPolygon 类型的 A 和 B ，二者之间的拓扑关系即是覆盖关系，这种关系是相互的。

#### Rotate 方法示例

示例说明：多边形 A ，基于一定的参照点，旋转得到多边形 B

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; Dot dot1 = new Dot(50,50); Dot dot2 = new Dot(150, 50); Dot dot3 = new Dot(150, 150); Dot dot4 = new Dot(50, 150); GeoVarLine line = new GeoVarLine(); line.Append(dot1); line.Append(dot2); line.Append(dot3); line.Append(dot4); line.Append(dot1); // 构造 A 多边形 GeoPolygon polygonA = new GeoPolygon(); GeoLines linesA = new GeoLines(); linesA.Append(line); polygonA.Append(linesA); // 绘制 disp.Begin(); disp.SetBrush(6, 0, 0, 0, 0); disp.PolyGon(polygonA); disp.End(); // 旋转 GeoPolygon polygonB = (GeoPolygon)polygonA.Rotate( new Dot(125, 125), 30); // 绘制 disp.Begin(); disp.SetBrush(5, 0, 0, 0, 0); disp.PolyGon(polygonB); disp.End(); |  |

备注： 请参考 GeoVarLine 、 GeoLines 等类相关说明。

#### Touches(IGeometry) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; GeoPolygon polygonA = new GeoPolygon(); GeoPolygon polygonB = new GeoPolygon(); GeoLines linesA = new GeoLines(); GeoLines linesB = new GeoLines(); GeoVarLine varLineA = new GeoVarLine(); GeoVarLine varLineB = new GeoVarLine(); // 构建两个多边形（三角形） // 构建多边形 A varLineA.Append( new Dot(50,50)); varLineA.Append( new Dot(150,50)); varLineA.Append( new Dot(100,100)); // 注意：加上第四个点，即加上第一个点，闭合 varLineA.Append( new Dot(50, 50)); linesA.Append(varLineA); polygonA.Append(linesA); // 构建多边形 B varLineB.Append( new Dot(150, 50)); varLineB.Append( new Dot(200, 50)); varLineB.Append( new Dot(175, 100)); varLineB.Append( new Dot(150, 50)); linesB.Append(varLineB); polygonB.Append(linesB); // 绘制 A disp.Begin(); disp.SetBrush(3, 0, 0, 0, 0); disp.PolyGon(polygonA); disp.End(); // 绘制 B disp.Begin(); disp.SetBrush(3, 0, 0, 0, 0); disp.PolyGon(polygonB); disp.End(); // 验证多边形 A 与 B 是否相接（事实应该相接） bool ctns = polygonA.Touches(polygonB); MessageBox.Show(ctns.ToString()); |  |

备注： 邻接 ， GeoPolygon 类型的 A 和 B ，二者之间的拓扑关系即是相邻接关系，这种关系是相互的。

## GeoRect1类

- Kind: `class`
- API name: `GeoRect1`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-GeoRect1%E7%B1%BB.htm
- Content checksum: `b70ed49777fbc0575463825626b1408ad3ca23dbe2861f79f978b07ce56a2bd1`

## GeoRect1 类

几何矩形对象，通过左下角点＋长度宽度＋角度方式来表示该矩形（请参考 GeoArc 类的相关方法说明及示例）

| 接口 | 描述 |
| --- | --- |
| IGeoLine | 继承接口 IGeometry, 几何线对象 |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public GeoRect1();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Angle | double | 可读写，角度 |
| Dimension | GeometryDimension | 只读，维数 |
| Height | double | 可读写，高度 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Type | GeometryType | 只读，返回几何对象类型 |
| Width | double | 可读写，宽度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空，可根据几何类型强转为相应的几何对象 | 获取几何的边界 说明：线求边界的结果为多点，是由线的首尾结点组成。若线的首尾点相同，则返回空 | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 根据左右缓冲半径，计算缓冲区，可设置结果几何的边角类型 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 |
| CalLength( SRefData srsdate ) | double 成功返回线长度，失败返回空 | 重载 . 根据空间参考信息，计算实地线长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | srsdate ：空间参考系对象 |
| CalLength() | double 成功返回线长度，失败返回空 | 重载 . 计算线长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | 无 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系 示例：请参考 GeoArc 类的 Contains(IGeometry,Double) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断 示例：请参考 GeoArc 类的 Contains(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算几何对象的凸闭包，主要用于构建三角网 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象。不支持 IGeoLine 类型间， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，不支持 IGeoLine 类型间， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象（单线、单区） |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的差集，不支持 IGeoLine 类型间， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| DisperseToDots( double dStep ) | bool 成功返回 true ，失败返回 false | 离散化几何线对象 | dStep ：步长 |
| Dispose() | 无 | 销毁对象 | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值，失败返回空 | 计算两个几何对象间的距离 示例：请参考 GeoArc 类的 Distance 方法示例 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象（单线） |
| Get2Dots() | Dots 成功返回二维点集对象，失败返回空 | 获取离散化后的二维点集 | 无 |
| Get3Dots() | Dot3D 成功返回三维点对象，失败返回空 | 获取离散化后的三维点集 | 无 |
| GetLBDot() | Dot 成功返回二维点对象，失败返回空 | 获取左下角坐标 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 示例：请参考 GeoArc 类的 Intersection 方法示例代码 | geom ：目标几何对象（单线、多线） |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| LoadWKB( byte[] b ) | bool 成功返回 true ，失败返回 false | 用 WKB 二进制字节流初始化 | b ：二进制字节流数组 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 几何镜像操作 示例：请参考 GeoArc 类的 Mirror 方法示例代码 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何偏移操作（该偏移的参考坐标系是设备坐标系，即客户区左下角为原点， X 轴正方向朝右， Y 轴正方向朝上。若偏移参数 offsetx 取正值 5 ，则表示向 X 正向平移 5 个像素。） 示例：请参考 GeoArc 类下的 Offset 方法示例代码 | offsetx ： X 方向偏移量，单位像素 offsety ： Y 方向偏移量，单位像素 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），判断在一定容差范围内两几何对象是否覆盖，该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间） | geom ：目标几何对象（单线） |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何缩放操作 示例：请参考 GeoVarLine 类的 Resize 方法示例代码 | rc ：缩放范围，单位像素（ rc 即是将该几何对象放大或缩小到该矩形范围） |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何旋转操作 示例：请参考 GeoArc 类的 Rotate 方法示例代码 | dot ：旋转中心点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| SaveWKB() | Byte[] 成功则返回 WKB 二进制字节流数组，失败则返回空 | 保存为 WKB 二进制字节流 | 无 |
| Set( Dot lbdot, double hei, double wid, double angle ) | bool 成功返回 true ，失败返回 false | 初始化几何矩形对象 | lbdot ：左下角坐标 hei ：高度 wid ：宽度 angle ：角度 |
| SetLBDot( Dot newVal ) | 无 | 设置左下角坐标 | newVal ：左下角坐标点 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 求简化操作 | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的的对称差 | geom ：目标几何对象 ( 单线、多线 ) |
| ToGeoJSON() | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象（单点、单线、单区） |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
| TwoSidesLinBuffer( double leftDist, double rightDist, int endCapStyle ) | IGeometry 成功返回几何多边形对象（ GeoPolygon ），失败返回空 | 双边缓冲 | leftDist ：左边半径 rightDist ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的并集 | geom ：目标几何对象 ( 单线、多线 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 | geom ：目标几何对象（单线、单区） |

## GeoRect类

- Kind: `class`
- API name: `GeoRect`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-GeoRect%E7%B1%BB.htm
- Content checksum: `09b6011ef0c31360465003d87a4c3cd0b3bf8fd272ec0dae8a58004a7f9a95ab`

## GeoRect 类

几何矩形对象，通过对角点 ( 左下和右上 ) ＋角度方式来表示该矩形（请参考 GeoArc 类的相关方法说明及示例）

| 接口 | 描述 |
| --- | --- |
| IGeoLine | 继承接口 IGeometry, 几何线对象 |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public GeoRect();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Angle | double | 可读写，角度 |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Type | GeometryType | 只读，返回几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空，可根据几何类型强转为相应的几何对象 | 获取几何的边界 说明：线求边界的结果为多点，是由线的首尾结点组成。若线的首尾点相同，则返回空 | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 根据左右缓冲半径，计算缓冲区，可设置结果几何的边角类型 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 |
| CalLength( SRefData srsdate ) | double 成功返回线长度，失败返回空 | 重载 . 根据空间参考信息，计算实地线长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | srsdate ：空间参考系对象 |
| CalLength() | double 成功返回线长度，失败返回空 | 重载 . 计算线长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | 无 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系 示例：请参考 GeoArc 类的 Contains(IGeometry,Double) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断 示例：请参考 GeoArc 类的 Contains(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算几何对象的凸闭包，主要用于构建三角网 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象。不支持 IGeoLine 类型间， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，不支持 IGeoLine 类型间， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象（单线、单区） |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的差集，不支持 IGeoLine 类型间， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| DisperseToDots( double dStep ) | bool 成功返回 true ，失败返回 false | 离散化几何线对象 | dStep ：步长 |
| Dispose() | 无 | 销毁对象 | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值，失败返回空 | 计算两个几何对象间的距离 示例：请参考 GeoArc 类的 Distance 方法示例 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象（单线） |
| Get2Dots() | Dots 成功返回二维点集对象，失败返回空 | 获取离散化后的二维点集 | 无 |
| Get3Dots() | Dot3D 成功返回三维点对象，失败返回空 | 获取离散化后的三维点集 | 无 |
| GetLBDot() | Dot 成功返回二维点对象，失败返回空 | 获取左下角坐标 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| GetRTDot() | Dot 成功返回二维点对象，失败返回空 | 获取右上角坐标 | 无 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 示例：请参考 GeoArc 类的 Intersection 方法示例代码 | geom ：目标几何对象（单线、多线） |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| LoadWKB( byte[] b ) | bool 成功返回 true ，失败返回 false | 用 WKB 二进制字节流初始化 | b ：二进制字节流数组 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 几何镜像操作 示例：请参考 GeoArc 类的 Mirror 方法示例代码 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何偏移操作（该偏移的参考坐标系是设备坐标系，即客户区左下角为原点， X 轴正方向朝右， Y 轴正方向朝上。若偏移参数 offsetx 取正值 5 ，则表示向 X 正向平移 5 个像素。） 示例：请参考 GeoArc 类下的 Offset 方法示例代码 | offsetx ： X 方向偏移量，单位像素 offsety ： Y 方向偏移量，单位像素 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），判断在一定容差范围内两几何对象是否覆盖，该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间） | geom ：目标几何对象（单线） |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何缩放操作 示例：请参考 GeoVarLine 类的 Resize 方法示例代码 | rc ：缩放范围，单位像素（ rc 即是将该几何对象放大或缩小到该矩形范围） |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何旋转操作 示例：请参考 GeoArc 类的 Rotate 方法示例代码 | dot ：旋转中心点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| SaveWKB() | Byte[] 成功则返回 WKB 二进制字节流数组，失败则返回空 | 保存为 WKB 二进制字节流 | 无 |
| Set( Dot lbdot, Dot rtdot, double angle ) | bool 成功返回 true ，失败返回 false | 初始化几何矩形对象 | lbdot ：左下角坐标 rtdot ：右上角坐标 angle ：角度 |
| SetLBDot( Dot newVal ) | 无 | 设置左下角坐标 | newVal ：左下角坐标点 |
| SetRTDot( Dot newVal ) | 无 | 获取右上角坐标 | newVal ：右上角坐标点 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 求简化操作 | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的的对称差 | geom ：目标几何对象 ( 单线、多线 ) |
| ToGeoJSON() | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象（单点、单线、单区） |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
| TwoSidesLinBuffer( double leftDist, double rightDist, int endCapStyle ) | IGeometry 成功返回几何多边形对象（ GeoPolygon ），失败返回空 | 双边缓冲 | leftDist ：左边半径 rightDist ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的并集 | geom ：目标几何对象 ( 单线、多线 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 | geom ：目标几何对象（单线、单区） |

## GeoSpline类

- Kind: `class`
- API name: `GeoSpline`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-GeoSpline%E7%B1%BB.htm
- Content checksum: `b64f262e0be670b0c5e4b24388fdb9d20029015899c0b9277c375967ac0ecf3c`

## GeoSpline 类

几何样条曲线对象（请参考 GeoArc 类的相关方法说明及示例）

| 接口 | 描述 |
| --- | --- |
| IGeoLine | 继承接口 IGeometry, 几何线对象 |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public GeoSpline();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Type | GeometryType | 只读，返回几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空，可根据几何类型强转为相应的几何对象 | 获取几何的边界 说明：线求边界的结果为多点，是由线的首尾结点组成。若线的首尾点相同，则返回空 | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 根据左右缓冲半径，计算缓冲区，可设置结果几何的边角类型 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 |
| CalLength( SRefData srsdate ) | double 成功返回线长度，失败返回空 | 重载 . 根据空间参考信息，计算实地线长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | srsdate ：空间参考系对象 |
| CalLength() | double 成功返回线长度，失败返回空 | 重载 . 计算线长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | 无 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系，不支持 IGeoLine 类型间的判断 示例：请参考 GeoArc 类的 Contains(IGeometry,Double) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，不支持 IGeoLine 类型间的判断 示例：请参考 GeoArc 类的 Contains(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算几何对象的凸闭包，主要用于构建三角网 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象。不支持 IGeoLine 类型间， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，不支持 IGeoLine 类型间， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象（单线、单区） |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的差集，不支持 IGeoLine 类型间， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| DisperseToDots( double dStep ) | bool 成功返回 true ，失败返回 false | 离散化几何线对象 | dStep ：步长 |
| Dispose() | 无 | 销毁对象 | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值，失败返回空 | 计算两个几何对象间的距离 示例：请参考 GeoArc 类的 Distance 方法示例 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象（单线） |
| Get2Dots() | Dots 成功返回二维点集对象，失败返回空 | 获取离散化后的二维点集 | 无 |
| Get3Dots() | Dot3D 成功返回三维点对象，失败返回空 | 获取离散化后的三维点集 | 无 |
| GetBegin() | Dot 成功则返回二维点对象，失败则返回空 | 获取起始点坐标 | 无 |
| GetCtrl0() | Dot 成功则返回二维点对象，失败则返回空 | 获取控制点一坐标 | 无 |
| GetCtrl1() | Dot 成功则返回二维点对象，失败则返回空 | 获取控制点二坐标 | 无 |
| GetEnd() | Dot 成功则返回二维点对象，失败则返回空 | 获取结束点坐标 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 示例：请参考 GeoArc 类的 Intersection 方法示例代码 | geom ：目标几何对象（单线、多线） |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| LoadWKB( byte[] b ) | bool 成功返回 true ，失败返回 false | 用 WKB 二进制字节流初始化 | b ：二进制字节流数组 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 几何镜像操作 示例：请参考 GeoVarLine 类的 Mirror 方法示例代码 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何偏移操作（该偏移的参考坐标系是设备坐标系，即客户区左下角为原点， X 轴正方向朝右， Y 轴正方向朝上。若偏移参数 offsetx 取正值 5 ，则表示向 X 正向平移 5 个像素。） 示例：请参考 GeoArc 类下的 Offset 方法示例代码 | offsetx ： X 方向偏移量，单位像素 offsety ： Y 方向偏移量，单位像素 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），判断在一定容差范围内两几何对象是否覆盖，该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象（单线） |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何缩放操作 示例：请参考 GeoVarLine 类的 Resize 方法示例代码 | rc ：缩放范围，单位像素（ rc 即是将该几何对象放大或缩小到该矩形范围） |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何旋转操作 示例：请参考 GeoArc 类的 Rotate 方法示例代码 | dot ：旋转中心点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| SaveWKB() | Byte[] 成功则返回 WKB 二进制字节流数组，失败则返回空 | 保存为 WKB 二进制字节流 | 无 |
| Set( Dot begin, Dot ctrl0, Dot ctrl1, Dot end ) | bool 成功返回 true ，失败返回 false | 初始化几何对象 | begin ：起始点坐标 ctrl0 ：控制点一坐标 ctrl1 ：控制点二坐标 end ：结束点坐标 |
| SetBegin( Dot newVal ) | 无 | 设置起始点坐标 | newVal ：起始点坐标 |
| SetCtrl0( Dot newVal ) | 无 | 设置控制点一坐标 | newVal ：点一坐标点 |
| SetCtrl1( Dot newVal ) | 无 | 设置控制点二坐标 | newVal ：点二坐标点 |
| SetEnd( Dot newVal ) | 无 | 设置结束点坐标 | newVal ：结束点坐标 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 求简化操作 | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的的对称差，该方法只适用于 GeoPolygon 、 GeoPolygons 等类 说明：对称差为不属于 A 几何和 B 几何相交的区域以外的区域，即剔除相交的区后的区域 | geom ：目标几何对象 ( 单线、多线 ) |
| ToGeoJSON() | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 GeoJOSN 字符串 | 保存为 JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象（单点、单线、单区） |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
| TwoSidesLinBuffer( double leftDist, double rightDist, int endCapStyle ) | IGeometry 成功返回几何多边形对象（ GeoPolygon ），失败返回空 | 双边缓冲 | leftDist ：左边半径 rightDist ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的并集 | geom ：目标几何对象 ( 单线、多线 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 | geom ：目标几何对象（单线、单区） |

## GeoVarLine类

- Kind: `class`
- API name: `GeoVarLine`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-GeoVarLine%E7%B1%BB.htm
- Content checksum: `dec4aa70ab4653f04058d6af933538ab11f973eb44f31053125d7594c8bcba5b`

## GeoVarLine 类

几何折线对象（请参考 GeoArc 类的相关方法说明及示例）

| 接口 | 描述 |
| --- | --- |
| IGeoLine | 继承接口 IGeometry, 几何线对象 |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public GeoVarLine();

构造函数： public GeoVarLine(Dots dots)

| 参数 | 描述 |
| --- | --- |
| dots | 二维点集 |

构造函数： public GeoVarLine(Dots3D dots)

| 参数 | 描述 |
| --- | --- |
| dots | 三维点集 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Dimension | GeometryDimension | 只读，维数 |
| DotNum | int | 只读，点数 |
| IsClosed | bool | 只读，线是否封闭 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Type | GeometryType | 只读，返回几何对象类型 |
| X(int index) | double | 只读，取指定点的 X 坐标值 |
| Y(int index) | double | 只读，取指定点的 Y 坐标值 |
| Z(int index) | double | 只读，取指定点的 Z 坐标值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append( Dot3D dot ) | int 成功则返回序号 | 重载 . 添加点（三维点） 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | dot ：三维点对象 |
| Append( Dot dot ) | int 成功则返回序号 | 重载 . 添加点（二维点） 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | dot ：二维点对象 |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空，可根据几何类型强转为相应的几何对象 | 获取几何的边界 说明：线求边界的结果为多点，是由线的首尾结点组成。若线的首尾点相同，则返回空 | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 根据左右缓冲半径，计算缓冲区，可设置结果几何的边角类型 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 |
| CalLength( SRefData srsdate ) | double 成功返回线长度，失败返回空 | 重载 . 根据空间参考信息，计算实地线长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | srsdate ：数据的空间参考系 ( 为 null 时 , 为计算图面长度 ) |
| CalLength() | double 成功返回线长度，失败返回空 | 重载 . 计算图面长度 示例：请参考 GeoArc 类的 CalLength(SRefData) 方法示例代码 | 无 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系，不支持 IGeoLine 类型间的判断 示例：请参考 GeoArc 类的 Contains(IGeometry,Double) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，不支持 IGeoLine 类型间的判断 示例：请参考 GeoArc 类的 Contains(IGeometry) 方法示例代码 | geom ：目标几何对象 ( 单点、单线 ) |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算几何对象的凸闭包，主要用于构建三角网 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象。不支持 IGeoLine 类型间， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，不支持 IGeoLine 类型间， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 | geom ：目标几何对象（单线、单区） |
| Delete( int index ) | bool 成功返回 true ，失败返回 false | 删除点 | index ：序号 |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的差集，不支持 IGeoLine 类型间， GeoPoint 、 GeoAnno 等类型的判断 示例：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 | geom ：目标几何对象 ( 单点、单线、单区 ) |
| DisperseToDots( double dStep ) | bool 成功返回 true ，失败返回 false | 离散化几何线对象 | dStep ：步长 |
| Dispose() | 无 | 销毁对象 | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值，失败返回空 | 计算两个几何对象间的距离 示例：请参考 GeoArc 类的 Distance 方法示例 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 说明：判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true | geom ：目标几何对象（单线） |
| Get2D( int index ) | Dot 成功则返回二维点对象，失败则返回空 | 获取二维点 | index ：序号 |
| Get2Dots() | Dots 成功返回二维点集对象，失败返回空 | 获取离散化后的二维点集 | 无 |
| Get3D( int index ) | Dot3D 成功则返回三维点对象，失败则返回空 | 获取三维点 | index ：序号 |
| Get3Dots() | Dot3D 成功返回三维点对象，失败返回空 | 获取离散化后的三维点集 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Insert( int index, Dots3D dots ) | int 成功返回点数 | 重载 . 插入点（三维点） | index ：序号 dots ：三维点集对象 |
| Insert( int index, Dots dots ) | int 成功返回点数 | 重载 . 插入点（二维点） | index ：序号 dots ：二维点集对象 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 示例：请参考 GeoArc 类的 Intersection 方法示例代码 | geom ：目标几何对象（单线、多线） |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系（此方法等价于 Crosses 方法，详情请参见 Crosses 方法） 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断（此方法等价于 Crosses 方法，详情请参见 Crosses 方法） 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| LoadWKB( byte[] b ) | bool 成功返回 true ，失败返回 false | 用 WKB 二进制字节流初始化 | b ：二进制字节流数组 |
| Mirror ( Dot dot1, Dot dot2 ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 几何镜像操作 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何偏移操作（该偏移的参考坐标系是设备坐标系，即客户区左下角为原点， X 轴正方向朝右， Y 轴正方向朝上。若偏移参数 offsetx 取正值 5 ，则表示向 X 正向平移 5 个像素。） 示例：请参考 GeoArc 类下的 Offset 方法示例代码 | offsetx ： X 方向偏移量，单位像素 offsety ： Y 方向偏移量，单位像素 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），判断在一定容差范围内两几何对象是否覆盖，该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断（覆盖关系判断一般用于 GeoPolygon 多边形之间），该功能不适于 IGeoLine 、 GeoPoint 、 GeoAnno 等类型的几何对象 | geom ：目标几何对象（单线） |
| Reduce( double step ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 抽稀线 | step ：步长 |
| Resize ( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何缩放操作 | rc ：缩放范围，单位像素（ rc 即是将该几何对象放大或缩小到该矩形范围） |
| Rotate ( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何旋转操作 ( 目前仅支持二维折线 ) | dot ：旋转中心点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| SaveWKB() | Byte[] 成功则返回 WKB 二进制字节流数组，失败则返回空 | 保存为 WKB 二进制字节流 | 无 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 求简化操作 | tolerance ：容差半径 |
| Smooth( int type, double step ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 光滑线 | Type ：插值方式： 0 （二次样条函数光滑曲线 ( 点坐标个数不变 ) ）， 1 （三次样条函数光滑曲线 ( 点坐标个数不变 ) ）， 2 （ 2 次 B 样条插值 ( 常用 ) ）， 3 （ 3 次 B 样条插值）， 4(2 次 B 样条插值 ) step ：步长 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的的对称差，该方法只适用于 GeoPolygon 、 GeoPolygons 等类 说明：对称差为不属于 A 几何和 B 几何相交的区域以外的区域，即剔除相交的区后的区域 | geom ：目标几何对象 ( 单线、多线 ) |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches ( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 | geom ：目标几何对象（单点、单线、单区） |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS ( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 重写 . 投影变换 | srsSref ：源参考系 desSref ：目的参考系 |
| TwoSidesLinBuffer( double leftDist, double rightDist, int endCapStyle ) | IGeometry 成功返回几何多边形对象（ GeoPolygon ），失败返回空 | 双边缓冲 | leftDist ：左边半径 rightDist ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的并集 | geom ：目标几何对象 ( 单线、多线 ) |
| Update( int index, Dot3D dot ) | bool 成功返回 true ，失败返回 false | 重载 . 更新点（三维点） | index ：序号 dot ：三维点对象 |
| Update( int index, Dot dot ) | bool 成功返回 true ，失败返回 false | 重载 . 更新点（二维点） | index ：序号 dot ：二维点对象 |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 | geom ：目标几何对象（单线、单区） |

### 示例

#### Mirror 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; GeoVarLine varLineA = new GeoVarLine(); // 折线 A GeoLines linesA = new GeoLines(); GeoVarLine varLineB = new GeoVarLine(); // 折线 B ，镜像标准线段 GeoLines linesB = new GeoLines(); GeoVarLine varLineC = new GeoVarLine(); // 折线 C ，存储折线 A 镜像的结果 GeoLines linesC = new GeoLines(); // 构造折线 A varLineA.Append( new Dot(50, 50)); varLineA.Append( new Dot(150, 50)); linesA.Append(varLineA); // 构造折线 B varLineB.Append( new Dot(160, 50)); varLineB.Append( new Dot(160, 150)); linesA.Append(varLineB); varLineC=(GeoVarLine)varLineA.Mirror( new Dot(160, 50), new Dot(160, 150)); // 镜像 linesC.Append(varLineC); // 绘制 A disp.Begin(); disp.PolyPolyLine(linesA); disp.End(); // 绘制 C disp.Begin(); disp.PolyPolyLine(linesC); disp.End(); |  |

#### Resize 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; GeoVarLine varLineA = new GeoVarLine(); GeoLines linesA = new GeoLines(); GeoVarLine varLineB = new GeoVarLine(); GeoLines linesB = new GeoLines(); // 构造折线 A varLineA.Append( new Dot(50, 50)); varLineA.Append( new Dot(100, 50)); varLineA.Append( new Dot(100, 100)); varLineA.Append( new Dot(50, 100)); varLineA.Append( new Dot(50, 50)); linesA.Append(varLineA); // 构造折线 B varLineB = (GeoVarLine)varLineA.Resize( new Rect(0, 0, 200, 200)); // 缩放 linesB.Append(varLineB); // 绘制 A disp.Begin(); disp.SetPen(2,6); disp.PolyPolyLine(linesA); disp.End(); // 绘制 B disp.Begin(); disp.SetPen(2, 5); disp.PolyPolyLine(linesB); disp.End(); |  |

#### Rotate 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; GeoVarLine varLineA = new GeoVarLine(); GeoLines linesA = new GeoLines(); GeoVarLine varLineB = new GeoVarLine(); GeoLines linesB = new GeoLines(); // 构造折线 A varLineA.Append( new Dot(50, 50)); varLineA.Append( new Dot(150, 50)); linesA.Append(varLineA); // 构造折线 B varLineB = (GeoVarLine)varLineA.Rotate( new Dot(50, 50), 60); // 旋转 linesB.Append(varLineB); // 绘制 A disp.Begin(); disp.PolyPolyLine(linesA); disp.End(); // 绘制 B disp.Begin(); disp.PolyPolyLine(linesB); disp.End(); |  |

#### Touches(IGeometry) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoMap; using MapGIS.GISControl; // 定义一个 MapControl 控件对象 MapControl mapControl1 = new MapControl(); mapControl1.Dock = DockStyle.Fill; this .panel1.Controls.Add(mapControl1); // 把 MapControl 控件承载在 Panel 控件上面 // 自定义绘图对象 Display disp = mapControl1.Display; GeoVarLine varLineA = new GeoVarLine(); GeoLines linesA = new GeoLines(); GeoVarLine varLineB = new GeoVarLine(); GeoLines linesB = new GeoLines(); // 构造折线 A varLineA.Append( new Dot(50, 50)); varLineA.Append( new Dot(150, 50)); linesA.Append(varLineA); // 构造折线 B varLineB.Append( new Dot(150, 50)); varLineB.Append( new Dot(150, 150)); linesB.Append(varLineB); // 绘制 A disp.Begin(); disp.PolyPolyLine(linesA); disp.End(); // 绘制 B disp.Begin(); disp.PolyPolyLine(linesB); disp.End(); // 验证折线 A 与 B 是否相接 bool ctns = varLineA.Touches(varLineB); MessageBox.Show(ctns.ToString()); |  |

#### TransSRS(SRefData,SRefData) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoObjects; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.SpatialRef; using MapGIS.GeoDataBase; // 变量定义 Server srv = null ; // 数据源 DataBase db = null ; // 数据库 // 空间参照系管理对象 SpatialRefMng refMng = null ; // 源坐标系 SRefData srsSaref = null ; // 目标坐标系 SRefData desSaref = null ; // 简单要素类 SFeatureCls sfcls = null ; // 源折线对象 GeoVarLine varLineA = null ; // 目的折线对象 GeoVarLine varLineB = null ; // 初始化 srv = new Server(); srv.Connect( "mapgislocal" , "" , "" ); db = srv.OpenGDB( "sample" ); refMng = new SpatialRefMng(db); // 地理坐标系 ( 北京 ) 度 srsSaref = refMng.Get(2); // 高斯大地坐标系 _ 北京 54_36 带 3_ 北 desSaref = refMng.Get(51); varLineA = new GeoVarLine(); varLineB = new GeoVarLine(); // 构造折线 A varLineA.Append( new Dot(112.875, 28.12)); varLineA.Append( new Dot(113.125, 28.12)); varLineA.Append( new Dot(113.125, 28.25)); varLineA.Append( new Dot(112.875, 28.25)); varLineA.Append( new Dot(112.875, 28.12)); // 投影变换 varLineB = (GeoVarLine)varLineA.TransSRS(srsSaref, desSaref); // 为便于查看投影后结果 // 将结果存储在简单要素类中 sfcls = (SFeatureCls)db.GetXClass(XClsType.SFCls); sfcls.Create( "srsTrans" , GeomType.Lin, 0, 51, null ); sfcls.Append(varLineB, null , null ); // 关闭相关对象 sfcls.Close(); db.Close(); srv.DisConnect(); |  |

## HtmlAnno类

- Kind: `class`
- API name: `HtmlAnno`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-HtmlAnno%E7%B1%BB.htm
- Content checksum: `9a1c89fbde95e369187cf9bb9313e2aa61e4a7c54f85e28ac5deee5f14a52421`

## HtmlAnno 类

Html 注记对象

| 父类 | 描述 |
| --- | --- |
| GeoAnno | 几何注记对象 |

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public HtmlAnno();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnchorDot | Dot | 可读写，控制点坐标 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| AnnInfo | AnnInfo | 可读写，注记信息 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| AnnType | AnnType | 只读，重写 . 注记类型 |
| Dimension | GeometryDimension | 只读，维数 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| Height | float | 可读写，注记高度 |
| IsEmpty | bool | 只读，重写 . 是否为空 |
| Length | int | 只读，返回数据长度 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| Text | string | 可读写，文本内容 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| Type | GeometryType | 只读，返回几何对象类型 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| Width | float | 可读写，注记宽度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空 | 获取几何的边界 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回缓冲区的几何多边形信息，失败返回空 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回缓冲区的几何多边形信息，失败返回空 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | lDis ：左边半径 rDis ：右边半径 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空 | 重写 . 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 说明：请参考 GeoArc 类的 Contains 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空 | 计算几何对象的凸闭包，主要用于创建三角网时使用 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空 | 计算两个几何对象的差集 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 说明：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、单线、单区 ) |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值 | 计算两个几何对象间的距离 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 重写 . 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点 ) |
| GetAnnInfo() | AnnInfo 成功返回注记参数对象，否则返回空 | 获取注记参数信息 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 示例：请参考 GeoArc 类的 Intersection 方法示例代码 | geom ：目标几何对象 ( 单点、多点 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 示例：请参考 GeoArc 类的 IsInRect 方法示例代码 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 示例：请参考 GeoArc 类的 IsInRect 方法示例代码 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | b ：二进制字节流数组 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何镜像操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何偏移操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | offsetx ： X 方向偏移量 offsety ： Y 方向偏移量 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断，判断在一定容差范围内两几何对象是否覆盖 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何缩放操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | rc ：缩放范围 |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何旋转操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | dot ：几何点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| SetAnnInfo( AnnInfo newVal ) | 无 | 设置注记参数信息 | newVal ：注记参数对象 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空 | 求简化操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空 | 计算两个几何对象的的对称差 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、多点 ) |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 示例：请参考 GeoArc 类的 Touches 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空 | 重载 . 重写 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空 | 计算两个几何对象的并集 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、多点 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单线、单区 ) |

### 示例

#### HtmlAnno 类示例

| C# |  |
| --- | --- |
| using MapGIS.GISControl; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; using MapGIS.GeoObjects.Att; using MapGIS.GeoMap; using MapGIS.GeoDataBase; // 地图视图控件 MapControl mapControl = new MapControl(); // 地图文档对象 Document doc = new Document(); // 图层基类 MapLayer layer = null ; // 注记类对象 AnnotationCls annCls = new AnnotationCls(); mapControl.Dock = DockStyle.Fill; this .splitContainer1.Panel2.Controls.Add(mapControl); doc.Open( @"C:\MapGIS 10\Sample\ 地图文档 .mapx" ); mapControl.ActiveMap = doc.GetMaps().GetMap(0); if (annCls != null ) { HtmlAnno htmlAnn = new HtmlAnno(); HTMLAnnInfo htmlAnnInfo = new HTMLAnnInfo(); Record rcd = new Record(); htmlAnnInfo.Height = 1000; htmlAnnInfo.Width = 1000; htmlAnnInfo.Ovprnt = true ; Dot dot = new Dot(0, 500); htmlAnn.AnchorDot = dot; htmlAnn.Text = "<html><body><p> 中地数码 </p></body></html>" ; htmlAnn.SetAnnInfo(htmlAnnInfo); long oid = annCls.Append(htmlAnn, rcd, htmlAnnInfo); mapCtrl.Restore(); } |  |

## ImageAnno类

- Kind: `class`
- API name: `ImageAnno`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-ImageAnno%E7%B1%BB.htm
- Content checksum: `072221a4b40c116f9b46e1ad64d5e1259776d85a0da41c4b3bfd9f3d25f9bdb4`

## ImageAnno 类

图像注记对象

| 父类 | 描述 |
| --- | --- |
| GeoAnno | 几何注记对象 |

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public ImageAnno();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnchorDot | Dot | 可读写，控制点坐标 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| Angle | float | 可读写，注记角度 |
| AnnInfo | AnnInfo | 可读写，注记信息 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| AnnType | AnnType | 只读，重写 . 注记类型 |
| Dimension | GeometryDimension | 只读，维数 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| Height | double | 可读写，注记高度 |
| ImageBuffer | byte[] | 可读写，图片缓存 |
| IsEmpty | bool | 只读，重写 . 是否为空 |
| Length | int | 只读，返回数据长度 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| Text | string | 可读写，重写 . 文本内容 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| Type | GeometryType | 只读，返回几何对象类型 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| Width | double | 可读写，注记宽度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空 | 获取几何的边界（无意义） ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回缓冲区的几何多边形信息，失败返回空 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回缓冲区的几何多边形信息，失败返回空 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | lDis ：左边半径 rDis ：右边半径 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空 | 重写 . 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 说明：请参考 GeoArc 类的 Contains 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空 | 计算几何对象的凸闭包，主要用于创建三角网时使用 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空 | 计算两个几何对象的差集 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 说明：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、单线、单区 ) |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值 | 计算两个几何对象间的距离 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 重写 . 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点 ) |
| GetAnnInfo() | AnnInfo 成功返回注记参数对象，否则返回空 | 获取注记参数信息 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 示例：请参考 GeoArc 类的 Intersection 方法示例代码 | geom ：目标几何对象 ( 单点、多点 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 示例：请参考 GeoArc 类的 IsInRect 方法示例代码 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 示例：请参考 GeoArc 类的 IsInRect 方法示例代码 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | b ：二进制字节流数组 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何镜像操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何偏移操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | offsetx ： X 方向偏移量 offsety ： Y 方向偏移量 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断，判断在一定容差范围内两几何对象是否覆盖 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何缩放操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | rc ：缩放范围 |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何旋转操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | dot ：几何点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| SetAnnInfo( AnnInfo newVal ) | 无 | 设置注记参数信息 | newVal ：注记参数对象 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空 | 求简化操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空 | 计算两个几何对象的的对称差 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、多点 ) |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 示例：请参考 GeoArc 类的 Touches 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空 | 重载 . 重写 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空 | 计算两个几何对象的并集 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、多点 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单线、单区 ) |

### 示例

#### ImageAnno 类示例

| C# |  |
| --- | --- |
| using MapGIS.GISControl; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; using MapGIS.GeoObjects.Att; using MapGIS.GeoMap; using MapGIS.GeoDataBase; // 地图视图控件 MapControl mapControl = new MapControl(); // 地图文档对象 Document doc = new Document(); // 图层基类 MapLayer layer = null ; // 注记类对象 AnnotationCls annCls = new AnnotationCls(); mapControl.Dock = DockStyle.Fill; this .splitContainer1.Panel2.Controls.Add(mapControl); doc.Open( @"C:\MapGIS 10\Sample\ 地图文档 .mapx" ); mapControl.ActiveMap = doc.GetMaps().GetMap(0); layer = doc.GetMaps().GetMap(0).get_Layer(3); annCls = layer.GetData() as AnnotationCls; if (annCls != null ) { OpenFileDialog ofd = new OpenFileDialog(); ofd.Filter = "TIFF (*.tif;*.tiff)|*.tif;*.tiff|JPEG (*.jpg;*.jpeg;*.jpe;*.jfif)|*.jpg;*.jpeg;*.jpe;*.jfif" ; if (ofd.ShowDialog() == DialogResult.OK) { FileInfo fInfo = new FileInfo(ofd.FileName); if (fInfo.Length < 500 * 1024 * 1024) { bool bError = false ; byte [] buffer = new byte [0]; Image img = null ; try { img = Image.FromFile(ofd.FileName); } catch { bError = true ; } if (!bError) { #region 生成注记 ImageAnno imgAnn = new ImageAnno(); ImageAnnInfo imgAnnInfo = new ImageAnnInfo(); Record rcd = new Record(); Dot dot = new Dot(-200, 200); imgAnn.AnchorDot = dot; imgAnn.Angle = 0; imgAnn.Width = img.Width; imgAnn.Height = img.Height; if (fInfo.Length > 30 * 1024 * 1024) { MemoryStream ms = new MemoryStream(); img.Save(ms, ImageFormat.Jpeg); imgAnn.ImageBuffer = ms.GetBuffer(); } else { imgAnn.ImageBuffer = File.ReadAllBytes(ofd.FileName); } imgAnnInfo.Height = 20; imgAnnInfo.Width = 20; long oid = annCls.Append(imgAnn, rcd, imgAnnInfo); mapCtrl.Restore(); #endregion } /*if (!bError)*/ } /*end of if (fInfo.Length < 500 * 1024 * 1024)*/ else { MessageBox.Show( " 图片尺寸过大，请确保图片小于 500M ！ " ); } } /*end of if (ofd.ShowDialog() == DialogResult.OK)*/ } /*end of if (annCls != null)*/ |  |

## ObjectIDs类

- Kind: `class`
- API name: `ObjectIDs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-ObjectIDs%E7%B1%BB.htm
- Content checksum: `188d851ba3fd9344e9ace3f32566cee4c8f9667e7af37b8fce40977c15812aa6`

## ObjectIDs 类

对象 ID 列表

构造函数： public ObjectIDs();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，点集数组长度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append( ObjectID id ) | int 成功返回序号，失败返回 -1 ，或小于 0 的错误码 | 添加 ID | id ：对象 ID |
| Clone() | ObjectIDs 成功返回新的 ObjectIDs 对象，失败返回空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetItem( int index ) | ObjectID 成功返回 ObjectID 对象，失败返回空 | 根据下标获取 ObjectID | index ：数组下标 |
| Insert( int index, ObjectID id ) | int 成功返回序号，失败返回 -1 ，或小于 0 的错误码 | 添加 ID | index ：序号 id ：对象 ID |
| Remove( int index ) | bool 成功返回 true ，失败返回 false | 删除指定的点 | index ：数组下标 |
| RemoveAll() | bool 成功返回 true ，失败返回 false | 清空 | 无 |
| SetItem( int index, ObjectID newVal ) | 无 | 根据下标设置 ObjectID | index ：数组下标 newVal ： ObjectID 对象 |

## ObjectID类

- Kind: `class`
- API name: `ObjectID`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-ObjectID%E7%B1%BB.htm
- Content checksum: `27bf9467fce01b485a851f95b6b253cbdd8bcba00a2c76a08ed2cfd0846c8d3a`

## ObjectID 类

对象 ID

构造函数： public ObjectID();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Int64Val | long | 可读写，对应的 Int64 值 |
| StringVal | string | 可读写，对应的字符串值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## Rect类

- Kind: `class`
- API name: `Rect`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-Rect%E7%B1%BB.htm
- Content checksum: `203075448d9fd89aade4531f07661103a2bfb5b07143609e6f234b3c36c6ef01`

## Rect 类

矩形对象类型

构造函数： public Rect();

构造函数： public Rect(double xmin,double ymin,double xmax,double ymax);

| 参数 | 描述 |
| --- | --- |
| xmin | 左下角 X 坐标值 |
| ymin | 左下角 Y 坐标值 |
| xmax | 右上角 X 坐标值 |
| ymax | 右上角 Y 坐标值 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| XMax | double | 可读写，右上角 X 坐标值 |
| XMin | double | 可读写，左下角 X 坐标值 |
| YMax | double | 可读写，右上角 Y 坐标值 |
| YMin | double | 可读写，左下角 Y 坐标值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | Rect 成功返回一个新的 Rect 对象，失败返回空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| Save() | byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| ToString() | String 成功返回字符串，失败返回空 | 转为字符串 | 无 |

## TextAnno类

- Kind: `class`
- API name: `TextAnno`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/1-TextAnno%E7%B1%BB.htm
- Content checksum: `8ae5301d3e5539e8d0ab2e96404914fa1e4ce45f082b4352cd1a3c0fffdf3023`

## TextAnno 类

Text 注记对象

| 父类 | 描述 |
| --- | --- |
| GeoAnno | 几何注记对象 |

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |
| IGeometryExp | 继承接口 IGeometry, 扩展了几何空间运算以及空间变换等操作 |

构造函数： public TextAnno();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnchorDot | Dot | 可读写，控制点坐标 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| AnnInfo | AnnInfo | 可读写，注记信息 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| AnnType | AnnType | 只读，重写 . 注记类型 |
| Dimension | GeometryDimension | 只读，维数 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| Height | float | 可读写，注记高度 |
| IsEmpty | bool | 只读，重写 . 是否为空 |
| Length | int | 只读，返回数据长度 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| Text | string | 可读写，文本内容 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| Type | GeometryType | 只读，返回几何对象类型 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) |
| Width | float | 可读写，注记宽度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功返回几何多边形信息，失败返回空 | 获取几何的边界（无意义） ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功返回缓冲区的几何多边形信息，失败返回空 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功返回缓冲区的几何多边形信息，失败返回空 | 重载 . 计算左右型缓冲区 ( 目前只支持双边等半径 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | lDis ：左边半径 rDis ：右边半径 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空 | 重写 . 复制 | 无 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 说明：请参考 GeoArc 类的 Contains 方法示例代码 | geom ：目标几何对象 tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空 | 计算几何对象的凸闭包，主要用于创建三角网时使用 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内，几何对象是否穿过目标几何对象 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空 | 计算两个几何对象的差集 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 说明：请参考 GeoArc 类的 Difference 方法示例代码 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、单线、单区 ) |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| Distance( DistanceType type, IGeometry geom ) | double 成功返回距离值 | 计算两个几何对象间的距离 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Empty() | bool 成功返回 true ，失败返回 false | 重写 . 清空对象 | 无 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点 ) |
| GetAnnInfo() | AnnInfo 成功返回注记参数对象，否则返回空 | 获取注记参数信息 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 示例：请参考 GeoArc 类的 Intersection 方法示例代码 | geom ：目标几何对象 ( 单点、多点 ) |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 示例：请参考 GeoArc 类的 IsInRect 方法示例代码 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 示例：请参考 GeoArc 类的 IsInRect 方法示例代码 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | b ：二进制字节流数组 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何镜像操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何偏移操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | offsetx ： X 方向偏移量 offsety ： Y 方向偏移量 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断，判断在一定容差范围内两几何对象是否覆盖 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 几何对象的相覆盖判断 ( 无意义 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何缩放操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | rc ：缩放范围 |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空 | 几何旋转操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | dot ：几何点对象 angle ：旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | 无 |
| SetAnnInfo( AnnInfo newVal ) | 无 | 设置注记参数信息 | newVal ：注记参数对象 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空 | 求简化操作 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空 | 计算两个几何对象的的对称差 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、多点 ) |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，判断一定容差半径内的几何对象是否相邻接 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) 示例：请参考 GeoArc 类的 Touches 方法示例代码 | geom ：目标几何对象 ( 单线、单区 ) |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空 | 重载 . 重写 . 投影变换 , 涉及椭球转换操作的投影变换 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空 | 重载 . 重写 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空 | 计算两个几何对象的并集 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单点、多点 ) |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，判断一定容差范围内几何对象是否被包含 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断 ( 从 MapGIS.GeoObjects.Geometry.GeoAnno 继承 ) | geom ：目标几何对象 ( 单线、单区 ) |

## IGeoLine接口

- Kind: `interface`
- API name: `IGeoLine`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/2-IGeoLine%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `0bc0ec36f721c875a0e1ac6463eb87183be4cbe80053afd6327cfb9da2dff65b`

## IGeoLine 接口

继承接口 IGeometry ，几何线对象

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CalLength( SRefData srsdate ) | double 成功返回线长度，失败返回空 | 重载 . 根据空间参考信息，计算实地线长度 | srsdate ：空间参考系对象 |
| CalLength() | double 成功返回线长度，失败返回空 | 重载 . 计算线长度 | 无 |
| DisperseToDots( double dStep ) | bool 成功返回 true ，失败返回 false | 离散化几何线对象 | dStep ：步长 |
| Get2Dots() | Dots 成功返回二维点集对象，失败返回空 | 获取离散化后的二维点集 | 无 |
| Get3Dots() | Dot3D 成功返回三维点对象，失败返回空 | 获取离散化后的三维点集 | 无 |
| LoadWKB( byte[] b ) | bool 成功返回 true ，失败返回 false | 用 WKB 二进制字节流初始化 | b ：二进制字节流数组 |
| SaveWKB() | Byte[] 成功则返回 WKB 二进制字节流数组，失败则返回空 | 保存为 WKB 二进制字节流 | 无 |

## IGeometryExp接口

- Kind: `interface`
- API name: `IGeometryExp`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/2-IGeometryExp%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `eb6d5af7e4af9435dd1e5f1dc8b19a38b8b16288ad0af1c36a4a605c7f5f7e7b`

## IGeometryExp 接口

继承接口 IGeometry ，扩展了几何空间运算以及空间变换等操作

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Boundary() | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 获取几何的边界，支持单 \ 多线、 ( 带洞 ) 单 \ 多区 说明：求边界操作的结果类型比当前几何类型低一维，即： a) 线求边界的结果为多点，是由线的首尾结点组成。当前对象为多线时结果为构成多线的每条单线的首尾结点构成的多点； b) 区求边界的结果为线，返回结果为多线 GeoLines 的情况只有两种：一是区是 GeoPolygons 类型 ( 此处可能是单区 ) 、二是区是带洞区； c) 点进行该操作结果为空 | 无 |
| Buffer( double lDis, double rDis, int endCapStyle ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区，支持单 \ 多点、单 \ 多线、 ( 带洞 ) 单 \ 多区 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 endCapStyle ： 0/1/2- 圆角 / 垂直 / 平角 |
| Buffer( double lDis, double rDis ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 重载 . 计算左右型缓冲区，支持单 \ 多点、单 \ 多线、 ( 带洞 ) 单 \ 多区 说明：当前几何对象为复合实体时，若各个单实体的缓冲结果有重叠则会进行合并，若合并后实体个数大于 1 则仍保持为复合实体，返回结果为 GeoPolygons ，否则结果为一个实体，返回 GeoPolygon 。 | lDis ：左边半径 rDis ：右边半径 |
| Contains( IGeometry geom, double tolerance ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，用于判断一定的容差半径内的对象与几何对象的包含关系，支持的几何实体有单点、单线、 ( 带洞 ) 单区，对多点、多线、多区不做处理 示例：请参考 GeoArc 类的 Contains(IGeometry,Double) 方法示例代码 说明：可以进行 “ 包含 ” 关系判断的参数实体类型组合有：线 - 点、线 - 线、区 - 点、区 - 线、区 - 区。 当前对象为区时，返回值为 false 的情况仅有： a) 落在区的边界上 ( 带洞区包含内外边界 ) 的点，线。 当前对象为线时，返回值为 true 的情况仅有： a) geom 为点时，其与当前对象线的组成节点中非首尾点的重合； b) geom 为线时，首先要求线 geom 与当前对象部分或完全重合，然后线 geom 与当前对象除开最后一段 ( 不考虑线方向 ) 重合的部分的节点均要与当前对象的节点重合 ( 如线 A 依次由 A1 ， A2 ， A3 ， A4 组成，最后一段为 A3-A4 ，线 B 由 B1 ， B2 ， B3 组成， A2 与 B1 重合， A3 与 B2 重合， B3 落在 A3-A4 段，则认定 A 包含 B ，但若 B1 落在 A2-A3 段，则认定 A 不包含 B) 。 | geom ：目标几何对象 tolerance ：容差半径 |
| Contains( IGeometry geom ) | bool 返回 true 则为包含，返回 false 则为不包含 | 重载 . 几何对象的包含判断，支持的几何实体有单点、单线、 ( 带洞 ) 单区，对多点、多线、多区不做处理 示例：请参考 GeoArc 类的 Contains(IGeometry,Double) 方法示例代码 说明：可以进行 “ 包含 ” 关系判断的参数实体类型组合有：线 - 点、线 - 线、区 - 点、区 - 线、区 - 区。 当前对象为区时，返回值为 false 的情况仅有： a) 落在区的边界上 ( 带洞区包含内外边界 ) 的点，线。 当前对象为线时，返回值为 true 的情况仅有： a) geom 为点时，其与当前对象线的组成节点中非首尾点的重合； b) geom 为线时，首先要求线 geom 与当前对象部分或完全重合，然后线 geom 与当前对象除开最后一段 ( 不考虑线方向 ) 重合的部分的节点均要与当前对象的节点重合 ( 如线 A 依次由 A1 ， A2 ， A3 ， A4 组成，最后一段为 A3-A4 ，线 B 由 B1 ， B2 ， B3 组成， A2 与 B1 重合， A3 与 B2 重合， B3 落在 A3-A4 段，则认定 A 包含 B ，但若 B1 落在 A2-A3 段，则认定 A 不包含 B) 。 | geom ：目标几何对象 |
| ConvexHull() | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算几何对象的凸闭包，支持单 \ 多点、单 \ 多线、 ( 带洞 ) 单 \ 多区 | 无 |
| Crosses( IGeometry geom, double tolerance ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，用于判断在某一容差半径范围内几何对象是否穿过目标几何对象，支持的几何实体有单线、 ( 带洞 ) 单区类型，对单点、多点、多线、多区不做处理 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 说明：可以进行 “ 相交 \ 穿过 ” 关系判断的参数实体类型组合有：线 - 线、线 - 区、区 - 线。 | geom ：目标几何对象 tolerance ：容差半径 |
| Crosses( IGeometry geom ) | bool 返回 true 则穿过，返回 false 则不穿过 | 重载 . 几何对象的穿过判断，支持的几何实体有单线、 ( 带洞 ) 单区类型，对单点、多点、多线、多区不做处理 示例：请参考 GeoArc 类的 Crosses(IGeometry) 方法示例代码 说明：可以进行 “ 相交 \ 穿过 ” 关系判断的参数实体类型组合有：线 - 线、线 - 区、区 - 线。 | geom ：目标几何对象 |
| Difference( IGeometry geom ) | IGeometry 成功返回几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的差集，即为只属于当前几何对象而不属于 geom 的部分，支持单 \ 多点、单 \ 多线、 ( 带洞 ) 单 \ 多区 示例：请参考 GeoArc 类的 Difference 方法示例代码 说明：设当前几何对象为 A ， geom 为 B ，可以进行 “ 求差 ” 关系判断的参数实体必须满足实体 A 的类型维度不大于实体 B 的类型维度，即可进行该运算的类型组合有： a) 点 - 点：结果为 A 中不与 B 中点重合的点 GeoPoints ； b) 点 - 线：结果为 A 中去掉经 B 中线穿过的点 GeoPoints ； c) 点 - 区：结果为 A 中没有落在 B 中区内的点 GeoPoints ； d) 线 - 点：不支持，结果为 A ； e) 线 - 线：结果为 A 中去掉与 B 中线段完全重合的部分； f) 线 - 区：结果为 A 截掉落在 B 中区内的部分后剩余线段； g) 区 - 点：不支持，结果为 A ； h) 区 - 线：不支持，结果为 A ； i) 区 - 区：结果为 A 去掉与 B 重叠的部分。 返回结果中若实体个数大于 1 则保持为复合实体，注意单线和区操作，结果可能产生多线。此外： a) A 为点时，结果不论是单点还是多点，返回 GeoPoints ； b) A 为线时，结果只有一条线时返回 GeoVarLine ，结果有多条线时返回 GeoLines ； c) A 为区时，结果只有单个区时返回 GeoPolygon ，结果有多个区时返回 GeoPolygons 。 若 A 为复合实体，且其中包含完全重合的实体，且结果中有该重合的实体，则结果中会去重复，只保留一个重复实体。如 A 由 A1 ， A2 ， A3 ， A4 组成，其中 A2 与 A3 重合，假设 A 与 B 求差后，还剩下 A1 ， A2 ， A3 ，由于 A2 ， A3 重叠则结果只有 A1 和 A2 或者 A1 和 A3 。 | geom ：目标几何对象 |
| Disjoint( IGeometry geom, double tolerance ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，判断在一定容差半径内几何对象与目标几何对象的相离关系，支持的几何实体有单点、单线、单区类型，对多点、多线、多区不做处理 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 说明：可以进行 “ 相离 ” 关系判断的参数实体类型组合有：点 - 点、点 - 线、点 - 区、线 - 点、线 - 线、线 - 区、区 - 点、区 - 线、区 - 区。两实体间只有完全没有重合点才算分离。 | geom ：目标几何对象 tolerance ：容差半径 |
| Disjoint( IGeometry geom ) | bool 返回 true 则相离，返回 false 则不相离 | 重载 . 几何对象的相离判断，支持的几何实体有单点、单线、单区类型，对多点、多线、多区不做处理 示例：请参考 GeoArc 类的 Disjoint(IGeometry) 方法示例 说明：可以进行 “ 相离 ” 关系判断的参数实体类型组合有：点 - 点、点 - 线、点 - 区、线 - 点、线 - 线、线 - 区、区 - 点、区 - 线、区 - 区。两实体间只有完全没有重合点才算分离。 | geom ：目标几何对象 |
| Distance ( DistanceType type, IGeometry geom ) | double 成功返回距离值，失败返回空 | 计算两个几何对象间的距离 | type ：计算距离类型，包含 Center （几何中心点）、 Max( 最远点）、 Min （最近点）三种类型。 geom ：目标几何对象 |
| Equals( IGeometry geom, double tolerance ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，判断在一定容差半径内几何对象与目标几何的相等关系，支持的几何实体有单点、单线、单区类型，对多点、多线、多区不做处理 说明：可以进行 “ 相等 ” 关系判断的参数实体类型组合有：点 - 点、线 - 线、区 - 区。 判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true 。 判断区 - 区时，只需两者边界完全重合就返回 true 。 | geom ：目标几何对象 tolerance ：容差半径 |
| Equals( IGeometry geom ) | bool 返回 true 则为相等，返回 false 则为不相等 | 重载 . 几何对象的相等判断，支持的几何实体有单点、单线、单区类型，对多点、多线、多区不做处理 说明：可以进行 “ 相等 ” 关系判断的参数实体类型组合有：点 - 点、线 - 线、区 - 区。 判断线 - 线时，只有两者完全重合且每条线的每一个顶点都在另一线上有对应的重合顶点才返回 true 。 判断区 - 区时，只需两者边界完全重合就返回 true 。 | geom ：目标几何对象 |
| Intersection( IGeometry geom ) | IGeometry 成功则返回几何信息，失败则返回空，可根据几何类型强转换为相应的几何对象 | 计算两个几何对象的交集，支持单 \ 多点、单 \ 多线、 ( 带洞 ) 单 \ 多区 示例：请参考 GeoArc 类的 Intersection 方法示例代码 说明：设当前几何对象为 A ， geom 为 B ，可以进行 “ 求交 ” 关系判断的参数实体类型组合有：点 - 点、线 - 线、区 - 区。即： a) 点 - 点：结果为 A 中与 B 中点重合的点 GeoPoints ； b) 线 - 线：结果为 A 中 B 中线段完全重合的部分，且若一条结果线中顶点个数大于 2 ，则会将每两个相邻顶点间的线段作为一条线合并为多线； c) 区 - 区：结果为 A 与 B 重叠的部分。 返回结果若实体个数大于 1 则保持为复合实体，且： a) A 为点时，结果不论是单点还是多点，返回 GeoPoints ； b) A 为线时，结果只有一条线且只有两个顶点时返回 GeoVarLine ，其他情况返回 GeoLines ； c) A 为区时，结果只有单个区时返回 GeoPolygon ，结果有多个区时返回 GeoPolygons 。 若 A 或 B 为复合实体，且其中包含完全重合的实体，且结果中有该重合的实体，则结果中会去重复，只保留一个重复实体。 | geom ：目标几何对象 |
| Intersects( IGeometry geom, double tolerance ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断，判断一定容差半径内两几何对象的相交关系 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 说明：此方法等价于 Crosses 方法，详情请参见 Crosses 方法。 | geom ：目标几何对象 tolerance ：容差半径 |
| Intersects( IGeometry geom ) | bool 返回 true 则为相交，返回 false 则为不相交 | 重载 . 几何对象的相交判断 示例：请参考 GeoArc 类的 Intersects(IGeometry) 方法示例 说明：此方法等价于 Crosses 方法，详情请参见 Crosses 方法。 | geom ：目标几何对象 |
| Mirror( Dot dot1, Dot dot2 ) | IGeometry 成功则返回结果几何信息，失败则返回空，可根据几何类型强转为相应的几何对象 | 几何镜像操作 示例：请参考 GeoVarLine 类的 Mirror 方法示例代码 | dot1 ：镜像参照线段起点 dot2 ：镜像参照线段终点 |
| Offset( double offsetx, double offsety ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何偏移操作 示例：请参考 GeoArc 类下的 Offset 方法示例代码 说明：该偏移的参考坐标系是设备坐标系，即客户区左下角为原点， X 轴正方向朝右， Y 轴正方向朝上。若偏移参数 offsetx 取正值 5 ，则表示向 X 正向平移 5 个像素。 | offsetx ： X 方向偏移量，单位像素 offsety ： Y 方向偏移量，单位像素 |
| Overlaps( IGeometry geom, double tolerance ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 同维集合实体间空间关系“交叠”判断，支持的几何实体有单线、单区类型，对单 \ 多点、多线、多区不做处理 说明：可以进行 “ 交叠 ” 关系判断的参数实体类型组合有：线 - 线、区 - 区。 对于线 - 线，返回值为 true 的情况不包括： a) 完全重合不算交叠，返回 false ； b) 其中一线完全是另一线的一部分，返回 false ； c) 两线有重叠，但是重叠部分线段的顶点不为两源线共同的顶点，返回 false 。 对于区 - 区，返回值为 true 的情况不包括： a) 完全重合不算交叠，返回 false ； b) 仅有顶点或边界重合亦不算交叠，返回 false 。 | geom ：目标几何对象 tolerance ：容差半径 |
| Overlaps( IGeometry geom ) | bool 返回 true 则为覆盖，返回 false 则为不覆盖 | 重载 . 同维集合实体间空间关系“交叠”判断，支持的几何实体有单线、单区类型，对单 \ 多点、多线、多区不做处理 说明：可以进行 “ 交叠 ” 关系判断的参数实体类型组合有：线 - 线、区 - 区。 对于线 - 线，返回值为 true 的情况不包括： a) 完全重合不算交叠，返回 false ； b) 其中一线完全是另一线的一部分，返回 false ； c) 两线有重叠，但是重叠部分线段的顶点不为两源线共同的顶点，返回 false 。 对于区 - 区，返回值为 true 的情况不包括： a) 完全重合不算交叠，返回 false ； b) 仅有顶点或边界重合亦不算交叠，返回 false 。 | geom ：目标几何对象 |
| Resize( Rect rc ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何缩放操作 示例：请参考 GeoVarLine 类的 Resize 方法示例代码 | rc ：缩放范围，单位像素（ rc 即是将该几何对象放大或缩小到该矩形范围） |
| Rotate( Dot dot, double angle ) | IGeometry 成功返回结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 几何旋转操作 示例：请参考 GeoPolygon 类的 Rotate 方法示例代码 | dot ：旋转中心点对象 angle ：旋转角度 |
| Simplify( double tolerance ) | IGeometry 成功返回简化后的结果几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 求简化操作，支持单 \ 多点、单 \ 多线、 ( 带洞 ) 单 \ 多区 | tolerance ：容差半径 |
| Split( IGeoLine line ) | IGeometry [] 成功返回分割得到的结果对象集，失败返回空 | 指定线分割对象 ( 不支持，暂未实现 ) | line ：分割线 |
| SymmetricDifference( IGeometry geom ) | IGeometry 成功返回几何对象，失败返回空，可根据几何类型强转为相应的几何对象 | 计算两个几何对象的的对称差，即求当前几何对象和 geom 中不属于两者交的部分，支持单 \ 多点、单 \ 多线、 ( 带洞 ) 单 \ 多区 说明：设当前几何对象为 A ， geom 为 B ，可以进行 “ 对称差 ” 关系判断的参数实体类型组合有：点 - 点、线 - 线、区 - 区。 返回结果中若实体个数大于 1 则保持为复合实体，且： a) A 为点时，结果不论是单点还是多点，返回 GeoPoints ； b) A 为线时，结果只有一条线且只有两个顶点时返回 GeoVarLine ，其他情况返回 GeoLines ； c) A 为区时，结果只有单个区时返回 GeoPolygon ，结果有多个区时返回 GeoPolygons 。 若 A 或 B 为复合实体，且其中包含完全重合的实体，且结果中有该重合的实体，则结果中会去重复，只保留一个重复实体。 | geom ：目标几何对象 |
| Touches( IGeometry geom, double tolerance ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，空间关系“相接”判断，支持的几何实体有单点、单线、 ( 带洞 ) 单区类型，对多点、多线、多区不做处理 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 说明：可以进行 “ 相接 ” 关系判断的参数实体类型组合有：点 - 线、点 - 区、线 - 点、线 - 线、线 - 区、区 - 点、区 - 线、区 - 区。 “ 相接 ” 判断返回值为 true 的情况如下： a) 点 - 线、线 - 点：点与线的首尾点重合； b) 点 - 区、区 - 点：点在区的内外边界上； c) 线 - 区、区 - 线：线与区的交点全部落在区的内外边界上； d) 线 - 线：两线有且仅有一个交点且该交点为两线的公共节点； e) 区 - 区：两区的交点全部落在两区的公共边界上。 | geom ：目标几何对象 tolerance ：容差半径 |
| Touches( IGeometry geom ) | bool 返回 true 则为邻接，返回 false 则为不邻接 | 重载 . 几何对象的相邻接判断，空间关系“相接”判断，支持的几何实体有单点、单线、 ( 带洞 ) 单区类型，对多点、多线、多区不做处理 示例：请参考 GeoVarLine 类的 Touches(IGeometry) 方法示例代码 说明：可以进行 “ 相接 ” 关系判断的参数实体类型组合有：点 - 线、点 - 区、线 - 点、线 - 线、线 - 区、区 - 点、区 - 线、区 - 区。 “ 相接 ” 判断返回值为 true 的情况如下： a) 点 - 线、线 - 点：点与线的首尾点重合； b) 点 - 区、区 - 点：点在区的内外边界上； c) 线 - 区、区 - 线：线与区的交点全部落在区的内外边界上； d) 线 - 线：两线有且仅有一个交点且该交点为两线的公共节点； e) 区 - 区：两区的交点全部落在两区的公共边界上。 | geom ：目标几何对象 |
| TwoSidesLinBuffer( double leftDist, double rightDist, int endCapStyle ) | IGeometry 成功返回缓冲后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象（多边形对象） | 双边缓冲 | leftDist ：左边半径 rightDist ：右边半径 endCapStyle ： 0/1/2-- 圆角 / 垂直 / 平角 |
| Union( IGeometry geom ) | IGeometry 成功返回结果几何，失败返回空，可根据几何类型强转为相应的几何对象 | 同维几何实体间的求并操作，支持的几何实体有单 \ 多点、单 \ 多线、 ( 带洞 ) 单 \ 多区 说明：可以进行 “ 求并 ” 关系判断的参数实体类型组合有：点 - 点、线 - 线、区 - 区。求并结果为两者的求交结果加上对称差结果。 返回结果中若实体个数大于 1 则保持为复合实体，且： a) 点操作时，结果不论是单点还是多点，返回 GeoPoints ； b) 线操作时，结果只有一条线且只有两个顶点时返回 GeoVarLine ，其他情况返回 GeoLines ； c) 区操作时，结果只有单个区时返回 GeoPolygon ，结果有多个区时返回 GeoPolygons 。 | geom ：目标几何对象 |
| Within( IGeometry geom, double tolerance ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 几何对象的被包含判断，空间关系“在内部” ( 被包含 ) 判断，支持的几何实体有单点、单线、单区类型，对多点、多线、多区不做处理 说明：可以进行 “ 在内部 ” 关系判断的参数实体类型组合有：点 - 线、点 - 区、线 - 线、线 - 区、区 - 区。 当 geom 为区时，返回值为 false 的情况包括如下临界情况： a) 落在区 geom 的边界上 ( 带洞区包含内外边界 ) 的点； b) 与区 geom 的边界 ( 带洞区包含内外边界 ) 完全重合的线。 当 geom 为线时，返回值为 true 的情况仅有： a) 当前对象为点时，其与线 geom 的组成节点中非首尾点的重合； b) 当前对象为线时，首先要求当前对象与线 geom 部分或完全重合，然后当前对象与线 geom 除开最后一段重合的部分的节点均要与 geom 的节点重合 ( 如线 A 依次由 A1 ， A2 ， A3 ， A4 组成，最后一段为 A3-A4 ，线 B 由 B1 ， B2 ， B3 组成， A2 与 B1 重合， A3 与 B2 重合， B3 落在 A3-A4 段，则认定 B 在 A 内部，但若 B1 落在 A2-A3 段，则 B 不在 A 内部 ) 。 | geom ：目标几何对象 tolerance ：容差半径 |
| Within( IGeometry geom ) | bool 返回 true 则为被包含，返回 false 则为不被包含 | 重载 . 空间关系“在内部” ( 被包含 ) 判断，支持的几何实体有单点、单线、单区类型，对多点、多线、多区不做处理 说明：可以进行 “ 在内部 ” 关系判断的参数实体类型组合有：点 - 线、点 - 区、线 - 线、线 - 区、区 - 区。 当 geom 为区时，返回值为 false 的情况包括如下临界情况： a) 落在区 geom 的边界上 ( 带洞区包含内外边界 ) 的点； b) 与区 geom 的边界 ( 带洞区包含内外边界 ) 完全重合的线。 当 geom 为线时，返回值为 true 的情况仅有： a) 当前对象为点时，其与线 geom 的组成节点中非首尾点的重合； b) 当前对象为线时，首先要求当前对象与线 geom 部分或完全重合，然后当前对象与线 geom 除开最后一段重合的部分的节点均要与 geom 的节点重合 ( 如线 A 依次由 A1 ， A2 ， A3 ， A4 组成，最后一段为 A3-A4 ，线 B 由 B1 ， B2 ， B3 组成， A2 与 B1 重合， A3 与 B2 重合， B3 落在 A3-A4 段，则认定 B 在 A 内部，但若 B1 落在 A2-A3 段，则 B 不在 A 内部 ) 。 | geom ：目标几何对象 |

### 示例

#### Distance 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects; // 定义变量 IGeometryExp IGeoExp = null ; // 几何空间运算对象 IGeometry Geometry = null ; IGeometry Geometry2 = null ; SFeatureCls VecCls = null ; SFeatureCls VecCls2 = null ; Server Svr = null ; DataBase GDB = null ; long OID2 = 0; long OID = 0; Svr = new Server(); // 打开数据源和数据库 Svr.Connect( "MapGISLocal" , "" , "" ); GDB = Svr.OpenGDB( "Develop" ); // 打开简单要素类 VecCls = new SFeatureCls(GDB); VecCls.Open( "line1" , 0); VecCls2 = new SFeatureCls(GDB); VecCls2.Open( "line2" , 0); OID = 1; // 取 OID 为 1 的 VecCls 简单要素类的对象 Geometry = VecCls.GetGeometry(OID); // 获取对象的几何信息 IGeoExp = (IGeometryExp)Geometry; OID2 = 1; // 取 0ID 为 1 的 VecCls2 简单要素类的对象 Geometry2 = VecCls2.GetGeometry(OID2); // 获取对象的几何信息 // 计算 2 个要素对象之间的距离 double len = IGeoExp.Distance(DistanceType.Min, Geometry2); // 关闭数据 VecCls.Close(); VecCls2.Close(); GDB.Close(); Svr.DisConnect(); |  |

## IGeometry接口

- Kind: `interface`
- API name: `IGeometry`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry/2-IGeometry%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `64ffa462fb0a63f0e3072d8c605259f99423a9285cb62d1b2b327bdaafb5154e`

## IGeometry 接口

基本几何对象基类接口

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回内存空间大小 |
| Type | GeometryType | 只读，返回几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算外包矩形 | 无 |
| Clone() | IGeometry 成功返回新几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 复制 | 无 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| IsInRect( Rect rc, Rect rc1 ) | bool 返回 true 则为在矩形范围内，返回 false 则不在矩形范围内 | 是否在矩形范围内 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 返回 true 则为相交，返回 false 则为不相交 | 是否和矩形相交 示例：请参考 GeoArc 类下的方法 IsInRect 方法示例 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| Save() | byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| ToGeoJSON() | string 成功返回 GeoJOSN 字符串 | 保存为 JSON( 不支持几何注记 ) | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 GeoJOSN 字符串 | 保存为 JSON( 不支持几何注记 ) | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 投影变换 , 涉及椭球转换操作的投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回投影后的几何信息，失败返回空，可根据几何类型强转为相应的几何对象 | 重载 . 投影变换 示例：请参考 GeoVarLine 类的 TransSRS(SRefData,SRefData) 方法示例代码 | srsSref ：源参考系 desSref ：目的参考系 |
