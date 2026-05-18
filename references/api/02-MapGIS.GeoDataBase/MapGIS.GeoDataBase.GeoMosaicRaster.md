# MapGIS.GeoDataBase.GeoMosaicRaster

- Assembly: `02-MapGIS.GeoDataBase`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoDataBase.GeoMosaicRaster命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoDataBase.GeoMosaicRaster`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/0-MapGIS.GeoDataBase.GeoMosaicRaster%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `772ef83cfc598ea2f1c8da0f78f468639325051fc6ccd2377e022f1583b13d9e`

# MapGIS.GeoDataBase.GeoMosaicRaster 命名空间

镶嵌栅格数据集组件

| 类 | 说明 |
| --- | --- |
| DynamicRaster | 动态投影栅格对象类 |
| MDAddRasterProperty | 镶嵌数据集添加数据信息对象 |
| MDBuildBoundaryProperty | 镶嵌数据集构建边界线信息对象 |
| MDBuilderMng | 镶嵌数据集过滤器对象管理器 |
| MDBuildFootprintsProperty | 镶嵌数据集构建轮廓线信息对象 |
| MDBuildSeamLinesProperty | 镶嵌数据集构建接缝线信息对象 |
| MDCalculateCellSizeRangesProperty | 镶嵌数据集计算像元大小范围信息对象 |
| MDCreateProperty | 镶嵌数据集创建信息对象 |
| MDDefineProperty | 镶嵌数据集定义概视图信息对象 |
| MDDelRasterProperty | 镶嵌数据集删除栅格数据信息对象 |
| MDGenerateProperty | 镶嵌数据集生成概视图信息对象 |
| MDRasterBuilder | 镶嵌数据集过滤器信息对象 |
| MdsInfo | 镶嵌数据集信息类 |
| MDUpdateBoundaryProperty | 镶嵌数据集更新边界线信息对象 |
| MosaicDataSet | 镶嵌数据集 |
| MosaicRaster | 镶嵌栅格对象 |
| RasCellSize | 像元大小 ( 分辨率大小 ) |
| RasDataSource | 数据源信息 |
| RasKeyMeteData | 波段定义对象 |
| RasMosaicDef | 镶嵌栅格构造设置 |
| RasMosaicImgProps | 镶嵌数据集图像属性信息 |
| RasrasterInfo | 栅格基本信息 |
| Raster | 基础栅格对象类 |

| 接口 | 说明 |
| --- | --- |
| IBasRaster | 基本栅格接口 |

| 枚举 | 说明 |
| --- | --- |
| MdsDataState | 镶嵌栅格状态 |
| RasBlendType | RAS_BLENDTYPE 未定义 |
| RasBlendUnitType | 像元混合类型计量单位 |
| RasCompessType | 数据压缩类型 |
| RasMosaicMethod | 镶嵌运算符类型 |
| RasPolyTransform | 多项式变换方式 |
| RasProductDefine | 产品定义 |
| RasSeamlineMethod | RAS_SEAMLINEMETHOD 未定义 |
| RasSortMethod | 允许的镶嵌方法 |

## DynamicRaster类

- Kind: `class`
- API name: `DynamicRaster`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-DynamicRaster%E7%B1%BB.htm
- Content checksum: `e783538561ef3b567648a63d4f518edd5815ecd274f8e939669fe3e9648817d5`

## DynamicRaster 类

动态投影栅格对象类

| 父类 | 描述 |
| --- | --- |
| Raster | 基础栅格对象类 |

构造函数： public DynamicRaster();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| DynamicTransfrom( SRefData pDstSRS, ElpTransParam pElpTrans, RasPolyTransform transFrom ) | int | 动态投影变换 | pDstSRS: 目的投影参考系信息 pElpTrans: 变换参数 transFrom: 多项式变换方式 |
| op_Assign( DynamicRaster raster ) | DynamicRaster | 动态投影栅格对象类‘ =’ 运算符重载 | raster: 输入基础栅格对象类 |
| Open( string Name, RasAccessType accType ) | bool 成功 / 失败 true/false | 打开数据 | name: 数据路径 accType: 打开方式 |
| RasterIO( int bandNo, int xoff, int yoff, int xsize, int ysize, int bufxsize, int bufysize, ref double[] datas, ref byte[] data_flags ) | int 成功 / 失败 1/0 | 重载 影像数据块读取 | bandNo: 波段号 xoff: 数据块列方向像元偏移 yoff: 数据块行方向像元偏移 xsize: 数据块列数 ysize: 数据块行数 bufxsize: 要求返回的数据块列数 bufysize: 要求返回的数据块行数 datas: 数据块信息 ( 像元值按行存储 ) data_flags: 数据块像元值无效标识信息 |
| RasterIO( int nBandNo, Rect range, int nBuffXSize, int nBuffYSize, ref double[] datas, ref byte[] data_flags ) | int 成功 / 失败 1/0 | 重载 影像数据块读取 | nBandNo: 波段号 range: 影像范围 ( 数据逻辑范围 ) nBuffXSize: 要求返回的数据块列数 nBuffYSize: 要求返回的数据块行数 datas: 数据块信息 ( 像元值按行存储 ) data_flags: 数据块像元值无效标识信息 |

## MDAddRasterProperty类

- Kind: `class`
- API name: `MDAddRasterProperty`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-MDAddRasterProperty%E7%B1%BB.htm
- Content checksum: `0d253d19f26e8ad9007297c24c0c1a7d0ec0ec2177b829ed4b1ea3be4bb32ab1`

## MDAddRasterProperty 类

镶嵌数据集添加数据信息对象

构造函数： public MDAddRasterProperty();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Builder | MDRasterBuilder | 可读写，镶嵌数据集过滤器对象 |
| ForceSRSUseOption | bool | 可读写，是否强制使用投影参考信息 |
| MaxPyramidCellsize | double | 可读写，栅格金字塔最大像元大小 |
| MaxPyramidLevel | int | 可读写，栅格金字塔最大级别 |
| MinRowColNum | int | 可读写，栅格金字塔最小行数或列数 |
| RasDataDescription | string | 可读写，数据描述信息 |
| SpatialReference | SRefData | 可读写，默认空间参照系信息 |
| UpdateBoundaryOption | bool | 可读写，添加完成后是否更新边界信息 |
| UpdateCellSizeOption | bool | 可读写，添加完成后是否更新像元大小范围 |
| UpdateOverviewsOption | bool | 可读写，添加完成后是否更新概视图信息 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## MDBuildBoundaryProperty类

- Kind: `class`
- API name: `MDBuildBoundaryProperty`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-MDBuildBoundaryProperty%E7%B1%BB.htm
- Content checksum: `368e13fdf39ceb128d0c6030339f2f88b334d1f94620b72bdd84fb524a9aff5a`

## MDBuildBoundaryProperty 类

镶嵌数据集构建边界线信息对象

构造函数： public MDBuildBoundaryProperty();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AddFlag | int | 可读写，新增或更新标识 |
| BufferDistance | double | 可读写，缓冲半径 |
| PntMaxNumber | int | 可读写，边界线最大允许点数 |
| QueryDefIn | string | 可读写，属性过滤查询信息 |
| Tolerance | double | 可读写，像元容差大小 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## MDBuilderMng类

- Kind: `class`
- API name: `MDBuilderMng`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-MDBuilderMng%E7%B1%BB.htm
- Content checksum: `c1ab9b1702266ad4fda33f261a4330b15c8e81680feb40a4585a47e249373c82`

## MDBuilderMng 类

镶嵌数据集过滤器对象管理器

构造函数： public MDBuilderMng();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，总过滤器数目 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CreateBuilder(string builderName) | MDRasterBuilder 成功 / 失败 过滤器对象 /null | 创建镶嵌数据集过滤器对象 | builderName: 过滤器对象名 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetBuilderName(int index) | string 成功 / 失败 过滤器名 /null | 获取指定索引过滤器名 | index: 索引号 |

## MDBuildFootprintsProperty类

- Kind: `class`
- API name: `MDBuildFootprintsProperty`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-MDBuildFootprintsProperty%E7%B1%BB.htm
- Content checksum: `da895669c6c9bb206f2279b4b6bdcb95fb55afb618c7ec6c35eb5e010ba44619`

## MDBuildFootprintsProperty 类

镶嵌数据集构建轮廓线信息对象

构造函数： public MDBuildFootprintsProperty();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BufferDistance | double | 可读写，缓冲半径 |
| CalMethod | int | 可读写，计算方式 ( 四方向 -0 ，八方向 -1) |
| PntMaxNumber | int | 可读写，轮廓线最大允许点数 |
| QueryDefIn | string | 可读写，属性过滤查询信息 |
| SkipOverviewerOption | bool | 可读写，是否跳过概视图轮廓线的构建 |
| Tolerance | double | 可读写，像元容差大小 |
| UpdateBoundaryOption | bool | 可读写，构建完成后是否更新镶嵌数据集边界线 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetVaildDataRange( out double dMin, out double dMax ) | int 成功 / 失败 1/0 | 获取有效像元值范围 | dMin: 最小值 dMax: 最大值 |
| SetVaildDataRange( double dMin, double dMax ) | int 成功 / 失败 1/0 | 设置有效像元值范围 | dMin: 最小值 dMax: 最大值 |

## MDBuildSeamLinesProperty类

- Kind: `class`
- API name: `MDBuildSeamLinesProperty`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-MDBuildSeamLinesProperty%E7%B1%BB.htm
- Content checksum: `9056ab906c2827c27c175e222d56161d51677775dc328bb352ab0e4b049c24e4`

## MDBuildSeamLinesProperty 类

镶嵌数据集构建接缝线信息对象

构造函数： public MDBuildSeamLinesProperty();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BlendType | RasBlendType | 可读写，混合方式 |
| BlendWidth | double | 可读写，混合区宽度 |
| SeamlineMethod | RasSeamlineMethod | 可读写，接缝线类型 |
| Tolerance | double | 可读写，容差大小 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## MDCalculateCellSizeRangesProperty类

- Kind: `class`
- API name: `MDCalculateCellSizeRangesProperty`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-MDCalculateCellSizeRangesProperty%E7%B1%BB.htm
- Content checksum: `ca17848cba2dc1ecafc4442819c1df15b5a70c79bfeb9bf27e3e3b14e359c571`

## MDCalculateCellSizeRangesProperty 类

镶嵌数据集计算像元大小范围信息对象

构造函数： public MDCalculateCellSizeRangesProperty();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CellRangeFactor | double | 可读写，范围系数 |
| CellSizeFactor | double | 可读写，像元大小系数 |
| ComputeMaxCell | bool | 可读写，计算最大像元值 |
| ComputeMinCell | bool | 可读写，计算最小像元值 |
| QueryDefIn | string | 可读写，属性过滤查询信息 |
| UpdateMissingFlag | int | 可读写，是否仅更新缺失值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## MDCreateProperty类

- Kind: `class`
- API name: `MDCreateProperty`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-MDCreateProperty%E7%B1%BB.htm
- Content checksum: `c04d4f3f94ea51eff92c1e03a0f8be47d5ffb62bec0081e19616fbf5b1e45d7a`

## MDCreateProperty 类

镶嵌数据集创建信息对象

构造函数： public MDCreateProperty();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BandCount | int | 可读写，波段数 |
| CellType | RasDataType | 可读写，像元类型 |
| KeyMeteData | List< RasKeyMeteData > | 可读写，波段定义信息 |
| ProductDefine | RasProductDefine | 可读写，产品定义信息 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## MDDefineProperty类

- Kind: `class`
- API name: `MDDefineProperty`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-MDDefineProperty%E7%B1%BB.htm
- Content checksum: `7890a31858628ab209334db838e84940f0ae7fd3adaf6347c190d904b328169e`

## MDDefineProperty 类

镶嵌数据集定义概视图信息对象

构造函数： public MDDefineProperty();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BaseCellSize | double | 可读写，第一级概视图像元大小 |
| CompressionQuality | double | 可读写，压缩质量 |
| OverviewerLevels | short | 可读写，概视图级数 |
| OverviewFactor | double | 可读写，概视图采样系数 |
| Path | string | 可读写，概视图存放路径 |
| Range | Rect | 可读写，处理范围 |
| Resampling | RasResampleType | 可读写，概视图采样方法 |
| TileCols | int | 可读写，概视图最大列数 |
| TileRows | int | 可读写，概视图最大行数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetCompressionMethod() | int 成功 / 失败 压缩方法类型 /0 | 获取压缩方法 | 无 |
| SetCompressionMethod() | int 成功 / 失败 1/0 | 设置压缩方法 | 无 |

## MDDelRasterProperty类

- Kind: `class`
- API name: `MDDelRasterProperty`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-MDDelRasterProperty%E7%B1%BB.htm
- Content checksum: `70af894ff6a70e6c01142d4cdeab4d9288b94a3d41124fe97c1856683012a464`

## MDDelRasterProperty 类

镶嵌数据集删除栅格数据信息对象

构造函数： public MDDelRasterProperty();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| MarkAffectedOverviewsOption | bool | 可读写，是否标记受影响概视图 |
| QueryDefIn | string | 可读写，属性过滤查询信息 |
| RemoveItemCahceOption | bool | 可读写，是否删除镶嵌数据集项缓存 |
| RemoveMdsItemOption | bool | 可读写，是否移除镶嵌数据集项 |
| RemoveOverviewsOption | bool | 可读写，是否删除概视图 |
| UpdateBoundaryOption | bool | 可读写，是否更新边界 |
| UpdateCellSizeRangeOption | bool | 可读写，是否更新像元大小范围 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## MDGenerateProperty类

- Kind: `class`
- API name: `MDGenerateProperty`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-MDGenerateProperty%E7%B1%BB.htm
- Content checksum: `e4c4c19ea186f0f022c1c5a7d1f779fc46e9b425b4ef86bf14bd7e5bdd120342`

## MDGenerateProperty 类

镶嵌数据集生成概视图信息对象

构造函数： public MDGenerateProperty();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DefMissingTiles | bool | 可读写，是否定义缺失概视图分块 |
| GenerateMissingOverviews | bool | 可读写，是否仅生成缺失概视图图像 |
| GenerateOverviews | bool | 可读写，是否生成概视图 |
| QueryDefIn | string | 可读写，属性过滤查询信息 |
| RegenerateStaleImages | bool | 可读写，是否仅生成过时概视图图像 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## MDRasterBuilder类

- Kind: `class`
- API name: `MDRasterBuilder`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-MDRasterBuilder%E7%B1%BB.htm
- Content checksum: `5815413e8035cd3db9d01d70d8ad7455598149aa9e005e97124021511c0f9033`

## MDRasterBuilder 类

镶嵌数据集过滤器信息对象

构造函数： public MDRasterBuilder();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AllSupportFileExts | List< RasFileExtInfo > | 只读，所有支持的文件扩展名 |
| BuilderName | string | 只读，过滤器名称 |
| CatalogStru | Fields | 可读写，属性结构信息 |
| CurrentItemAtt | Record | 只读，当前属性记录 |
| CurrentItemURL | string | 只读，当前文件路径 |
| Filter | string | 可读写，过滤符字符串（支持文件查找通配符） |
| FullStru | Fields | 可读写，属性结构信息 |
| ItemCount | int | 只读，得到的数据条目数 |
| KeyMeteDatas | List< RasKeyMeteData > | 可读写，波段定义信息 |
| Paths | List<string> | 可读写，路径列表 |
| TraversalFlag | bool | 可读写，是否搜索子目录 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| BaginConstruction() | int | 开始数据过滤 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Next() | int | 获取下一个数据对象 | 无 |

## MdsInfo类

- Kind: `class`
- API name: `MdsInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-MdsInfo%E7%B1%BB.htm
- Content checksum: `5835c231129f9dfd67d2360da5c3a837b8a6a641552761863af17d1c7a02f29c`

