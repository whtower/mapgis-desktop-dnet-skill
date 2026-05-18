# MapGIS.G3DAnalysis.GeoModeling

- Assembly: `06-MapGIS.G3DAnalysis`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.G3DAnalysis.GeoModeling命名空间

- Kind: `namespace`
- API name: `MapGIS.G3DAnalysis.GeoModeling`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/0-MapGIS.G3DAnalysis.GeoModeling%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `1d0324f14b587629dcc0222b2b2d25221033e81e71e44ab6cf1b7ccef0da10d1`

# MapGIS.G3DAnalysis.GeoModeling 命名空间

三维建模

| 类 | 说明 |
| --- | --- |
| GeoModelCommon | 通用建模函数 |
| GeoModelPipe | 管线建模函数 |
| GeoPointCloudModeling | 离散点云建模 |
| PipeArchSec | 拱形管道截面 |
| PipeCircleSec | 圆形管道截面 |
| PipeModelInfo | 管线建模信息 |
| PipeNodeInfo | 管线节点信息 |
| PipePolySec | 正多边形管道截面 |
| PipeSection | 管道截面 |
| PipeSectionInfo | 各个截面信息字段表达式设置 |
| PipeSingleCirlceSec | 单圈圆形管道截面 |
| PipeSquare | 方形管道截面 |
| PipeStarSec | 星形管道截面 |
| PipeWellInfo | 管井的管道信息类 |
| PipiGrooveSec | 凹槽形管道截面 |

| 委托 | 说明 |
| --- | --- |
| GeoPointCloudModeling.ProgressCallBackDelegate | 离散点云建模的进度消息处理函数 |

| 枚举 | 说明 |
| --- | --- |
| CornerBuildMode | 管线转弯处建模方式信息 |
| CornerSmootMode | 如果是采用平滑建模，则可以分为下面几种方式 |
| PipeSecType | 管线截面样式 |
| WellShapeMode | 管井类型 |

## GeoModelCommon类

- Kind: `class`
- API name: `GeoModelCommon`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/1-GeoModelCommon%E7%B1%BB.htm
- Content checksum: `e03bd86c6d99544d2d8929694bdb1089c17afb66494d32dd38b7f8ddb42e58b1`

## GeoModelCommon 类

通用建模函数

