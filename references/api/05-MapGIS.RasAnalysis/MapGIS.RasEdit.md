# MapGIS.RasEdit

- Assembly: `05-MapGIS.RasAnalysis`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.RasEdit命名空间

- Kind: `namespace`
- API name: `MapGIS.RasEdit`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasEdit/0-MapGIS.RasEdit%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `653a28ec84af74743c2e86a57099f4e723b59aa1ef3eab192d55d977e137fd60`

# MapGIS.RasEdit 命名空间

影像编辑，包括色表编辑、 AOI 编辑

| 类 | 说明 |
| --- | --- |
| RasAoiEdit | AOI 编辑 |
| RasCreateRaster | 条件生成栅格 |
| RasDataUpdate | 栅格数据更新 |
| RasGcpErrCalc | 残差计算 ( 控制点量测 ) |
| RasGcpOption | 残差模型参数 ( 控制点量测 ) |
| RasGCPRevise | 栅格几何校正 |
| RasLutEdit | 色表编辑 |
| RasPntExtract | 重要点集提取 / 高程坐标查询 |
| RasValueConvert | 有效值 / 无效值转换 |

## RasAoiEdit类

- Kind: `class`
- API name: `RasAoiEdit`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasEdit/1-RasAoiEdit%E7%B1%BB.htm
- Content checksum: `4a496f779179b9ead6217318864e3c9e3aa8a7c47605d1fe179754c2a5a469d7`

## RasAoiEdit 类

AOI 编辑

构造函数： public RasAoiEdit();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddAoi( AOIPloygon Aoi, bool bGeo ) | Int32 成功 / 失败 1/0 | 添加一个 Aoi | Aoi ： aoi bGeo ：是否是地理坐标 |
| AddAoiPloygon( int AoiId, Dot [] AoiPolygon, bool bGeo ) | Int32 成功 / 失败 1/0 | 为某个 Aoi 添加一个区 | AoiId ： AoiId([0,n]) AoiPolygon ：闭合区 bGeo ：是否是地理坐标 |
| AutoAddAoiPolygon( Dot cXY, out Dot [] AoiPolygon, bool bGeo ) | Int32 成功 / 失败 1/0 | 自动获取 Aoi 区 | cXY ：当前生长点 ( 空间坐标 ) AoiPolygon ：返回的 Aoi 区 bGeo ：返回的 AoI 区是否为空间坐标 |
| BulidAois( string AopFilePath ) | Int32 成功 / 失败 1/0 | 重载 . 创建 Aoi | AopFilePath ： aop 文件路径 |
| BulidAois( SFeatureCls RegAoi ) | Int32 成功 / 失败 1/0 | 重载 . 创建 Aoi | RegAoi ：区简单要素类 |
| DelAoi( int AoiId ) | Int32 成功 / 失败 1/0 | 删除 Aoi | AoiId ： AoiId([0,n]) |
| DelAoiPloygon( int AoiId, int PolygonId ) | Int32 成功 / 失败 1/0 | 删除 Aoi | AoiId ： AoiId([0,n]) PolygonId ： PolygonId([0,n]) |
| GetAoi( int AoiId, out AOIPloygon Aoi, bool bGeo ) | Int32 成功 / 失败 1/0 | 得到 Aoi | AoiId ： AoiId([0,n]) Aoi ： Aoi bGeo ：是否是地理坐标 |
| GetAoiNum( ref int AoiNum ) | Int32 成功 / 失败 1/0 | 得到 Aoi 个数 | AoiNum ： Aoi 个数 |
| GetAoiPloygon( int AoiId, int PolygonId, out Dot [] AoiPolygon, bool bGeo ) | Int32 成功 / 失败 1/0 | 得到某个 Aoi 的某个区 | AoiId ： AoiId([0,n]) PolygonId ： PolygonId([0,n]) AoiPolygon ：区 bGeo ：是否是地理坐标 |
| GetAoiPloygonNum( int AoiId, ref int AoiPloygonNum ) | Int32 成功 / 失败 1/0 | 得到某个 Aoi 区个数 | AoiId ： AoiId([0,n]) AoiPloygonNum ：区个数 |
| GetAois( out AOIPloygon [] Aois, bool bGeo ) | Int32 成功 / 失败 1/0 | 得到所有 Aoi | Aois ： Aoi bGeo ：是否是地理坐标 |
| Save() | Int32 成功 / 失败 1/0 | 将编辑的 Aoi 保存到栅格数据中 | 无 |
| SaveAs( string AopFilePath ) | Int32 成功 / 失败 1/0 | 重载 . 另存 aop 为区简单要素类 | AopFilePath ： aop 文件路径 |
| SaveAs( SFeatureCls RegAoi ) | Int32 成功 / 失败 1/0 | 重载 . 另存 aoi 为区简单要素类 | RegAoi ：区简单要素类 |
| SetAoiGrowParam( int SearchRadius, sbyte NeighborType, double MaxDis, double StdMul, double MaxArea, sbyte SmoothType, double SmoothRadius ) | Int32 成功 / 失败 1/0 | 设置 Aoi 自动生长标志 | SearchRadius ：搜索半径 NeighborType ：增长方式 (0- 四邻域， 1- 八邻域 ) MaxDis ：标准差倍数 StdMul ：欧式距离阀值 MaxArea ：最大面积 SmoothType ：光滑类型 (0- 不光滑， 1- 二次 Bizer ， 2-3 次 Bizer) SmoothRadius ：光滑 |
| SetData( RasterDataSet RsDataSet ) | 无 | 设置栅格数据 | RsDataSet ：栅格数据 |

