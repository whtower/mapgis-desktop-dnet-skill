# MapGIS.GeoObjects.Geometry3D

- Assembly: `01-MapGIS.GeoObjects`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoObjects.Geometry3D命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoObjects.Geometry3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry3D/0-MapGIS.GeoObjects.Geometry3D%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `74029201e22d9258bfeb176c16bc68d0b2a682a6b708fddafc8adbd302163759`

# MapGIS.GeoObjects.Geometry3D 命名空间

三维几何实体组件，主要是针对三维几何实体对象，提供单体、单面、多体、多面的定义及操作功能。

| 类 | 说明 |
| --- | --- |
| GeoAnyEntity | 单体对象 |
| GeoAnySurface | 单面对象 |
| GeoMultiEntity | 多体对象 |
| GeoMultiSurface | 多面对象 |
| Rect3D | 三维矩形对象类型 |

| 接口 | 说明 |
| --- | --- |
| IGeometry3D | 基本三维几何对象基类接口 |

| 枚举 | 说明 |
| --- | --- |
| Cls3DType | 三维要素类的类型枚举类型 |
| OutFlg3D | 查询对象参数设置 |

## GeoAnyEntity类

- Kind: `class`
- API name: `GeoAnyEntity`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry3D/1-GeoAnyEntity%E7%B1%BB.htm
- Content checksum: `79562ea93eba8e3f600fbf8aac98d2ee62c434853aff602e4015dea559ecf890`

## GeoAnyEntity 类

单体对象

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |
| IGeometry3D | 基本三维几何对象基类接口 |

构造函数： public GeoAnyEntity();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Type | GeometryType | 只读，返回二维几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AppendSurface | GeoAnySurface 成功返回单面对象，失败返回空 | 添加单面 | 无 |
| CalcTextureCoor() | int 成功返回大于 0 ，失败返回小于等于 0 | 计算默认纹理坐标（当且仅当没有纹理坐标的时候才进行计算） | 无 |
| CalcTextureCoorMap( List<int> symIndexList, EntityInfo info ) | int 成功返回大于 0 ，失败返回小于等于 0 | 根据体的符号子项引用计算纹理坐标的映射关系 | symIndexList ：体的符号子项引用序列 info ：体图形参数 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算矩形范围 | 无 |
| CalRect3D() | Rect3D 成功返回要素范围，失败返回空 | 计算三维要素范围 | 无 |
| CalSurfArea() | double 面积 | 计算面积 | 无 |
| CalVolume() | double 体积 | 计算体积 | 无 |
| Clone() | IGeometry 成功返回新几何对象 | 复制 | 无 |
| DelSurface( int idx ) | int 成功返回 1 ，失败返回 0 | 删除单面 | idx ：要删除的单面的序号 |
| Dispose() | 无 | 销毁对象 | 无 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| GetBoundary() | IGeometry 成功返回边界对象 | 获取几何边界 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| GetSurface( int idx ) | GeoAnySurface 成功返回单面对象，失败返回空 | 获取指定序号的单面 | idx ：要获取的单面的序号 |
| GetSurfaceNum() | int 成功返回体中单面个数，失败返回 0 | 获取单体中单面的个数 | 无 |
| HasSymbolSubInfo( EntityInfo info ) | bool 关联了符号子项返回 true ，没有关联符号子项返回 false | 判断是否关联符号子项 | info: 体图形参数 |
| InverseTextureCoorMap( EntityInfo inf, ref List<int> symIndexList ) | int 成功返回大于 0 ，失败返回小于等于 0 | 根据纹理坐标的映射关系反算体的符号子项引用 | inf ：体图形参数 symIndexList ：【输出】面的符号子项引用 |
| IsInRect( Rect rc, Rect rc1 ) | bool 在返回 true ，不在返回 false | 是否在矩形范围内 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 相交返回 true ，不相交返回 false | 是否和矩形相交 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| Move( double dx, double dy, double dz ) | GeoAnyEntity 成功返回单体对象 | 根据多边形构造体 ( 支持带洞的多边形 ) 体平移 | dx ：点 X 坐标 dy ：点 Y 坐标 dz ：点 Z 坐标 |
| New( int surfaceNum ) | int 成功返回 1 ，失败返回 0 | 为单体申请内存 | surfaceNum ：单体中单面的个数 |
| Rotate( Dot3D center, double angx, double angy, double angz ) | GeoAnyEntity 成功返回单体对象 | 体旋转 | center ：旋转距离 angx ：旋转点 X 坐标 angy ：旋转点 Y 坐标 angz ：旋转点 Z 坐标 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| Scale( Dot3D center, double dx, double dy, double dz ) | GeoAnyEntity 成功返回缩放后的单体对象 | 体缩放 | center ：中心点 dx ： X 缩放比例 dy ： Y 缩放比例 dz ： Z 缩放比例 |
| SetDefaultSymbolSubInfo( EntityInfo info ) | 无 | 设置默认符号子项对应关系 | info: 设置默认对应关系的图形参数 |
| ToGeoJSON() | string 成功返回 JSON 格式 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 JSON 格式 | 保存为JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回结果几何，失败返回空 | 重载 . 投影变换 | srsSref ：源参考系 desSref ：目标参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回结果几何，失败返回空 | 重载 . 投影变换 | srsSref ：源参考系 desSref ：目的参考系 |