构造函数： public GeoModelCommon();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static CalcHorizontalSurfaceTexcoord( GeoAnySurface anySurface, double xTexScale, double yTexScale ) | int 1-- 成功 , 其他值 -- 失败 | 计算水平面纹理坐标 | anySurface: 结果面对象 xTexScale: X 方向纹理缩放系数 yTexScale: X 方向纹理缩放系数 |
| static CalcVerticalSurfaceTexcoord( GeoAnySurface anySurface, double xTexScale, double yTexScale ) | int 1-- 成功 , 其他值 -- 失败 | 计算竖直面纹理坐标 | anySurface: 结果面对象 xTexScale: X 方向纹理缩放系数 yTexScale: Y 方向纹理缩放系数 |
| static CreateAnySurface( GeoAnySurface sur, Dots3D dots, Dots3D ctrldots, Dots hole, int ctype, double[] plat ) | int 成功返回值大于 0 | 创建任意面 | sur ：结果面对象 dots ：边界坐标点序列 ctrldots ：控制点坐标序列 , 可为空 hole ：在存在封闭边界的情况下指明空洞的位置 , 可为空 ctype ：三角化时的投影面类型 :0/xoy 平面 1/ 自动计算投影面 2/ 传入投影面 , 默认为 0 plat ：平面方程的 4 个参数 a,b,c,d, 长度为 4, 可为空 |
| static CreateBox( IGeometry3D geom, Dots3D dot, float fHeight, float fSlope ) | int 成功返回值大于 0 | 创建只有侧面和底面的包围盒，开挖分析使用 | geom ：结果面对象类型为 GeoMultiSurface dot ：需要创建包围盒的边界三维点 fHeight ：包围盒底部高度值 fSlope ：包围盒坡度 |
| static CreateClosedSurByReg ( IGeometry3D geom, GeoPolygon range, float gGeoHeight, float fHeightOffSet, RasterDataSet dataSet, double terrainScale ) | int 成功返回值大于 0 | 根据区创建封闭的面 ( 几何体 ) ，如建筑物 | geom: 用来存放创建的封闭面或者几何体 range: 创建的封闭面或几何体的范围 gGeoHeight: 封闭面或几何体的高度 fHeightOffSet: 封闭面或几何体的底面相对于地形的高度，当地形高度为 NULL 时该值为地形高度 dataSet: 地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale: 地形高程缩放比 |
| static CreateClosedSursByReg ( SFeatureCls srcSFcls, SFeatureCls dstSFcls, string strHeight, GeomInfo surInfo, bool isUseSrcCol, TransGlobeModel isGlobeMode, Dot3D offset, short attCopyMode, string strHeightOffSet, RasterDataSet dataSet, double terrainScale, MPDNativeInterface hCallBackProc ) | int 成功建模的要素个数 | 根据区要素类批量创建封闭的面，如建筑物 | srcSFcls: 源要素类，为区类型或者体类型 dstSFcls: 已打开的三维要素类，用于存储三维要素到数据库，不能为空 strHeight: 建筑物高度的字段名或者是查询语句，如字段名 *2 surInfo: 生成的封闭面的符号信息，不能为 NULL isUseSrcCol: 是否使用源要素类的颜色 , true: 使用； false ：不使用 isGlobeMode: 是否生成球面模式的数据 offset: 生成椭球面数据是的偏移值 , 图层范围最小值 xy z = 0 attCopyMode: 要素类的转换模式， 0: 不拷贝源类的属性结构和属性，属性值由用户自己设定 ;1: 只拷贝源类的属性结构，属性值由用户设定 ; 2: 拷贝源类的属性结构和属性，用户无需自己设定值 strHeightOffSet: 封闭面 ( 几何体 ) 的地面相对于地形的高度的字段名或者是查询语句，当地形高度为 NULL 时该值为地形高度 dataSet: 地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale: 地形高程缩放比 hCallBackProc: 回调参数，获取成功转换的个数 |
| static CreateCrossTree( GeoAnySurface surface, Dot3D pos, float fTreeHei, float fTreeWid, int nBoardPageCount ) | int 成功返回值大于 0 | 根据点坐标创建交叉树模型 | surface ：生成的交叉树，为面要素类型 pos ：需要生成的交叉树的坐标 fTreeHei ：树的高度 fTreeWid ：树的宽度 nBoardPageCount ：交叉面的面树，一般为 2 |
| static CreateHorizontalSurByLine( GeoAnySurface sur, GeoVarLine lin, float fWidth, float fHeightOffSet, RasterDataSet dataSet, double terrainScale ) | int 成功返回值大于 0 | 根据点的集合 ( 线包含的 ) 创建带宽度的水平面，如道路、堤坝 | sur ：用来存放创建的面，为面类型 lin ：创建水平面依据的线 fWidth ：创建的面的宽度 fHeightOffSet ：水平面的底面相对于地形的高度，当地形高度为 NULL 时该值为地形高度 dataSet ：地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale ：地形高程缩放比 |
| static CreateHorizontalSurByReg( GeoAnySurface sur, GeoPolygon range, float fHeightOffSet, RasterDataSet dataSet, double terrainScale ) | int 成功返回值大于 0 | 根据多边形创建水平的面，如草地 | sur ：用来存放创建的水平面，为面类型的要素 range ：需要创建的水平面的范围 fHeightOffSet ：水平面的底面相对于地形的高度，当地形高度为 NULL 时该值为地形高度 dataSet ：地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale ：地形高程缩放比 |
| static CreateHorizontalSursByLine ( SFeatureCls srcSFcls, SFeatureCls dstSFcls, SurfaceInfo surInfo, string strWidth, bool isUseSrcCol, TransGlobeModel isGlobeMode, Dot3D offset, short attCopyMode, string strHeightOffSet, RasterDataSet dataSet, double terrainScale, MPDNativeInterface hCallBackProc ) | int 成功建模的要素个数 | 根据线类型的要素类批量创建水平面，如道路 | srcSFcls: 建模的源要素类，为线类型 dstSFcls: 已打开的三维要素类，用于存储三维要素到数据库，不能为空 surInfo: 水平面的符号信息，不能为 NULL strWidth: 水平面的宽度 isUseSrcCol: 是否使用源要素类的颜色 , true: 使用； false ：不使用 isGlobeMode: 是否生成球面模式的数据 offset: 生成椭球面数据是的偏移值 , 图层范围最小值 xy z = 0 attCopyMode: 要素类的转换模式， 0: 不拷贝源类的属性结构和属性，属性值由用户自己设定 ;1: 只拷贝源类的属性结构，属性值由用户设定 ; 2: 拷贝源类的属性结构和属性，用户无需自己设定值 strHeightOffSet: 水平面的底面相对于地形的高度，当地形高度为 NULL 时该值为地形高度 dataSet: 地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale: 地形高程缩放比 hCallBackProc: 回调参数，获取成功转换的个数 |
| static CreateHorizontalSursByReg ( SFeatureCls srcSFcls, SFeatureCls dstSFcls, SurfaceInfo surInfo, bool isUseSrcCol, TransGlobeModel isGlobeMode, Dot3D offset, short attCopyMode, string strHeightOffSet, RasterDataSet dataSet, double terrainScale, MPDNativeInterface hCallBackProc ) | int 成功建模的要素个数 | 根据区类型的要素类批量创建水平面，比如草地 | srcSFcls: 源要素类，为区类型 dstSFcls: 已打开的三维要素类，用于存储三维要素到数据库，不能为空 surInfo: 生成的面的符号信息，不能为 NULL isUseSrcCol: 是否使用源要素类的颜色 , true: 使用； false ：不使用 isGlobeMode: 是否生成球面模式的数据 offset: 生成椭球面数据是的偏移值 , 图层范围最小值 xy z = 0 attCopyMode: 要素类的转换模式， 0: 不拷贝源类的属性结构和属性，属性值由用户自己设定 ;1: 只拷贝源类的属性结构，属性值由用户设定 ; 2: 拷贝源类的属性结构和属性，用户无需自己设定值 strHeightOffSet: 水平面的地面相对于地形的高度，当地形高度为 NULL 时该值为地形高度 dataSet: 地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale: 地形高程缩放比 hCallBackProc: 回调参数，获取成功转换的个数 |
| static CreateObliqueSurByLine( SFeatureCls srcSFcls, SFeatureCls dstSFcls, SurfaceInfo surInfo, string strHeight, string strAngle, bool isUseSrcCol, TransGlobeModel isGlobeMode, Dot3D offset, short attCopyMode, string strHeightOffSet, RasterDataSet dataSet, double terrainScale, MPDNativeInterface hCallBackProc ) | int 成功建模的要素个数 | 根据线类型的要素类批量创建倾斜面，类似河堤 | srcSFcls: 源要素类，为区类型 dstSFcls: 已打开的三维要素类，用于存储三维要素到数据库，不能为空，为面类型 surInfo: 创建面的符号信息，不能为 NULL strHeight: 倾斜面的斜面高度 strAngle: 倾斜面与竖直面的夹角角度顺时针方向 0~360 isUseSrcCol: 是否使用源要素类的颜色 , true: 使用； false ：不使用 isGlobeMode: 是否生成球面模式的数据 offset: 生成椭球面数据是的偏移值 , 图层范围最小值 xy z = 0 attCopyMode: 要素类的转换模式， 0: 不拷贝源类的属性结构和属性，属性值由用户自己设定 ;1: 只拷贝源类的属性结构，属性值由用户设定 ; 2: 拷贝源类的属性结构和属性，用户无需自己设定值 strHeightOffSet: 垂直面的底面相对于地形的高度，当地形高度为 NULL 时该值为地形高度 dataSet: 地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale: 地形高程缩放比 hCallBackProc: 回调参数，获取成功转换的个数 |
| static CreateObliqueSurByLineSurByLine( GeoAnySurface sur, GeoVarLine lin, float fHeight, float fAngle, float fHeightOffSet, RasterDataSet dataSet, double terrainScale ) | int 成功建模的要素个数 | 根据线创建倾斜面，类似河堤 | sur: 用来存放创建的垂直面，为面类型 lin: 线数据 fHeight: 倾斜面高度 fAngle: 倾斜面与竖直面的夹角角度顺时针方向 0~360 fHeightOffSet: 垂直面的底面相对于地形的高度，当地形高度为 NULL 时该值为地形高度 dataSet: 地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale: 地形高程缩放比 |
| static CreatePipeSurByLine ( IGeometry3D geom, GeoVarLine lin, PipeSection section, PipeModelInfo paramInfo, float fHeightOffSet, RasterDataSet dataSet, double terrainScale ) | int 成功返回值大于 0 | 根据线所含的点集进行管道建模，生成管道模型，并添加到要素类里面去。 | geom ：用来存放生成的管道模型，不能为空，为面类型或者体类型 lin ：创建管线依据的线 section ：管线设置的截面 paramInfo ：管道参数，注意管道厚度不能大于截面的内接圆半径，否则厚度为 0 fHeightOffSet ：管道的高程偏移，如果设置了则不会采用管道默认高程 dataSet ：地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale ：地形高程缩放比 |
| static CreatePipeSursByLine( SFeatureCls srcSfcls, SFeatureCls dstSfcls, PipeSection section, GeomInfo surInfo, bool isUseSrcCol, TransGlobeModel isGlobeMode, Dot3D offset, short attCopyMode, PipeModelInfo paramInfo, string strHeightOffSet, RasterDataSet dataSet, double terrainScale, MPDNativeInterface hCallBackProc ) | int 成功建模的要素个数 | 根据源线型要素类的线批量创建管道，此管道截面首尾相同，且没有节点。 | srcSfcls: 源要素类，为线类型 dstSfcls: 已打开的目的要素类，用来存放建好的管道信息。为面类型或者体类型 section: 创建的管道的截面 surInfo: 管道符号信息，不能为 NULL isUseSrcCol: 是否使用源要素类的颜色 , true: 使用； false ：不使用 isGlobeMode: 是否生成球面模式的数据 offset: 生成椭球面数据是的偏移值 , 图层范围最小值 xy z = 0 attCopyMode: 要素类的转换模式， 0: 不拷贝源类的属性结构和属性，属性值由用户自己设定 ;1: 只拷贝源类的属性结构，属性值由用户设定 ; 2: 拷贝源类的属性结构和属性，用户无需自己设定值 paramInfo: 管道的建模参数，注意管道厚度不能大于截面的内接圆半径，否则厚度为 0 strHeightOffSet: 管道的高程偏移，如果设置了则不会采用管道默认高程 dataSet: 地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale: 地形高程缩放比 hCallBackProc: 回调参数，用于获取转换个数 |
| static CreateSideSur( GeoAnySurface sur, Dots3D topDots, Dots3D botDots ) | int 成功返回值大于 0 | 根据边界点创建侧面 | sur ：用来存放创建的结果面，为面类型 topDots ：创建面依据的顶面坐标边界点 botDots ：创建面依据的底面坐标边界点 |
| static CreateSurByTwoLine( GeoAnySurface sur, Dots3D linA, Dots3D linB, int horizontalNum, int verticalNum ) | int 成功返回 1 ，失败返回 0 | 根据顶部线和底部线插值构建曲面 | sur ：构建曲面 linA ：顶部线 linB ：底部线，与顶部线方向相同 , 且点数相同 horizontalNum ：顶部线和底部线加密参数，两点之间线段插值点数 , 大于 2 有效 verticalNum ：顶部线与底部线之间加密线数目，大于 2 有效 |
| static CreateVerticalEntitiesByline( SFeatureCls srcSfcls, SFeatureCls dstSfcls, GeomInfo geomInfo, string strHeight, string strQuality, bool isUseSrcCol, TransGlobeModel isGlobeMode, Dot3D offset, short attCopyMode, string strHeightOffSet, RasterDataSet dataSet, double terrainScale, MPDNativeInterface hCallBackProc ) | int 成功建模的要素个数 | 根据线要素类批量创建带厚度的垂直体 ( 类似城墙 ) | srcSfcls: 已打开的源要素类，为线类型 dstSfcls: 已打开的目的要素类，用来存放创建好的垂直体，为面或者体类型 geomInfo: 垂直体的符号信息 strHeight: 需要生成的垂直体的高度 strQuality: 需要生成的垂直体的厚度 isUseSrcCol: 是否使用源要素类的颜色 , true: 使用； false ：不使用 isGlobeMode: 是否生成球面模式的数据 offset: 生成椭球面数据是的偏移值 , 图层范围最小值 xy z = 0 attCopyMode: 要素类的转换模式， 0: 不拷贝源类的属性结构和属性，属性值由用户自己设定 ;1: 只拷贝源类的属性结构，属性值由用户设定 ; 2: 拷贝源类的属性结构和属性，用户无需自己设定值 strHeightOffSet: 生成的垂直体相对于地形的高程偏移 dataSet: 地形数据集，生成的垂直体所依附的地形，可以为 null terrainScale: 地形高程缩放比 hCallBackProc: 回调信息 |
| static CreateVerticalEntityByline( IGeometry3D geom, GeoVarLine lin, float fHeight, float fQuality, float fHeightOffSet, RasterDataSet dataSet, double terrainScale ) | int 成功返回值大于 0 | 根据线生成带厚度的垂直体 ( 类似于城墙 ) 要素，可以生成多面或者体类型要素 | geom ：生成的垂直体，为多面或者体要素类型 lin ：创建垂直体依据的线 fHeight ：垂直体的厚度 fQuality ： fHeightOffSet ：垂直体相对于高程的偏移值 dataSet ：地形数据，垂直体依附的地形，可以为 null terrainScale ：地形高程缩放比 |
| static CreateVerticalSurByLine( GeoAnySurface sur, GeoVarLine lin, float fHeight, float fHeightOffSet, RasterDataSet dataSet, double terrainScale ) | int 成功返回值大于 0 | 根据线包含的点的集合创建垂直的面，如围墙 | sur ：用来存放创建的垂直面，为面类型 lin ：创建垂直面依据的线 fHeight ：需要创建的垂直面的高度 fHeightOffSet ：垂直面的底面相对于地形的高度，当地形高度为 NULL 时该值为地形高度 dataSet ：地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale ：地形高程缩放比 |
| static CreateVerticalSurByReg( GeoAnySurface sur, GeoPolygon reg, float fHeight, float fHeightOffSet, RasterDataSet dataSet, double terrainScale ) | int 成功返回值大于 0 | 重载 . 根据区的边界创建垂直面 , 如果是多圈的只能取最外围的一圈创建，不能依附地形 | sur ：用来存放创建的垂直面，为面类型 reg ：创建垂直面依据的区 fHeight ：需要创建的垂直面的高度 fHeightOffSet ：垂直面的底端相对于地形的高度，当地形高度为 NULL 时该值为地形高度 dataSet ：地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale ：地形高程缩放比 |
| static CreateVerticalSurByReg( GeoMultiSurface sur, GeoPolygon reg, float fHeight, float fHeightOffSet, RasterDataSet dataSet, double terrainScale ) | int 成功返回值大于 0 | 重载 . 根据区的边界创建垂直面，可以创建多圈 | sur ：用来存放创建的垂直面，为多面面类型 reg ：创建垂直面依据的区 fHeight ：需要创建的垂直面的高度 fHeightOffSet ：垂直面的底端相对于地形的高度，当地形高度为 NULL 时该值为地形高度 dataSet ：地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale ：地形高程缩放比 |
| static CreateVerticalSursByLine ( SFeatureCls srcSFcls, SFeatureCls dstSFcls, SurfaceInfo surInfo, string strHeight, bool isUseSrcCol, TransGlobeModel isGlobeMode, Dot3D offset, short attCopyMode, string strHeightOffSet, RasterDataSet dataSet, double terrainScale, MPDNativeInterface hCallBackProc ) | int 成功建模的要素个数 | 根据线类型的要素类批量创建创建垂直面 , 类似栅栏、围墙 | srcSFcls: 源要素类，为区类型 dstSFcls: 已打开的三维要素类，用于存储三维要素到数据库，不能为空，为面类型 surInfo: 创建的垂直面的符号信息，不能为 NULL strHeight: 垂直面的高度 isUseSrcCol: 是否使用源要素类的颜色 , true: 使用； false ：不使用 isGlobeMode: 是否生成球面模式的数据 offset: 生成椭球面数据是的偏移值 , 图层范围最小值 xy z = 0 attCopyMode: 要素类的转换模式， 0: 不拷贝源类的属性结构和属性，属性值由用户自己设定 ;1: 只拷贝源类的属性结构，属性值由用户设定 ; 2: 拷贝源类的属性结构和属性，用户无需自己设定值 strHeightOffSet: 垂直面的底面相对于地形的高度，当地形高度为 NULL 时该值为地形高度 dataSet: 地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale: 地形高程缩放比 hCallBackProc: 回调参数，获取成功转换的个数 |
| static CreateVerticalSursByReg ( SFeatureCls srcSFcls, SFeatureCls dstSFcls, SurfaceInfo surInfo, string strHeight, bool isUseSrcCol, TransGlobeModel isGlobeMode, Dot3D offset, short attCopyMode, string strHeightOffSet, RasterDataSet dataSet, double terrainScale, MPDNativeInterface hCallBackProc ) | int 成功建模的要素个数 | 根据区类型的要素类边界批量创建创建垂直面 , 类似栅栏、围墙 | srcSFcls: 源要素类，为线类型 dstSFcls: 已打开的三维要素类，用于存储三维要素到数据库，不能为空 surInfo: 创建的垂直面的符号信息，不能为 NULL strHeight: 垂直面的高度 isUseSrcCol: 是否使用源要素类的颜色 , true: 使用； false ：不使用 isGlobeMode: 是否生成球面模式的数据 offset: 生成椭球面数据是的偏移值 , 图层范围最小值 xy z = 0 attCopyMode: 要素类的转换模式， 0: 不拷贝源类的属性结构和属性，属性值由用户自己设定 ;1: 只拷贝源类的属性结构，属性值由用户设定 ; 2: 拷贝源类的属性结构和属性，用户无需自己设定值 strHeightOffSet: 垂直面的底面相对于地形的高度，当地形高度为 NULL 时该值为地形高度 dataSet: 地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale: 地形高程缩放比 hCallBackProc: 回调参数，获取成功转换的个数 |
| static IsSurfaceVertical( GeoAnySurface anySurface ) | bool 是 -true 否 -false | 判断面是否为竖直面 | anySurface: 面对象 |
| static TranGeoPointToCartesian( double x, double y, double z ) | Dot3D 转换后的坐标 | 地理坐标转球面坐标 | x ： x 坐标 y ： y 坐标 z ： z 坐标 |