## RasCreateRaster类

- Kind: `class`
- API name: `RasCreateRaster`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasEdit/1-RasCreateRaster%E7%B1%BB.htm
- Content checksum: `31016c7db25f433cc149715efa1621f77416b6066abb83aa7252b3ed037c6b83`

## RasCreateRaster 类

条件生成栅格

构造函数： public RasCreateRaster();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static RsCreateRasByMath( string pExpression, Rect LayerRange, double XCellSize, double YCellSize, string DstURL, int IsIntType ) | Int32 成功 / 失败 1/0 | 函数生成数据层 | pExpression ：函数表达式字符串 LayerRange ：生成数据层范围 XCellSize ： X 方向网格间距 YCellSize ： Y 方向网格间距 DstURL ：结果文件 URL IsIntType ：是否保存为整型数据， 0 表示不保存为整型， 1 表示保存为整型 |

## RasDataUpdate类

- Kind: `class`
- API name: `RasDataUpdate`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasEdit/1-RasDataUpdate%E7%B1%BB.htm
- Content checksum: `2f13442bab5a9710dbf434d9ad71e0fd84204e71921332b7b979c17554f0ee4a`

## RasDataUpdate 类

栅格数据更新

构造函数： public RasDataUpdate(RasterDataSet RsDataSet,int BandNo);

