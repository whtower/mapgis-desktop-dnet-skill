# MapGIS.G3DAnalysis.ModelCut

- Assembly: `06-MapGIS.G3DAnalysis`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.G3DAnalysis.ModelCut命名空间

- Kind: `namespace`
- API name: `MapGIS.G3DAnalysis.ModelCut`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.ModelCut/0-MapGIS.G3DAnalysis.ModelCut%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `4bd9c0db046d244cfafc0b9c382fb077a2670a90d6da860d1d06ccef4fd609a9`

# MapGIS.G3DAnalysis.ModelCut 命名空间

三维切割

| 类 | 说明 |
| --- | --- |
| G3DModelCut | 三维模型切割类 |

| 委托 | 说明 |
| --- | --- |
| G3DModelCut.CutHandle | 三维模型切割事件处理函数 |
| G3DModelCut.CutProHandler | 三维模型切割回调事件， CLI 层要素批量切割时，记录切割进度 |

## G3DmodelCut类

- Kind: `class`
- API name: `G3DmodelCut`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.ModelCut/1-G3DmodelCut%E7%B1%BB.htm
- Content checksum: `a7a9fc2a57230c36497a5f8d8a13407b82059823a964978112cb3486a16a271c`

## G3DmodelCut 类

三维模型切割类