## GeoAnySurface类

- Kind: `class`
- API name: `GeoAnySurface`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry3D/1-GeoAnySurface%E7%B1%BB.htm
- Content checksum: `79731e41bea308896045e258e69023b5be8225ad36d3de6e803455eb2f8cba3e`

## GeoAnySurface 类

单面对象

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |
| IGeometry3D | 基本三维几何对象基类接口 |

构造函数： public GeoAnySurface();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Type | GeometryType | 只读，返回二维几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CalculateSize() | bool 成功返回 true ，失败返回 false | 计算字段头需要占用的存储空间 | 无 |
| CalcTextureCoor() | int 成功返回大于 0 ，失败返回小于等于 0 | 计算默认纹理坐标（当且仅当没有纹理坐标的时候才进行计算） | 无 |
| CalcTextureCoorMap( int symIndex, SurfaceInfo info ) | int 成功返回大于 0 ，失败返回小于等于 0 | 根据面的符号子项引用计算纹理坐标的映射关系 | symIndex ：面的符号子项引用 info ：面图形参数 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算矩形范围 | 无 |
| CalRect3D() | Rect3D 成功返回要素范围，失败返回空 | 计算三维要素范围 | 无 |
| CalSurfArea() | double 面积 | 计算面积 | 无 |
| Clone() | IGeometry 成功返回新几何对象 | 复制 | 无 |
| DelColor() | int 成功返回 1 ，失败返回 0 | 删除面中的颜色信息 | 无 |
| DelNormalVector() | int 成功返回 1 ，失败返回 0 | 删除面中的法向量信息 | 无 |
| DelTexturePosition() | int 成功返回 1 ，失败返回 0 | 删除面中的纹理坐标信息 | 无 |
| DelTopo() | int 成功返回 1 ，失败返回 0 | 删除面中的三角形拓扑信息 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| GetBoundary() | IGeometry 成功返回边界对象 | 获取几何边界 | 无 |
| GetColor() | uint[] 成功返回顶点颜色信息，失败返回空 | 获取面中顶点颜色 | 无 |
| GetNormalVector() | Dot3D 成功返回顶点法向量，失败返回空 | 获取面中顶点法向量 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| GetPointNum() | int 成功返回点个数，失败返回 0 | 获取面中点的个数 | 无 |
| GetPoints() | Dot3D 成功返回点序列，失败返回空 | 获取面中点序列 | 无 |
| GetTextureLayerNum() | int 成功返回纹理分层数，失败返回 -1 | 获取面中纹理阶段分层数 | 无 |
| GetTexturePosition( int texturelayerNum ) | Dots 成功返回纹理坐标，失败返回空 | 获取面中纹理坐标 | texturelayerNum ：纹理阶段号 |
| GetTopo() | uint[] 成功返回三角形拓扑每三个作为一个三角形对象，失败返回空 | 获取面中三角形拓扑序列 | 无 |
| GetTriangleNum() | int 成功返回三角形个数，失败返回－ 1 | 获取面中三角形个数 | 无 |
| GetTriangles() | uint[] 成功返回三角形序列每三个作为一个三角形对象，失败返回空 | 获取面中三角形序列 | 无 |
| HasColor() | int 成功返回大于 0 为拥有，失败返回小于等于 0 为没有 | 是否拥有顶点颜色信息 | 无 |
| HasNormalVector() | int 成功返回大于 0 为拥有，失败返回小于等于 0 为没有 | 是否拥有顶点法向量信息 | 无 |
| HasTexturePosition() | int 成功返回大于 0 为拥有，失败返回小于等于 0 为没有 | 是否拥有纹理坐标信息 | 无 |
| HasTopo() | int 成功返回大于 0 为拥有，失败返回小于等于 0 为没有 | 是否拥有三角形拓扑信息 | 无 |
| InverseTextureCoorMap( SurfaceInfo info, ref int symIndex ) | int 成功返回大于 0 ，失败返回小于等于 0 | 根据纹理坐标的映射关系反算面的符号子项引用 | info ：面图形参数 symIndex ：面的符号子项引用 |
| IsInRect( Rect rc, Rect rc1 ) | bool 在返回 true ，不在返回 false | 是否在矩形范围内 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 相交返回 true ，不相交返回 false | 是否和矩形相交 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| Move( double dx, double dy, double dz ) | GeoAnySurface 成功返回单面对象 | 面平移 | dx: x 方向平移值 dy: y 方向平移值 dz: z 方向平移值 |
| New( int pntNum, int triangleNum, int texturelayerNum ) | int 成功返回 1 ，失败返回 0 | 构建面所要存放的内存 | pntNum ：面中点的个数 triangleNum ：面中三角形个数 texturelayerNum ：面中纹理阶段数 |
| Rotate( Dot3D center, double angx, double angy, double angz ) | GeoAnySurface 成功返回单面对象 | 面旋转 | center: 旋转中心点 angx: x 方向旋转角度 angy: y 方向旋转角度 angz: z 方向旋转角度 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| Scale( Dot3D center, double dx, double dy, double dz ) | GeoAnySurface 成功返回缩放的单面对象 | 面缩放 | center: 缩放中心点 dx: x 方向缩放比例 dy: y 方向缩放比例 dz: z 方向缩放比例 |
| Set ( Dots3D dots, uint[] triangles, uint[] topo, uint[] colors, Dots3D normals, int texturelayerNum, Dots texturePos ) | int 成功返回大于 0 ，失败返回小于等于 0 | 设置面信息 | dots ：面中点序列 triangles ：面中三角形序列，每三个值构成一个三角形 topo ：面中三角形拓扑序列，每三个值构成一个三角形拓扑信息 , 可为空 colors ：面中顶点颜色信息，可为空 normals ：面中顶点法向量信息，可为空 texturelayerNum ：纹理阶段层数 texturePos ：纹理坐标，可为空 |
| SetDefaultSymbolSubInfo( SurfaceInfo info ) | 无 | 设置默认符号子项对应关系 | info: 设置默认对应关系的图形参数 |
| ToGeoJSON() | string 成功返回 JSON 格式 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 JSON 格式 | 保存为JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回结果几何，失败返回空 | 重载 . 投影变换 | srsSref ：源参考系 desSref ：目标参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回结果几何，失败返回空 | 重载 . 投影变换 | srsSref ：源参考系 desSref ：目的参考系 |