## MdsInfo 类

镶嵌数据集信息类

构造函数： public MdsInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| aliasName | string | 可读写，数据别名 |
| CreateTime | DateTime | 可读写，创建时间 |
| Description | string | 可读写，描述信息 |
| DsID | int | 可读写，所属要素数据集 ID |
| Guid | ValueType | 只读，数据 GUID |
| ID | int | 只读，要素对象 ID |
| modelName | string | 可读写，模式名 |
| ModifyTime | DateTime | 可读写，最后修改时间 |
| Name | string | 可读写，数据名称 |
| Owner | string | 可读写，数据库所有者 |
| SrID | int | 可读写，所引用的空间参考系 ID |
| Type | XClsType | 只读，类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| Load(byte[] b) | bool 成功 / 失败 true/false | 用二进制字节流初始化 | b: 二进制字节流数组 |
| Save() | byte[] 成功 / 失败 二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |

## MDUpdateBoundaryProperty类

- Kind: `class`
- API name: `MDUpdateBoundaryProperty`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-MDUpdateBoundaryProperty%E7%B1%BB.htm
- Content checksum: `eaf303c9a717abb13d64e89b92d25d3ac82a0cfcab440915a59fe87300712e09`

## MDUpdateBoundaryProperty 类

镶嵌数据集更新边界线信息对象

