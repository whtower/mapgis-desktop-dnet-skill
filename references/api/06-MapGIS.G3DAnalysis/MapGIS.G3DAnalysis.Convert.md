# MapGIS.G3DAnalysis.Convert

- Assembly: `06-MapGIS.G3DAnalysis`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.G3DAnalysis.Convert命名空间

- Kind: `namespace`
- API name: `MapGIS.G3DAnalysis.Convert`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Convert/0-MapGIS.G3DAnalysis.Convert%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `254b383b213e6b2fdd9cc4eadd4cb902feb96bc3802109fa2d5d66bc72e46380`

# MapGIS.G3DAnalysis.Convert 命名空间

三维数据转换组件，包括模型数据导入、导出

| 类 | 说明 |
| --- | --- |
| GeoDataConv3D | 三维数据转换类 |
| McxParam | mcx 参数类 |

| 委托 | 说明 |
| --- | --- |
| GeoDataConv3D.ProgressHandler | 消息事件 |

## GeoDataConv3D类

- Kind: `class`
- API name: `GeoDataConv3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Convert/1-GeoDataConv3D%E7%B1%BB.htm
- Content checksum: `f787503693231d4475d617468c9b36f13aa9aa88c9c04cec50263dd66b3a83d5`

## GeoDataConv3D 类

三维数据转换类

构造函数： public GeoDataConv3D();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Close() | int 成功返回大于 0 ，失败返回小于等于 0 | 转换完成 | 无 |
| Convert () | int 成功返回大于 0 ，失败返回小于等于 0 | 开始转换 | 无 |
| static CreateMcxFile ( string strDataFilePath, string mcxFileName, McxParam mcxParam, bool bCoverWrite ) | int 1 成功 0 打开文件失败 -1 没有符合要求的数据 -2 创建索引文件失败 -3 已存在同名索引文件且不覆盖 | 生成数据数据索引文件 | strDataFilePath ：原始数据文件路径根目录 mcxFileName ：生成的索引文件名 mcxParam ：参数类 mcx 参数 bCoverWrite ：是否覆盖同名索引文件 |
| Dispose() | 无 | 销毁对象 | 无 |
| static GenXmlCfg( string strSrcFile, List< Dot3D > posList, List< Dot3D > scaleList, List< Dot3D > quaternionList, List<string> filePathList ) | int 0: 写入失败 -1: 参数错误 1: 成功 | 生成批量模型配置文档 | strSrcFile ：配置文件绝对路径 posList ：模型定位点列表 scaleList ：模型缩放系数列表 quaternionList ：模型旋转系数列表 filePathList ：模型文件相对路径列表 |
| static GenXmlCfgEx( string szXMLName, string szSrcURL, string szDataDir, string dataDescFldName, string posXFldName, string posYFldName, string posZFldName, string scaleXFldName, string scaleYFldName, string scaleZFldName, string rotateXFldName, string rotateYFldName, string rotateZFldName ) | int 0: 写入失败 -1: 参数错误 1: 成功 | 通过外部批量定位信息生成数据批量配置 xml 文件 | szXMLName: xml 配置文件名称，数据直接生成到 szDataDir 文件夹中 szSrcURL: 批量导入变换参数 url ， Mapgis 支持的本地文件 或 Mapgis 简单要素类 / 对象类 szDataDir: 包含外部三维模型文件的本地文件夹路径 dataDescFldName: url 指定数据中描述三维模型文件在本地文件夹中的相对路径字段名称，为 null 或 "" 则数据不处理 posXFldName: url 指定数据中描述 x 轴偏移字段名称，为 null 或 "" 表示从几何中获取值 posYFldName: url 指定数据中描述 y 轴偏移字段名称，为 null 或 "" 表示从几何中获取值 posZFldName: url 指定数据中描述 z 轴偏移字段名称，为 null 或 "" 表示从几何中获取值 scaleXFldName: url 指定数据中描述 x 轴旋转字段名称，为 null 或 "" 表示无变化 scaleYFldName: url 指定数据中描述 y 轴旋转字段名称，为 null 或 "" 表示无变化 scaleZFldName: url 指定数据中描述 z 轴旋转字段名称，为 null 或 "" 表示无变化 rotateXFldName: url 指定数据中描述 x 轴缩放字段名称，为 null 或 "" 表示无变化 rotateYFldName: url 指定数据中描述 y 轴缩放字段名称，为 null 或 "" 表示无变化 rotateZFldName: url 指定数据中描述 z 轴缩放字段名称，为 null 或 "" 表示无变化 |
| static GetMcxFileInfo( string mcxFileName, ref int dataType, ref Dot3D posiTion ) | bool 成功返回 true ，失败返回 false | 解析获取 mcx 文件信息 获取 mcx 数据类型和定位点坐标 | mcxFileName ：索引文件 mcx 文件 dataType ：数据类型数据类型 posiTion ：模型参考点定位点 |
| GetTranslation() | Dot3D 返回导出对应的平移坐标 | 获取导出对应的平移坐标 当且仅当 SetExpDataSrc 方法设置了 isTranslation=true 时才有意义，默认返回 (0,0,0) | 无 |
| static ImportDymLine( string strSrcFile, ref List< Dots3D > posList, RasterDataSet dataSet, double terrainScale ) | int 成功返回 1 ，失败返回小于等于 0 | 导入动态点轨迹 | strSrcFile ：数据文件 posList ：轨迹线序列 dataSet ：地形 terrainScale ：地形缩放比 |
| static ImportRoadPressure( string szLineURL, string strSrcFile, ref List< Dots3D > lineList, ref List<List<float>> roadPressure, RasterDataSet dataSet, double terrainScale ) | int 成功返回 1 ，失败返回小于等于 0 | 导入道路压力数据 | szLineURL ：道路数据 URL strSrcFile ：道路压力文件 lineList ：内存道路线数据 roadPressure ：内存道路线数据 dataSet ：地形 terrainScale ：地形缩放比 |
| static ImportXModel( string szFilePath, GeoMultiEntity model ) | int 成功返回 1 ，失败返回小于等于 0 | 导入 .x 模型，转为简单要素 | szFilePath ： .x 数据文件 model ：内存模型 |
| SaveRegionDataToMongoDB( List<string> RegionFileDirPathList, string mongDbName, string mongoDbURL) | int 成功返回 1 ，失败返回 0 | 将缓存数据 (Region 和 osgb 数据 ) 保存到 MongoDB 数据库 | RegionFileDirPathList: Region 数据文件的根目录列表 mongDbName: mongBd 的名称 mongoDbURL: MongoDb 的 URL 地址，具体到 MongoDb 的端口号即可 |
| SetExpDataSrc( SFeatureCls srcSFCls, string destFile, bool isTranslation ) | int 成功返回 1 ，失败返回小于等于 0 | 数据导出函数 设置数据导出函数原始和目的数据源信息 ; 其中目的数据源通过文件后缀名来判断 obj/3ds 等类型 ; 设置导出时，是否将数据进行中心平移，默认是不平移，同时配合 GetTranslation 一起使用 | srcSFCls ：原始数据源 destFile ：目的数据源文件 isTranslation ：是否将数据进行中心平移 |
| SetImpDataSrc( string strSrcFile, SFeatureCls destSFCls ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . 数据导入函数 设置数据导入函数原始和目的数据源信息 ; 其中原始数据源通过文件后缀名来判断 obj/3ds 等类型 ; | strSrcFile ：原始数据源文件 destSFCls ：目的数据源 |
| SetImpDataSrc( List<string> strSrcFileList, SFeatureCls destSFCls ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . 数据导入函数 设置数据导入函数原始和目的数据源信息 ; 其中原始数据源通过文件后缀名来判断 obj/3ds 等类型 ; | strSrcFileList ：原始数据源文件 destSFCls ：目的数据源 |
| SetOption( bool bComplex, bool bOverwrite ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . 设置数据转换参数 | bComplex ：是否将文件作为一个要素导入 , 缺省值为 false bOverwrite ：是否将系统库中已存在的纹理覆盖 , 缺省值为 true |
| SetProcessCallback( MPDNativeInterface callBackProc ) | int 成功返回 1 ，失败返回小于等于 0 | 设置回调函数 | callBackProc ：注册回调函数类（处理信息） |
| SetSymDataSrc( string modelFile, Symbol3DLibrary symlib ) | int 成功返回点符号 ID | 符号导入函数 ; 其中原始数据源通过文件后缀名来判断 obj/3ds 类型 ; | modelFile ：原始模型数据文件 ; 后缀为 obj/3ds 类型 symlib ：三维符号库 |
| SetTransOption( bool bPlanet, Dot3D pos, Dot3D scale, Dot3D quaternion ) | int 成功返回 1 ，失败返回小于等于 0 | 设置数据变换属性 | bPlanet ：是否转为球面数据 pos ：平移参考点 scale ： x,y,z 方向缩放比 quaternion ： x,y,z 旋转参数 ; 以度为单位 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event GeoDataConv3D.ProgressHandler ProgressMsg | 消息事件 | 无 |

### 示例

#### Convert 方法示例

| C# |
| --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; using MapGIS.G3DAnalysis.Convert; // 关联数据源 Server svr = new Server(); svr.Connect( "mapgislocal" , "" , "" ); // 设置导入模型的目的数据库 DataBase db = svr.OpenGDB( "TestDB" ); if (db != null ) { // 创建简单要素类对象，为模型导入到数据库的简单要素类 SFeatureCls desSfcls = new SFeatureCls(db); // 创建打开文件对话框 OpenFileDialog openFilelDialog = new OpenFileDialog(); // 设置打开文件对话框的文件格式 openFilelDialog.Filter = "*.3ds;*.obj;*.dae;*.osgb|*.3ds;*.obj;*.dae;*.osgb" ; if (openFilelDialog.ShowDialog() != DialogResult.OK) return ; //// 获取选中文件的路径 string path = openFilelDialog.FileName; int index = path.LastIndexOf( '\\' ); // 截取模型名称 string name = path.Substring(index + 1); // 设置类类型为面类型 GeomType type = GeomType.Surface; //// 创建简单要素类，名为 " 导入的模型 " int clsID = desSfcls.Create(name, type, 0, 0, null ); // 创建数据转换对象 GeoDataConv3D covert3D = new GeoDataConv3D(); // 数据导入 int result = covert3D.SetImpDataSrc(path, desSfcls); // 设置数据转换参数 , 第一个参数是否将文件作为一个要素导入 , 缺省值为 false ，第二个参数是否将系统库中已存在的纹理覆盖 , 缺省值为 true covert3D.SetOption( false , true ); // 设置导入模型的位置 Dot3D posDot = new Dot3D(0, 0, 0); Dot3D scale = new Dot3D(1, 1, 1); Dot3D angle = new Dot3D(0, 0, 0); // 设置数据变换属性 covert3D.SetTransOption( false , posDot, scale, angle); // 开始转换 int i = covert3D.Convert(); if (i > 0) MessageBox.Show( " 导入成功 " ); // 结束转换 covert3D.Close(); desSfcls.Close(); db.Close(); } else { MessageBox.Show( " 数据库打开失败！ " ); } svr.DisConnect(); |

备注

1. 通过本方法，可以将外部模型导入到 MapGIS 数据库中。

2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ， MapGIS.GeoMap.dll ， MapGIS.G3DAnalysis 。

3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### CreateMcxFile 方法示例

本示例为将本地的倾斜影像数据转换成 MCX 文件。

| C# |
| --- |
| using MapGIS.G3DAnalysis.Convert; using MapGIS.GeoObjects.Geometry ； Dot3D post = new Dot3D(); post.X = 0; post.Y = 0; post.Z = 0; // 执行数据转换 int i = GeoDataConv3D.CreateMcxFile( @"F:\data\3Ddata\ 倾斜摄影数据 \ 测试数据 \testData" , @"F:\data\3Ddata\ 倾斜摄影数据 \ 测试数据 \testGD.mcx" , post); if (i>0) { MessageBox.Show( " 转换成功！ " ); } else { MessageBox.Show( " 转换失败！ " ); } |

## McxParam类

- Kind: `class`
- API name: `McxParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Convert/1-McxParam%E7%B1%BB.htm
- Content checksum: `6d730649e5a2dd2db885fc766acde0e0585940b15ca670929193f158235c6b49`

## McxParam 类

mcx 参数类

构造函数： public McxParam();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CenterPoint | Dot3D | 可读写，中心点 |
| IsLongLatDegree | bool | 可读写，是否为经纬度数据 |
| IsSphere | bool | 可读写，是否为球面模式 |
| Rotate | Dot3D | 可读写，旋转 |
| Scale | Dot3D | 可读写，缩放比 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## GeoDataConv3D.ProgressHandler委托

- Kind: `delegate`
- API name: `GeoDataConv3D.ProgressHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Convert/3-GeoDataConv3D.ProgressHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `ae743c7d99f4a7db14f101b6aab7584fe7b9e446e60dfd08224c9b477e9d5fe1`

## GeoDataConv3D.ProgressHandler 委托

三维数据转换进度的消息事件

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate GeoDataConv3D.ProgressHandler( int CurValue, int MaxValue, string strMsg ) | 无 | 三维数据转换进度的消息事件 | CurValue ：当前值 MaxValue ：最大值 strMsg ：消息 |