### 示例

#### CreateClosedSurByReg 方法示例

| C# |
| --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Geometry3D; using MapGIS.G3DAnalysis.GeoModeling; GeoCir cir = new GeoCir(); // 设置中心点及圆柱半径 cir.Set( new Dot(75.4399, 90.382), 7.3188); cir.DisperseToDots(10.97 / Math.Min(386, 437) * 20); GeoLines lines = new GeoLines(); lines.Append(cir); // 构建多边形 GeoPolygon polygon = new GeoPolygon(); polygon.Append(lines); GeoAnyEntity entity = new GeoAnyEntity(); // 构建圆柱体 int k= GeoModelCommon.CreateClosedSurByReg(entity, polygon, ( float )31.5, ( float )-5.25, null , 1); if (k>0) { MessageBox .Show ( " 成功！ " ); } |

#### CreateClosedSursByReg 方法

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; using MapGIS.G3DAnalysis.GeoModeling; Server svr = new Server(); // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开简单要素类 bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 建筑物 " ); if (!rtn) { MessageBox.Show( " 打开失败！ " ); return ; } // 设置导入模型的目的数据库 DataBase db = svr.OpenGDB( "TestDB" ); if (db == null ) { MessageBox.Show( " 数据库打开失败！ " ); return ; } // 创建结果简单要素类对象，为模型导入到数据库的简单要素类 SFeatureCls desSfcls = new SFeatureCls(db); string name = sfcls.ClsName + "_result 封闭面 " ; // 设置类类型为面类型 GeomType type = GeomType.Surface; int clsID = desSfcls.Create(name, type, 0, 0, null ); if (clsID > 0) { // 高程表达式，字段名或者是查询语句，如字段名 *2 string strHeight = "20"; // 生成的封闭面的符号信息，不能为 NULL SurfaceInfo surInfo = new SurfaceInfo(); surInfo.PatID = 30000001; surInfo.FillColor = 0; // 是否使用源要素类的颜色 , true: 使用； flase ：不使用 bool isUseSrcCol = false; // 数据转换的模式 TransGlobeModel globeMode = TransGlobeModel.PlanePattern; // 生成椭球面数据的偏移值 , 图层范围最小值 xyz = 0 Dot3D offset = null; // 要素类的转换模式， 0: 不拷贝源类的属性结构和属性，属性值由用户自己设定 ;1: 只拷贝源类的属性结构，属性值由用户设定 ; 2: 拷贝源类的属性结构和属性，用户无需自己设定值 short attCopyMode = 2; // 封闭面 ( 几何体 ) 的地面相对于地形的高度的字段名或者是查询语句，当地形高度为 NULL 时该值为地形高度 string strHeightOffSet = "2"; // 地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 RasterDataSet dataSet = new RasterDataSet(); // 地形高程缩放比 double terrainScale = 1; // 区生成封闭面 int result = GeoModelCommon.CreateClosedSursByReg(sfcls, desSfcls, strHeight, surInfo, isUseSrcCol, globeMode, offset, attCopyMode, strHeightOffSet, dataSet, terrainScale, null); if (result > 0) MessageBox.Show( " 成功！ " ); } else { MessageBox.Show( " 结果图层创建失败！ " ); return ; } sfcls.Close(); desSfcls.Close(); db.Close(); svr.DisConnect(); |