| 参数 | 描述 |
| --- | --- |
| RsDataSet | 栅格数据集 |
| BandNo | 波段号 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RsUpdateBatch( RasterDataSet RepDs, int lRepBand, float OrgWeight, float NewWeight, string DstFilePath ) | Int32 成功 / 失败 1/0 | 批量数据更新，支持某一波段数据对某一段波段原始数据的更新 | RepDs ：更新数据 lRepBand ：更新数据波段 OrgWeight ：原始数据权值 NewWeight ：新值数据权值 DstFilePath ：结果日志文件路径 |
| RsUpdateByLayers( string DstURL, SFeatureCls SFCls, RasterDataSet RepInDs, int lRepInBandNo, RasterDataSet RepOutDs, int lRepOutBandNo ) | Int32 成功 / 失败 1/0 | 批量替换数据层区域高程值 ( 区域内外高程值替换为数据层 / 数据层 ) | DstURL ：输出栅格数据 URL SFCls ：区简单要素类 RepInDs ：区域内替换栅格数据 lRepInBandNo ：区域内替换栅格数据波段号 RepOutDs ：区域外替换栅格数据 lRepOutBandNo ：区域外替换栅格数据波段号 |
| RsUpdateByNoData( string DstURL, SFeatureCls SFCls, int bIsInside ) | Int32 成功 / 失败 1/0 | 批量替换数据层区域高程值 ( 区域内外高程值替换为原始值或无效值 ) | DstURL ：输出栅格数据 URL SFCls ：区简单要素类 bIsInside ：标识区域内外替换高程值方式 ,0- 区域内高程值替换为无效值，区域外高程值替换为原始值 ;1 与 0 相反 |
| RsUpdateByNumLayer( string DstURL, SFeatureCls SFCls, RasterDataSet RepDS, int lRepBandNo, double dRepValue, int bIsInside ) | Int32 成功 / 失败 1/0 | 批量替换数据层区域高程值 (1- 区域内外高程值替换为数值或数据层 ;1 与 0 相反 ) | DstURL ：输出栅格数据 URL SFCls ：区简单要素类 RepDS ：输入参考栅格数据 lRepBandNo ：输入参考栅格数据的波段号 dRepValue ：输入参考替换值 bIsInside ：替换方式 ,0- 区域内高程值替换为指定数据层对应的高程值，区域外高程值替换为指定数值 ;1 与 0 相反 |
| RsUpdateByNums( string DstURL, SFeatureCls SFCls, double dRepInVal, double dRepOutVal ) | Int32 成功 / 失败 1/0 | 批量替换数据层区域高程值 ( 区域内外高程值替换为数值 / 数值 ) | DstURL ：输出栅格数据 URL SFCls ：区简单要素类 dRepInVal ：区域中替换值 dRepOutVal ：区域外替换值 |
| RsUpdateByPolygon( string DstURL, GeoPolygon polygon, double dValue ) | Int32 成功 / 失败 1/0 | 用指定值更新区域内高程值 | DstURL ：输出栅格数据 URL polygon ：点集 dValue ：替换值 |
| RsUpdateByPolygonToLayer( string DstURL, GeoPolygon polygon, RasterDataSet RepDS, int lRepBandNo ) | Int32 成功 / 失败 1/0 | 用指定数据层更新区域内高程值 ( 造区 ) | DstURL ：输出栅格数据 URL polygon ：点集 RepDS ：替换栅格数据 lRepBandNo ：替换波段号 |

## RasGcpErrCalc类

- Kind: `class`
- API name: `RasGcpErrCalc`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasEdit/1-RasGcpErrCalc%E7%B1%BB.htm
- Content checksum: `958bdd9c6de0b9033e3bd0250e17b7011110187954f1e5ced86efe33a185fcdf`

## RasGcpErrCalc 类

残差计算 ( 控制点量测 )

构造函数： public RasGcpErrCalc(RasterDataSet srcRasData);

| 参数 | 描述 |
| --- | --- |
| srcRasData | 栅格数据集 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddGCPs( List< GCP > gcpInfo ) | Int32 成功 / 失败 1/0 | 增加控制点列表 | gcpInfo ：输入控制点列表 |
| ComputeErr( out List<double> gcpErrorXList, out List<double> gcpErrorYList, out List<double> gcpErrorList ) | Int32 成功 / 失败 1/0 | 残差 计算错误 | gcpErrorXList ：错误控制点 X 列表 gcpErrorYList ：错误控制点 Y 列表 gcpErrorList ：错误列表 |
| Dispose() | 无 | 销毁对象 | 无 |
| SetGcpOption( RasGcpOption gcpoption ) | Int32 成功 / 失败 1/0 | 设置 残差模型 参数 | gcpoption ： 残差模型 参数 |

## RasGcpOption类