构造函数： public G3DModelCut();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CommonEntitys( GeoAnyEntity entityA, GeoAnyEntity entityB, GeoMultiEntity resultEntity ) | int 成功返回大于 0 ，失败返回小于等于 0 | 求两个体的公共部分 | entityA ：目标体 entityB ：目标体 resultEntity ：两个体的公共体 |
| CommonSurfaces( GeoAnySurface surfaceA, GeoAnySurface surfaceB, GeoAnySurface totalSurf ) | int 成功返回大于 0 ，失败返回小于等于 0 | 求两个面的公共部分 | surfaceA ：目标面 surfaceB ：目标面 totalSurf ：两个面的公共面 |
| CutEntityByGeomtry( GeoAnyEntity entityA, GeoAnySurface surfaceB, GeoMultiEntity resultEntityA, double tolerance, sbyte topBuildFlag ) | int 成功返回大于 0 ，失败返回小于等于 0 | 几何切割体，主要是面切割体 | entityA ：用来被切割的体要素 surfaceB ：切割的面要素 resultEntityA ：切割后的结果集 tolerance ：对函数进行描述说明 topBuildFlag ：对函数进行描述说明 |
| CutGeometryByGeometry ( IGeometry3D geomA, GeomInfo infoA, IGeometry cutGeom, Dot3D refDot, IGeometry3D resGeom1, GeomInfo resInfo1, IGeometry3D resGeom2, GeomInfo resInfo2 ) | int 切割成功返回 1 ；不相交，与参考点同侧返回 -1 ；不相交，与参考点异侧返回 -2 ；切割失败返回 0 。 | 几何切割几何，主要是面或体切割面、体、多面或多体 | geomA ：被切割对象，支持面、体、多面或多体，不能传空 infoA ：被切割对象的图形参数 cutGeom ：切割对象，支持面或体，不能传空 refDot ：分边参考点 , 可以传空 resGeom1 ：与参考点同侧的切割结果 1 ，类型与被切割对象相同，如果不需要可以传空 resInfo1 ：切割对象 1 的图形参数，如果不需要切割结果 1 可以传空 resGeom2 ：与参考点异侧的切割结果 2 ，类型与被切割对象相同，如果不需要可以传空 resInfo2 ：切割对象 2 的图形参数，如果不需要切割结果 1 可以传空 |
| CutGeomtryByPlane( IGeometry3D geomA, Dot3D orgDot, Dot3D normalDot, IGeometry3D resultGeom ) | int 成功返回大于 0 ，失败返回小于等于 0 | 平面切割几何 | geomA ：用来被切割的几何，主要是面或体两种类型，不能为 null orgDot ：平面的原点，不能为 null normalDot ：平面的法向量，和原点一起组成一个平面，不能为 null resultGeom ：用来存放切割后生成的几何，主要是多面或者多体类型。可以为 null |
| CutSFCls ( SFeatureCls sfclsA, IGeometry3D cutObj, Dot3D refDot, SFeatureCls resultSFclsA, GeomInfo infoA, SFeatureCls resultSFclsB, GeomInfo infoB ) | int 成功返回 1 ，失败返回 0 | 批量切割面简单要素类 | sfclsA ：被切割的要素类 cutObj ：切割对象 B refDot ：参考点 resultSFclsA ：用来存放 A 被切割后，剩余的面 A 的要素类 infoA ： A 被切割后，剩余的面 A1 的符号参数 resultSFclsB ：用来存放 A 被切割后，剩余的面 B 的要素类 infoB ： A 被切割后，剩余的面 B 的符号参数 |
| CutSFClsByGeometry3D ( SFeatureCls sfcls, IGeometry3D cutObj, DataBase dataBase, int dsID, int saveMdl, string mdlNamePrefix, ref List<int> mdlClsIDs, int saveSect, string sectNamePrefix, ref List<int> sectClsIDs, int saveReg, string regNamePrefix, ref List<int> regClsIDs, double dScalX, double dScalY ) | int 成功返回 1 ，失败返回 0 | 面，多面，体，多体切割面或体简单要素类，支持保存切割后模型，切割剖面等。 | sfcls ：被切割的面或体简单要素类 cutObj ：切割对象，支持面，多面，体，多体 dataBase ：保存切割后模型或剖面的数据库对象，与 mdlClsIDs 和 sectClsIDs 中简单要素类一致，如果传空则从 sfcls 中获取。 dsID ：内部自动创建简单要素类时数据集 ID ，可以传 0 。 saveMdl ：保存切割后模型的标识。大于 0 ，保存模型 ; 等于 0 ，不保存模型。 mdlNamePrefix ：内部自动创建简单要素类时模型名称前缀，可以传空。 mdlClsIDs ：传入传出切割后模型的简单要素类 ID 列表， 如果不保存模型可以传空。如果需要将模型保存到指定的简单要素类中，则上层接口调用者创建好简单要素类，传入 ID 列表；也可以传入地理数据库，数据集 ID 和简单要素类名称前缀，内部自动创建若干个简单要素类。 saveSect ：保存切割后剖面的标识，对切割体时有效。大于 0 ，保存剖面；等于 0 ，不保存剖面。 sectNamePrefix ：内部自动创建简单要素类时剖面名称前缀，可以传空。 sectClsIDs ：传入传出切割后剖面的简单要素类 ID 列表， 如果不保存剖面可以传空。如果需要将剖面保存到指定的简单要素类中，则上层接口调用者创建好简单要素类，传入 ID 列表；也可以传入地理数据库，数据集 ID 和简单要素类名称前缀，内部自动创建若干个简单要素类。 saveReg ：保存切割后二维剖面的标识，对切割体时有效。大于 0 ，保存二维剖面；等于 0 ，不保存二维剖面。 regNamePrefix ：内部自动创建二维剖面简单要素类时二维剖面名称前缀，可以传空。 regClsIDs ： 传入传出切割后二维剖面的简单要素类 ID 列表，如果不保存剖面可以传空。如果需要将剖面保存到指定的简单要素类中，则上层接口调用者创建好简单要素类，传入 ID 列表；也可以传入地理数据库，数据集 ID 和简单要素类名称前缀，内部自动创建若干个简单要素类。 dScalX ：二维剖面横向比例尺 dScalY ：二维剖面纵向比例尺 |
| Dispose() | 无 | 销毁对象 | 无 |
| static ExportLinToFile( IGeometry geoLin, string path ) | int 成功返回 1 ，失败返回 0 | 将线保存成 pat 文件（与路径漫游格式相同） | geoLin ：三维线数据 path ： pat 文件全路径 |
| static ExportSFClsToTmFile( SFeatureCls sfcls, string path ) | int 成功返回 1 ，失败返回 0 | 导出三维简单要素类为 TM 文件 | sfcls ：面简单要素类 path ： tm 文件全路径 |
| FillSurfaceByLines( List< Dot3D > dotList1, List< Dot3D > dotList2, out GeoAnySurface anySurface ) | int 成功返回 1 ，失败返回 0 | 封闭的两条轮廓线构曲面 | dotList1 ：轮廓线 dotList2 ：轮廓线 anySurface ：由轮廓线拼接的构造面 |
| FillSurfaceByOneLine( List< Dot3D > dotList, ref GeoAnySurface anySurface ) | int 成功返回大于 0 ，失败返回小于等于 0 | 封闭的单条轮廓线构面 | dotList ：线数据 anySurface ：曲面 |
| FuseEntitys( GeoAnyEntity entityA, GeoAnyEntity entityB, GeoMultiEntity resultEntity ) | int 成功返回大于 0 ，失败返回小于等于 0 | 求两个体的融合 | entityA ：目标体 entityB ：目标体 resultEntity ：两个体的融合体 |
| FuseSurfaces( GeoAnySurface surfaceA, GeoAnySurface surfaceB, GeoAnySurface totalSurf ) | int 成功返回大于 0 ，失败返回小于等于 0 | 求两个面的融合面 | surfaceA ：目标面 surfaceB ：目标面 totalSurf ：两个面的融合面 |
| static GetCloseLinByLinAndRect( ref Dots closeLin, Dots lin, Rect rect ) | int 成功返回 1 ，失败返回小于 0 | 线与矩形范围叠加分析，获取封闭的一圈线 | closeLin ：计算的封闭线 lin ：线 rect ：矩形范围 |
| ModifyModelTexcoordByGeometry3D( DataBase dataBase, List<int> mdlClsIDs, IGeometry3D geoObj ) | int 成功返回 1 ，失败返回 0 | 根据几何的纹理坐标，修改已知模型上的纹理坐标 | dataBase: 数据库 mdlClsIDs: 体简单要素类 ID 列表 geoObj: 切割面模型，多面解构 |
| static PathFileToLin( string path, IGeometry geoLin ) | int 成功返回大于 0 ，失败返回小于等于 0 | 导入 pat 文件为线 | path ： pat 文件全路径 geoLin ：三维线数据 |
| SectionSurfaces( GeoAnySurface surfaceA, GeoAnySurface surfaceB, GeoLines lins ) | int 成功返回大于 0 ，失败返回小于等于 0 | 求面的交线 | surfaceA ：目标面 surfaceB ：目标面 lins ：两个面的交线 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event G3DModelCut.CutHandle CutMsg | 事件 CutMsg | 无 |
| public event G3DModelCut.CutProHandler CutProgress | 切割进度 | 无 |