备注

1. 通过本方法，可以根据矢量区图层创建封闭面。

2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ， MapGIS.GeoMap.dll ， MapGIS.G3DAnalysis.dll 。

3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### CreateHorizontalSursByLine 方法

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; using MapGIS.G3DAnalysis.GeoModeling; Server svr = new Server(); // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开简单要素类 bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 围墙 " ); if (!rtn) { MessageBox.Show( " 打开失败！ " ); return ; } // 设置导入模型的目的数据库 DataBase db = svr.OpenGDB( "TestDB" ); if (db == null ) { MessageBox.Show( " 数据库打开失败！ " ); return ; } // 创建结果简单要素类对象，为模型导入到数据库的简单要素类 SFeatureCls desSfcls = new SFeatureCls(db); string name = sfcls.ClsName + "_result 线生成水平面 " ; // 设置类类型为面类型 GeomType type = GeomType.Surface; int clsID = desSfcls.Create(name, type, 0, 0, null ); if (clsID > 0) { // 符号信息 SurfaceInfo surInfo = new SurfaceInfo(); surInfo.PatID = 30000001; surInfo.FillColor = 0; // 水平面宽度 string strWidth = "20"; // 是否使用源要素类的颜色 , true: 使用； flase ：不使用 bool isUseSrcCol = false; // 数据转换的模式 TransGlobeModel globeMode = TransGlobeModel.PlanePattern; // 生成椭球面数据的偏移值 , 图层范围最小值 xyz = 0 Dot3D offset = null; // 要素类的转换模式， 0: 不拷贝源类的属性结构和属性，属性值由用户自己设定 ;1: 只拷贝源类的属性结构，属性值由用户设定 ; 2: 拷贝源类的属性结构和属性，用户无需自己设定值 short attCopyMode = 2; // 水平面的底面相对于地形的高度，当地形高度为 NULL 时该值为地形高度 string strHeightOffSet = "0"; // 地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 RasterDataSet dataSet = new RasterDataSet(); // 地形高程缩放比 double terrainScale = 1; // 线生成水平面 int result = GeoModelCommon.CreateHorizontalSursByLine(sfcls, desSfcls, surInfo, strWidth, isUseSrcCol, globeMode, offset, attCopyMode, strHeightOffSet, dataSet, terrainScale, null); if (result > 0) MessageBox.Show( " 成功！ " ); } else { MessageBox.Show( " 结果图层创建失败，请检查是否已有该图层名！ " ); } sfcls.Close(); desSfcls.Close(); db.Close(); svr.DisConnect(); |

备注

1. 通过本方法，可以根据矢量线图层创建水平面。

2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ， MapGIS.GeoMap.dll ， MapGIS.G3DAnalysis.dll 。

3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### CreateHorizontalSursByReg 方法

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; using MapGIS.G3DAnalysis.GeoModeling; Server svr = new Server(); // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开简单要素类 bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 建筑物 " ); if (!rtn) { MessageBox.Show( " 打开失败！ " ); return ; } // 设置导入模型的目的数据库 DataBase db = svr.OpenGDB( "TestDB" ); if (db == null ) { MessageBox.Show( " 数据库打开失败！ " ); return ; } // 创建结果简单要素类对象，为模型导入到数据库的简单要素类 SFeatureCls desSfcls = new SFeatureCls(db); string name = sfcls.ClsName + "_result 水平面 " ; // 设置类类型为面类型 GeomType type = GeomType.Surface; int clsID = desSfcls.Create(name, type, 0, 0, null ); if (clsID > 0) { // 生成的面的符号信息，不能为 NULL SurfaceInfo surInfo = new SurfaceInfo(); surInfo.PatID = 30000001; surInfo.FillColor = 0; // 是否使用源要素类的颜色 , true: 使用； flase ：不使用 bool isUseSrcCol = false; // 数据转换的模式 TransGlobeModel globeMode = TransGlobeModel.PlanePattern; // 生成椭球面数据的偏移值 , 图层范围最小值 xyz = 0 Dot3D offset = null; // 要素类的转换模式， 0: 不拷贝源类的属性结构和属性，属性值由用户自己设定 ;1: 只拷贝源类的属性结构，属性值由用户设定 ; 2: 拷贝源类的属性结构和属性，用户无需自己设定值 short attCopyMode = 2; // 水平面的地面相对于地形的高度，当地形高度为 NULL 时该值为地形高度 string strHeightOffSet = "0"; // 地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 RasterDataSet dataSet = new RasterDataSet(); // 地形高程缩放比 double terrainScale = 1; // 区生成水平面 int result = GeoModelCommon.CreateHorizontalSursByReg(sfcls, desSfcls, surInfo, isUseSrcCol, globeMode, offset, attCopyMode, strHeightOffSet, dataSet, terrainScale, null); if (result > 0) MessageBox.Show(" 成 功！ "); } else { MessageBox.Show( " 结果图层创建失败！ " ); } sfcls.Close(); desSfcls.Close(); db.Close(); svr.DisConnect(); |

备注

1. 通过本方法，可以根据矢量区图层创建水平面。

2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ， MapGIS.GeoMap.dll ， MapGIS.G3DAnalysis.dll 。

3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### CreatePipeSurByLine 方法