- Kind: `class`
- API name: `RasGcpOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasEdit/1-RasGcpOption%E7%B1%BB.htm
- Content checksum: `7e9ec110525fed556fb0ef0d6fca8c78ba3a820ebd784ffd0fe4f75d556326f3`

## RasGcpOption 类

残差模型参数 ( 控制点量测 )

构造函数： public RasGcpOption();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| dElevVal | double | 可读写，高程数据 |
| dFocusLen | double | 可读写，焦距值 |
| dIncAngle | double | 可读写，入射角 |
| dPixelSize | double | 可读写，像素值 |
| dx0 | double | 可读写， dx0 |
| dy0 | double | 可读写， dy0 |
| elevType | int | 可读写，高程类型： MANUAL_ELEV = 0,CONST_VAL = 1,ELEV_FILE = 2 |
| lRpcPolyOrder | int | 可读写， RPC 仿射变换的阶数，支持 0~3 阶 |
| nPolyNum | int | 可读写，多项式阶数 |
| RectifyType | int | 可读写，校正类型： POLY = 0,DLT = 1,CCD = 2,FRAME = 3,RPC = 4 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## RasGCPRevise类

- Kind: `class`
- API name: `RasGCPRevise`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasEdit/1-RasGCPRevise%E7%B1%BB.htm
- Content checksum: `ad6c3ea1880fa03c93ebd6dba60524dc751d86fd938cc93df447b2c7e9ae7cb9`

## RasGCPRevise 类

栅格几何校正

构造函数： public RasGCPRevise(RasterDataSet srcRasData);

| 参数 | 描述 |
| --- | --- |
| srcRasData | 栅格数据集 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddGCPs( List< GCP > gcpInfo ) | Int32 成功 / 失败 1/0 | 增加控制点列表 | gcpInfo ：输入控制点列表 |
| AddOneGCP( GCP gcp ) | Int32 成功 / 失败 1/0 | 增加一个控制点 | gcp ：输入控制点 |
| AppraiseGCP( string filePath ) | Int32 成功 / 失败 1/0 | 质量评估文件 | filePath ：输出文本路径 |
| AppraiseGCPByFrameNo( string filePath ) | Int32 成功 / 失败 1/0 | 图幅质量评估文件 ( 只适用于标准图幅校正 ) | filePath ：输出文本路径 |
| CoordinateMath( double Line, double LineCell, ref Dot dot ) | Int32 成功 / 失败 1/0 | 坐标匹配 ( 至少要有三个控制点 ) | Line ：行 LineCell ：列 dot ：地理坐标 |
| DeleteAllGCPs() | Int32 成功 / 失败 1/0 | 删除控制点列表 | 无 |
| DeleteOneGCP( int index ) | Int32 成功 / 失败 1/0 | 删除除控制点 | index ：控制点序号 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetFrameRange( Dot leftTop, Dot rightTop, Dot leftBottom, Dot rightBottom ) | Int32 成功 / 失败 1/0 | 得到图幅范围 | leftTop ：左上角 rightTop ：右上角 leftBottom ：左下角 rightBottom ：右下角 |
| GetGCPErrors( out List<double> gcpErrorList ) | Int32 成功 / 失败 1/0 | 得到控制点残差 | gcpErrorList ：传出的控制点残差列表 |
| GetGCPs( out List< GCP > gcpInfo ) | Int32 成功 / 失败 1/0 | 获取控制点列表 | gcpInfo ：输入控制点列表 |
| GetMapRange( ref Rect MapRange ) | Int32 成功 / 失败 1/0 | 得到校正后影像范围 | MapRange ：校正后影像范围 |
| GetOneGCP( int index, out GCP gcp ) | Int32 成功 / 失败 1/0 | 获取控制点 | index ：控制点序号 gcp ：输出控制点 |
| GetPrj( ref SRefData SRef ) | Int32 成功 / 失败 1/0 | 获取校正影像 gcp 控制点的投影信息 | SRef ：投影信息 |
| MakeGCPs( bool bUsePntRange ) | Int32 成功 / 失败 1/0 | 生成控制点 | bUsePntRange ：是否选择四内图轮廓点计算 |
| static ReadGCPFile( string filePath, out List< GCP > gcpInfo ) | Int32 成功 / 失败 1/0 | 读控制点文件 | filePath ：输入控制点文件绝对路径 gcpInfo ：输出控制点列表 |
| Revise( sbyte ReciseType, RasResampleType resampleType, RasDataType DstRasType, double XCellSize, double YCellSize, Rect OutImgRect, string DstURL ) | Int32 成功 / 失败 1/0 | 几何校正 | ReciseType ： 0- 几何校正， 1- 几何精校正， 3- 逐格网校正 resampleType ：栅格重采样方式 DstRasType ：重采样方式 XCellSize ：输出栅格 x 分辨率 YCellSize ：输出栅格 y 分辨率 OutImgRect ：输出栅格范围 DstURL ：输出栅格 RUL |
| SetFrameNo( string frmaeNo, double gridCell, int imageCord, double minDistance, int bUseActical, int is4PntRange ) | Int32 成功 / 失败 1/0 | 设置图幅号 | frmaeNo ：图幅号 gridCell ：网格间距：单位 ( 千米 ) imageCord ：椭球体参数类型； 1- 北京 54 、 2- 西安 80 、 3- 中国 2000 minDistance ：最小 bUseActical ：是否使用大地坐标 is4PntRange ：图框类型 ,1- 四点框， 0- 加密框 |
| SetFramePoints( Dot leftTopDot, Dot rightTopDot, Dot leftButtomDot, Dot rightButtonDot ) | Int32 成功 / 失败 1/0 | 设置图框四个角点对应的行列值 | leftTopDot ：坐上角 rightTopDot ：右上角 leftButtomDot ：左下角 rightButtonDot ：右下角 |
| SetPrj( SRefData SRef ) | Int32 成功 / 失败 1/0 | 设置校正影像 gcp 控制点的投影信息 | SRef ：投影信息 |
| UpDataOneGCP( int index, GCP gcp ) | Int32 成功 / 失败 1/0 | 更新控制点 | index ：控制点序号 gcp ：控制点 |
| static WriteGCPFile( List< GCP > gcpInfo, string filePath ) | Int32 成功 / 失败 1/0 | 写控制点文件 | gcpInfo ：写入控制点文件绝对路径 filePath ：输入控制点列表 |

## RasLutEdit类

- Kind: `class`
- API name: `RasLutEdit`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasEdit/1-RasLutEdit%E7%B1%BB.htm
- Content checksum: `4692d835a12f77f4ebaef0e8f80d1ec4b5993843e84d3ac3e797bac49e7522e6`

## RasLutEdit 类

色表编辑

构造函数： public RasLutEdit();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RsReadLutInfo( string LutFilePath ) | ColorEntry [] | 从 lut 文件读取色表 | LutFilePath ： lut 文件路径 |
| RsWriteLutInfo( ColorEntry [] ColorArray, string LutFilePath ) | Int32 成功 / 失败 1/0 | 从 lut 文件读取色表 | ColorArray ：色表数据 LutFilePath ： lut 文件路径 |

## RasPntExtract类

- Kind: `class`
- API name: `RasPntExtract`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasEdit/1-RasPntExtract%E7%B1%BB.htm
- Content checksum: `6ea347865a31674f304115dd777c352c335ea8a31cfdc1744cbab0bfe203c383`

## RasPntExtract 类

重要点集提取 / 高程坐标查询

构造函数： public RasPntExtract(RasterDataSet RsDataSet,int RsBandNo);

| 参数 | 描述 |
| --- | --- |
| RsDataSet | 输入栅格数据 |
| RsBandNo | 波段号 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RsBatchQueryPntsToSFCls( SFeatureCls OutSFCls, string szInFilePath, PntInfo PntInformation ) | Int32 成功 / 失败 1/0 | 高程点坐标查询 ( 输出为点简单要素类 ) | OutSFCls ：输出结果简单要素类 URL szInFilePath ：传入点文本路径 PntInformation ：点结构信息 |
| RsBatchQueryPntsToTxt( string szInFilePath, string szOutFilePath ) | Int32 成功 / 失败 1/0 | 高程点坐标查询 ( 输出为文本 ) | szInFilePath ：传入点文本路径 szOutFilePath ：传出结果文本路径 |
| RsGetVIPToDEM( string DstRsURL, short GetMethod, float Threshold, int VipPntNum ) | Int32 成功 / 失败 1/0 | 重要点集 (VIP) 提取将结果输入到栅格数据集中 . | DstRsURL ：结果栅格数据 URL GetMethod ：提取方法 Threshold ：输出质量阈值 VipPntNum ：输出 VIP 点数 |
| RsGetVIPToPntSFCLS( SFeatureCls PntSFcls, short GetMethod, float Threshold, int VipPntNum ) | Int32 成功 / 失败 1/0 | 重要点集 (VIP) 提取将结果输入到简单要素类中 . | PntSFcls ：结果简单要素类 URL GetMethod ：提取方法 Threshold ：输出质量阈值 VipPntNum ：输出 VIP 点数 |
| RsGetVIPToTxt( string pOutFileName, short GetMethod, float Threshold, int VipPntNum ) | Int32 成功 / 失败 1/0 | 重要点集 (VIP) 提取将结果输入到统计文本中 . | pOutFileName ：输出文本路径和名称 GetMethod ：提取方法 Threshold ：输出质量阈值 VipPntNum ：输出 VIP 点数 |

## RasValueConvert类

- Kind: `class`
- API name: `RasValueConvert`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasEdit/1-RasValueConvert%E7%B1%BB.htm
- Content checksum: `9f69023918caed40ab095286bfd22813d4240fa057317e0ac106123fcfdbd0f4`

## RasValueConvert 类

有效值 / 无效值转换

构造函数： public RasValueConvert();

构造函数： public RasValueConvert(RasterDataSet RsDataSet,int BandNo);

| 参数 | 描述 |
| --- | --- |
| RsDataSet | 输入栅格数据 |
| BandNo | 波段号 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RsInvalidToValidByInterp( string DstURL, int InsMethod, short SearchRadius, short QuadNum ) | Int32 成功 / 失败 1/0 | 无效值转化为有效值 :: 无效点控制插值 | DstURL ：输出栅格数据 URL InsMethod ：插值方式： 0: 全部未知点邻域均插化 /1: 未知点控制加权插值 SearchRadius ：搜索半径 QuadNum ：有效象限数 |
| RsInvalidToValidByLayer( string DstURL, RasterDataSet RepDS, int lRepBandNo ) | Int32 成功 / 失败 1/0 | 无效值转化为有效值 :: 有效值为指定数据层相应的值 | DstURL ：输出栅格数据 URL RepDS ：替换数据 lRepBandNo ：替换数据波段号 |
| RsInvalidToValidByValue( string DstURL, double dRepValue ) | Int32 成功 / 失败 1/0 | 无效值转化为有效值 :: 有效值为指定值 | DstURL ：输出栅格数据 URL dRepValue ：要替换的值 |
| RsValidToInvalidByLayer( string DstURL, string szExpression, RasterDataSet RepDs, int lRepBandNo ) | Int32 成功 / 失败 1/0 | 有效值转化为无效值 :: 数据层对应值 | DstURL ：输出栅格数据 URL szExpression ：有效值表达式 RepDs ：替换数据 lRepBandNo ：替换数据波段 |
| RsValidToInvalidByOriginal( string DstURL, string szExpression ) | Int32 成功 / 失败 1/0 | 有效值转化为无效值 :: 原始值 | DstURL ：输出栅格数据 URL szExpression ：有效值表达式 |
| RsValidToInvalidByValue( string DstURL, string szExpression, double dRepVal ) | Int32 成功 / 失败 1/0 | 有效值转化为无效值 :: 指定值 | DstURL ：输出栅格数据 URL szExpression ：有效值表达式 dRepVal ：替 s 换值 |
| SetData( RasterDataSet RsDataSet, int BandNo ) | 无 | 设置数据 | RsDataSet BandNo |