构造函数： public MDUpdateBoundaryProperty();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BoundaryType | short | 可读写 |
| DstConnFld | string | 可读写，目的连接字段名 对应边界 / 轮廓线简单要素类中的某个属性字段名 ( 数值型或字符串型 ) |
| InConnFld | string | 可读写，输入连接字段名 对应输入的更新区简单要素类中的某个属性字段名 ( 数值型或字符串型 ) |
| UpdateWay | short | 可读写，更新方式 (0 ：按查询条件方式更新 1: 按连接字段方式更新 ) |
| WhereClause | string | 可读写，查询条件 ( 更新边界线时可以设置的输入数据查询过滤条件 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## MosaicDataSet类

- Kind: `class`
- API name: `MosaicDataSet`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-MosaicDataSet%E7%B1%BB.htm
- Content checksum: `cf154aae2341b7472a48f004d451b576f5ac3933059bad8b6fb09870642632b2`

## MosaicDataSet 类

镶嵌数据集

构造函数： public MosaicDataSet();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Boundary | SFeatureCls | 只读，边界线 |
| Catalog | SFeatureCls | 只读，目录简单要素类 ( 条目信息存储在简单要素类中 ) |
| CellSizeLevel | SFeatureCls | 只读，像元大小等级 |
| ClsID | int | 只读，获取类 ID |
| ClsInfo | IXClsInfo | 只读，类信息 |
| ClsName | string | 可读写，类名 |
| ClsType | XClsType | 只读，获取类型 |
| DataSource | RasDataSource | 只读，数据源信息 |
| GDataBase | DataBase | 只读，获取地理数据库 |
| KeyMeteData | List< RasKeyMeteData > | 只读，镶嵌数据集波段定义信息 |
| MosaicAliasName | string | 只读，别名 |
| MosaicMethod | RasMosaicMethod | 可读写，镶嵌方法 |
| Num | int | 只读，条目个数 |
| ProductDefine | RasProductDefine | 只读，镶嵌数据集产品定义 |
| Range | Rect | 只读，矩形范围 |
| RasterInfo | RasrasterInfo | 只读，镶嵌数据集基本信息 |
| SeamLine | SFeatureCls | 只读，接缝线 |
| SRefID | int | 只读，投影 ID |
| URL | string | 只读，获取类 URL |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddRasters( MDAddRasterProperty pAddRasterProperty, LogEventReceiver pCallBack ) | int 成功 / 失败 >=0( 返回成功标识添加成功的栅格数目 )/-1 | 添加栅格数据 | pAddRasterProperty: 栅格添加属性 pCallBack: 日志回调对象 |
| BuildBoundary( MDBuildBoundaryProperty pBuildBoundaryProperty, LogEventReceiver pCallBack ) | int 成功 / 失败 1/0 | 构建边界线 | pBuildBoundaryProperty: 构建边界线参数对象 pCallBack: 日志回调对象 |
| BuildFootprints( MDBuildFootprintsProperty pBuildFootPrintProperty, LogEventReceiver pCallBack ) | int 成功 / 失败 1/0 | 构建轮廓线 | pBuildFootPrintProperty: 构建轮廓线参数对象 pCallBack: 日志回调对象 |
| BuildSeamlines( MDBuildSeamLinesProperty pBuildSeamline, LogEventReceiver pCallBack ) | int 成功 / 失败 1/0 | 定义概视图 | pBuildSeamline: 定义概视图参数对象 pCallBack: 日志回调对象 |
| CalculateCellSizeRanges( MDCalculateCellSizeRangesProperty pCellSizeRangeProperty, LogEventReceiver pCallBack ) | int 成功 / 失败 1/0 | 计算项目可见性 ( 像元大小范围 ) | pCellSizeRangeProperty: 计算项目像元大小范围参数对象 pCallBack: 日志回调对象 |
| Close() | bool 成功 / 失败 true/false | 关闭镶嵌数据集 | 无 |
| Create( DataBase ptGDB, string Name, string AliasName, int srID, MDCreateProperty pMDCreateProperty ) | int 成功 / 失败 1/0 | 创建镶嵌数据集 | ptGDB: 数据库对象 Name: 镶嵌数据集名 AliasName: 别名 srID: 投影参考系 ID pMDCreateProperty: 创建镶嵌数据集参数对象 |
| CreateMosaicRaster( RasMosaicDef Def, Rect Rect, string WhereClause ) | MosaicRaster 成功 / 失败 动态镶嵌栅格对象 /null | 重载 按指定数据 OID 列表创建镶嵌栅格对象 | Def: 镶嵌栅格构造参数对象 Rect: 指定范围 WhereClause: 属性查询过滤条件 |
| CreateMosaicRaster(List<long> IdsList) | MosaicRaster 成功 / 失败 动态镶嵌栅格对象 /null | 重载 按指定数据 OID 列表创建镶嵌栅格对象 | IdsList: 源数据的 ObjectID 列表 |
| CreateRaster(long id) | DynamicRaster 成功 / 失败 动态投影栅格 /null | 按指定数据 OID 创建虚拟动态投影栅格 | id: 源数据的 ObjectID |
| DefineOverviews( MDDefineProperty pDefProperty, LogEventReceiver pCallBack ) | int 成功 / 失败 1/0 | 定义概视图 | pDefProperty: 定义概视图参数对象 pCallBack: 日志回调对象 |
| DelRasters( MDDelRasterProperty pDelRasterProperty, LogEventReceiver pCallBack ) | int 成功 / 失败 1/0 | 移除栅格 | pDelRasterProperty: 移除栅格参数对象 pCallBack: 日志回调对象 |
| Dispose() | 无 | 销毁对象 | 无 |
| GenerateOverviews( MDGenerateProperty pGenerateOverviewProperty, LogEventReceiver pCallBack ) | int 成功 / 失败 1/0 | 生成概视图 | pGenerateOverviewProperty: 生成概视图参数对象 pCallBack: 日志回调对象 |
| GetMetadata(bool isSync) | GeoMetadata 成功返回元数据类句柄，失败返回 nullptr | 获取元数据 | isSync: 是否先同步再获取元数据 |
| GetMosaicImgProperties( out RasMosaicImgProps ImgProps ) | int 成功 / 失败 1/0 | 获取镶嵌图像属性信息 | ImgProps: 镶嵌数据集属性对象 |
| GetNoData( int band, out bool bHasNoData, out double dNoData ) | int 成功 / 失败 1/0 | 获取无效值 | band: 波段号 bHasNoData: 是否有无效值 dNoData: 无效值 |
| GetStatistics( int nBandNo, out double pdfMin, out double pdfMax, out double pdfMean, out double padfStdDev, int bApproxOK, int bForce, LogEventReceiver pCallBack ) | int 成功 / 失败 1/0 | 获取统计信息 | nBandNo: 波段号 pdfMin: 最小值 pdfMax: 最大值 pdfMean: 平均值 padfStdDev: 方差 bApproxOK: 是否取近视值 bForce: 是否强制统计 pCallBack: 日志回调对象 |
| IsEmpty() | bool | 是否打开成功 | 无 |
| Open( DataBase ptGDB, int id ) | bool 成功 / 失败 true/false | 重载 打开镶嵌数据集 | ptGDB: 数据库对象 id: 镶嵌数据集 ID |
| Open( DataBase ptGDB, string filePath ) | bool 成功 / 失败 true/false | 重载 打开镶嵌数据集 | ptGDB: 数据库对象 filePath: 镶嵌数据集名 /URL( 当前 GDB 为 null 时可以穿 URL 打开 ) |
| static RemoveMosaicDS( DataBase ptGDB, int mdsID ) | bool 成功 / 失败 true/false | 移除镶嵌数据集 | ptGDB: 数据库对象 mdsID: 镶嵌数据集 ID |
| Select( QueryDef queryDef) | RecordSet 成功 / 失败 结果集 /null | 根据指定条件查询目录表结果集 | queryDef: 查询过滤条件 |
| SelectMIDs( QueryDef queryDef) | List<long> 成功 / 失败 OID 列表 /null | 根据指定条件查询目录表记录 OID 列表 | queryDef: 查询过滤条件 |
| SetMetadata( GeoMetadata metadata) | bool 成功 / 失败 true/false | 设置元数据 | metadata: 元数据类句柄 |
| SetMosaicImgProperties( RasMosaicImgProps ImgProps ) | int 成功 / 失败 1/0 | 设置镶嵌图像属性信息 | ImgProps: 镶嵌数据集属性对象 |
| SetNoData( int band, bool bHasNoData, double dNoData ) | int 成功 / 失败 1/0 | 设置无效值 | band: 波段号 bHasNoData: 是否有无效值 dNoData: 无效值 |
| SetStatistics( int nBandNo, double dfMin, double dfMax, double dfMean, double dfStdDev ) | int 成功 / 失败 1/0 | 设置统计信息 | nBandNo: 波段号 dfMin: 最小值 dfMax: 最大值 dfMean: 平均值 dfStdDev: 方差 |
| SyncMetadata() | bool 成功 / 失败 true/false | 同步元数据 | 无 |
| UpdateAliasName(string pszAliasName) | int | 更新别名 | pszAliasName |
| UpdateBoundary( SFeatureCls InRegSFcls, MDUpdateBoundaryProperty UpdateBoundaryProperty, LogEventReceiver pCallBack ) | int 成功 / 失败 >=0( 返回更新成功的几何数目 )/-1 | 更新边界 / 轮廓线 | InRegSFcls: 输入的更新区简单要素类 UpdateBoundaryProperty: 边界更新参数对象 pCallBack: 日志回调对象 |

## MosaicRaster类

- Kind: `class`
- API name: `MosaicRaster`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-MosaicRaster%E7%B1%BB.htm
- Content checksum: `2533482082764f7e82d69f102313eeb7b1b80ed80bcbccc02357cf9d0564c514`

## MosaicRaster 类

镶嵌栅格对象

| 父类 | 描述 |
| --- | --- |
| Raster | 基础栅格对象类 |

构造函数： public MosaicRaster();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| MosaicMethod | RasMosaicMethod | 可读写，镶嵌方法 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddRaster( DynamicRaster pRaster) | int 成功 / 失败 1/0 | 添加动态投影栅格对象 | pRaster: 动态投影栅格对象 |
| DelRaster(int index) | int 成功 / 失败 1/0 | 删除动态投影栅格对象 | index: 动态投影栅格对象索引 |
| GetRaster(int index) | DynamicRaster 成功 / 失败 动态投影栅格对象 /null | 获取指定索引的动态投影栅格对象 | index: 动态投影栅格对象索引 |
| GetRasterCount() | int | 获取镶嵌的动态投影栅格个数 | 成功 / 失败 个数 /0 |
| Open( string Name, RasAccessType operType ) | bool 成功 / 失败 true/false | 打开数据 | name: 数据路径 accType: 打开方式 |
| RasterIO( int bandNo, int xoff, int yoff, int xsize, int ysize, int bufxsize, int bufysize, ref double[] datas, ref byte[] data_flags ) | int 成功 / 失败 1/0 | 重载 影像数据块读取 | bandNo: 波段号 xoff: 数据块列方向像元偏移 yoff: 数据块行方向像元偏移 xsize: 数据块列数 ysize: 数据块行数 bufxsize: 要求返回的数据块列数 bufysize: 要求返回的数据块行数 datas: 数据块信息 ( 像元值按行存储 ) data_flags: 数据块像元值无效标识信息 |
| RasterIO( int nBandNo, Rect range, int nBuffXSize, int nBuffYSize, ref double[] datas, ref byte[] data_flags ) | int 成功 / 失败 1/0 | 重载 影像数据块读取 | nBandNo: 波段号 range: 影像范围 ( 数据逻辑范围 ) nBuffXSize: 要求返回的数据块列数 nBuffYSize: 要求返回的数据块行数 datas: 数据块信息 ( 像元值按行存储 ) data_flags: 数据块像元值无效标识信息 |
| SetBandCount(int nBandNumber) | int 成功 / 失败 1/0 | 设置镶嵌栅格的波段数 | nBandNumber: 波段数 |
| SetCellType( RasDataType eType) | int 成功 / 失败 1/0 | 设置镶嵌栅格的数据类型 | eType: 数据类型 |
| SetRange( Rect range) | int 成功 / 失败 1/0 | 设置镶嵌栅格的数据范围 | range: 范围 |
| SetXSize(int nXSize) | int 成功 / 失败 1/0 | 设置镶嵌栅格的像元列数 | nXSize: 列数 |
| SetYSize(int nYSize) | int 成功 / 失败 1/0 | 设置镶嵌栅格的像元行数 | nYSize: 行数 |

## RasCellSize类

- Kind: `class`
- API name: `RasCellSize`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-RasCellSize%E7%B1%BB.htm
- Content checksum: `735dafd501977c4ae5341f07e016eee4e4bfe518fd98030c741f928bc4fb58a5`

## RasCellSize 类

像元大小 ( 分辨率大小 )

构造函数： public RasCellSize();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| xsize | double | 可读写，列方向像元大小 |
| ysize | double | 可读写，行方向像元大小 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## RasDataSource类

- Kind: `class`
- API name: `RasDataSource`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-RasDataSource%E7%B1%BB.htm
- Content checksum: `71dddb9618a47e07e08bb7b922fd87e677baec299ff288fa5dcd1fc4399cb147`

## RasDataSource 类

数据源信息

构造函数： public RasDataSource();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| dataName | string | 可读写，数据名称 |
| dataType | string | 可读写，数据类型 |
| gdbName | string | 可读写， GDB 名称 |
| isBoundary | sbyte | 可读写，是否有边界线数据 |
| isSeamline | sbyte | 可读写，是否有接缝线数据 |
| ownerName | string | 可读写，数据源所属表空间 |
| svrName | string | 可读写，数据源名 |
| version | string | 可读写，数据版本 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## RasKeyMeteData类

- Kind: `class`
- API name: `RasKeyMeteData`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-RasKeyMeteData%E7%B1%BB.htm
- Content checksum: `a7e54df50b2466f89beb6e9250f0557f128462b6121333790719719e7c59f9fa`

## RasKeyMeteData 类

波段定义对象

构造函数： public RasKeyMeteData();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| band | int | 可读写，波段号 ( 从 1 开始 ) |
| maxWaveLength | double | 可读写，波长最大值 |
| minWaveLength | double | 可读写，波长最小值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## RasMosaicDef类

- Kind: `class`
- API name: `RasMosaicDef`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-RasMosaicDef%E7%B1%BB.htm
- Content checksum: `7744bf1820e09b95ccf474b463118a1019d7b735e447af21b263542b38c02a6c`

## RasMosaicDef 类

镶嵌栅格构造设置

构造函数： public RasMosaicDef();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Ascending | bool | 可读写，是否升序排列 |
| FldIndex | int | 可读写，字段所在索引 ( 当排列方式选择为按字段方式排列有效 ) |
| MaxMosaicRasters | int | 可读写，最大可镶嵌栅格数目 |
| MosaicMethod | RasMosaicMethod | 可读写，镶嵌方法 |
| ResampleType | RasResampleType | 可读写，采样类型 |
| SortMethod | RasSortMethod | 可读写，排列方式 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## RasMosaicImgProps类

- Kind: `class`
- API name: `RasMosaicImgProps`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-RasMosaicImgProps%E7%B1%BB.htm
- Content checksum: `a65bd429fab1c22b8b839c3fd202d62975207d6d76b177f8f27f8494e2c8f55a`

## RasMosaicImgProps 类

镶嵌数据集图像属性信息

构造函数： public RasMosaicImgProps();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AllowedFields | List<string> | 可读写，允许的字段 |
| AllowedSortModes | List< RasSortMethod > | 可读写，允许的镶嵌方法 |
| AppyColorCorrection | bool | 可读写，是否应用色彩校正 |
| Ascending | bool | 可读写，各镶嵌栅格影像是否升序排列 |
| BlendUnit | RasBlendUnitType | 可读写，像元混合单位 |
| BlendWidth | double | 可读写，像元混合宽度 |
| ClipToBound | bool | 可读写，是否始终将栅格裁剪至其边界 |
| ClipToRange | bool | 可读写，是否始终将栅格裁剪至其轮廓 |
| DefaultMosaicMethod | RasMosaicMethod | 可读写，镶嵌方法 |
| ImageSizeTolerance | double | 可读写，像元大小容差系数 |
| MaxMosaicRasters | int | 可读写，每次镶嵌使用栅格影像的最大个数 |
| MaxRequestLineCells | int | 可读写，最大请求列数 |
| MaxRequestLines | int | 可读写，最大请求行数 |
| RangeHasNoData | bool | 可读写，是否轮廓线可能含有 NoData |
| Resamping | RasResampleType | 可读写，默认重采样方法 |
| ViewPoint | Dot3D | 可读写，视点位置 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## RasrasterInfo类

- Kind: `class`
- API name: `RasrasterInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-RasrasterInfo%E7%B1%BB.htm
- Content checksum: `e156a4bc97c2bffef70f7e2c33bec943e9147c37f92a9695413185cf97183142`

## RasrasterInfo 类

栅格基本信息

构造函数： public RasrasterInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| bandCount | int | 可读写，波段数 |
| cellSize | RasCellSize | 可读写，像元大小 |
| cellType | RasDataType | 可读写，像元类型 |
| linecells | int | 可读写，列数 |
| lines | int | 可读写，行数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## Raster类

- Kind: `class`
- API name: `Raster`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/1-Raster%E7%B1%BB.htm
- Content checksum: `624ca5364c40df79d131953eecbb8427acad2b8d27e121c2b2c57b001801caa4`

## Raster 类

基础栅格对象类

构造函数： public Raster();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BandCount | int | 只读 |
| Boundary | IGeometry | 可读写 |
| BoundaryUseOff | bool | 可读写 |
| DataType | RasDataType | 只读 |
| Height | int | 只读 |
| Range | Rect | 只读 |
| Resampling | RasResampleType | 可读写 |
| SpatialReference | SRefData | 可读写 |
| Width | int | 只读 |
| XResolution | double | 只读 |
| YResolution | double | 只读 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AdaptiveBand(int nBandNo) | int 成功 / 失败 1/0 | 直方图变换 ( 自适应变换 ) | nBandNo: 波段号 |
| ApplayTransform( bool bTransOrient, double dx, double dy, out double dxOut, out double dyOut ) | int 成功 / 失败 1/0 | 坐标变换 | bTransOrient: 是否为逆变换 dx: X 坐标值 dy: Y 坐标值 dxOut: 变换后的 X 坐标值 dyOut: 变换后的 Y 坐标值 |
| BootBand(int nBandNo) | int 成功 / 失败 1/0 | 直方图变换 ( 平方根变换 ) | nBandNo: 波段号 |
| Dispose() | 无 | 销毁对象 | 无 |
| EqualizeBand(int nBandNo) | int 成功 / 失败 1/0 | 直方图变换 ( 均衡化变换 ) | nBandNo: 波段号 |
| GetColorTable() | ColorEntry [] 成功 / 失败 色表信息数组 /null | 获取色表信息 | 无 |
| GetContrastTable( int nBandNo, out byte[] ContrastTable ) | int 成功 / 失败 1/0 | 获取色表映射表信息 | nBandNo: 波段号 ContrastTable: 映射表数组 |
| GetHistogram( int bandno, ref double dfMin, ref double dfMax, ref int nBuckets, out int[] histogram, bool includeOutOfRange, bool approxOK, LogEventReceiver pCallBack ) | int 成功 / 失败 1/0 | 获取直方图信息 | bandno: 波段号 dfMin: 最小值 dfMax: 最大值 nBuckets: 存储分段数 histogram: 直方图统计信息 includeOutOfRange: 是否统计范围外信息 approxOK: 是否采用近似统计信息 pCallBack: 日志回调对象 |
| GetNoData( int bandNo, out double nodata, out int hasnodata ) | int 成功 / 失败 1/0 | 获取无效值信息 | bandNo: 波段号 nodata: 无效值 hasNoData: 是否有无效值 |
| GetPyLayerNum(out int nPyLayerNum) | int 金字塔层数 | 取金字塔层数 | nPyLayerNum: 层数 |
| GetPyLayerXResolution( int nPyLayerNo, out double dXResolution ) | int | 取指定层金字塔数据列方向分辨率 | nPyLayerNo: 金字塔层号 dXResolution: 列方向分辨率 |
| GetPyLayerXSize( int nPyLayerNo, out int nXSize ) | int | 取指定层金字塔数据列数 | nPyLayerNo: 金字塔层号 nXSize: 列数 |
| GetPyLayerYResolution( int nPyLayerNo, out double dYResolution ) | int | 取指定层金字塔数据行方向分辨率 | nPyLayerNo: 金字塔层号 dXResolution: 行方向分辨率 |
| GetPyLayerYSize( int nPyLayerNo, out int nYSize ) | int | 取指定层金字塔数据行数 | nPyLayerNo: 金字塔层号 nXSize: 行数 |
| GetStatistics( int bandno, out double minvalue, out double maxvalue, out double meanvalue, out double stdvalue, bool bApproxOK, bool bForce, LogEventReceiver pCallBack ) | int 成功 / 失败 1/0 | 获取统计信息 | bandno: 波段号 minvalue: 最小值 maxvalue: 最大值 meanvalue: 中值 stdvalue: 标准差 bApproxOK: 是否可采用近似值 bForce: 是否强制统计 pCallBack: 回调日志对象 |
| HasOpened() | bool 成功 / 失败 true/false | 是否打开成功 | 无 |
| InvertBand(int nBandNo) | int 成功 / 失败 1/0 | 直方图变换 ( 反转变换 ) | nBandNo: 波段号 |
| LinearBand(int nBandNo) | int 成功 / 失败 1/0 | 直方图变换 ( 线性变换 ) | nBandNo: 波段号 |
| NoneBand(int nBandNo) | int 成功 / 失败 1/0 | 直方图变换 ( 无变换 ) | nBandNo: 波段号 |
| NormalizeBand( int nBandNo, double fHalfWidth ) | int 成功 / 失败 1/0 | 直方图变换 ( 归一化变换 ) | nBandNo: 波段号 fHalfWidth: 标准差 |
| op_Assign( Raster raster) | Raster | 基础栅格对象类‘ =’ 运算符重载 | raster: 输入基础栅格对象类 |
| Open( string name, RasAccessType accType ) | bool 成功 / 失败 true/false | 打开数据 | name: 数据路径 accType: 打开方式 |
| RasterIO( int bandNo, int xoff, int yoff, int xsize, int ysize, int bufxsize, int bufysize, ref double[] datas, ref byte[] data_flags ) | int 成功 / 失败 1/0 | 重载 影像数据块读取 | bandNo: 波段号 xoff: 数据块列方向像元偏移 yoff: 数据块行方向像元偏移 xsize: 数据块列数 ysize: 数据块行数 bufxsize: 要求返回的数据块列数 bufysize: 要求返回的数据块行数 datas: 数据块信息 ( 像元值按行存储 ) data_flags: 数据块像元值无效标识信息 |
| RasterIO( int nBandNo, Rect range, int nBuffXSize, int nBuffYSize, ref double[] datas, ref byte[] data_flags ) | int 成功 / 失败 1/0 | 重载 影像数据块读取 | nBandNo: 波段号 range: 影像范围 ( 数据逻辑范围 ) nBuffXSize: 要求返回的数据块列数 nBuffYSize: 要求返回的数据块行数 datas: 数据块信息 ( 像元值按行存储 ) data_flags: 数据块像元值无效标识信息 |
| SetColorTable( ColorEntry [] colorEntry) | int 成功 / 失败 1/0 | 设置色表信息 | colorEntry: 色表信息数组 |
| SetContrastTable( int nBandNo, byte[] ContrastTable ) | int 成功 / 失败 1/0 | 设置色表映射表信息 | nBandNo: 波段号 ContrastTable: 映射表数组 ( 长度 256) |
| SetHistogram( int bandno, double minvalue, double maxvalue, int nBuckets, int[] histogram ) | int 成功 / 失败 1/0 | 设置直方图信息 | bandno: 波段号 minvalue: 最小值 maxvalue: 最大值 nBuckets: 存储分段数 histogram: 直方图统计信息 |
| SetNoData( int bandNo, double nodata ) | int 成功 / 失败 1/0 | 设置无效值信息 | bandNo: 波段号 nodata: 无效值 |
| SetStatistics( int bandno, double minvalue, double maxvalue, double meanvalue, double stdvalue ) | int 成功 / 失败 1/0 | 设置统计信息 | bandno: 波段号 minvalue: 最小值 maxvalue: 最大值 meanvalue: 中值 stdvalue: 标准差 |
| SquareBand( int nBandNo, int lGrayLt, int lGrayRt1, double fX, double fY ) | int 成功 / 失败 1/0 | 直方图变换 ( 平方变换 ) | nBandNo: 波段号 lGrayLt: 拉伸区间的左端点 lGrayRt1: 拉伸区间的右端点 fX: 尾部去除的左端点 fY: 尾部去除的右端点 |

## IBasRaster接口

- Kind: `interface`
- API name: `IBasRaster`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/2-IBasRaster%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `ee3f758ac3ae1ec9627d45bb121cf2dec7f90f29c11d2a44eda93f3d16f9d644`

## IBasRaster 接口

基本栅格接口

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BandCount | int | 只读，波段数 |
| Boundary | IGeometry | 可读写，轮廓线几何信息 |
| DataType | RasDataType | 只读，数据类型 |
| Height | int | 只读，行数 |
| Range | Rect | 只读，范围 |
| Resampling | RasResampleType | 可读写，采样方式 |
| SpatialReference | SRefData | 可读写，空间参考系信息 |
| Width | int | 只读，列数 |
| XResolution | double | 只读，列方向分辨率 |
| YResolution | double | 只读，行方向分辨率 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| ApplayTransform( bool bTransOrient, double dx, double dy, out double dxOut, out double dyOut ) | int 成功 / 失败 1/0 | 坐标变换 | bTransOrient: 是否为逆变换 dx: X 坐标值 dy: Y 坐标值 dxOut: 变换后的 X 坐标值 dyOut: 变换后的 Y 坐标值 |
| GetColorTable() | ColorEntry [] 成功 / 失败 色表信息数组 /null | 获取色表信息 | 无 |
| GetHistogram( int bandno, ref double dfMin, ref double dfMax, ref int nBuckets, out int[] histogram, bool includeOutOfRange, bool approxOK, LogEventReceiver pCallBack ) | int 成功 / 失败 1/0 | 获取直方图信息 | bandno: 波段号 minvalue: 最小值 maxvalue: 最大值 nBuckets: 存储分段数 histogram: 直方图统计信息 includeOutOfRange: 是否统计范围外信息 approxOK: 是否采用近似统计信息 pCallBack: 日志回调对象 |
| GetNoData( int bandNo, out double nodata, out int hasNoData ) | int 成功 / 失败 1/0 | 获取无效值信息 | bandNo: 波段号 nodata: 无效值 hasNoData: 是否有无效值 |
| GetStatistics( int bandno, out double minvalue, out double maxvalue, out double meanvalue, out double stdvalue, bool bApproxOK, bool bForce, LogEventReceiver pCallBack ) | int 成功 / 失败 1/0 | 获取统计信息 | bandno: 波段号 minvalue: 最小值 maxvalue: 最大值 meanvalue: 中值 stdvalue: 标准差 bApproxOK: 是否可采用近似值 bForce: 是否强制统计 pCallBack: 回调日志对象 |
| HasOpened() | bool 成功 / 失败 true/false | 是否打开成功 | 无 |
| Open( string name, RasAccessType accType ) | bool 成功 / 失败 true/false | 打开数据 | name: 数据路径 accType: 打开方式 |
| RasterIO( int bandNo, int xoff, int yoff, int xsize, int ysize, int bufxsize, int bufysize, ref double[] datas, ref byte[] data_flags ) | int 成功 / 失败 1/0 | 重载 影像数据块读取 | bandNo: 波段号 xoff: 数据块列方向像元偏移 yoff: 数据块行方向像元偏移 xsize: 数据块列数 ysize: 数据块行数 bufxsize: 要求返回的数据块列数 bufysize: 要求返回的数据块行数 datas: 数据块信息 ( 像元值按行存储 ) data_flags: 数据块像元值无效标识信息 |
| RasterIO( int nBandNo, Rect range, int nBuffXSize, int nBuffYSize, ref double[] datas, ref byte[] data_flags ) | int 成功 / 失败 1/0 | 重载 影像数据块读取 | nBandNo: 波段号 range: 影像范围 ( 数据逻辑范围 ) nBuffXSize: 要求返回的数据块列数 nBuffYSize: 要求返回的数据块行数 datas: 数据块信息 ( 像元值按行存储 ) data_flags: 数据块像元值无效标识信息 |
| SetColorTable( ColorEntry [] colorEntry) | int 成功 / 失败 1/0 | 设置色表信息 | colorEntry: 色表信息数组 |
| SetHistogram( int bandno, double minvalue, double maxvalue, int nBuckets, int[] histogram ) | int 成功 / 失败 1/0 | 设置直方图信息 | bandno: 波段号 minvalue: 最小值 maxvalue: 最大值 nBuckets: 存储分段数 histogram: 直方图统计信息 |
| SetNoData( int bandNo, double nodata ) | int 成功 / 失败 1/0 | 设置无效值信息 | bandNo: 波段号 nodata: 无效值 |
| SetStatistics( int bandno, double minvalue, double maxvalue, double meanvalue, double stdvalue ) | int 成功 / 失败 1/0 | 设置统计信息 | bandno: 波段号 minvalue: 最小值 maxvalue: 最大值 meanvalue: 中值 stdvalue: 标准差 |

## MdsDataState枚举

- Kind: `enum`
- API name: `MdsDataState`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/4-MdsDataState%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `13e70522a6a975a8718e72b34e1535a067273a493854a7ebadfb4cc3c70c719e`

## MdsDataState 枚举

镶嵌栅格状态

### 成员

| 成员 | 说明 |
| --- | --- |
| CATEGORY_AbandonOverviews | 因重新定义而产生的废弃概视图 |
| CATEGORY_NeedRemoveOverviews | 需要删除的概视图栅格数据 |
| CATEGORY_None | 未定义 |
| CATEGORY_OutdatedOverviews | 需要更新的概视图栅格数据 |
| CATEGORY_Overviews | 定义后构建的概视图栅格数据 |
| CATEGORY_Primary | 源数据 |
| CATEGORY_UnprocessedOverviews | 定义的概视图栅格数据 |

## RasBlendType枚举

- Kind: `enum`
- API name: `RasBlendType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/4-RasBlendType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `da563273905b2a512a6b445ce11bcc143df7d18c6ccfe1c14e56bd95fe8190c2`

## RasBlendType 枚举

RAS_BLENDTYPE 未定义

### 成员

| 成员 | 说明 |
| --- | --- |
| RAS_BLENDTYPE_None | 无定义 |

## RasBlendUnitType枚举

- Kind: `enum`
- API name: `RasBlendUnitType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/4-RasBlendUnitType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `cd37d001dff9eb7c4ab183a1ad24286c7b63c3e71b04015cfa4b7abe06547a8f`

## RasBlendUnitType 枚举

像元混合类型计量单位

### 成员

| 成员 | 说明 |
| --- | --- |
| Default | 默认 |
| Logic | 逻辑单位 |
| Pixel | 像素单位 |

## RasCompessType枚举

- Kind: `enum`
- API name: `RasCompessType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/4-RasCompessType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `4d45b3a942fccf66c611178d75935fc3f1e409fbffc28d52730c4aa06dce1bc2`

## RasCompessType 枚举

数据压缩类型

### 成员

| 成员 | 说明 |
| --- | --- |
| RAS_COMPRESSION_2VALUE_RCL_HUMAN | 2 值行程编码 |
| RAS_COMPRESSION_DEFAULT | 缺省 |
| RAS_COMPRESSION_DEFLATE_ADOBE | ADOBE 之 DEFLATE 编码 |
| RAS_COMPRESSION_DPCM_HUMAN | 差分哈夫曼编码 |
| RAS_COMPRESSION_JPEGMSI | JPEG 方式编码 |
| RAS_COMPRESSION_NO | 无定义 |
| RAS_COMPRESSION_RCL_HUMAN | 行程哈夫曼编码 |
| RAS_COMPRESSION_ZIP | ZIP 压缩 |

## RasMosaicMethod枚举

- Kind: `enum`
- API name: `RasMosaicMethod`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/4-RasMosaicMethod%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `49c392bc600fbb92e79f6e46d65118d190d4aa54d35053b220c31e9a119f334f`

## RasMosaicMethod 枚举

镶嵌运算符类型

### 成员

| 成员 | 说明 |
| --- | --- |
| RAS_MOSAIC_Blend | 融合 - 通过对重叠的像元值进行融合来获得重叠区域；该融合值依据一种算法得出，该算法基于权重且与重叠区域内像元与边之间的距离相关 |
| RAS_MOSAIC_First | 第一个 - 重叠区域将包含源中所列出的第一个栅格数据集中的像元 |
| RAS_MOSAIC_Last | 最后一个 - 重叠区域将包含源中所列出的最后一个栅格数据集中的像元 |
| RAS_MOSAIC_Max | 最大值 - 重叠区域将包含所有重叠像元中的最大像元值 |
| RAS_MOSAIC_Mean | 平均值 - 重叠区域将包含所有重叠像元中的平均像元值 |
| RAS_MOSAIC_Min | 最小值 - 重叠区域将包含所有重叠像元中的最小像元值 |

## RasPolyTransform枚举

- Kind: `enum`
- API name: `RasPolyTransform`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/4-RasPolyTransform%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `48e6a67fda5acb86ee8c732d696b0ffb6639cfac73992aa397028055f29e9bd1`

## RasPolyTransform 枚举

多项式变换方式

### 成员

| 成员 | 说明 |
| --- | --- |
| RAS_HWTOCOFORM_1CONVERT_TYPE | 一次线性 |
| RAS_HWTOCOFORM_2CONVERT_TYPE | 二次多项式 |
| RAS_HWTOCOFORM_3CONVERT_TYPE | 三次多项式 |
| RAS_HWTOCOFORM_4CONVERT_TYPE | 四次多项式 |
| RAS_HWTOCOFORM_5CONVERT_TYPE | 五次多项式 |
| RAS_HWTOCOFORM_NOCONVERT_TYPE | 无变换 |

## RasProductDefine枚举

- Kind: `enum`
- API name: `RasProductDefine`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/4-RasProductDefine%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `99c1654054a04dd0d06a8368c1c046fc3c8c7fc4b9ac49f452ea574acc8c941c`

## RasProductDefine 枚举

产品定义

### 成员

| 成员 | 说明 |
| --- | --- |
| RAS_PRODUECT_CUSTOM | 自定义 |
| RAS_PRODUECT_FALE_COLOR_RGB | 假彩色 |
| RAS_PRODUECT_NATURAL_COLOR_RGB | 真彩色 |
| RAS_PRODUECT_NONE | 无定义 |

## RasSeamlineMethod枚举

- Kind: `enum`
- API name: `RasSeamlineMethod`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/4-RasSeamlineMethod%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `054e50c02948fbfea5e5177bbcc00ed3cdc912687d1af0e0b6b3f4711ba46d47`

## RasSeamlineMethod 枚举

RAS_SEAMLINEMETHOD 未定义

### 成员

| 成员 | 说明 |
| --- | --- |
| RAS_SEAMLINEMETHOD_None | 无定义 |

## RasSortMethod枚举

- Kind: `enum`
- API name: `RasSortMethod`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoMosaicRaster/4-RasSortMethod%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `eee5a20de7f0335818cd3707b0ceb176e247591b17d6011fc20e88a166b96ab3`

## RasSortMethod 枚举

允许的镶嵌方法

### 成员

| 成员 | 说明 |
| --- | --- |
| RAS_SORT_Attribute | 根据已定义的元数据属性及其与基值的差对栅格进行排序 |
| RAS_SORT_Center | 根据栅格中心与视图中心的距离对栅格进行排序，与视图中心距离越小，栅格的默认次序越靠前 |
| RAS_SORT_Nadir | 据像底点位置和视图中心的距离对栅格进行排序 |
| RAS_SORT_NONE | 无变换 |
| RAS_SORT_NorthWest | 采用独立于视图的方式对栅格进行排序，中心越靠近西北的栅格显示的位置越靠上 |
| RAS_SORT_Seamline | 使用预定义的接边形状分割栅格 |
| RAS_SORT_Viewpoint | 根据用户定义的视点位置与栅格的像底点位置对栅格数据进行排序 |