### 示例

#### Set 方法示例

此示例代码主要是介绍设置面信息方法的使用

| C# |
| --- |
| namespace MapGIS.GeoObjects.Geometry3D ； private void 围墙 ToolStripMenuItem_Click( object sender, EventArgs e) { Server svr = new Server(); svr.Connect( "mapgislocal" , "" , "" ); DataBase db = svr.OpenGDB( " 三维测试 " ); // 创建地上景观基本面模型 SFeatureCls fcls3D = new SFeatureCls(db); fcls3D.Create( "WallModel06" , GeomType.Surface, 0, 0, null ); // 设置面图形信息对象 SurfaceInfo surInfo = new SurfaceInfo(); surInfo.LibID = 0; surInfo.FillColor = 9; surInfo.PatID = 30000032; surInfo.TransparentColor = 10; surInfo.TextureScale = 10; // 定义变量 Dots3D Dots3d = null ; Dot3D dot1 = null ; Dot3D dot2 = null ; Dot3D dot3 = null ; Dot3D dot4 = null ; Dots dots = null ; Dot d1 = null ; Dot d2 = null ; Dot d3 = null ; Dot d4 = null ; #region 创建 4 个面 for ( int i = 0; i <= 600; i += 600) { // 面对象 GeoAnySurface surface1 = new GeoAnySurface(); //3 维点集 Dots3d = new Dots3D(); //dot1 = new Dot3D(0 + i, 0, 20); //dot2 = new Dot3D(0 + i, 400, 20); //dot3 = new Dot3D(400 + i, 400, 20); //dot4 = new Dot3D(400 + i, 0, 20); dot1 = new Dot3D(0 + i, 0, 20); dot2 = new Dot3D(0 + i, 400, 20); dot3 = new Dot3D(0 + i, 400, 420); dot4 = new Dot3D(0 + i, 0, 420); Dots3d.Append(dot1); Dots3d.Append(dot2); Dots3d.Append(dot3); Dots3d.Append(dot4); // 面中三角形序列 uint [] Triangles = { 0, 1, 2, 2, 3, 0 }; // 纹理坐标点集 dots = new Dots(); d1 = new Dot(0, 0); d2 = new Dot(1, 0); d3 = new Dot(0, 1); d4 = new Dot(1, 1); dots.Append(d1); dots.Append(d2); dots.Append(d3); dots.Append(d4); // 设置面几何信息 int irtn = surface1.Set(Dots3d, Triangles, null , null , null , 1, dots); if (irtn > 0) { // 设置纹理 surInfo.PatID = 30000033; // 添加面 fcls3D.Append(surface1, null , surInfo); } } for ( int i = 0; i <= 600; i += 600) { // 面对象 GeoAnySurface surface1 = new GeoAnySurface(); //3 维点集 Dots3d = new Dots3D(); dot1 = new Dot3D(0 + i, 600, 20); dot2 = new Dot3D(0 + i, 1000, 20); dot3 = new Dot3D(400 + i, 1000, 20); dot4 = new Dot3D(400 + i, 600, 20); Dots3d.Append(dot1); Dots3d.Append(dot2); Dots3d.Append(dot3); Dots3d.Append(dot4); // 面中三角形序列 uint [] Triangles = { 0, 1, 2, 2, 3, 0 }; // 纹理坐标点集 dots = new Dots(); d1 = new Dot(0, 0); d2 = new Dot(1, 0); d3 = new Dot(0, 1); d4 = new Dot(1, 1); dots.Append(d1); dots.Append(d2); dots.Append(d3); dots.Append(d4); // 设置面几何信息 int irtn = surface1.Set(Dots3d, Triangles, null , null , null , 1, dots); if (irtn > 0) { // 设置纹理 surInfo.PatID = 30000034; // 添加面 fcls3D.Append(surface1, null , surInfo); } } #endregion if (fcls3D.HasOpen()) { MessageBox.Show( " 创建墙面成功 " ); ShowLayer(fcls3D, this .sceneCtrl); } else { MessageBox.Show( " 创建墙面失败 " ); } return ; } |

备注： 此处代码只是介绍 GeoAnySurface 的设置面信息方法的使用，完整示例请参考 LandScapeModel 。

## GeoMultiEntity类

- Kind: `class`
- API name: `GeoMultiEntity`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry3D/1-GeoMultiEntity%E7%B1%BB.htm
- Content checksum: `5f90dc153b690a3411f72bc21811ead6e75501276a6222988139c6f43ef97c19`

## GeoMultiEntity 类

多体对象

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |
| IGeometry3D | 基本三维几何对象基类接口 |

构造函数： public GeoMultiEntity();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Type | GeometryType | 只读，返回二维几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append | GeoAnyEntity 成功返回添加的单体对象内存，失败返回空 | 添加单体对象 | 无 |
| CalcTextureCoor() | int 成功返回大于 0 ，失败返回小于等于 0 | 计算默认纹理坐标（当且仅当没有纹理坐标的时候才进行计算） | 无 |
| CalcTextureCoorMap( List<int> symIndexList, EntityInfo info ) | int 成功返回大于 0 ，失败返回小于等于 0 | 根据体的符号子项引用计算纹理坐标的映射关系 | symIndexList ：体的符号子项引用序列 info ：体图形参数 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算矩形范围 | 无 |
| CalRect3D() | Rect3D 成功返回要素范围，失败返回空 | 计算三维要素范围 | 无 |
| CalSurfArea() | double 面积 | 计算面积 | 无 |
| CalVolume() | double 体积 | 计算体积 | 无 |
| Clone() | IGeometry 成功返回新几何对象 | 复制 | 无 |
| Del( int idx ) | int 成功返回 1 ，失败返回 0 | 删除指定序号的单体对象 | idx ：单体序号 |
| Dispose() | 无 | 销毁对象 | 无 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Get( int idx ) | GeoAnyEntity 成功返回单体对象，失败返回空 | 获取指定序号的单体对象 | idx ：单体序号 |
| GetNum() | int 成功返回单体个数，失败返回 0 | 获取多体中单体个数 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| HasSymbolSubInfo( EntityInfo info ) | bool 是返回 true ，否返回 false | 判断是否关联符号子项 | info: 体图形参数 |
| InverseTextureCoorMap( EntityInfo inf, ref List<int> symIndexList ) | int 成功返回大于 0 ，失败返回小于等于 0 | 根据纹理坐标的映射关系反算体的符号子项引用 | inf ：体图形参数 symIndexList ：面的符号子项引用 |
| IsInRect( Rect rc, Rect rc1 ) | bool 在返回 true ，不在返回 false | 是否在矩形范围内 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 相交返回 true ，不相交返回 false | 是否和矩形相交 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| Move( double dx, double dy, double dz ) | GeoMultiEntity 成功返回多体对象 | 体平移 | dx ：点 X 坐标 dy ：点 Y 坐标 dz ：点 Z 坐标 |
| New( int num ) | int 成功返回 1 ，失败返回 0 | 为多体申请 num 个单体内存 | num ：单体个数 |
| Rotate( Dot3D center, double angx, double angy, double angz ) | GeoMultiEntity 成功返回多体对象 | 体旋转 | center ：旋转距离 angx ：旋转点 X 坐标 angy ：旋转点 Y 坐标 angz ：旋转点 Z 坐标 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| Scale( Dot3D center, double dx, double dy, double dz ) | GeoMultiEntity 成功返回缩放的多体对象 | 体缩放 | center ：中心点 dx ： X 缩放比例 dy ： Y 缩放比例 dz ： Z 缩放比例 |
| SetDefaultSymbolSubInfo( EntityInfo info ) | 无 | 设置默认符号子项对应关系 | info: 设置默认对应关系的图形参数 |
| ToGeoJSON() | string 成功返回 JSON 格式 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 JSON 格式 | 保存为JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回结果几何，失败返回空 | 重载 . 投影变换 | srsSref ：源参考系 desSref ：目标参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回结果几何，失败返回空 | 重载 . 投影变换 | srsSref ：源参考系 desSref ：目的参考系 |

## GeoMultiSurface类

- Kind: `class`
- API name: `GeoMultiSurface`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry3D/1-GeoMultiSurface%E7%B1%BB.htm
- Content checksum: `b9dd785be0fd80be73c0d7b7726cf1fc8e713ac9f05d1497c3b70bd5b5ec5596`

## GeoMultiSurface 类

多面对象

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |
| IGeometry3D | 基本三维几何对象基类接口 |

构造函数： public GeoMultiSurface();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Dimension | GeometryDimension | 只读，维数 |
| IsEmpty | bool | 只读，是否为空 |
| Length | int | 只读，返回数据长度 |
| Type | GeometryType | 只读，返回二维几何对象类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append | GeoAnySurface 成功返回添加的单面对象内存，失败返回空 | 添加单面对象 | 无 |
| CalcTextureCoor() | int 成功返回大于 0 ，失败返回小于等于 0 | 计算默认纹理坐标（当且仅当没有纹理坐标的时候才进行计算） | 无 |
| CalcTextureCoorMap( List<int> symIndexList, SurfaceInfo info ) | int 成功返回大于 0 ，失败返回小于等于 0 | 根据面的符号子项引用计算纹理坐标的映射关系 | symIndexList ：面的符号子项引用序列 info ：面图形参数 |
| CalRect() | Rect 成功返回外包矩形范围，失败返回空 | 计算矩形范围 | 无 |
| CalRect3D() | Rect3D 成功返回要素范围，失败返回空 | 计算三维要素范围 | 无 |
| CalSurfArea() | double 面积 | 计算面积 | 无 |
| Clone() | IGeometry 成功返回新几何对象 | 复制 | 无 |
| Del( int idx ) | int 成功返回 1 ，失败返回 0 | 删除指定序号的单面对象 | idx ：要删除的单面序号 |
| Dispose() | 无 | 销毁对象 | 无 |
| Empty() | bool 成功返回 true ，失败返回 false | 清空对象 | 无 |
| Get( int idx ) | GeoAnySurface 成功返回指定序号的单面对象，失败返回空 | 获取指定序号的单面对象 | idx ：要获取的单面序号 |
| GetBoundary() | IGeometry 成功返回边界对象 | 获取几何边界 | 无 |
| GetNum() | int 成功返回单面个数，失败返回 0 | 获取多面中单面个数 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| HasSymbolSubInfo( SurfaceInfo info ) | bool 是返回 true ，否返回 false | 判断是否关联符号子项 | info: 面图形参数 |
| InverseTextureCoorMap( SurfaceInfo info, ref List<int> symIndexList ) | int 成功返回大于 0 ，失败返回小于等于 0 | 根据纹理坐标的映射关系反算面的符号子项引用 | info ：面图形参数 symIndexList ：面的符号子项引用 |
| IsInRect( Rect rc, Rect rc1 ) | bool 在返回 true ，不在返回 false | 是否在矩形范围内 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| IsInterRect( Rect rc, Rect rc1 ) | bool 相交返回 true ，不相交返回 false | 是否和矩形相交 | rc ：矩形范围 rc1 ：几何对象外包矩形 , 可为空 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| Move( double dx, double dy, double dz ) | GeoMultiSurface 成功返回多面对象 | 根据多边形构造面 ( 多面 , 含顶底面以及侧面 ) 面平移 | dx ：点 X 坐标 dy ：点 Y 坐标 dz ：点 Z 坐标 |
| New( int num ) | int 成功返回 1 ，失败返回 0 | 为构建多面申请内存 | num ：多面中单面的个数 |
| Rotate( Dot3D center, double angx, double angy, double angz ) | GeoMultiSurface 成功返回多面对象 | 面旋转 | center ：旋转距离 angx ：旋转点 X 坐标 angy ：旋转点 Y 坐标 angz ：旋转点 Z 坐标 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| Scale( Dot3D center, double dx, double dy, double dz ) | GeoMultiSurface 成功返回缩放的多面对象 | 面缩放 | center ： dx ： dy ： dz ： |
| SetDefaultSymbolSubInfo( SurfaceInfo info ) | 无 | 设置默认符号子项对应关系 | info: 设置默认对应关系的图形参数 |
| ToGeoJSON() | string 成功返回 JSON 格式 | 保存为 JSON | 无 |
| ToGeoJSON( int coordPrecision ) | string 成功返回 JSON 格式 | 保存为JSON | coordPrecision: 坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| TransSRS( SRefData srsSref, SRefData desSref, ElpTransParam param ) | IGeometry 成功返回结果几何，失败返回空 | 重载 . 投影变换 | srsSref ：源参考系 desSref ：目标参考系 param ：椭球实体转换参数对象 |
| TransSRS( SRefData srsSref, SRefData desSref ) | IGeometry 成功返回结果几何，失败返回空 | 重载 . 投影变换 | srsSref ：源参考系 desSref ：目的参考系 |

## Rect3D类

- Kind: `class`
- API name: `Rect3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry3D/1-Rect3D%E7%B1%BB.htm
- Content checksum: `8424abed9c83af875dde9e8b16d0fa080a5ebfe4885ed4ee566e7d1f1620db2f`

## Rect3D 类

三维矩形对象类型

构造函数： public Rect3D();

构造函数： public Rect3D(double xmin,double ymin,double zmin,double xmax,double ymax,double zmax) ；

| 参数 | 描述 |
| --- | --- |
| xmin | X 方向的最小值 |
| ymin | Y 方向的最小值 |
| zmin | Z 方向的最小值 |
| xmax | X 方向的最大值 |
| ymax | Y 方向的最大值 |
| zmax | Z 方向的最大值 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| XMax | double | 可读写， X 方向最大值 |
| XMin | double | 可读写， X 方向的最小值 |
| YMax | double | 可读写， Y 方向最大值 |
| YMin | double | 可读写， Y 方向的最小值 |
| ZMax | double | 可读写， Z 方向最大值 |
| ZMin | double | 可读写， Z 方向的最小值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | Rect3D 成功返回返回一个新的 Rect3D 对象，失败返回空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| Save() | Byte[] 成功返回二进制字节流数组，失败返回空 | 保存为二进制字节流 | 无 |
| ToString() | string 成功返回字符串 | 转为字符串 | 无 |

## IGeometry3D接口

- Kind: `interface`
- API name: `IGeometry3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry3D/2-IGeometry3D%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `e57bab38245b8df2c8bf621d87766ce61fcb29e3670836987d34e4f08c0c3009`

## IGeometry3D 接口

基本三维几何对象基类接口

| 接口 | 描述 |
| --- | --- |
| IGeometry | 基本几何对象基类接口 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CalRect3D() | Rect3D 成功返回三维要素范围，失败返回 null | 计算三维要素范围 | 无 |
| GetBoundary() | IGeometry 成功返回 边界对象 | 获取几何边界 | 无 |

## Cls3DType枚举

- Kind: `enum`
- API name: `Cls3DType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry3D/4-Cls3DType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `a4b63c7ff59e83cf6db3f7c5e225a55cc95a823d064eaa808759b940014d764c`

## Cls3DType 枚举

三维要素类的类型枚举类型

### 成员

| 成员 | 说明 |
| --- | --- |
| FCLS_SENTITY | 体类型 |
| FCLS_SSURFACE | 面类型 |
| Unknown | 未知类型 |

## OutFlg3D枚举

- Kind: `enum`
- API name: `OutFlg3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Geometry3D/4-OutFlg3D%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `10a455a89f67bf278ebaa8350023f7f9e466f02f659c5f38ee6f47dd4b520d71`

## OutFlg3D 枚举

查询对象参数设置

### 成员

| 成员 | 说明 |
| --- | --- |
| REG3D_CONTAIN | 查询对象完全在多边形内 |
| REG3d_DISJOINT | 查询对象完全在多边形外 |
| REG3D_MBR_OVERLAP | 查询对象的最小外包络矩形与多边形相交 |
| REG3D_OVERLAP | 查询对象与多边形相交 |
| Unknown | 未知类型 |