### 示例

#### CutGeometryByGeometry 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry3D; using MapGIS.G3DAnalysis.ModelCut; using MapGIS.GeoObjects.Geometry; using MapGIS.G3DAnalysis.GeoModeling; Server svr = new Server(); // 连接数据源 svr.Connect( "MapGISLocal" , "" , "" ); DataBase db = svr.OpenGDB( " 示例数据 " ); if (db != null ) { // 该示例是以 Z 轴为切割轴实现圆柱体切割功能 SFeatureCls srcsfcls = new SFeatureCls(db); // 打开被切割简单要素类 bool rtn = srcsfcls.Open( " 景观 _ 模型 " , 0); if (rtn) { // 创建结果简单要素类对象，为剖切模型的结果简单要素类 1 。其中创建的两个结果类必须保存在数据库同一目录下 SFeatureCls leftSfcls = new SFeatureCls(); int leftClsID = leftSfcls.Create( "gdbp://MapGisLocal/ 示例数据 /sfcls/ 景观 _ 模型 _ 圆柱体切割 cutA" , srcsfcls.GeomType); // 创建结果简单要素类对象，为剖切模型的结果简单要素类 2 SFeatureCls rightSfcls = new SFeatureCls(); int rightClsID = rightSfcls.Create( "gdbp://MapGisLocal/ 示例数据 /sfcls/ 景观 _ 模型 _ 圆柱体切割 cutB" , srcsfcls.GeomType); // 创建三维模型切割对象 G3DModelCut modelCut = new G3DModelCut(); // 构建切割圆柱体对象 GeoCir cir = new GeoCir(); // 设置切割圆柱参数，中心点及圆柱半径 cir.Set( new Dot(75.4399, 90.382), 50); cir.DisperseToDots(10.97 / Math.Min(386, 437) * 20); GeoLines lines = new GeoLines(); lines.Append(cir); GeoPolygon polygon = new GeoPolygon(); polygon.Append(lines); // 构建圆柱体 GeoAnyEntity entity = new GeoAnyEntity(); GeoModelCommon.CreateClosedSurByReg(entity, polygon, ( float )31.5, ( float )-5.25, null , 1); IGeometry3D geomtry = entity; if (geomtry != null ) { GeomInfo gInfo1 =srcsfcls.GetInfo(15); GeomInfo gInfo2 = srcsfcls.GetInfo(15); GeoMultiSurface geomA =srcsfcls.GetGeometry(15) as GeoMultiSurface; GeoMultiSurface resGeom1= new GeoMultiSurface (); GeoMultiSurface resGeom2= new GeoMultiSurface (); Dot3D refDot= new Dot3D (0,0,0); int i = modelCut.CutGeometryByGeometry(geomA, srcsfcls.GetInfo(1), geomtry, refDot, resGeom1, gInfo1, resGeom2, gInfo2); if (i > 0) { leftSfcls.Append(resGeom1, null , gInfo1); rightSfcls.Append(resGeom2, null , gInfo2); MessageBox.Show( " 切割成功！ " ); } else { MessageBox.Show( " 切割失败！ " ); } srcsfcls.Close(); leftSfcls.Close(); rightSfcls.Close(); return ; } } else { MessageBox.Show( " 打开失败！ " , " 提示 " ); return ; } } |