| C# |
| --- |
| using MapGIS.G3DAnalysis.GeoModeling; private void 根据线建管道 ToolStripMenuItem_Click( object sender, EventArgs e) { Server svr = new Server(); svr.Connect( "mapgislocal" , "" , "" ); DataBase db = svr.OpenGDB( " 三维测试 " ); // 创建地上景观基本面模型 SFeatureCls sfcls = new SFeatureCls(db); sfcls.Create( " 管道 0321" , GeomType.Surface, 0, 0, null ); // 多面对象 GeoMultiSurface multiSurface = new GeoMultiSurface(); // 二维折线对象 GeoVarLine varLine = new GeoVarLine(); // 设置折线 Dot dot1 = new Dot(100, 100); Dot dot2 = new Dot(1000, 1000); varLine.Append(dot1); varLine.Append(dot2); // 二维折线对象 GeoVarLine varLine3D = new GeoVarLine(); // 设置折线 Dot3D dot13 = new Dot3D(100, 100,20); Dot3D dot23 = new Dot3D(1000, 1000,200); varLine3D.Append(dot13); varLine3D.Append(dot23); // 圆形管道截面 PipeCircleSec CircleSec = new PipeCircleSec(25, 3, 1); // 参数说明：圆的个数，半径， 厚度 // 管线建模信息 PipeModelInfo info = new PipeModelInfo(); info.CBType = CornerBuildMode.Direct; // 管线拐弯处建模方式 --- 直接建模 info.IsDoubleCreate = false ; // 是否双面建模 info.IsShowEdges = false ; // 是否显示模型分明的棱角 int rtn = GeoModelCommon.CreatePipeSurByLine(multiSurface, varLine3D, CircleSec, info, -20, null ); SurfaceInfo surfaceInfo = new SurfaceInfo(); surfaceInfo.FillColor = 6; surfaceInfo.LibID = 0; surfaceInfo.PatID = 30000032; surfaceInfo.TransparentColor = 20; sfcls.Append(multiSurface, null , surfaceInfo); if (sfcls.HasOpen()) { MessageBox.Show( " 创建管道成功 " ); ShowLayer(sfcls, this .sceneCtrl); } else MessageBox.Show( " 创建管道失败 " ); return ; } |

备注

1. 此示例介绍了 MeoModelCommon 的 CreatePipeSurByLine 方法 int rtn = GeoModelCommon.CreatePipeSurByLine(multiSurface, varLine3D, CircleSec, info, -20, null) 使用。

2. 此示例需要引入 MapGIS.GeoDataBase.dll 和 MapGIS.G3DAnalysis.dll 程序集，程序集在 ../MapGIS 10/Program 目录下。

#### CreateVerticalSursByLine 方法

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; using MapGIS.G3DAnalysis.GeoModeling; using MapGIS.GeoDataBase.Convert; private void 线生成竖面 ToolStripMenuItem_Click( object sender, EventArgs e) { Server svr = new Server(); // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开简单要素类 ( 线图层 ) bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 围墙 " ); if (!rtn) { MessageBox.Show( " 打开失败！ " ); return ; } // 设置导入模型的目的数据库 DataBase db = svr.OpenGDB( "TestDB" ); if (db == null ) { MessageBox.Show( " 数据库打开失败！ " ); return ; } // 创建结果简单要素类对象，为模型导入到数据库的简单要素类 SFeatureCls desSfcls = new SFeatureCls(db); string name = sfcls.ClsName + "_result 线生成竖面 " ; // 设置类类型为面类型 GeomType type = GeomType.Surface; int clsID = desSfcls.Create(name, type, 0, 0, null ); if (clsID > 0) { // 符号信息 SurfaceInfo surInfo = new SurfaceInfo(); surInfo.PatID = 30000001; surInfo.FillColor = 0; // 垂直面高度 string strHeight = "50"; // 是否使用源要素类的颜色 , true: 使用； flase ：不使用 bool isUseSrcCol = false; // 数据转换的模式 TransGlobeModel globeMode = TransGlobeModel.PlanePattern; // 生成椭球面数据的偏移值 , 图层范围最小值 xyz = 0 Dot3D offset = null; // 要素类的转换模式， 0: 不拷贝源类的属性结构和属性，属性值由用户自己设定 ;1: 只拷贝源类的属性结构，属性值由用户设定 ; 2: 拷贝源类的属性结构和属性，用户无需自己设定值 short attCopyMode = 2; // 垂直面的底面相对于地形的高度，当地形高度为 NULL 时该值为地形高度 string strHeightOffSet = "0"; // 地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 RasterDataSet dataSet = new RasterDataSet(); // 地形高程缩放比 double terrainScale = 1; // 线生成竖面 int result = GeoModelCommon.CreateVerticalSursByLine(sfcls, desSfcls, surInfo, strHeight, isUseSrcCol, globeMode, offset, attCopyMode, strHeightOffSet, dataSet, terrainScale, null); if (result > 0) MessageBox.Show( " 成功！ " ); } else { MessageBox.Show( " 结果图层创建失败，请检查是否已有该图层名！ " ); } sfcls.Close(); desSfcls.Close(); db.Close(); svr.DisConnect(); } void int ProcCvtInfoEvent( int cvtunm, int minfo) { MessageBox .Show ( "" ); return 0; } |

#### CreateVerticalSursByReg 方法

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; using MapGIS.G3DAnalysis.GeoModeling; Server svr = new Server(); // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开简单要素类 bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 建筑物 " ); // 设置导入模型的目的数据库 DataBase db = svr.OpenGDB( " 测试数据库 " ); // 创建结果简单要素类对象，为模型导入到数据库的简单要素类 SFeatureCls desSfcls = new SFeatureCls(db); string name = sfcls.ClsName + "_result 竖面 " ; // 设置类类型为面类型 GeomType type = GeomType.Surface; int clsID = desSfcls.Create(name, type, 0, 0, null ); // 符号信息 SurfaceInfo surInfo = new SurfaceInfo(); surInfo.PatID = 30000001; surInfo.FillColor = 0; // 垂直面高度 string strHeight = "50"; // 是否使用源要素类的颜色 , true: 使用； flase ：不使用 bool isUseSrcCol = false; // 数据转换的模式 TransGlobeModel globeMode = TransGlobeModel.PlanePattern; // 生成椭球面数据的偏移值 , 图层范围最小值 xyz = 0 Dot3D offset = null; // 要素类的转换模式， 0: 不拷贝源类的属性结构和属性，属性值由用户自己设定 ;1: 只拷贝源类的属性结构，属性值由用户设定 ; 2: 拷贝源类的属性结构和属性，用户无需自己设定值 short attCopyMode = 2; // 垂直面的底面相对于地形的高度，当地形高度为 NULL 时该值为地形高度 string strHeightOffSet = "0"; // 地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 RasterDataSet dataSet = new RasterDataSet(); // 地形高程缩放比 double terrainScale = 1; // 区生成竖面 int result = GeoModelCommon.CreateVerticalSursByReg(sfcls, desSfcls, surInfo, strHeight, isUseSrcCol, globeMode, offset, attCopyMode, strHeightOffSet, dataSet, terrainScale, null); if (result > 0) MessageBox.Show( " 成功！ " ); |

备注

1. 通过本方法，可以根据矢量区图层创建竖面。

2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ， MapGIS.GeoMap.dll ， MapGIS.G3DAnalysis.dll 。

3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

## GeoModelPipe类

- Kind: `class`
- API name: `GeoModelPipe`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/1-GeoModelPipe%E7%B1%BB.htm
- Content checksum: `53b499868786508301ca6950b3b457527d81c4e547513d5fb84f6d3cfe82fa11`

## GeoModelPipe 类

管线建模函数

构造函数： public GeoModelPipe();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static CreatePipeJoint( IGeometry3D geom, PipeNodeInfo pipeNodeInfo, int segments, float fHeightOffSet, RasterDataSet dataSet, double terrainScale ) | int 成功返回 1 ，失败返回小于等于 0 | 创建管点 | geom ：结果面对象 pipeNodeInfo ：管点信息 segments ： 圆段数 fHeightOffSet ：垂直面的底面相对于地形的高度 dataSet ：地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale ：地形高程缩放比 |
| static CreatePipeWell( IGeometry3D geom, Dot3D dot, PipeWellInfo pipeWellInfo, int segments, float fHeightOffSet, RasterDataSet dataSet, double terrainScale ) | int 成功返回 1 ，失败返回小于等于 0 | 创建管井 | geom ：结果面对象 dot ：管井点位置 pipeWellInfo ：管井信息 segments ： 圆段数 fHeightOffSet ： 高程偏移 dataSet ： 地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale ： 地形高程缩放比 |
| static CreatePipeWellLid( IGeometry3D geom, Dot3D dot, PipeWellInfo pipeWellInfo, int segments, float fHeightOffSet, RasterDataSet dataSet, double terrainScale ) | int 成功返回 1 ，失败返回小于等于 0 | 创建井盖 | geom ：结果面对象 dot ：井盖点位置 pipeWellInfo ：井盖信息 segments ： 圆段数 fHeightOffSet ： 高程偏移 dataSet ： 地形数据集 , 用来获取地形对应点的高程值 , 为空则地形基准为 0 terrainScale ： 地形高程缩放比 |

## GeoPointCloudModeling类

- Kind: `class`
- API name: `GeoPointCloudModeling`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/1-GeoPointCloudModeling%E7%B1%BB.htm
- Content checksum: `0eb3f64f72fd6539692c78a33d0d0576cf927c659cd39206da5adafadeb818cc`

## GeoPointCloudModeling 类

离散点云建模

构造函数： public GeoPointCloudModeling();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CreatePointCloudModel( List< SFeatureCls > anySFClsLst, float fParam, double dResolution, int nPaddingSize, int nMaxBinarySearchLevel ) | bool 成功返回 true ，失败返回 false | 点云建模，调用时通过分类后的数量构建 List | anySFClsLst: 待创建简单要素类列表不能为空，由外部创建 fParam: k 最邻近搜索数量 dResolution: 体素边长 nPaddingSize: 填充空洞大小 nMaxBinarySearchLevel: 二分法最大搜索深度 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetSortNum( bool bSort ) | int 点云数据分类后的数量 | 返回点云数据分类后的数量，此函数需要在 CreatePointCloudModel 函数前调用 | bSort: 是否分类， true 分类， false 不分类 |
| SetLasPath( string pstrLasPath ) | 无 | 设置点云文件 .Las 文件路径 | pstrLasPath ： .Las 文件路径 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event GeoPointCloudModeling.ProgressCallBackDelegate ProgressMsgCallBack | 离散点云建模的进度事件 | 无 |

## PipeArchSec类

- Kind: `class`
- API name: `PipeArchSec`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/1-PipeArchSec%E7%B1%BB.htm
- Content checksum: `1e39da7c08d09503b8e75a8fe824bf149463a69664dd3873066472ed24a97bac`

## PipeArchSec 类

拱形管道截面

| 父类 | 描述 |
| --- | --- |
| PipeSection | 管道截面类 |

构造函数： public PipeArchSec();

构造函数： public PipeArchSec(int nVltNum,double dVltWidth,double dVltHeight,double dRadius,double dPly);

| 参数 | 描述 |
| --- | --- |
| nVltNum | 拱形弧段划分段数 |
| dVltWidth | 拱形宽度 |
| dVltHeight | 拱形高度 |
| dRadius | 拱形外接圆半径 |
| dPly | 拱形厚度 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Ply | double | 可读写， 设置和获取拱形厚度 |
| Radius | double | 可读写， 设置和获取拱形外接圆半径 |
| type | PipeSecType | 只读，重写 . 获取截面类型 |
| VltHeight | double | 可读写， 设置和获取拱形高度 |
| VltNum | int | 可读写， 设置和获取拱形弧段划分段数 |
| VltWidth | double | 可读写， 设置和获取拱形宽度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Build() | int 成功返回 1 ，失败返回小于等于 0 | 设置完各个属性之后调用此函数创建对象； | 无 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetCentPnt() | Dot 成功返回拱形中心点 | 获取拱形中心点，由于拱形截面中心点不容易定位，所以构建时设置了中心点，建模时设置中心点。 | 无 |
| GetCirNum() | int 成功返回截面多边形圈数 | 获取截面多边形圈数 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetDots() | Dots 成功返回截面坐标点 | 获取截面坐标点 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| Ne() | List<int> 成功返回截面多边形圈数 | 获取截面多边形圈数 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| New( int nVltNum, double dVltWidth, double dVltHeight, double dRadius, double dPly ) | int 成功返回 1 ，失败返回小于等于 0 | 构建凹槽形管道截面 | nVltNum ：拱形弧段分段数目 dVltWidth ：拱形宽度 dVltHeight ：拱形高度 dRadius ：拱形外接圆半径 dPly ：管道厚度 |

## PipeCircleSec类

- Kind: `class`
- API name: `PipeCircleSec`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/1-PipeCircleSec%E7%B1%BB.htm
- Content checksum: `b4fbd4db7f2fd392c55e68840df465239990ff33ae05d510a7d9f8d78d188eec`

## PipeCircleSec 类

圆形管道截面

| 父类 | 描述 |
| --- | --- |
| PipeSection | 管道截面类 |

构造函数： public PipeCircleSec();

构造函数： public PipeCircleSec(int nCirSecNum,double dRadius,double dPly);

| 参数 | 描述 |
| --- | --- |
| nCirSecNum | 圆的弧段数目 |
| dRadius | 圆的半径 |
| dPly | 圆的厚度 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CirSecNum | int | 可读写， 获取和设置圆的弧段数目 |
| Ply | double | 可读写， 圆的厚度 |
| Radius | double | 可读写， 圆的半径 |
| type | PipeSecType | 只读，重写 . 获取截面类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Build() | int 成功返回 1 ，失败返回小于等于 0 | 设置完各个属性之后调用此函数创建对象； | 无 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetCirNum() | int 成功返回截面多边形圈数 | 获取截面多边形圈数 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetDots() | Dots 成功返回截面坐标点 | 获取截面坐标点 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| Ne() | List<int> 成功返回截面多边形圈数 | 获取截面多边形圈数 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| New( int nCirSecNum, double dRadius, double dPly ) | int 成功返回 1 ，失败返回小于等于 0 | 构建圆形管道截面 | nCirSecNum ：圆的分段数目，越多圆形构建的越精细 dRadius ：半径 dPly ：管道厚度 |

## PipeModelInfo类

- Kind: `class`
- API name: `PipeModelInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/1-PipeModelInfo%E7%B1%BB.htm
- Content checksum: `b34444b0dc1571824088260485e9bb72286a3d57306672075b47c965c0667cbd`

## PipeModelInfo 类

管线建模信息

构造函数： public PipeModelInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CBType | CornerBuildMode | 可读写， 管线拐弯处建模方式 |
| CornerPara | double | 可读写， 拐弯出建模参数 平滑建模时拐弯出的基本角度或者截面数目，仅当建模方法为平滑建模时有效，只有在 modelType = 2 时才有效 |
| IsBegin | bool | 可读写， 是否封闭起始截面 |
| IsDoubleCreate | bool | 可读写， 是否双面建模 |
| IsEnd | bool | 可读写， 是否封闭终止截面 |
| IsEveryCover | bool | 可读写， 是否封闭每个截面 |
| IsShowEdges | bool | 可读写， 是否显示模型分明的棱角 |
| SMType | CornerSmootMode | 可读写， 平滑建模方式 只有在 modelType = 2 时才有效 |

## PipeNodeInfo类

- Kind: `class`
- API name: `PipeNodeInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/1-PipeNodeInfo%E7%B1%BB.htm
- Content checksum: `ea7f1942f9374eb97d75855dc272ead5b3d13f0ed438d204596b1bc6c231a5c2`

## PipeNodeInfo 类

管线节点信息

构造函数： public PipeNodeInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| bTooth | bool | 可读写，是否构建牙子 |
| centerPos | Dot3D | 可读写，管点中心点坐标 |
| connNum | int | 可读写， 与管点相连的 管段通道个数 |
| length | double | 可读写，长度 |
| raduisList | double[] | 可读写，管段半径长度列表 |
| relatedDots | Dots3D | 可读写，各管段方向点信息，即 与管点各通相连的管道端点或者管道上的点，用于计算各点与管道相连接的各个方向 |
| toothLength | double | 可读写，牙子长度 |
| toothRadExtra | double | 可读写，突出牙子半径长度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## PipePolySec类

- Kind: `class`
- API name: `PipePolySec`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/1-PipePolySec%E7%B1%BB.htm
- Content checksum: `04728ce09f7666695baa7e5dd092e8ffe44b1b412b4aad59d0839368db96e18c`

## PipePolySec 类

正多边形管道截面

| 父类 | 描述 |
| --- | --- |
| PipeSection | 管道截面类 |

构造函数： public PipePolySec();

构造函数： public PipePolySec(int nEdgeNum,double dRadius,double dPly);

| 参数 | 描述 |
| --- | --- |
| nEdgeNum | 多边形边数 |
| dRadius | 多边形外接圆半径 |
| dPly | 管道厚度 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| EdgeNum | int | 可读写， 获取和设置多边形边数 |
| Ply | double | 可读写， 获取和设置管道厚度 |
| Radius | double | 可读写， 获取和设置多边形外接圆半径 |
| type | PipeSecType | 只读，重写 . 获取截面类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Build() | int 成功返回 1 ，失败返回小于等于 0 | 设置完各个属性之后调用此函数创建对象； | 无 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetCirNum() | int 成功返回截面多边形圈数 | 获取截面多边形圈数 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetDots() | Dots 成功返回截面坐标点 | 获取截面坐标点 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| Ne() | List<int> 成功返回截面多边形圈数 | 获取截面多边形圈数 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| New( int nEdgeNum, double dRadius, double dPly ) | int 成功返回 1 ，失败返回小于等于 0 | 构建正多边形管道截面 | nEdgeNum ：多边形边数 dRadius ：多边形外接圆半径 dPly ：管道厚度 |

## PipeSectionInfo类

- Kind: `class`
- API name: `PipeSectionInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/1-PipeSectionInfo%E7%B1%BB.htm
- Content checksum: `b18c14210e73cc68f85d4e41e8257133c7a08a45203ba064576ffbcf63fea84a`

## PipeSectionInfo 类

各个截面信息字段表达式设置

| 父类 | 描述 |
| --- | --- |
| PipeSection | 管道截面类 |

构造函数： public PipeSectionInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| type | PipeSecType | 只读，获取截面类型 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetArchSecInfo( out int nVltNum, out string vltHeight, out string vltWidth, out string radius, out string ply ) | int 成功返回 1 ，失败返回小于等于 0 | 获取拱形管道截面信息 | nVltNum ： 段数 vltHeight ： 高度 vltWidth ： 宽度 radius ：半径 ply ： 厚度 |
| GetCircleSecInfo( out int nCirSecNum, out string radius, out string ply ) | int 成功返回 1 ，失败返回小于等于 0 | 获取圆形管道截面信息 | nCirSecNum ： 圆面段数 radius ： 半径 ply ： 厚度 |
| GetCirNum() | int 成功返回截面多边形圈数 | 获取截面多边形圈数 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetDots() | Dots 成功返回截面坐标点 | 获取截面坐标点 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetGrooveSecInfo( out string outWidth, out string outHeight, out string inWidth, ref string inHeight, out string ply ) | int 成功返回 1 ，失败返回小于等于 0 | 获取凹槽形管道截面信息 | outWidth ： 外部宽度 outHeight ： 外部高度 inWidth ： 内部宽度 inHeight ：内部高度 ply ：厚度 |
| GetPipeSecType() | PipeSecType 成功返回管线截面样式 | 获取管线截面样式 | 无 |
| GetPloySecInfo( out int nEdgeNum, out string radius, out string ply ) | int 成功返回 1 ，失败返回小于等于 0 | 获取正多边形管道截面信息 | nEdgeNum ： 多边形边数 radius ： 半径 ply ： 厚度 |
| GetSquareInfo( out string inWidth, out string inHeight, out string ply ) | int 成功返回 1 ，失败返回小于等于 0 | 获取方形管道截面信息 | inWidth ： 宽度 inHeight ： 高度 ply ： 厚度 |
| GetStarSecInfo( out int nDegNum, out string inRaduis, out string outRadius, out string ply ) | int 成功返回 1 ，失败返回小于等于 0 | 获取星形管道截面信息 | nDegNum ： 星形边个数 inRaduis ： 内部半径 outRadius ： 外部半径 ply ： 厚度 |
| Ne() | List<int> 成功返回截面多边形圈数 | 获取截面多边形圈数 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| setArchSecInfo( int nVltNum, string vltHeight, string vltWidth, string radius, string ply ) | int 成功返回 1 ，失败返回小于等于 0 | 设置拱形管道截面信息 | nVltNum ： 拱形圆段数 vltHeight ： 拱形高度 vltWidth ： 拱形宽度 radius ： 半径 ply ： 厚度 |
| SetCircleSecInfo( int nCirSecNum, string radius, string ply ) | int 成功返回 1 ，失败返回小于等于 0 | 设置圆形管道截面信息 | nCirSecNum ： 圆面段数 radius ： 半径 ply ： 厚度 |
| SetGrooveSecInfo( string outWidth, string outHeight, string inWidth, string inHeight, string ply ) | int 成功返回 1 ，失败返回小于等于 0 | 设置凹槽形管道截面信息 | outWidth ： 外部宽度 outHeight ： 外部高度 inWidth ： 内部宽度 inHeight ： 内部高度 ply ： 厚度 |
| SetPloySecInfo( int nEdgeNum, string radius, string ply ) | int 成功返回 1 ，失败返回小于等于 0 | 设置正多边形管道截面信息 | nEdgeNum ： 多边形边数 radius ： 半径 ply ： 厚度 |
| SetSquareInfo( string inWidth, string inHeight, string ply ) | int 成功返回 1 ，失败返回小于等于 0 | 设置方形管道截面信息 | inWidth ： 内部宽度 inHeight ： 内部高度 ply ： 厚度 |
| SetStarSecInfo( int nDegNum, string inRaduis, string outRadius, string ply ) | int 成功返回 1 ，失败返回小于等于 0 | 设置星形管道截面信息 | nDegNum ： 星形边数 inRaduis ： 内部半径 outRadius ： 外部半径 ply ： 厚度 |

## PipeSection类

- Kind: `class`
- API name: `PipeSection`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/1-PipeSection%E7%B1%BB.htm
- Content checksum: `eab1c0f438b4ff07df00bcb01ec1e26f4e83e3c3845b1886be59d305191854ac`

## PipeSection 类

管道截面类

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| type | PipeSecType | 只读，重写 . 获取截面类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetCirNum() | int 成功返回截面多边形圈数 | 获取截面多边形圈数 | 无 |
| GetDots() | Dots 成功返回截面坐标点 | 获取截面坐标点 | 无 |
| Ne() | List<int> 成功返回截面多边形圈数 | 获取截面多边形圈数 | 无 |

## PipeSingleCirlceSec类

- Kind: `class`
- API name: `PipeSingleCirlceSec`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/1-PipeSingleCirlceSec%E7%B1%BB.htm
- Content checksum: `bad2268a13667c9461a5557b066e34774979334188113d62c03066049c050417`

## PipeSingleCirlceSec 类

单圈圆形管道截面

| 父类 | 描述 |
| --- | --- |
| PipeSection | 管道截面类 |

构造函数： public PipeSingleCirlceSec();

构造函数： public PipeSingleCirlceSec(int nCirSecNum,double dRadius);

| 参数 | 描述 |
| --- | --- |
| nCirSecNum | 圆的弧段数目 |
| dRadius | 圆的半径 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CirSecNum | int | 可读写， 获取和设置圆的弧段数目 |
| Radius | double | 可读写， 圆的半径 |
| type | PipeSecType | 只读，重写 . 获取截面类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Build() | int 成功返回 1 ，失败返回 0 | 设置完各个属性之后调用此函数创建对象 | 无 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetCirNum() | int 成功返回截面多边形圈数 | 获取截面多边形圈数 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetDots() | Dots 成功返回截面坐标点 | 获取截面坐标点 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| Ne() | List<int> 成功返回截面多边形圈数 | 获取截面多边形圈数 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| New( int nCirSecNum, double dRadius ) | int 成功返回 1 ，失败返回 0 | 构建 单圈 圆形截面 | nCirSecNum ：段数 dRadius ：圆形半径 |

## PipeSquare类

- Kind: `class`
- API name: `PipeSquare`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/1-PipeSquare%E7%B1%BB.htm
- Content checksum: `da14fdb1362a3f9a9ccd54041b56517fcd6c0f79670166ca13a8e5458dddf125`

## PipeSquare 类

方形管道截面

| 父类 | 描述 |
| --- | --- |
| PipeSection | 管道截面类 |

构造函数： public PipeSquare();

构造函数： public PipeSquare(double dOutWidth,double dOutHeight,double dPly);

| 参数 | 描述 |
| --- | --- |
| dOutWidth | 方管外宽 |
| dOutHeight | 方管外高 |
| dPly | 厚度 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| OutHeight | double | 可读写， 获取和设置方管外高 |
| OutWidth | double | 可读写， 获取和设置方管外宽 |
| Ply | double | 可读写， 设置和获取厚度 |
| type | PipeSecType | 只读，重写 . 获取截面类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Build() | int 成功返回 1 ，失败返回小于等于 0 | 设置完各个属性之后调用此函数创建对象； | 无 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetCirNum() | int 成功返回截面多边形圈数 | 获取截面多边形圈数 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetDots() | Dots 成功返回截面坐标点 | 获取截面坐标点 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| Ne() | List<int> 成功返回截面多边形圈数 | 获取截面多边形圈数 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| New( double dWidth, double dHeight, double dPly ) | int 成功返回 1 ，失败返回小于等于 0 | 构建方形管道截面 | dWidth ：方形宽度 dHeight ：方形高度 dPly ：管道厚度 |

## PipeStarSec类

- Kind: `class`
- API name: `PipeStarSec`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/1-PipeStarSec%E7%B1%BB.htm
- Content checksum: `e6f643773c771f37ed08fe295335dfb01df2f1026c2fca6c11a4a14193bb29cc`

## PipeStarSec 类

星形管道截面

| 父类 | 描述 |
| --- | --- |
| PipeSection | 管道截面类 |

构造函数： public PipeStarSec();

构造函数： public PipeStarSec(int nDegNum,double dInR,double dOutR,double dPly);

| 参数 | 描述 |
| --- | --- |
| nDegNum | 星的角数目 |
| dInR | 星形截面的内接圆半径 |
| dOutR | 星形截面的外接圆半径 |
| dPly | 管道厚度 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DegNum | int | 可读写， 获取和设置星的角数目 |
| InR | double | 可读写， 获取和设置星形截面的内接圆半径 |
| OutR | double | 可读写， 获取和设置星形截面的外接圆半径 |
| Ply | double | 可读写， 获取和设置管道厚度 |
| type | PipeSecType | 只读，重写 . 获取截面类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Build() | int 成功返回 1 ，失败返回小于等于 0 | 设置完各个属性之后调用此函数创建对象； | 无 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetCirNum() | int 成功返回截面多边形圈数 | 获取截面多边形圈数 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetDots() | Dots 成功返回截面坐标点 | 获取截面坐标点 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| Ne() | List<int> 成功返回截面多边形圈数 | 获取截面多边形圈数 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| New( int nDegNum, double dInR, double dOutR, double dPly ) | int 成功返回 1 ，失败返回小于等于 0 | 构建星形管道截面 | nDegNum ：星形的角数目 dInR ：星形外接圆半径 dOutR ：星形内接圆半径 dPly ：管道厚度 |

## PipeWellInfo类

- Kind: `class`
- API name: `PipeWellInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/1-PipeWellInfo%E7%B1%BB.htm
- Content checksum: `17622eac66bbb8bdcaee0662324f84f4c553d0077a79d818ecc9cbd3474ae2e3`

## PipeWellInfo 类

管井的管道信息类

构造函数： public PipeWellInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Depth | double | 可读写， 管井深度 |
| Length | double | 可读写， 方井内长度 |
| WellDiam | double | 可读写， 圆井的管井、井盖直径 , 不含井室厚度 |
| WellLidPly | double | 可读写， 井盖厚度 |
| WellRoomPly | double | 可读写， 井室厚度 |
| WellShapeType | WellShapeMode | 可读写， 管井类型 |
| Width | double | 可读写， 方井内宽度 |

## PipiGrooveSec类

- Kind: `class`
- API name: `PipiGrooveSec`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/1-PipiGrooveSec%E7%B1%BB.htm
- Content checksum: `8286326aef83812ac742860365d52adfd743265b5a637cd228c832d041116e8c`

## PipiGrooveSec 类

凹槽形管道截面

| 父类 | 描述 |
| --- | --- |
| PipeSection | 管道截面类 |

构造函数： public PipiGrooveSec();

构造函数： public PipiGrooveSec(double dOutWidth, double dOutHeight, double dInWidth, double dIntHeight, double dPly);

| 参数 | 描述 |
| --- | --- |
| dOutWidth | 凹槽外部宽度 |
| dOutHeight | 凹槽外部高度 |
| dInWidth | 凹槽内部宽度 |
| dIntHeight | 凹槽内部高度 |
| dPly | 管道厚度 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| InHeight | double | 可读写， 获取和设置凹槽内部高度 |
| InWidth | double | 可读写， 获取和设置凹槽内部宽度 |
| OutHeight | double | 可读写， 获取和设置凹槽外部高度 |
| OutWidth | double | 可读写， 获取和设置凹槽外部宽度 |
| Ply | double | 可读写， 获取和设置管道厚度 |
| type | PipeSecType | 只读，重写 . 获取截面类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Build() | int 成功返回 1 ，失败返回小于等于 0 | 设置完各个属性之后调用此函数创建对象； | 无 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetCirNum() | int 成功返回截面多边形圈数 | 获取截面多边形圈数 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| GetDots() | Dots 成功返回截面坐标点 | 获取截面坐标点 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| Ne() | List<int> 成功返回截面多边形圈数 | 获取截面多边形圈数 ( 从 MapGIS.G3DAnalysis.GeoModeling.PipeSection 继承 ) | 无 |
| New( double dOutWidth, double dOutHeight, double dInWidth, double dIntHeight, double dPly ) | int 成功返回 1 ，失败返回小于等于 0 | 构建凹槽形管道截面 | dOutWidth ：凹槽形的外宽 dOutHeight ：凹槽形的外高 dInWidth ：凹槽形的内宽 dIntHeight ：凹槽形的内高 dPly ：管道厚度 |

## GeoPointCloudModeling.ProgressCallBackDelegate委托

- Kind: `delegate`
- API name: `GeoPointCloudModeling.ProgressCallBackDelegate`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/3-GeoPointCloudModeling.ProgressCallBackDelegate%E5%A7%94%E6%89%98.htm
- Content checksum: `db8b357ed188dd56ad004eae10bd3f3f18ddd5ddb7b7a730994dddc5cce681a0`

## GeoPointCloudModeling.ProgressCallBackDelegate 委托

离散点云建模的进度消息事件处理函数

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate ProgressCallBackDelegate( int nCurValue, int nMaxValue, string strMsg ) | 无 | 离散点云建模的进度消息事件处理函数 | nCurValue ：当前进度值 nMaxValue ：整体进度值 strMsg ：当前在建的点云数据 las 文件所构建的对应简单要素类名称 |

## CornerBuildMode枚举

- Kind: `enum`
- API name: `CornerBuildMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/4-CornerBuildMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `b7009711bccca4c15877cb8e64b9eff355310b3bbdd0ebec15f44deff8257964`

## CornerBuildMode 枚举

管线转弯处建模方式信息

### 成员

| 成员 | 说明 |
| --- | --- |
| Direct | 直接建模 |
| Smooth | 平滑建模 |
| UnKnow | 未定义 |

## CornerSmootMode枚举

- Kind: `enum`
- API name: `CornerSmootMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/4-CornerSmootMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `d74d77d066264be03c31588386cc03dba88690cdd350a450bf7019b9f716d9c7`

## CornerSmootMode 枚举

如果是采用平滑建模，则可以分为下面几种方式

### 成员

| 成员 | 说明 |
| --- | --- |
| Degree | 按指定角度划分 |
| Secnum | 按指定段数划分 |
| UnKnow | 未定义 |

## PipeSecType枚举

- Kind: `enum`
- API name: `PipeSecType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/4-PipeSecType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `07eabb63ab294b3e2b1ca18bd3b832d92cd90b9fe37ad97fd0aead5391baaa7e`

## PipeSecType 枚举

管线截面样式

### 成员

| 成员 | 说明 |
| --- | --- |
| Sec_Arch | 拱形 |
| Sec_Circle | 圆形 |
| Sec_Groove | 凹槽形 |
| Sec_Polygon | 多边形 |
| Sec_Square | 方形 |
| Sec_Star | 星形 |
| Unknown | 未定义 |

## WellShapeMode枚举

- Kind: `enum`
- API name: `WellShapeMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.GeoModeling/4-WellShapeMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `f983bfc4810c5b43f2bc28aa1b6475c1d825caa120f3a00ea283e44dd6653e29`

## WellShapeMode 枚举

管井类型枚举

### 成员

| 成员 | 说明 |
| --- | --- |
| CircleWell | 圆形管井 |
| NoneWell | 未定义 |
| SuqareWell | 方形 |