#### CutSFCls 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.G3DAnalysis.ModelCut; using MapGIS.GeoObjects.Geometry3D; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; // 本示例是以 YOZ 为切割面 SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开被切割简单要素类 bool rtn = sfcls.Open( "gdbp://MapGisLocal/TestDB/sfcls/ 景观 _ 模型 " ); if (rtn) { // 创建结果简单要素类对象，为剖切模型的结果简单要素类 1 SFeatureCls leftSfcls = new SFeatureCls(); int r = leftSfcls.Create( "gdbp://MapGisLocal/TestDB/sfcls/ 景观 _ 模型 _cutA" , sfcls.GeomType); // 创建结果简单要素类对象，为剖切模型的结果简单要素类 2 SFeatureCls rightSfcls = new SFeatureCls(); int rr = rightSfcls.Create( "gdbp://MapGisLocal/TestDB/sfcls/ 景观 _ 模型 _cutB" , sfcls.GeomType); if (r > 0 && rr > 0) { // 创建三维模型切割对象 G3DModelCut modelCut = new G3DModelCut(); // 创建几何单面对象 GeoAnySurface surface = new GeoAnySurface(); Dots3D dots = new Dots3D(); dots.Append( new Dot3D(75.43, 9.87, 22.05)); dots.Append( new Dot3D(75.43, 170.88, 22.05)); dots.Append( new Dot3D(75.43, 170.88, -1.05)); dots.Append( new Dot3D(75.43, 9.87, -1.05)); dots.Append( new Dot3D(75.43, 9.87, -1.05)); uint [] tran = new uint [] { 0, 1, 2, 0, 2, 3 }; surface.Set(dots, tran, null , null , null , 0, null ); // 创建面图形参数对象，为切割结果面的符号对象 SurfaceInfo surInfo1 = new SurfaceInfo(); surInfo1.PatID = 30000001; surInfo1.FillColor = 2; surInfo1.TransparentColor = 0; surInfo1.TextureScale = 1; // 创建面图形参数对象，为切割结果面的符号对象 SurfaceInfo surInfo2 = new SurfaceInfo(); surInfo2.PatID = 30000001; surInfo2.FillColor = 2; surInfo2.TransparentColor = 0; surInfo2.TextureScale = 1; // 调用批量切割面简单要素类方法，执行切割 int t = modelCut.CutSFCls(sfcls, surface, null , leftSfcls, surInfo1, rightSfcls, surInfo2 ， CutType.CutOther); if (t > 0) MessageBox.Show( " 切割成功！ " ); else MessageBox.Show( " 切割失败！ " ); sfcls.Close(); leftSfcls.Close(); rightSfcls.Close(); return ; } } else { MessageBox.Show( " 打开失败！ " , " 提示 " ); return ; } |  |

#### CutSFClsByGeometry3D 方法示例

本示例为实现圆柱体切割功能。

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry3D; using MapGIS.G3DAnalysis.ModelCut; using MapGIS.GeoObjects.Geometry; using MapGIS.G3DAnalysis.GeoModeling; Server svr = new Server(); // 连接数据源 svr.Connect( "MapGISLocal" , "" , "" ); DataBase db = svr.OpenGDB( " 示例数据 " ); if (db != null ) { // 该示例是以 Z 轴为切割轴实现圆柱体切割功能 SFeatureCls srcsfcls = new SFeatureCls(db); // 打开被切割简单要素类 bool rtn = srcsfcls.Open( " 景观 _ 模型 " , 0); if (rtn) { // 创建结果简单要素类对象，为剖切模型的结果简单要素类 1 SFeatureCls leftSfcls = new SFeatureCls(); int leftClsID = leftSfcls.Create( "gdbp://MapGisLocal/ 示例数据 /sfcls/ 景观 _ 模型 _ 圆柱体切割 cutA" , srcsfcls.GeomType); // 创建结果简单要素类对象，为剖切模型的结果简单要素类 2 SFeatureCls rightSfcls = new SFeatureCls(); int rightClsID = rightSfcls.Create( "gdbp://MapGisLocal/ 示例数据 /sfcls/ 景观 _ 模型 _ 圆柱体切割 cutB" , srcsfcls.GeomType); // 创建三维模型切割对象 G3DModelCut modelCut = new G3DModelCut(); // 构建切割圆柱体对象 GeoCir cir = new GeoCir(); // 设置切割圆柱参数，构造圆柱体需要中心点及圆柱半径 cir.Set( new Dot(75.4399, 90.382), 20); cir.DisperseToDots(10.97 / Math.Min(386, 437) * 20); GeoLines lines = new GeoLines(); lines.Append(cir); GeoPolygon polygon = new GeoPolygon(); polygon.Append(lines); // 构建圆柱体 GeoAnyEntity entity = new GeoAnyEntity(); // 根据区创建封闭的面（结果几何实体、范围面、圆柱高、最小 Z 值、地形数据集、地形高程缩放比） GeoModelCommon.CreateClosedSurByReg(entity, polygon, ( float )31.5, ( float )-5.25, null , 1); IGeometry3D geomtry = entity; Model model = new Model(); model.FromGeometry(entity); model.CreateAnyEntity(); uint ii = this .sceneCtrl.Append(model); this .sceneCtrl.UpdateScene( this .sceneCtrl.GetScene(0), 0, ii, ModelOperType.UpdateMdl); if (geomtry != null ) { List< int > cutMdlClsIDs = new List< int >(); // 初始化三维切割模型简单要素类 ID 列表 List< int > cutSectClsIDs = new List< int >(); // 初始化三维切割剖面简单要素类 ID 列表 List< int > cutRegClsIDs = new List< int >(); // 初始化二维切割剖面简单要素类 ID 列表 // 在列表中添加三维切割模型简单要素类 ID cutMdlClsIDs.Add(leftClsID); cutMdlClsIDs.Add(rightClsID); // 执行切割 //CutSFClsByGeometry3D 方法参数说明： // SFeatureCls sfcls ，被切割的源简单要素类，可以是体模型，也可以是面模型； //IGeometry3D cutObj ，做切割的实体，如平面、长方体、圆柱体等 //DataBase dataBase ，源类所在的数据库 //int dsID ，源类所在要素数据集的 ID //int saveMdl ，是否保存成切割模型的标志， 0/1 代表否 / 是 //string mdlNamePrefix ，三维切割模型的标志名称，随意赋值，无特别意义 //ref List<int> mdlClsIDs ，三维切割模型简单要素类 ID 列表 //int saveSect ，是否保存成三维剖面的标志， 0/1 代表否 / 是 , 其中只有当被切割的模型类型为体模型时有效 //string sectNamePrefix ，三维剖面的标志名称，随意赋值，无特别意义 //ref List<int> sectClsIDs ，三维切割剖面简单要素类 ID 列表 //int saveReg ，是否保存成二维维剖面的标志， 0/1 代表否 / 是 , 此参数无效，平台暂时无法实现生成二维剖面的功能 //string regNamePrefix ，二维剖面的标志名称，随意赋值，无特别意义 //ref List<int> regClsIDs ，二维切割剖面简单要素类 ID 列表 //double dScalX ，横向比例尺 //double dScalY ，纵向比例尺 int i = modelCut.CutSFClsByGeometry3D(srcsfcls, geomtry, srcsfcls.GDataBase, srcsfcls.DsID, 1, " 圆柱体切割模型 " , ref cutMdlClsIDs, 0, " 圆柱体三维切割剖面 " , ref cutSectClsIDs, 0, " 圆柱体二维切割剖面 " , ref cutRegClsIDs, 1, 1); if (i > 0) { MessageBox.Show( " 切割成功！ " ); } else { MessageBox.Show( " 切割失败！ " ); } srcsfcls.Close(); return ; } } else { MessageBox.Show( " 打开失败！ " , " 提示 " ); return ; } } |  |

## G3DModelCut.CutHandle委托

- Kind: `delegate`
- API name: `G3DModelCut.CutHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.ModelCut/3-G3DModelCut.CutHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `ac15616186fa32813f3870517edd6657efa4c4f44b0cd46a8043bc21138770f3`

## G3DModelCut.CutHandle 委托

三维模型切割的切割事件处理函数

### 委托

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate G3DModelCut.CutHandle( object sender, string msg ) | 无 | 三维模型切割的切割事件处理函数 | sender ：源事件 msg ：切割事件参数，记录切割信息 |

## G3DModelCut.CutProHandler委托

- Kind: `delegate`
- API name: `G3DModelCut.CutProHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.ModelCut/3-G3DModelCut.CutProHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `26e69934ebb888c2111a623a15fe8e4894530b5987b181624fa774e3a17a0f5e`

## G3DModelCut.CutProHandler 委托

三维模型切割的回调事件， CLI 层要素批量切割时，记录切割进度

### 委托

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate G3DModelCut.CutProHandler( SFeatureCls sfcls, long oid, double progress, ref bool cancel, string msg ) | 无 | 回调事件， CLI 层要素批量切割时，记录切割进度 | sfcls ：正在切割的要素类 oid ：正在切割的要素 ID ，此时还未切割。当 oid 等于 -1 时，表示切割结束 progress ：进度百分比，为已经切割的数目 / 要素总数 cancel ：是否取消切割，当需要停止切割时，在事件中将该参数设为 true ，会停止切割 msg ：保留参数，记录切割信息 |
