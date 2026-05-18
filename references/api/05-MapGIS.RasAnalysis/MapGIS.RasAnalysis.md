# MapGIS.RasAnalysis

- Assembly: `05-MapGIS.RasAnalysis`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.RasAnalysis命名空间

- Kind: `namespace`
- API name: `MapGIS.RasAnalysis`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/0-MapGIS.RasAnalysis%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `3014888c8f6e1faef1e65834a81e6408206c6264fd360e0171d1d30ffca9db58`

# MapGIS.RasAnalysis 命名空间

影像分析，包括重采样、影像分类、等值线追踪

| 类 | 说明 |
| --- | --- |
| FftEditor | FFT 滤波编辑器 |
| HistogramAnalysis | 直方图分析 |
| RasAtosCor | 辐射校正 |
| RasBinaryExtract | 影像二值化 |
| RasChangeDetection | 变化检测 |
| RasClass | 影像分类 |
| RasClassificationAnalyse | 影像分类后处理 |
| RasCommonFunction | 影像通用功能 |
| RasDataCheck | 数据检查 |
| RasDistanceAnalysis | 距离分析 |
| RasFilter | 影像滤波 |
| RasFusion | 影像融合 |
| RasGeoCorrect | 几何校正 |
| RasGraphOut | 栅格制图输出 |
| RasHydrologyAnalysis | 水文分析 |
| RasImgChange | 影像变换 |
| RasImgEnhance | 影像增强 |
| RasImgSubset | 影像子集提取 |
| RasInterpolation | 插值分析 |
| RasInterpolationEx | 插值分析 - 离散数据网格化多线程导出接口 |
| RasMosaic | 影像镶嵌 |
| RasOIFInfo | 最佳组合因子 |
| RasReproject | 投影变换 |
| RasResample | 重采样 |
| RasSurfaceAnalysis | 表面分析 |
| RasTerrainData | 地形数据 |
| RasTinAnalysis | Tin 分析 |
| RasTinBaseOperate | Tin 基本操作 |
| RasTraceContour | 等值线追踪 |
| RasTrans | 数据转换 |

## FftEditor类

- Kind: `class`
- API name: `FftEditor`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-FftEditor%E7%B1%BB.htm
- Content checksum: `4a2fd71adb288db7f99a9547a0e63999bc2d40bd44a4c15e1b66149fa7a6717a`

## FftEditor 类

FFT 滤波编辑器

构造函数： public FftEditor();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static RsGetCell( string InFileName, int x, int lLine, int lLineCell, ref float res ) | Int32 成功 / 失败 1/0 | 取像元 | InFileName x lLine lLineCell res |
| static RsSaveFFT( string InFileName, int m_iWinFunc, int m_iFilterType, double m_dLowBmpValues, double m_dHightBmpValues, double m_dFilterBmpInCir, double m_dFilterBmpCir, string OutFileName ) | Int32 成功 / 失败 1/0 | 保存 | InFileName m_iWinFunc m_iFilterType m_dLowBmpValues m_dHightBmpValues m_dFilterBmpInCir m_dFilterBmpCir OutFileName |
| static TransToHz( string RasImgURL, string TempRasImgURL, ref double dCirculCenterX, ref double dCirculCenterY, ref double dXDiff, ref double dYDiff, ref int nXSizeCenter, ref int nYSizeCenter, ref Rect rect ) | Int32 成功 / 失败 1/0 | 转为频域 | RasImgURL TempRasImgURL dCirculCenterX dCirculCenterY dXDiff dYDiff nXSizeCenter nYSizeCenter rect |

## HistogramAnalysis类

- Kind: `class`
- API name: `HistogramAnalysis`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-HistogramAnalysis%E7%B1%BB.htm
- Content checksum: `d27d294eda785eeadf141ee6bb897dd0149a133c83ea01f6d5a911c00cd48da7`

## HistogramAnalysis 类

直方图分析

构造函数： public HistogramAnalysis();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CptHistGraphBySFCls( SFeatureCls pSFCls, string pFldName, int lTranMode, int lHistType, int lHistClassNum, double[] pHistPntX, double[] pHistPntY, ref int lVarDatNum, ref double dDatMax, ref double dDatMin, ref double dMed, ref double dUqt, ref double dLqt, ref double dDatMean, ref double dStdDev, ref double dAlter, ref double dApex, ref double dDeflect ) | int 成功 / 失败 : 0/-1 | 根据简单要素类生成直方图 ( 目前仅支持属性字段为双精度 ) | pSFCls ：简单要素类 pFldName ：需要统计的字段名称 lTranMode ：变换类型 (0 ：无变换 1 ：对数变换 2 ：正态变换 ) lHistType ：直方图类型 (0 ：统计直方图 1 ：累积概率直方图 ) lHistClassNum ：直方图分类个数 pHistPntX ：直方图中 X 坐标点 ( 由外部分配和释放 ) pHistPntY ：直方图中 Y 坐标点 ( 由外部分配和释放 ) lVarDatNum ：有效数据个数 dDatMax ：数据最大值 dDatMin ：数据最小值 dMed ：数据中值 dUqt ：数据四分之三分位数 dLqt ：数据四分之一分位数 dDatMean ：数据平均值 dStdDev ：数据标准方差 dAlter ：变差系数 dApex ：峰度 dDeflect ：偏度 |
| Gs_NormalQQGraphBySFCls( SFeatureCls pSFCls, string pFldName, int lTransMode, ref int lNormalQQPntNum, ref double[] ppNormalQQPntX, ref double[] ppNormalQQPntY ) | int 成功 / 失败 : 0/-1 | 根据简单要素类生成正态 QQ 图 ( 必须和 Gs_NormalQQGraphFree 配套使用 )(2012.7.30) 函数说明：根据简单要素类生成正态 QQ 图 ( 必须和 Gs_NormalQQGraphFree 配套使用 )(2012.7.30) | pSFCls ：简单要素类简单要素类 pFldName ：需要统计的字段名称 lTransMode ：变换类型 (0 ：无变换 1 ：对数变换 2 ：正态变换 ) 变换类型（ 0 ：无变换 1 ：对数变换 2 ：正态变换 ) lNormalQQPntNum ：正态 QQ 图数据个数正态 QQ 图数据个数 ppNormalQQPntX ：正态 QQ 图数据值 ( 由内部分配，外部释放 ) 正态 QQ 图数据值（由内部分配，外部释放） ppNormalQQPntY ：正态 QQ 图数据值 ( 由内部分配，外部释放 ) 正态 QQ 图数据值（由内部分配，外部释放） |

## RasAtosCor类

- Kind: `class`
- API name: `RasAtosCor`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasAtosCor%E7%B1%BB.htm
- Content checksum: `a7906f552a9a802ae8b9a0fa05fd88affd49db8e4555221e7fcd9d2c753cce49`

## RasAtosCor 类

辐射校正

构造函数： public RasAtosCor(RasterDataSet RsDataSet);

| 参数 | 描述 |
| --- | --- |
| RsDataSet | 栅格数据集 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RsDarkTarget( string DstURL, RasDataType DataType ) | Int32 成功 / 失败 1/0 | 暗目标法 | DstURL ：结果路径 DataType ：结果像元类型 |
| RsDarkTargetValue( string DstURL, RasDataType DataType, int[] BandValArray ) | Int32 成功 / 失败 1/0 | 数组暗目标法 | DstURL ：源影像 DataType ：结果影像 BandValArray ：值数组 ( 和要处理的波段数组大小一致 ) |
| RsInteriorAvrg( string DstURL, RasDataType DataType ) | Int32 成功 / 失败 1/0 | 内部平均相对反射模型 | DstURL ：结果路径 DataType ：结果像元类型 |
| RsLogarithDifferH( string DstURL, RasDataType DataType ) | Int32 成功 / 失败 1/0 | 对数残差模型 | DstURL ：结果路径 DataType ：结果像元类型 |
| RsPixelDarkTarget( string DstURL, RasDataType DataType, AOIPloygon pAoiSel ) | Int32 成功 / 失败 1/0 | 像元暗目标法 | DstURL ：结果路径 DataType ：结果像元类型 pAoiSel ： AOI 区 |
| RsRegressAnylz( string DstURL, RasDataType DataType, int StndBand, int StndNum ) | Int32 成功 / 失败 1/0 | 波段间回归分析模型 | DstURL ：结果路径 DataType ：结果像元类型 StndBand ：参照波段 StndNum ：采样数 |
| RsSetCommonPara( int[] BandArray, int xOffset, int yOffset, int xSize, int ySize ) | Int32 成功 / 失败 1/0 | 设置参数 ( 不调用此函数默认处理所有波段 ) | BandArray ：波段数组 xOffset ：开始列 yOffset ：开始行 xSize ：列大小 ySize ：行大小 |
| RsSolarCorrByOneImage( string DstURL, RasDataType DataType, double dZenAngle ) | Int32 成功 / 失败 1/0 | 太阳高度角校正 ( 绝对校正 ) | DstURL ：结果路径 DataType ：结果像元类型 dZenAngle ：太阳高度角 |
| RsSolarCorrByTwoImage( string DstURL, RasDataType DataType, double dStdAngle, double dZenAngle ) | Int32 成功 / 失败 1/0 | 太阳高度角校正 ( 两幅影像相对校正 ) | DstURL ：结果路径 DataType ：结果像元类型 dStdAngle ：标准太阳高度角 dZenAngle ：太阳高度角 |
| RsTopographicCorrec( string DstURL, RasDataType DataType, RasterDataSet DemDataSet, int DemBandNo, double dDemFactor, double dSolarAzimuth, double dSolarElevation ) | Int32 成功 / 失败 1/0 | 地形因子校正 | DstURL ：结果路径 DataType ：结果像元类型 DemDataSet ： DEM 数据 DemBandNo ： DEM 数据波段号 dDemFactor ： DME 高程因子 dSolarAzimuth ：太阳方位角 dSolarElevation ：太阳高度角 |

## RasBinaryExtract类

- Kind: `class`
- API name: `RasBinaryExtract`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasBinaryExtract%E7%B1%BB.htm
- Content checksum: `4f49e9a24374ad7e31141da9f7cdfdcf293c0c0e4ff9641b88750520ff8c915c`

## RasBinaryExtract 类

影像二值化

构造函数： public RasBinaryExtract();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RSAdaptThreshold( int nThreshold, string DstURL ) | Int32 成功 / 失败 1/0 | 自适应二值化 | nThreshold ：阈值大小 DstURL ：输出影像 URL |
| RsAdaptZonedDualThreshold( RasterDataSet SmthRas, int lBandNoSmth, int nRectSize, int nStep, int nRng, int nVariance, int nTimes, string DstURL ) | Int32 成功 / 失败 1/0 | 可变分区双阈值二值化 | SmthRas ：平滑影像 lBandNoSmth ：平滑影像波段 nRectSize ：分区大小 nStep ：扩展步长 nRng ：级差大小 , 当区内灰度级差小于该值时 , 扩展区域 nVariance ：方差大小 , 均方差 nTimes ：最大扩展次数 , 当区域扩展次数大于该值时 , 停止扩展 DstURL ：输出影像 URL |
| RsAdaptZonedOptThreshold( int nRectSize, int nStep, int nRng, int nVariance, int nTimes, string DstURL ) | Int32 成功 / 失败 1/0 | 自适应分区最佳阈值二值化 | nRectSize ：分区大小 (unit:pixels) nStep ：扩展步长 (unit:pixels) nRng ：级差大小 , 当区内灰度级差小于该值时 , 扩展区域 nVariance ：方差大小 , 均方差 nTimes ：最大扩展次数 , 当区域扩展次数大于该值时 , 停止扩展 DstURL ：输出影像 URL |
| RsOptThreshold( RasterDataSet SmthRas, int lBandNoSmth, string DstURL ) | Int32 成功 / 失败 1/0 | 最优阈值二值化 | SmthRas ：平滑影像 lBandNoSmth ：平滑影像波段号 DstURL ：输出影像 URL |
| RsSingleThreshold( int nThreshold, string DstURL ) | Int32 成功 / 失败 1/0 | 灰度图单阈值二值化 | nThreshold ：阈值大小 DstURL ：输出影像 URL |
| RsVariableThreshold( int nCoeff, string DstURL ) | Int32 成功 / 失败 1/0 | 可变阈值二值化函数 | nCoeff ：阈值大小 DstURL ：输出影像 URL |
| RsZonedDualThreshold( RasterDataSet SmthRas, int lBandNoSmth, int nRectSize, string DstURL ) | Int32 成功 / 失败 1/0 | 分区双阈值二值化 | SmthRas ：平滑影像 lBandNoSmth ：平滑影像波段 nRectSize ：分区大小 DstURL ：输出影像 URL |
| RsZonedOptThreshold( int nRectSize, string DstURL ) | Int32 成功 / 失败 1/0 | 分区最佳阈值二值化 | nRectSize ：分区大小 (unit:pixels) DstURL ：输出影像 URL |
| SetCommonParams( int lStartLine, int lStartLineCell, int lEndLine, int lEndLineCell ) | 无 | 设置影像处理范围 | lStartLine ：开始行 lStartLineCell ：开始列 lEndLine ：结束行 lEndLineCell ：结束列 |
| SetData( RasterDataSet Data, int BandNo ) | 无 | 设置处理影像 | Data ：处理影像 BandNo |

## RasChangeDetection类

- Kind: `class`
- API name: `RasChangeDetection`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasChangeDetection%E7%B1%BB.htm
- Content checksum: `71b833d56e66debae5c82538de14668503abe45a5d7cb6b5e83f8b4922b10bd6`

## RasChangeDetection 类

变化检测

构造函数： public RasChangeDetection();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static RsCDCAV( RasterDataSet PreviousImg, int[] PreviousImgBandNos, RasterDataSet LaterImg, int[] LaterImgBandNos, int[] DiffColorIds, double[] ThresholdValues, bool bPercentType, string DstURL, string CVImageURL, string GImageURL ) | Int32 成功 / 失败 1/0 | 变化向量法变化检测 | PreviousImg ： T1 时相的影像 PreviousImgBandNos ： T1 时相处理波段号 LaterImg ： T2 时相的影像 LaterImgBandNos ： T2 时相处理波段号 DiffColorIds ： 0- 减小 /1- 未变化 /2- 增大颜色 ID ，对应中地的颜色 ID( 注 : 数组长度为 3) ThresholdValues ：减小 / 增大阈值的指针， ThresholdValues[0] / ThresholdValues[1]-- 减小阈值 / 增大阈值。传 NULL 时执行自动阈值选取 ( 注 : 数组长度为 2) bPercentType ：百分比或值类型。 ture/false -- 百分比 (0-1)/ 值 DstURL ：变化检测结果路径 CVImageURL ：变化向量 ( 为空表示不输出 ) GImageURL ：变化强度 ( 为空表示不输出 ) |
| static RsCDClass( RasterDataSet PreviousImg, RasterDataSet LaterImg, string DstURL, string[] ReportInfo ) | Int32 成功 / 失败 1/0 | 分类后变化检测 | PreviousImg ： T1 时相的影像 LaterImg ： T2 时相的影像 DstURL ：变化检测结果路径 ReportInfo ：输出报告信息 ( 数组大小为 7 ，分别是 0- 标题、 1- 变化前矩阵标题、 2- 变化后矩阵标题、 3- 影像单位、 4- 报告输出单位、 5- 保存路径、 6- 报告类型 ) |
| static RsCDDiff( RasterDataSet PreviousImg, int PreviousImgBandNo, RasterDataSet LaterImg, int LaterImgBandNo, int[] DiffColorIds, double[] ThresholdValues, bool bPercentType, string DstURL, string DiffURL ) | Int32 成功 / 失败 1/0 | 差分法变化检测 | PreviousImg ：变化前时相影像 PreviousImgBandNo ：变化前时相影像波段号 LaterImg ：变化后时相影像 LaterImgBandNo ：变化后时相影像波段号 DiffColorIds ： 0- 减小 /1- 未变化 /2- 增大颜色 ID ，对应中地的颜色 ID( 注 : 数组长度为 3) ThresholdValues ：减小 / 增大阈值的指针， ThresholdValues[0] / ThresholdValues[1]-- 减小阈值 / 增大阈值。传 NULL 时执行自动阈值选取 ( 注 : 数组长度为 2) bPercentType ：百分比或值类型。 ture/false -- 百分比 (0-1)/ 值 DstURL ：变化检测结果路径 DiffURL ：中间结果 |
| static RsCDSlope( RasterDataSet PreviousImg, int PreviousImgBandNo, RasterDataSet LaterImg, int LaterImgBandNo, int[] DiffColorIds, double[] ThresholdValues, bool bPercentType, string DstURL, string DiffURL ) | Int32 成功 / 失败 1/0 | 比值法变化检测 | PreviousImg ：变化前时相影像 PreviousImgBandNo ：变化前时相影像波段号 LaterImg ：变化后时相影像 LaterImgBandNo ：变化后时相影像波段号 DiffColorIds ： 0- 减小 /1- 未变化 /2- 增大颜色 ID ，对应中地的颜色 ID( 注 : 数组长度为 3) ThresholdValues ：减小 / 增大阈值的指针， ThresholdValues[0] / ThresholdValues[1]-- 减小阈值 / 增大阈值。传 NULL 时执行自动阈值选取 ( 注 : 数组长度为 2) bPercentType ：百分比或值类型。 ture/false -- 百分比 (0-1)/ 值 DstURL ：变化检测结果路径 DiffURL ：中间结果 |

## RasClassificationAnalyse类

- Kind: `class`
- API name: `RasClassificationAnalyse`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasClassificationAnalyse%E7%B1%BB.htm
- Content checksum: `ba4bf3cf25185919a9fcdfe023c8790adc722c1b7d0caa2571882c38aa19728f`

## RasClassificationAnalyse 类

影像分类后处理

构造函数： public RasClassificationAnalyse();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RsClassificationAccuracyAnalyse( RasterDataSet OriginalData, bool bErrMatrix, bool bClsAccu, bool bTtlAccu, bool bKappa, string ResultFile ) | Int32 成功 / 失败 1/0 | 重载 . 精度评价 ( 抽样点法 ) | OriginalData ：分类前原始数据 bErrMatrix ：是否统计误差矩阵信息 bClsAccu ：是否统计各类精度 bTtlAccu ：是否统计总体精度 bKappa ：是否统计 Kappa 系数 ResultFile |
| RsClassificationAccuracyAnalyse( string SPCoorFile, string SPClsFile, bool bErrMatrix, bool bClsAccu, bool bTtlAccu, bool bKappa, string ResultFile ) | Int32 成功 / 失败 1/0 | 重载 . 精度评价 ( 抽样点法 ) | SPCoorFile ：抽样点坐标文件全路径名 SPClsFile ：抽样点分类文件全路径名 bErrMatrix ：是否统计误差矩阵信息 bClsAccu ：是否统计各类精度 bTtlAccu ：是否统计总体精度 bKappa ：是否统计 Kappa 系数 ResultFile ：结果文件 |
| RsClassificationAreaStatistic( string OutputFile ) | Int32 成功 / 失败 1/0 | 面积统计 | OutputFile ：输出文件路径 |
| RsClassificationClusterAnalyse( int nNearLinks, string DstURL, string DstClusterFile ) | Int32 成功 / 失败 1/0 | 聚类分析 ( 主要是对分类后影像进行处理 ) | nNearLinks ：邻域数 (4 领域 -4 ， 8 领域 -8) DstURL ：结果数据 DstClusterFile ：聚类统计文件 |
| RsClassificationEliminateAnalyse( int nMinCellNum, string InputFile, string DstURL, string OutputFile ) | Int32 成功 / 失败 1/0 | 去除分析 ( 对做过聚类统计或过滤分析之后的影像进行处理 ) | nMinCellNum ：聚类块最小像元数 InputFile ：聚类后的统计文件 DstURL ：结果数据 OutputFile ：过滤生成的统计文件 |
| RsClassificationExportLegend( string OutURL, string RegName, string AnnName, double dXOff, double dYOff, double dSizeGene, bool bHasUncls ) | Int32 成功 / 失败 1/0 | 自动生成分类图例 ( 生成 7X 数据 ) | OutURL ：图例目的 GDB 路径 ( 可以为要素数据集路径 ) RegName ：图例 ( 区简单要素类 ) 名称路径长 MAX_XCLS_NAME_LEN=128 AnnName ：图例 ( 注记类 ) 名称路径长 MAX_XCLS_NAME_LEN=128 dXOff ：图例位置点 ( 图例右下角的位置 )X 方向偏移 dYOff ：图例位置点 ( 图例右下角的位置 )Y 方向偏移 dSizeGene ：大小因子 bHasUncls ：未分类是否导出图例。 false/true-- 否 / 是 |
| RsClassificationImgNibbleSmallRegionMerge( int CellNums, string OutputFile ) | Int32 成功 / 失败 1/0 | Nibble 临近小区合并 | CellNums ： OutputFile ： |
| RsClassificationImgSmallRegionMerge( int CellNums, string OutputFile ) | Int32 成功 / 失败 1/0 | 小区合并 | CellNums OutputFile |
| RsClassificationSieveAnalyse( int nMinCellNum, string SrcClusterFile, string DstURL, string DstSieveFile ) | Int32 成功 / 失败 1/0 | 过滤分析 ( 主要是对做过聚类统计后的影像进行处理 ) | nMinCellNum ：聚类块最小像元数 SrcClusterFile ：聚类统计文件 DstURL ：结果数据 DstSieveFile ：聚类统计文件 |
| RSExpand( List<int> Zone_values, int number_cells, string DstURL, LogEventReceiver pCallBack ) | Int32 成功 / 失败 1/0 | 栅格像元值扩展 ( 按指定的像元数目扩展指定的栅格区域 ) | Zone_values ：指定要扩张的像元值列表 number_cells ：每个指定像元要扩展的像元数 DstURL ：结果影像 URL pCallBack ： |
| RsGetClassInfo( out MsClassInfo_Stru [] ClsInfo ) | Int32 成功 / 失败 1/0 |  | ClsInfo |
| RsSaveEditedInfo( sbyte[] OldVals, sbyte[] NewVals, MsClassInfo_Stru [] ClsInfo, string DstURL ) | Int32 成功 / 失败 1/0 | 保存分类后编辑结果 ( 只修改值 ) | OldVals ：旧的分类值 NewVals ：新的分类值 ClsInfo ：新的分类信息 DstURL ：结果影像 URL |
| RSShrink( List<int> Zone_values, int number_cells, string DstURL, LogEventReceiver pCallBack ) | Int32 成功 / 失败 1/0 | 栅格像元值收缩 ( 按指定像元数目收缩所选区域 , 方法是用邻域中出现最频繁的像元值替换该区域的值 ) | Zone_values ：指定要收缩的像元值列表 number_cells ：每个指定像元要收缩的像元数 DstURL ：结果影像 URL pCallBack ： |
| RsWriteClassInfo( sbyte[] Operate, MsClassInfo_Stru [] ClsInfo, string DstURL ) | Int32 成功 / 失败 1/0 |  | Operate ClsInfo DstURL |
| SetCommonParam( int StartLine, int StartLineCell, int EndLine, int EndLineCell ) | 无 | 设置影像处理范围 | StartLine ：开始行 StartLineCell ：开始列 EndLine ：结束行 EndLineCell ：结束列 |
| SetData( RasterDataSet SrcData, int nBandNo ) | 无 | 设置处理影像 | SrcData ：处理影像 nBandNo |

## RasClass类

- Kind: `class`
- API name: `RasClass`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasClass%E7%B1%BB.htm
- Content checksum: `291289fb6bd2ef3149ff9e87fa9013d0e35dcc20539dab9ace0085c038651a48`

## RasClass 类

影像分类

构造函数： public RasClass();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RsARTNeuralNetworkUnsupervisedClassification( int ClassNums, int SampleStep, double StudyRate, double NoiseThresh, double Vigilance, int MaxIterNums, string DstRasURL ) | Int32 成功 / 失败 1/0 | 非监督 ART 神经网络分类 | ClassNums ：期望类数 SampleStep ：采样间隔 StudyRate ：网络训练学习率 NoiseThresh ：噪音阀值 Vigilance ：警戒值 MaxIterNums ：最大迭代次数 DstRasURL ：生成分类影像 |
| RsBoxSupervisedClassification ( bool bStdRefuse, double[] MaxStdParamArray, string DstRasURL ) | Int32 成功 / 失败 1/0 | 平行六面体监督分类 | bStdRefuse ：是否设置可信分类边界 MaxStdParamArray ：各类别边界值 DstRasURL ：生成分类影像 |
| RsBoxUnsupervisedClassification ( int ClassNums, int SampleStep, string DstRasURL ) | Int32 成功 / 失败 1/0 | 非监督平行六面体分类 | ClassNums ：期望类数 SampleStep ：采样间隔 DstRasURL ：生成分类影像 |
| RsBPNeuralNetworkSupervisedClassification( List<int> HideNodeList, double StudyRate, double MomtenRate, double MinError, double MaxIterNums, string DstRasURL ) | Int32 成功 / 失败 1/0 | BP 神经网络监督分类 | HideNodeList ：隐层节点数列表 StudyRate ：学习率 MomtenRate ：动量了率 MinError ：最小均方误差 MaxIterNums ：各类迭代次数 DstRasURL ：生成分类影像 |
| RsFuzzyARTNeuralNetworkUnsupervisedClassification( int ClassNums, int SampleStep, double StudyRate, double NoiseThresh, double Vigilance, int MaxIterNums, string DstRasURL ) | Int32 成功 / 失败 1/0 | 非监督 FuzzyART 神经网络分类 | ClassNums ：期望类数 SampleStep ：采样间隔 StudyRate ：网络训练学习率 NoiseThresh ：噪音阀值 Vigilance ：警戒值 MaxIterNums ：最大迭代次数 DstRasURL ：生成分类影像 |
| RsGeneralMiniDistanceSupervisedClassification( bool bStdRefuse, double[] MaxStdParamArray, string DstRasURL ) | Int32 成功 / 失败 1/0 | 监督广义最小距离分类 | bStdRefuse ：是否设置可信分类边界 MaxStdParamArray ：各类别边界值 DstRasURL ：生成分类影像 |
| RsGeneralMiniDistanceUnsupervisedClassification( int ClassNums, int SampleStep, string DstRasURL ) | Int32 成功 / 失败 1/0 | 非监督广义最小距离分类 | ClassNums ：期望类数 SampleStep ：采样间隔 DstRasURL ：生成分类影像 |
| RsHRBPNeuralNetworkSupervisedClassification( List<int> HideNodeList, double StudyRate, bool bIsSelCnvg, double CnvgCoef, double MinError, int MaxIterNums, string DstRasURL ) | Int32 成功 / 失败 1/0 | 高阶神经网络监督分类 | HideNodeList ：隐层节点列表 StudyRate ：训练输出层学习率 bIsSelCnvg ：是否选择加快网络训练的收敛 CnvgCoef ：网络训练收敛系数 MinError ：最小均方误差 MaxIterNums ：训练输出层最大迭代次数 DstRasURL ：生成分类影像 |
| RsIsoClusterUnsupervisedClassification( int ClassNums, double MaxStd, int MaxLoopCount, double MoveThrs, double MinInterClassDist, int MinCellNums, int MaxLumpNums, int SampleStep, string DstRasURL ) | Int32 成功 / 失败 1/0 | ISODATA 非监督分类 | ClassNums ：期望类数 MaxStd ：集群分裂标准，每类的最大标准差 MaxLoopCount ：迭代最大次数 MoveThrs ：类中心位移阈值 MinInterClassDist ：集群合并标准，即两类集群中心的最小距离 MinCellNums ：每类中的最小点数 MaxLumpNums ：每次迭代合并的最大类数 SampleStep ：采样间隔 DstRasURL ：生成分类影像 |
| RsKohonenNeuralNetworkUnsupervisedClassification( int ClassNums, int SampleStep, double StudyRate, double MinError, int MaxIterNums, string DstRasURL ) | Int32 成功 / 失败 1/0 | 非监督 Kohonen 神经网络分类 | ClassNums ：期望类数 SampleStep ：采样间隔 StudyRate ：网络训练学习率 MinError ：警戒值 MaxIterNums ：最大迭代次数 DstRasURL ：生成分类影像 |
| RsLinearDecompose( AOIPloygon [] Aois, Rect rect, string DstRasURL ) | Int32 成功 / 失败 1/0 | 混合像元分解 | Aois rect DstRasURL ：分解结果影像 |
| RsLVO2NeuralNetworkSupervisedClassification( double KohoStudyRate, int KohoMaxIter, double StudyRate, int MaxIterNums, string DstRasURL ) | Int32 成功 / 失败 1/0 | LVQ2 神经网络监督分类 | KohoStudyRate ：训练 Kohonen 层学习率 KohoMaxIter ：训练 Kohonen 层最大迭代次数 StudyRate ：训练 LVQ 层学习率 MaxIterNums ：训练 LVQ 层最大迭代次数 DstRasURL ：生成分类影像 |
| RsMaxLiklihoodSupervisedClassification( double MinProb, string DstRasURL ) | Int32 成功 / 失败 1/0 | 最大似然法分类 | MinProb ：最小概率 DstRasURL ：生成分类影像 |
| RsMiniDistanceSupervisedClassification( bool bStdRefuse, double[] MaxStdParamArray, bool bDisRefuse, double[] MaxDisParamArray, string DstRasURL ) | Int32 成功 / 失败 1/0 | 监督最小距离分类 | bStdRefuse ：是否设置可信分类边界 MaxStdParamArray ：各类别边界值 bDisRefuse ：是否设置可信分类最大距离 MaxDisParamArray ：各类别最大距离值 DstRasURL ：生成分类影像 |
| RsMiniDistanceUnsupervisedClassification( int ClassNums, int SampleStep, string DstRasURL ) | Int32 成功 / 失败 1/0 | 非监督最小距离分类 | ClassNums ：期望类数 SampleStep ：采样间隔 DstRasURL ：生成分类影像 |
| RsRBFNeuralNetworkSupervisedClassification( double RBFStudyRate, double RBFMinError, int RBFMaxIter, double StudyRate, double MinError, int MaxIterNums, string DstRasURL ) | Int32 成功 / 失败 1/0 | LVQ2 神经网络监督分类 | RBFStudyRate ：训练 RBF 层学习率 RBFMinError ：训练 RBF 层最小均方误差 RBFMaxIter ：训练 RBF 层最大迭代次数 StudyRate ：训练输出层学习率 MinError ：训练输出层最小均方误差 MaxIterNums ：训练输出层最大迭代次数 DstRasURL ：生成分类影像 |
| SetCommonParam( int[] SelBands, int StartLine, int StartLineCell, int EndLine, int EndLineCell ) | 无 |  | SelBands StartLine ：开始行 StartLineCell ：开始列 EndLine ：结束行 EndLineCell ：结束列 |
| SetData( RasterDataSet Data ) | 无 | 设置数据 | Data |

### 示例

#### RsBoxSupervisedClassification 方法示例

| C# |
| --- |
| using MapGIS.RasAnalysis; using MapGIS.GeoDataBase.GeoRaster; using MapGIS.RasCommonObj; // 打开影像数据集 RasterDataSet rs = new RasterDataSet(); rs.OpenByURL( @"gdbp://MapGisLocal/ 示例数据 /ras/china" , RasAccessType.RasAccessType_Update); // 影像分类对象 RasClass rasCls = new RasClass(); rasCls.SetData(rs); // 设置影像分类对象的通用参数，包括源波段序列和处理范围 int [] selBands = { 1 }; rasCls.SetCommonParam(selBands, 0, 0, 2294, 3781); int num = rs.GetAOIs().Length; double [] MaxStdParamArray = new double [num]; double [] MaxDisParamArray = new double [num]; for ( int i = 0; i < num; i++) { MaxStdParamArray[i] = i; MaxDisParamArray[i] = i; } // 监督平行六面体分类 int rtn = rasCls.RsBoxSupervisedClassification( false , null , @"gdbp://MapGisLocal/ 示例数据 /ras/RsBoxSupervisedData" ); if (rtn > 0) MessageBox.Show( " 分析成功 " ); else MessageBox.Show( " 分析失败 " ); return ; |

#### RsBoxUnsupervisedClassification 方法示例

| C# |
| --- |
| using MapGIS.RasAnalysis; using MapGIS.GeoDataBase.GeoRaster; using MapGIS.RasCommonObj; // 打开影像数据集 RasterDataSet rs = new RasterDataSet(); rs.OpenByURL( @"gdbp://MapGisLocal/ 示例数据 /ras/china" , RasAccessType.RasAccessType_Update); // 影像分类对象 RasClass rasCls = new RasClass(); rasCls.SetData(rs); // 设置影像分类对象的通用参数，包括源波段序列和处理范围 int [] selBands = { 1 }; rasCls.SetCommonParam(selBands, 0, 0, 2294, 3781); // 非监督最小距离分类 int rtn = rasCls.RsMiniDistanceUnsupervisedClassification(8, 16, @"gdbp://MapGisLocal/ 示例数据 /ras/MiniDistanceUnsupervisedData" ); // 非监督平行六面体分类 rtn = rasCls.RsBoxUnsupervisedClassification(8, 16, @"gdbp://MapGisLocal/ 示例数据 /ras/BoxUnsupervisedData" ); if (rtn > 0) MessageBox.Show( " 分析成功 " ); else MessageBox.Show( " 分析失败 " ); return ; |

## RasCommonFunction类

- Kind: `class`
- API name: `RasCommonFunction`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasCommonFunction%E7%B1%BB.htm
- Content checksum: `7e68d6163779365e825864f568490087f356a8b40d66ebc40c063f42abe8becb`

## RasCommonFunction 类

栅格影像通用功能

构造函数： public RasCommonFunction();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static RsCalculateLength( Dots Line ) | double 折线长度 | 计算折线长度 | Line ：折线 |
| static RsGetCriteriaNumb( double sfDat, ref short sPower ) | short | 获取标准编号 | sfDat ： sPower ：【输出】 |
| static RsGetDefaultLineInfo() | LinInfo 成功 / 失败 LinInfo/null | 获取默认线信息 | 无 |
| static RsPolygonCrossRect( Dot [] Polygon, Rect Rect2 ) | bool 相交 / 不相交 true/false | 多边形是否和矩形相交 | Polygon ：多边形 Rect2 ：矩形 2 |
| static RsQuickSort( RasterDataSet hRsDataSet, int BandNo, int LeftValue, int RightValue ) | bool 成功 / 失败 true/fale | 影像快速分类排序 | hRsDataSet ：栅格影像集 BandNo ： LeftValue ： RightValue ： |
| static RsReadText( string FilePath, TextFormat_Stru TextFormat, int ColNum, out Double[] Data ) | bool 成功 / 失败 true/fale | 读取文本数据 | FilePath ：文本路径 TextFormat ：文本格式 ColNum ：读取列数 Data ：读取的数据 |
| static RsRect1CrossRect2( Rect Rect1, Rect Rect2 ) | bool 相交 / 不相交 true/false | 矩形是否相交 | Rect1 ：矩形 1 Rect2 ：矩形 2 |

## RasDataCheck类

- Kind: `class`
- API name: `RasDataCheck`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasDataCheck%E7%B1%BB.htm
- Content checksum: `781cfcd49e7881024d850de00940c3ec74c72f7420229727036184b18e3d0e10`

## RasDataCheck 类

数据检查

构造函数： public RasDataCheck();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RsCheckContourError( ErrorCheckSet_Stru CheckSetInfo, ref List< ErrorDesctbl_Stru > ErrorList ) | Int32 成功 / 失败 1/0 | 等高线错误检查 | CheckSetInfo ：错误检查设置信息指针 ErrorList ：错误描述表 |
| RsCheckDemElev( double dMinValue, double dMaxValue, string ResultFile ) | Int32 成功 / 失败 1/0 | 栅格数据高程异常检查 | dMinValue ：统计值域左值 dMaxValue ：统计值域右值 ResultFile ：异常点统计结果文件 |
| RsCheckDemQuality( string OriginalFile, TextFormat_Stru TextFormat, string DstResFile ) | Int32 成功 / 失败 1/0 | 栅格数据质量检查 | OriginalFile ：原始数据文件 TextFormat ：原始数据文件文件格式 DstResFile ：误差统计结果文件 |
| RsCheckPntAndLin( SFeatureCls SLinFcls, string LinAtt, double Exp, string OutFileName ) | Int32 成功 / 失败 1/0 | Dem 与等高线相关性误检查 | SLinFcls ：线简单要素类指针 LinAtt ：线属性字段 Exp ：相关系数 OutFileName ：检查结果文件名 |
| SetData( SFeatureCls Data ) | 无 | 重载 . 设置数据 ( 等高线错误检查 ) | Data ：分析用栅格数据 |
| SetData( RasterDataSet Data, int nBandNo ) | 无 | 重载 . 设置数据 ( 栅格数据质量检查 , 栅格数据高程异常检查 , 高程点与等高线相关性误检查 ) | Data ：分析用栅格数据 nBandNo ：波段号 |
| ShowProgressBar( bool showProgressBar ) | 无 | 进度条 | showProgressBar ：是否显示进度条 |

## RasDistanceAnalysis类

- Kind: `class`
- API name: `RasDistanceAnalysis`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasDistanceAnalysis%E7%B1%BB.htm
- Content checksum: `acbb411a9cb69d4714d2e848ca2836802e594a885e93c7af84a4a95ebc55a31d`

## RasDistanceAnalysis 类

距离分析

构造函数： public RasDistanceAnalysis();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RsDensityAnalyze( sbyte cType, double dRadius, double XCellSize, double YCellSize, string DstURL ) | Int32 成功 / 失败 1/0 | 根据简单要素类进行密度制图分析 | cType ：计算类型 (0/1/2/3: 核密度制图 - 平方倒数加权 / 核密度制图 - 倒数加权 / 核密度制图 - 平方根倒数加权 / 简单密度制图 ) dRadius ：搜索半径 XCellSize ：输入的制图结果网格列间距 YCellSize ：输入的制图结果网格行间距 DstURL ：输出数据 |
| RsDistanceAnalyzeBySFcls( double MaxDis, double XCellSize, double YCellSize, Rect rect, string DstDistanceURL, string DstDirectionURL, string DstAlloctionURL ) | Int32 成功 / 失败 1/0 | 根据简单要素类进行距离制图分析 | MaxDis ：输入的最大制图距离 , 默认为 0 对整个制图区域制图 XCellSize ：输入的制图结果网格列间距 YCellSize ：输入的制图结果网格行间距 rect ：输入的制图范围 , 可以为空 DstDistanceURL ：直线距离 , 可以为空不输出 DstDirectionURL ：直线方向 , 可以为空不输出 DstAlloctionURL ：分配数据集 , 可以为空不输出 |
| RsDistanceCostAnlyzBySFcls( RasterDataSet CostDataSet, int nBandNo, double MaxDis, string DstDistanceURL, string DstDirectionURL, string DstAlloctionURL ) | Int32 成功 / 失败 1/0 | 根据简单要素类进行成本加权距离制图分析 | CostDataSet ：输出的直线距离数据库指针 nBandNo ：输入成本栅格波段号 MaxDis ：输入的最大制图距离 , 默认为 0 对整个制图区域制图 DstDistanceURL ：直线距离 , 可以为空不输出 DstDirectionURL ：直线方向 , 可以为空不输出 DstAlloctionURL ：分配数据集 , 可以为空 |
| RsRouteAnalyze( Dot [] PntSet, sbyte Type, SFeatureCls LineSFCls, SFeatureCls RegSFCls ) | Int32 成功 / 失败 1/0 | 最佳路径分析 | PntSet ：进行路径分析的点序列 Type ： bType =0 表示最佳路径分析， bType =1 表示最短路径分析 LineSFCls ：路径分析线简单要素类 RegSFCls ：路径分析区简单要素类 |
| SetData( SFeatureCls Data, string FieldName ) | 无 | 重载 . 设置数据 ( 制图分析 ) | Data ：简单要素类 FieldName ：简单要素类属性字段 ( 密度制图分析不能传空，其余传空 ) |
| SetData( RasterDataSet Data, int nBandNo ) | 无 | 重载 . 设置数据 ( 最佳路径分析 , 最短路径分析 ) | Data ：栅格数据 nBandNo ：栅格数据波段 |
| ShowProgressBar( bool showProgressBar ) | 无 | 进度条 | showProgressBar ：是否显示进度条 |

## RasFilter类

- Kind: `class`
- API name: `RasFilter`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasFilter%E7%B1%BB.htm
- Content checksum: `a59998ef4022835fe46c5c93e220ca0d4e8383164b93c717c17dc93639ed4e1f`

## RasFilter 类

影像滤波

构造函数： public RasFilter();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| IFourierTransform( string DstURL ) | Int32 成功 / 失败 1/0 | 傅立叶逆变换 (FFT 逆变换 ) | DstURL ：输出结果 ( 输出为栅格数据 ) |
| RsAdaptFilter( int WinXSize, int WinYSize, int FilterType, double[] Coefficient, RasterDataSet DstDataType, string DstRasURL ) | Int32 成功 / 失败 1/0 | 自适应滤波 | WinXSize ： x 窗口大小 WinYSize ： y 窗口大小 FilterType ：滤波类型 (1-Frost,2-Enhanced Frost,3-Lee,4-Enhanced Lee,5-Kuan,6-Gamma,7-Modified Wiener) Coefficient ：滤波参数 ( 长度为 5 的数组 , 缺省 {0.2,0.2,0.2,0.2,0.2}) DstDataType ：输出影像数据类型 DstRasURL ：输出影像数据 URL |
| RsAvgAdjacent( bool isFour, string DstRasURL ) | Int32 成功 / 失败 1/0 | 灰度四或八邻域平均 | isFour DstRasURL |
| RSCleanBurr1bitImg( string DstURL ) | Int32 成功 / 失败 1/0 | 去除毛刺 , 二值图像 | DstURL |
| RSCleaning1bitImg( string DstURL ) | Int32 成功 / 失败 1/0 | 去除二值图像中的污点 ( 净化 ) | DstURL |
| RsCoMatrixTexture( int sWinSizeX, int sWinSizeY, int sDistX, int sDistY, bool bIsRadius, MatrixGrayPressType GreyPressType, MatrixFeatureParamType ParamType, RasDataType DstDataType, string DstURL, string DstTxtPath ) | Int32 成功 / 失败 1/0 | 灰度共生矩阵纹理分析 | sWinSizeX ：滑动窗口大小，行数 sWinSizeY ：滑动窗口大小，列数 sDistX ： X 方向的距离差分值 sDistY ： Y 方向的距离差分值 bIsRadius ： sDistX 是否表示半径，是则按 4 方向计算，否则根据 sDistX 、 sDistY 计算 GreyPressType ：灰度压缩等级 ParamType ：特征参数类型 , 可以移位多选 DstDataType ：输出影像类型 DstURL ：输出影像 DstTxtPath |
| RsCommonFilter( RasFilterEnumType RasFilterType, RasDataType DstDataType, string DstRasURL ) | Int32 成功 / 失败 1/0 | 常规滤波 | RasFilterType ：滤波方式 DstDataType ：输出影像数据类型 DstRasURL ：输出影像数据 URL |
| RsCustomFilter( double[] Kernel, int XSize, int YSize, RasDataType DstDataType, string DstRasURL ) | Int32 成功 / 失败 1/0 | 自定义滤波 | Kernel ：滤波算子，大小为 sXSize*sYSize XSize ：滤波算子 x 大小 YSize ：滤波算子 y 大小 DstDataType ：输出影像数据类型 DstRasURL ：输出影像数据 URL |
| RsFourierFilter( int FTtype, int WinType, double Radius, double LowGain, double HighGain, string DstURL ) | Int32 成功 / 失败 1/0 | 重载 . 傅立叶滤波 | FTtype ：滤波类型 (0- 低通滤波 ,1- 高通滤波 ) WinType ：窗口函数 (1-Ideal 窗口函数， 2-Bartlett 窗口函数， 3-Butterworth 窗口函数， 4-Gaussian 窗口函数， 5-Hanning 窗口函数 ) Radius ：滤波半径 ( 缺省 50) LowGain ：低频增益 ( 缺省低通滤波 (1), 缺省高通滤波 (0)) HighGain ：高频增益 ( 缺省低通滤波 (0), 缺省高通滤波 (1)) DstURL ：输出结果 ( 输出为 mft 文件 ) |
| RsFourierFilter( int FTtype, int WinType, double Radius1, double Radius2, double StripGain, double RestrainGain, string DstURL ) | Int32 成功 / 失败 1/0 | 重载 . 傅立叶滤波 | FTtype ：滤波类型 (0- 带通滤波 ,1- 带阻滤波 ) WinType ：窗口函数 (1-Ideal 窗口函数， 2-Bartlett 窗口函数， 3-Butterworth 窗口函数， 4-Gaussian 窗口函数， 5-Hanning 窗口函数 ) Radius1 ：滤波内径 ( 缺省 10) Radius2 ：滤波外径 ( 缺省 100) StripGain ：带通增益 ( 缺省带通滤波 (1), 缺省带阻滤波 (0)) RestrainGain ：带阻增益 ( 缺省带通滤波 (0), 缺省带阻滤波 (1)) DstURL ：输出结果 ( 输出为 mft 文件 ) |
| RsFourierTransform( string DstFilePath ) | Int32 成功 / 失败 1/0 | 傅立叶变换 (FFT 变换 ) | DstFilePath ：输出结果 ( 输出为 mft 文件 ) |
| RsGetKernel( string filepath, out double[] Kernel, ref int XSize, ref int YSize ) | Int32 成功 / 失败 1/0 | 根据传入文本获取滤波核信息 | filepath ：传入参数，滤波信息文本路径 Kernel ：传出参数，滤波核信息 , 长度为 XSize*YSize XSize ：传出参数，滤波算子 x 大小 YSize ：传出参数，滤波算子 y 大小 |
| RsHomographicFilter( double Radius, double LowGain, double HighGain, RasDataType DstDataType, string DstRasURL ) | Int32 成功 / 失败 1/0 | 同态滤波 | Radius ：截止频率 ( 缺省 3) LowGain ：照明频率 ( 缺省 0.5) HighGain ：反射频率 ( 缺省 2 DstDataType ：输出影像数据类型 DstRasURL ：输出影像数据 URL |
| RsMathMorphologyFilter( MathMorphologyType MMType, double[] Kernel, int xSize, int ySize, int xCentrePoint, int yCentrePoint, RasDataType DstDataType, string DstURL ) | Int32 成功 / 失败 1/0 | 数学形态学滤波 | MMType ：滤波类型 Kernel ：滤波算子，大小为 xSize*ySize xSize ：滤波算子矩阵 x 大小 ySize ：滤波算子矩阵 y 大小 xCentrePoint ：中心点 x 值 yCentrePoint ：中心点 y 值 DstDataType ：输出影像类型 DstURL ：输出影像 |
| RsSaveKernel( string filepath, double[] Kernel, int XSize, int YSize ) | Int32 成功 / 失败 1/0 | 将滤波和信息存入到指定的文本中 | filepath ：存入滤波信息的文本路径 , 长度为 XSize*YSize Kernel ：滤波核信息 XSize ：滤波算子 x 大小 YSize ：滤波算子 y 大小 |
| RsSpatialFilter( int FilterType, int FilterMethod, RasDataType DstDataType, string DstRasURL ) | Int32 成功 / 失败 1/0 | 平滑锐化 | FilterType ：滤波类型 (1- 平滑， 2- 锐化 ) FilterMethod ：滤波方法 ( 平滑 (1- 中值 3*3,2- 中值 5*5) ；锐化 (1-Lplace4,2-Lplace8)) DstDataType ：输出影像数据类型 DstRasURL ：输出影像数据 URL |
| RsWallisFilter( int WinSize, int TargetAver, int TargetSD, double dfA, double dfB, RasDataType DstDataType, string DstRasURL ) | Int32 成功 / 失败 1/0 | 设置 Wallis 参数 | WinSize ：窗口边长 ( 默认给 15) TargetAver ：目标均值 ( 默认给 127) TargetSD ：目标方差 ( 默认给 32) dfA ：亮度系数 ( 默认给 0.5) dfB ：反差扩展 ( 默认给 0.5) DstDataType ：输出影像数据类型 DstRasURL ：输出影像数据 URL |
| SetCommonParam( int[] SelBands, int StartLine, int StartLineCell, int EndLine, int EndLineCell ) | 无 | 设置参数 | SelBands ：波段数组 StartLine ：开始行 StartLineCell ：开始列 EndLine ：结束行 EndLineCell ：结束列 |
| SetData( RasterDataSet Data ) | 无 | 设置参数 | Data ：滤波数据 |

## RasFusion类

- Kind: `class`
- API name: `RasFusion`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasFusion%E7%B1%BB.htm
- Content checksum: `fd1d8ff5c9c90f1a47973c15cfec8dbea631e103f2cec0f34236eb00fc79ef4c`

## RasFusion 类

影像融合

构造函数： public RasFusion();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RsImgFusionAssessed( RasterDataSet FusionData, RasFusionAssessedType AssessedType, string AssessedFile ) | Int32 成功 / 失败 1/0 | 影像融合质量评价 | FusionData ：融合后的影像 AssessedType ：评价指标 ( 可以是多个指标 ) AssessedFile ：影像融合质量评价文件 |
| RsImgFusionInIHS( int Interpolate, string DstURL ) | Int32 成功 / 失败 1/0 | IHS 法影像融合 ( 只能对 3 个波段的影像进行处理 ) | Interpolate ：重采样方式： 0 最邻近， 1 双线性 2 双线性 DstURL ：输出影像 |
| RsImgFusionInPCA( int Interpolate, string DstURL ) | Int32 成功 / 失败 1/0 | 主成分分析影像融合 ( 该处理对多光谱数据所有波段进行 ) | Interpolate ：重采样方式： 0 最邻近， 1 双线性 2 双线性 DstURL ：输出影像 |
| RsImgFusionInTrous( int Interpolate, string DstURL ) | Int32 成功 / 失败 1/0 | Trous 小波影像融合 | Interpolate ：重采样方式： 0 最邻近， 1 双线性 2 双线性 DstURL ：输出影像 |
| RsImgFusionInTrousIHS( int Interpolate, string DstURL ) | Int32 成功 / 失败 1/0 | Trous 小波 IHS 法融合 ( 该处理仅可对 3 个波段的影像进行 ) | Interpolate ：重采样方式： 0 最邻近， 1 双线性 2 双线性 DstURL ：输出影像 |
| RsImgFusionInWeight( double[] dWeights, int Interpolate, string DstURL ) | Int32 成功 / 失败 1/0 | 权值法影像融合 | dWeights ： RGB 波段权值 Interpolate ：重采样方式： 0 最邻近， 1 双线性 2 双线性 DstURL ：输出影像 |
| SetData( RasterDataSet HighData, int HighBandNo, RasterDataSet LowData, int[] LowBandNos ) | 无 | 设置数据 | HighData ：全色影像 HighBandNo ：全色影像波段 LowData ：多光谱影像 LowBandNos ：多光谱影像波段列表 |

## RasGeoCorrect类

- Kind: `class`
- API name: `RasGeoCorrect`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasGeoCorrect%E7%B1%BB.htm
- Content checksum: `5276a188021ecb45dd4a4203b2cf0bbb63be86f3d50f8c5f33e3a054cd07a7ad`

## RasGeoCorrect 类

几何校正

构造函数： public RasGeoCorrect();

构造函数： public RasGeoCorrect (string RasterURL);

| 参数 | 描述 |
| --- | --- |
| RasterURL | 数据 URL |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetOutImgDefalutInfo( ref Rect DefalutRect, ref double xSize, ref double ySize ) | Int32 成功 / 失败 1/0 | 获取默认的结果参数 | DefalutRect ：结果范围 xSize ： x 分辨率 ySize ： y 分辨率 |
| static GetSolarAngle( int year, int month, int day, int hour, int min, double sec, int timeZone, double lat, double lon, double alt, out double zenith, out double azimuth ) | Int32 成功 / 失败 1/0 | 计算太阳天顶角和方位角 ( 单位 : 度 ) | year ：年 month ：月 day ：日 hour ：小时 min ：分钟 sec ：秒 timeZone ：时区 lat ：纬度 lon ：经度 alt ：高程值 zenith ：太阳天顶角 ( 与太阳高度角互余 ) azimuth ：太阳方位角 |
| Init( string RasterURL ) | Int32 成功 / 失败 1/0 | 初始化 | RasterURL ：栅格地图 URL |
| Process() | Int32 成功 / 失败 1/0 | 执行校正 | 无 |
| Release() | 无 |  | 无 |
| SetElevInfo( int nElevType, double dElevaVal, string strElevPath ) | Int32 成功 / 失败 1/0 | 设置高程信息 | nElevType ：高程类型： 0- 固定高程， 1- 高程文件 dElevaVal ： nElevType=0 时使用此值 strElevPath ： nElevType=1 时使用此值 |
| SetInterInfo( double dFocusLen, double dPixelSize, double dIncAngle, double dx0, double dy0 ) | Int32 成功 / 失败 1/0 | 设置内方位元素信息 | dFocusLen ：焦距 dPixelSize ：像元大小 dIncAngle ：入射角 dx0 ：像主点 x0( 框幅模型需要 ) dy0 ：像主点 y0( 框幅模型需要 ) |
| SetModCeff( string strCeffPath, RasPolyTransform PolyCeff, string strGCPPath, out List< GCP > GCPArray, out List<double> xErrArray, out List<double> yErrArray, out List<double> mixErrArray ) | Int32 成功 / 失败 1/0 | 重载 . 设置 RPC 变换的模型参数 | strCeffPath ：输入 RPC 参数 PolyCeff ：多项式系数 strGCPPath ：输入控制点路径 GCPArray ： xErrArray ：输出控制点 x 残差 yErrArray ：输出控制点 y 残差 mixErrArray ：输出控制点总残差 |
| SetModCeff( string strGCPPath, out List< GCP > GCPArray, out List<double> xErrArray, out List<double> yErrArray, out List<double> mixErrArray ) | Int32 成功 / 失败 1/0 | 重载 . 设置除仿射变换、多项式变换外和 RPC 变换的模型参数 | strGCPPath ：输入控制点路径 GCPArray ：输出控制点 xErrArray ：输出控制点 x 残差 yErrArray ：输出控制点 y 残差 mixErrArray ：输出控制点总残差 |
| SetModCeff( RasPolyTransform PolyCeff, string strGCPPath, out List< GCP > GCPArray, out List<double> xErrArray, out List<double> yErrArray, out List<double> mixErrArray ) | Int32 成功 / 失败 1/0 | 重载 . 设置多项式变换模型参数 | PolyCeff ：多项式系数 strGCPPath ：输入控制点路径 GCPArray ：输出控制点 xErrArray ：输出控制点 x 残差 yErrArray ：输出控制点 y 残差 mixErrArray ：输出控制点总残差 |
| SetModCeff( double dKx, double dKy, double dOffetx, double dOffsety, double dRotateAng, int nAngType, int nReflectType ) | Int32 成功 / 失败 1/0 | 重载 . 设置仿射变换参数 | dKx ： X 比例 dKy ： Y 比例 dOffetx ： X 偏移 dOffsety ： Y 偏移 dRotateAng ：旋转角度 nAngType ：旋转类型 :1- 逆时针 ,2- 顺时针 nReflectType ：翻转参数 :0- 不翻转 ,1- 左右翻转 ,2- 上下翻转 ,3- 左右翻转加上下翻转 |
| SetMode( RasGeoCorrectMode Mode ) | Int32 成功 / 失败 1/0 | 几何校正模型 | Mode ：几何校正模型 |
| SetModSRef( SRefData PrjRef ) | Int32 成功 / 失败 1/0 | 设置模型参数的投影参数 | PrjRef ：投影参数 |
| SetOrthoImgSRef( SRefData PrjRef ) | Int32 成功 / 失败 1/0 | 设置正射影像的投影参数 | PrjRef ：投影参数 |
| SetOutImgInfo( string OutImgURL, Rect OutImgRect, double OutImgXSize, double OutImgYSize, int nResample, bool bResampleStyle, int nResampleBlkSz ) | Int32 成功 / 失败 1/0 | 设置结果参数 | OutImgURL ：结果影像 URL OutImgRect ：结果范围 OutImgXSize ： x 分辨率 OutImgYSize ： y 分辨率 nResample ：重采样方式： 0 最邻近， 1 双线性 2 双线性 3 三次立方 4 双三次立方 bResampleStyle ：是否按快校正 nResampleBlkSz ：块大小 |

## RasGraphOut类

- Kind: `class`
- API name: `RasGraphOut`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasGraphOut%E7%B1%BB.htm
- Content checksum: `eb9f55d1aa6cd3b164050fc360cc46cd95e6524fd9293ffd679acc7cff70a258`

## RasGraphOut 类

栅格制图输出

构造函数： public RasGraphOut();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static GetDefault3DParam( RasterDataSet Data, int nBandNo, ref Graph3DParam_Stru graph3dpam ) | Int32 成功 / 失败 1/0 | 获取格网立体等值线的参数 | Data ：栅格数据集 nBandNo ：波段号 graph3dpam ：输出的三维渔网立体图参数 |
| RsDemClassPostGraph( PostMapInfo_Stru PostInfo, Rect PostRect, SFeatureCls DstLine, SFeatureCls DstPnt, AnnotationCls DstNote ) | Int32 成功 / 失败 1/0 | 高程点分类标注制图 | PostInfo ：制图参数结构 PostRect ：制图范围 , 为空时默认取栅格数据集范围 DstLine ：输出的制图结果线简单要素类 DstPnt ：输出的点简单要素类 DstNote ：输出的注记类 |
| RsDemPostGraph( PostMapInfo_Stru PostInfo, SFeatureCls RegSFcls, Rect PostRect, SFeatureCls DstLine, SFeatureCls DstPnt, AnnotationCls DstNote ) | Int32 成功 / 失败 1/0 | 高程点标注制图 | PostInfo ：制图参数结构 RegSFcls ：输入的等值线区简单要素类 PostRect ：制图参范围 , 为空时默认取栅格数据集范围 DstLine ：输出的线简单要素类 DstPnt ：输出的点简单要素类 DstNote ：输出的注记类 |
| RsGraph3DToSFCls( Graph3DParam_Stru Graph3DParam, SFeatureCls SLinFcls, AnnotationCls NoteACls ) | Int32 成功 / 失败 1/0 | 格网立体图绘制 | Graph3DParam ：三维渔网立体图参数 SLinFcls ：输出的等高线简单要素类 NoteACls ：输出的注记要素类 |
| RsReClassDemToRegMap( TraceInfo_Stru [] ClassInfo, Rect ClassRect, string FieldName, bool IsSmooth, SFeatureCls DstLine, SFeatureCls DstReg, AnnotationCls DstNote ) | Int32 成功 / 失败 1/0 | 栅格数据集分类转区制图输出 | ClassInfo ：分类信息结构 ClassRect ：参与分类的块范围，为空时对整个栅格数据集进行分类 FieldName ：区分级属性字段名，如“ ClassCode” IsSmooth ：是否光滑区 DstLine ：输出的制图结果线简单要素类 DstReg ：输出的区简单要素类 DstNote ：输出的注记类 |
| SetData( RasterDataSet Data, int nBandNo ) | 无 | 设置数据 | Data ：制图栅格数据 nBandNo ：波段号 |
| ShowProgressBar( bool showProgressBar ) | 无 | 进度条 | showProgressBar ：是否显示进度条 |

## RasHydrologyAnalysis类

- Kind: `class`
- API name: `RasHydrologyAnalysis`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasHydrologyAnalysis%E7%B1%BB.htm
- Content checksum: `d0721cbaa3eff49bf9ddb85c163cd11ae15e5775604b0c7bc89d53d62dbd21a1`

## RasHydrologyAnalysis 类

水文分析

构造函数： public RasHydrologyAnalysis();

构造函数： public RasHydrologyAnalysis(RasterDataSet Data,int nBandNo);

| 参数 | 描述 |
| --- | --- |
| Data | 栅格数据集 |
| nBandNo | 波段号 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RsDarcyFlowAndVelocityAnalysis( RasterDataSet RasHead, int nHeadBandNo, RasterDataSet RasPorosity, int nPorosityBandNo, RasterDataSet RasThick, int nThickBandNo, RasterDataSet RasInfiltrationrate, int nInfiltrationrateBandNo, string DstResidueURL, string DstDirectionURL, string DstMagURL ) | Int32 成功 / 失败 1/0 | 地下水分析 - 达西水流和达西速度 | RasHead ：水头 nHeadBandNo ：水头栅格数据集波段号 RasPorosity ：孔隙度 nPorosityBandNo ：孔隙度栅格数据集波段号 RasThick ：厚度 nThickBandNo ：厚度栅格数据集波段号 RasInfiltrationrate ：渗透率 nInfiltrationrateBandNo ：渗透率栅格数据集波段号 DstResidueURL ：输出残留水量栅格数据 URL DstDirectionURL ：输出水流方向栅格数据集 URL DstMagURL ：输出水流大小栅格数据集 URL |
| RsFloodRouting( FloodAnalyze_Stru FloodParam, SFeatureCls DstSFCls ) | Int32 成功 / 失败 1/0 | 洪水淹没 | FloodParam ：淹没分析参数 DstSFCls ：洪水淹没范围区简单要素类 |
| RsParticleTrack( RasterDataSet RasDir, int nDirBandNo, RasterDataSet RasMag, int nMagBandNo, double X_Coord, double Y_Coord, double StepLen, double TrackTime, string DstLineURL, string DstFileURL ) | Int32 成功 / 失败 1/0 | 地下水分析 - 质子跟踪计算 | RasDir ：水流方向 nDirBandNo ：水流方向栅格数据集波段号 RasMag ：水流大小 nMagBandNo ：水流大小栅格数据集波段号 X_Coord ：原点 x 轴坐标 Y_Coord ：原点 y 轴坐标 StepLen ：跟踪步长 TrackTime ：停止跟踪时间 DstLineURL ：跟踪路线线简单要素 URL DstFileURL ：跟踪坐标记录文本 |
| RsPuffSpread( RasterDataSet RasPorosity, int nPorosityBandNo, RasterDataSet RasThick, int nThickBandNo, string FilePathName, double dMass, double dTime, double dHceo, double disPerRatio, double dRetardation, double dDisintegration, string DstConsisURL ) | Int32 成功 / 失败 1/0 | 地下水分析 - 孔隙扩散计算 | RasPorosity ：孔隙度 nPorosityBandNo ：孔隙度栅格数据集波段号 RasThick ：厚度 nThickBandNo ：厚度栅格数据集波段号 FilePathName ：跟踪坐标记录文本 dMass ：污染物质量 dTime ：污染物扩散时间 dHceo ：横向扩散系数 disPerRatio ：扩散系数比率 dRetardation ：延迟系数 dDisintegration ：衰变系数 DstConsisURL ：输出浓度栅格数据 URL |
| RsWatershedAnalysis( SFeatureCls DstLine, string FillURL, string DirURL, string SpeerURL, string NetURL, string BasinURL, double dZLimit, int nSeeperV, int nLevel, RasterDataSet RasSeeper, int nSeeperBandNo, RasterDataSet RasNet, int nNetBandNo ) | Int32 成功 / 失败 1/0 | 水文表面流域分析入口函数 | DstLine ：输出河网区简单要素类 FillURL ：输出的填洼后栅格数据集 URL DirURL ：输出的水流方向栅格数据集 URL SpeerURL ：输出的汇流累计量栅格数据集 URL NetURL ：输出的栅格河网栅格数据集 URL BasinURL ：输出的汇水区栅格数据集 URL dZLimit ：填洼时的最大下陷值 nSeeperV ：河网阀值 nLevel ：河网分级时的级别： 0/1/2-- 不分级 /strahler 分级 /shreve 分级 RasSeeper ：输入的积流阈值对应的栅格数据集指针，可以为空 nSeeperBandNo ：积流阈值栅格数据集波段号 RasNet ：输入的河网阈值对应的栅格数据集指针，可以为空 nNetBandNo ：河网阈值栅格数据集波段号 |
| SetData( RasterDataSet Data, int nBandNo ) | 无 | 栅格数据 | Data ：分析用栅格数据 nBandNo ：波段号 |
| ShowProgressBar( bool showProgressBar ) | 无 | 进度条 | showProgressBar ：是否显示进度条 |

## RasImgChange类

- Kind: `class`
- API name: `RasImgChange`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasImgChange%E7%B1%BB.htm
- Content checksum: `5d7396bf66c121cda2de9186a0c0a9ea378fd4b703bf4c9ade63feab4cca31a4`

## RasImgChange 类

影像变换

构造函数： public RasImgChange();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static IsWaveletInverseImgValid( RasterDataSet SrcData ) | bool | 判断小波逆变换影像是否满足要求 | SrcData ：输入数据 |
| static RsGetOIFBandsNo( RasterDataSet RasData, List<int> BandList, ref int BandR, ref int BandG, ref int BandB, out List< RasOIFInfo > RasOIFInfoList ) | Int32 成功 / 失败 1/0 | 获取最佳组合 R 、 G 、 B 波段 | RasData ：栅格集 BandList ：波段列表 BandR ：【输出】波段 R 值 BandG ：【输出】波段 G 值 BandB ：【输出】波段 B 值 RasOIFInfoList ：【输出】最佳组合 R 、 G 、 B 波段列表 |
| static RsImgBandsCombine( List< RasterDataSet > SrcDataList, List<int[]> BandList, int StartLine, int StartLineCell, int EndLine, int EndLineCell, RasDataType DstType, string DstURL ) | Int32 成功 / 失败 1/0 | 波段合成 | SrcDataList ：输入数据列表 BandList ：合成波段列表 StartLine ：开始行 StartLineCell ：开始列 EndLine ：结束行 EndLineCell ：结束列 DstType ：输出数据类型 DstURL ：输出数据 URL |
| static RsImgBandsSplit( RasterDataSet SrcData, List<int> BandList, List<string> DstURLList, Rect Range, bool bGeo ) | Int32 成功 / 失败 1/0 | 波段分解 | SrcData ：输入数据 BandList ：分解波段列表 DstURLList ：输出数据 URL Range ：处理范围 ( 空表示处理整幅影像 ) bGeo ： true-Range 为地理范围， false-Range 为图像范围 |
| static RsImgColorCombine( List< RasterDataSet > SrcDataList, List<int> BandList, RasColorCombineType CombineType, int StartLine, int StartLineCell, int EndLine, int EndLineCell, string DstURL ) | Int32 成功 / 失败 1/0 | 色彩合成 | SrcDataList ：输入数据列表 ( 列表大小为 3) BandList ：分解波段列表 ( 列表大小为 3) CombineType ：色彩合成类型 StartLine ：开始行 StartLineCell ：开始列 EndLine ：结束行 EndLineCell ：结束列 DstURL ：结果影像 URL |
| static RsImgColorSplit( RasterDataSet SrcData, List<int> BandList, RasColorSlipType SlipType, int StartLine, int StartLineCell, int EndLine, int EndLineCell, List<string> DstURLList ) | Int32 成功 / 失败 1/0 | 色彩分解 | SrcData ：输入数据 BandList ：分解波段列表 ( 列表大小为 3) SlipType ：色彩分解类型 StartLine ：开始行 StartLineCell ：开始列 EndLine ：结束行 EndLineCell ：结束列 DstURLList ：结果列表 ( 列表大小为 3) |
| static RsImgColorTransform( RasterDataSet SrcData, List<int> BandList, RasColorTransType ColorTransType, int StartLine, int StartLineCell, int EndLine, int EndLineCell, string DstURL ) | Int32 成功 / 失败 1/0 | 色彩转换 | SrcData ：输入数据 BandList ：转换波段列表 ( 列表大小为 3) ColorTransType ：色彩转换类型 StartLine ：开始行 StartLineCell ：开始列 EndLine ：结束行 EndLineCell ：结束列 DstURL ：结果影像 URL |
| static RsImgComponentInverseTransform( RasterDataSet SrcData, List<int> BandList, string SrcMatPath, RasDataType DstType, string DstURL ) | Int32 成功 / 失败 1/0 | 主成分逆变换 | SrcData ：输入数据 BandList ：波段列表 SrcMatPath ：矩阵路径 DstType ：输出影像类型 DstURL ：结果影像 URL |
| static RsImgComponentTransform( RasterDataSet SrcData, List<int> BandList, int HopeNums, int StartLine, int StartLineCell, int EndLine, int EndLineCell, RasDataType DstType, string DstURL, string DstMatPath ) | Int32 成功 / 失败 1/0 | 主成分变换 | SrcData ：输入数据 BandList ：波段列表 HopeNums ：期望成分 ( 要小于 BandList.Count) StartLine ：开始行 StartLineCell ：开始列 EndLine ：结束行 EndLineCell ：结束列 DstType ：输出影像类型 DstURL ：结果影像 URL DstMatPath ：输出矩阵文件 |
| static RsImgWaveletInverseTransform( RasterDataSet SrcData, string DstURL ) | Int32 成功 / 失败 1/0 | 小波逆变换 | SrcData ：输入数据 DstURL ：结果影像 URL |
| static RsImgWaveletTransform( RasterDataSet SrcData, int SplitLevels, string DstURL ) | Int32 成功 / 失败 1/0 | 小波变换 | SrcData ：输入数据 SplitLevels ：分解层数 DstURL ：结果影像 URL |

## RasImgEnhance类

- Kind: `class`
- API name: `RasImgEnhance`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasImgEnhance%E7%B1%BB.htm
- Content checksum: `2558124814fe444270b16e3dfb765abbe0a11d2afce3b8175c25e1c35b7867c0`

## RasImgEnhance 类

影像增强

构造函数： public RasImgEnhance(RasterDataSet hRsDataSet);

| 参数 | 描述 |
| --- | --- |
| hRsDataSet | 栅格数据集 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RsDecorelationStrech( string DstURL ) | Int32 成功 / 失败 1/0 | 去相关拉伸 | DstURL ：输出结果影像 URL |
| RsImgBadLineWipeOff( string DstURL, int[] BadLineNoArray, int[] BadLineNumsArray, bool RowType, int ByAvgVal ) | Int32 成功 / 失败 1/0 | 坏线去除 | DstURL ：输出 URL BadLineNoArray ：每条坏线起始行或列号 BadLineNumsArray ：每条坏线的行或列数目 RowType ：坏线类型： 0- 行坏线， 1- 列坏线 ByAvgVal ：替换值类型。 0/1/2-- 平均值 / 上侧行或左侧列 / 下侧行或右侧列值替换 |
| RsImgBadStripeWipeOff( string DstURL, bool BadStripeType, sbyte SmoothType, int SampleTimes, int SampleSpace ) | Int32 成功 / 失败 1/0 | 条带去除 | DstURL ：输出 URL BadStripeType ：条带类型： false- 行， true- 列 SmoothType ： 0- 多项式 /1- 平方 /2- 三角 /3- 指数 /4- 高斯 SampleTimes ：采样次数 SampleSpace ：采样间隔 |
| RsImgCloudWipeOff( string DstURL, double Radius, double ReflectGain, double LightGain ) | Int32 成功 / 失败 1/0 | 薄云去除 | DstURL ：输出 URL Radius ：截止频率 ReflectGain ：反射频率 LightGain ：照明频率 |
| RsImgHazeReductionWipeOff( string DstURL, sbyte HazeType ) | Int32 成功 / 失败 1/0 | 雾霾去除 | DstURL ：输出 URL HazeType ：雾霾类型： 0- 严重雾霾， 1- 轻度雾霾 |
| RsImgHistogramExtrude( string DstURL, int[] ReferBandArray, RsEnhanceType EnhanceType ) | Int32 成功 / 失败 1/0 | 影像直方图拉伸 ( 色表拉伸 ) | DstURL ：输出栅格 URL ReferBandArray ：处理波段 ( 当为灰度或 RGB 拉伸时 ,ReferBandArray 长度为 3, 全部时 ReferBandArray 为栅格波段个数顺序排列 ) EnhanceType ：增强类型 |
| RsImgHistogramMatch( string DstURL, RasterDataSet ReferRas, int[] ReferBandArray, bool isAllImg ) | Int32 成功 / 失败 1/0 | 影像直方图匹配 | DstURL ：结果影像 URL ReferRas ：参照影像 ReferBandArray ：参照影像中匹配的波段号 isAllImg ： true: 整个影像 false: 重叠区域 |
| RsImgNaturalColorProc( string DstURL, RasDataType DstDataType, int RBandNo, int NIRBandNo, int GBandNo, int nMethod ) | Int32 成功 / 失败 1/0 | 自然色处理 | DstURL ：结果影像 DstDataType ：结果影像数据类型 RBandNo ：源影像的红波段号 NIRBandNo ：源影像的近红外波段号 GBandNo ：源影像的灰度波段号 nMethod ：处理方法 ( 方法 1 ： ( 红＋绿＋近红外 )/3 ；方法 2 ： (3* 绿＋近红外 )/4) |
| RsImgNoiseWipeOff( string DstURL, RasDataType DstDataType, int WinSize, int SigmaWidth, double MinPixNum, int FilterType ) | Int32 成功 / 失败 1/0 | 噪声去除 | DstURL ：输出 URL DstDataType ：输出栅格像元类型 WinSize ：滤波窗口大小 SigmaWidth ： Sigma 宽度 MinPixNum ：最小像元数 FilterType ：最滤波算子类型 :0-Sigma,1-Modified Singma |
| SetHistogramExtrudeParam( double StandardDev, int GrayLeft, int GrayRight, double fX, double fY ) | Int32 成功 / 失败 1/0 | 设置直方图拉伸所需要的参数 | StandardDev ：标准差：在均衡化拉伸时用到 GrayLeft ：拉伸区间的左端点 : 平方 / 平方根 / 线性拉伸用到 GrayRight ：拉伸区间的右端点 : 平方 / 平方根 / 线性拉伸用到 fX ：尾部去除的左端点 : 平方 / 平方根 / 线性拉伸用到 fY ：尾部去除的右端点 : 平方 / 平方根 / 线性拉伸用到 |
| SetParams( int[] BandArray, int Xoffset, int Yoffset, int Xsize, int Ysize ) | Int32 成功 / 失败 : 0/-1 | 设置处理参数 | BandArray ：需处理的波段列表 Xoffset ：处理范围 x 起点 Yoffset ：处理范围 y 起点 Xsize ：处理范围 x 长度 Ysize ：处理范围 y 长度 |
| ShowProgressDlg( bool ShowProgress ) | Int32 成功 / 失败 : 0/-1 | 是否显示进度条 | ShowProgress ：是否显示进度条 |

## RasImgSubset类

- Kind: `class`
- API name: `RasImgSubset`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasImgSubset%E7%B1%BB.htm
- Content checksum: `5a03c14e445230f308453c12f107bab2f02b4db8f3bb872e28aa3fb6ba32930c`

## RasImgSubset 类

影像子集提取

构造函数： public RasImgSubset();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AppendRasClipAoi( double excludeMinVal, double excludeMaxVal, int srchType, bool isMultiEdge ) | Int32 成功 / 失败 1/0 | 边界追踪 ( 只支持一个波段 ) | excludeMinVal ：值域最小值 excludeMaxVal ：值域最大值 srchType ： 0: 角点模式 1: 边界模式 isMultiEdge ： true: 多区 false: 单区 |
| IsAddClipAOI( bool bAddClipAOI ) | 无 | 结果数据是否添加裁剪 AOI | bAddClipAOI ：否添加裁剪 AOI |
| IsIntersected( SFeatureCls RegSfcls ) | bool | 重载 . 判断区是否和当前设置的数据是否相交 | RegSfcls ：区简单要素类 |
| IsIntersected( GeoPolygon Polygon ) | bool | 重载 . 判断区是否和当前设置的数据是否相交 | Polygon ：区 |
| RsClipCatalogByPolygon( GeoPolygon Polygon, sbyte Mode, sbyte OutType, string DstRasURL ) | Int32 成功 / 失败 1/0 | 影像库裁剪 , 到影像数据集 ( 多边形裁剪 ) | Polygon ：裁剪多边形坐标 ( 多圈 ) Mode ：边界保留方式 (1/2/3, 保留图形点 / 中心点 / 边界全路径 OutType ： 0- 输出为栅格数据集， 1- 输出为栅格目录 DstRasURL ：裁剪后影像 ( 只支持地理数据库路径 ) |
| RsClipCatalogBySFCls( SFeatureCls RegSFCls, sbyte Mode, sbyte OutType, string DstRasURL ) | Int32 成功 / 失败 1/0 | 影像库裁剪 , 到影像数据集 ( 简单要素类裁剪 ) | RegSFCls ：区简单要素类 Mode ：边界保留方式 (1/2/3, 保留图形点 / 中心点 / 边界全路径 OutType ： 0- 输出为栅格数据集， 1- 输出为栅格目录 DstRasURL ：裁剪后影像 ( 只支持地理数据库路径 ) |
| RsClipImageByAoi( AOIPloygon [] AOIs, byte bMultyClip, byte Mode, string DstRasURL ) | Int32 成功 / 失败 1/0 | 影像裁剪 (AOI 裁剪 ) | AOIs ： AOI bMultyClip ：是否每个裁剪 AOI 输出一幅影像 Mode ：边界保留方式 (1/2/3, 保留图形点 / 中心点 / 边界全路径 ) DstRasURL ：裁剪后影像 |
| RsClipImageByPolygon( GeoPolygon Polygon, byte Mode, string DstRasURL ) | Int32 成功 / 失败 1/0 | 影像裁剪 ( 单区裁剪 ) | Polygon ：裁剪范围 Mode ：边界保留方式 (1/2/3, 保留图形点 / 中心点 / 边界全路径 ) DstRasURL ：裁剪后影像 |
| RsClipImageBySFCls( SFeatureCls RegSFCls, byte bMultyClip, sbyte Mode, string DstRasURL ) | Int32 成功 / 失败 1/0 | 影像裁剪 ( 简单要素类裁剪 ) | RegSFCls ：区简单要素类 bMultyClip ：是否每个区输出一幅影像 Mode ：边界保留方式 (1/2/else, 保留图形点 / 中心点 / 边界全路径 ) DstRasURL ：裁剪后影像 |
| RsImgMaskByAoi( string strAoiFile, sbyte AoiType, bool bMaskInAoi, RasDataType DstDaTaType, string DstURL ) | Int32 成功 / 失败 1/0 | 用 AOI 掩膜影像 | strAoiFile ： AOI 文件路径 AoiType ： AOI 类型 :0001 即 1- 用于选择区域的 AOI ， 0010 即 2- 用于裁减区区域的 AOI; 可以两种都选 :0011 即 3 bMaskInAoi ：掩膜范围： true/false-- 把 AOI 内 /AOI 外 掩掉 DstDaTaType ：结果影像类型 DstURL ：结果影像 URL |
| RsImgMaskByImg( RasterDataSet MaskRsDataSet, double[] MaskValArray, bool bSrcImgRc, bool bSrcImgRes, RasDataType DstDaTaType, string DstURL ) | Int32 成功 / 失败 1/0 | 用掩膜影像掩膜源影像 ( 掩膜影像为 8 位无符号类型，一般为分类影像 ) | MaskRsDataSet ：掩膜影像 MaskValArray ：掩膜值 bSrcImgRc ： true/false: 原影像范围 / 相交范围 bSrcImgRes ： true/false: 原影像分辨率 / 最高分辨率 DstDaTaType ：结果影像类型 DstURL ：结果影像 URL |
| RsImgMaskByScls( SFeatureCls MaskScls, string strVecExp, bool bMaskInScls, RasDataType DstDaTaType, string DstURL ) | Int32 成功 / 失败 1/0 | 用简单要素类掩膜影像 | MaskScls ：掩膜矢量 strVecExp ：矢量选择表达式 bMaskInScls ：掩膜范围： true/false-- 把要素类内 / 要素类外 掩掉 DstDaTaType ：结果影像类型 DstURL ：结果影像 URL |
| RsImgMaskByValue( double[] MaskValArray, double dEsp, RasDataType DstDaTaType, string DstURL ) | Int32 成功 / 失败 1/0 | 用值掩膜影像 | MaskValArray ：掩膜值 dEsp ：掩膜误差范围 ( 区间 [MaskValArray[n]-dEsp,MaskValArray[n]+dEsp] 中的值都被掩膜成 0) DstDaTaType ：结果影像类型 DstURL ：结果影像 URL 结果影像 URL |
| SetClipType( sbyte Type ) | 无 | 设置裁剪类型 (0- 内裁 ,1- 外裁 ) | Type |
| SetData( RasterCatalog srcData ) | 无 | 重载 . 设置栅格目录 | srcData ：输入数据 |
| SetData( RasterDataSet SrcData, int[] SelBands ) | 无 | 重载 . 设置影像处理波段 | SrcData ：输入数据 SelBands ：处理波段列表 |
| SetDstNoDataValue( double dDstNoDataValue ) | 无 | 设置输出数据无效值 ( 只对裁剪有效 ) | dDstNoDataValue ：输出数据无效值 |

## RasInterpolationEx类

- Kind: `class`
- API name: `RasInterpolationEx`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasInterpolationEx%E7%B1%BB.htm
- Content checksum: `2c2454dd99e3fd30cb8046035094b71ccf30f755f8fbba8a65e7aac4e47ccef1`

## RasInterpolationEx 类

插值分析 - 离散数据网格化多线程导出接口

构造函数： public RasInterpolationEx();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DistInsOptions | DistInsStrcT_Stru | 可读写，设置 / 获取距离反比加权参数 |
| IndexStep | double | 可读写，设置 / 获取索引步长，在单点插值时使用 |
| InterpMethod | RasMeshingMethod | 可读写，设置 / 获取插值类型 |
| KringOptions | KringParmStrcT_Stru | 可读写，设置 / 获取泛克里金插值方法 |
| MulBSPlineOptions | MBSplineParamStrcT_Stru | 可读写，设置 / 获取多层 B 样条参数 |
| repDotProc | short | 可读写，设置 / 获取处理重复点的方式 |
| SearchOptions | SearchDatStrcT_Stru | 可读写，设置 / 获取离散数据搜索结构 |
| Tolerance | double | 可读写，设置 / 获取容差值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| InitialData( SFeatureCls Sfcls, string pszXAttName, string pszYAttName, string pszZAttName ) | Int32 成功 / 失败 : 1/0 | 重载 使用简单那要素类初始化离散点信息 | Sfcls: 输入简单那要素类数据 pszXAttName: 可为 "x" 以及简单要素类属性字段 pszYAttName: 可为 "y" 以及简单要素类属性字段 pszZAttName: 可为 "z" 以及简单要素类属性字段 |
| InitialData( string TextFile, int Xcol, int Ycol, int Zcol ) | Int32 成功 / 失败 : 1/0 | 重载 使用文本数据初始化离散点信息 | TextFile: 文本数据源 Xcol: x 值对应的列 Ycol: y 值对应的列 Zcol: z 值对应的列 |
| InitialData( List< Dot3D > dots ) | Int32 成功 / 失败 : 1/0 | 重载 使用点集初始化处理的离散点信息 | dots: 离散点数据 |
| Interplate( DemInfoStrcT_Stru demInfo, string DstRasterURL, LogEventReceiver pCallBack ) | Int32 成功 / 失败 : 1/0 | 重载 离散数据网格化 - 插值到栅格 | demInfo: 网格高程数据信息结构 DstRasterURL: 输出栅格数据集 URL |
| Interplate( DemInfoStrcT_Stru demInfo, ref List<double> tZptr, LogEventReceiver pCallBack ) | Int32 成功 / 失败 : 1/0 | 重载 离散数据网格化 - 插值到内存 | demInfo: 网格高程数据信息结构 tZptr: 输出内存数据 |
| Interplate( List< Dot > ptDots, ref List<double> tzPtr, LogEventReceiver pCallBack ) | Int32 成功 / 失败 : 1/0 | 重载 离散数据网格化 - 单点插值 | ptDots: 输入处理点数据 tzPtr: 输出单点插值结果 |

## RasInterpolation类

- Kind: `class`
- API name: `RasInterpolation`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasInterpolation%E7%B1%BB.htm
- Content checksum: `c885e46718cf995ff407af607bf579debade3ed7ee5948f24e7352707d00526f`

## RasInterpolation 类

插值分析

构造函数： public RasInterpolation();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Dots3d | Dots3D | 可读写，离散多点 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddDots( List< Dot3D > Dots ) | 无 | 添加离散点 | Dots ：离散点 |
| ClearDots () | 无 | 清楚离散点 | 无 |
| GetDefaultParam( DemInfoStrcT_Stru DemInfo, SearchDatStrcT_Stru SearchParam, DistInsStrcT_Stru DistParam, KringParmStrcT_Stru KringParam, MBSplineParamStrcT_Stru MBSplineParam ) | Int32 成功 / 失败 1/0 | 获取默认的网格化信息 获取默认的网格化信息 | DemInfo ：高程参数 ( 给空表示不传出参数 ) 高程参数（给空表示不传出参数） SearchParam ：搜索参数 ( 给空表示不传出参数 ) 搜索参数（给空表示不传出参数） DistParam ：距离幂反比插值参数 ( 给空表示不传出参数 ) 距离幂反比插值参数（给空表示不传出参数） KringParam ：克立金插值参数 ( 给空表示不传出参数 ) 克立金插值参数（给空表示不传出参数） MBSplineParam ：多层 B-Spline 插值参数 ( 给空表示不传出参数 ) 多层 B-Spline 插值参数（给空表示不传出参数） |
| static GetDiscreteData ( string TextFile, int Xcol, int Ycol, int Zcol ) | List< Dot3D > 成功 / 失败 : 多点 /null | 重载 . 获取离散点信息 | TextFile ：文本数据源 Xcol ： x 值对应的列 Ycol ： y 值对应的列 Zcol ： z 值对应的列 |
| static GetDiscreteData( SFeatureCls Sfcls, string FieldNameX, string FieldNameY, string FieldNameZ ) | List< Dot3D > 成功 / 失败 : 点集 /null | 重载 . 获取离散点信息 | Sfcls ：点、线简单要素类 FieldNameX ：可为 "x" 以及简单要素类属性字段 FieldNameY ：可为 "y" 以及简单要素类属性字段 FieldNameZ ：可为 "z" 以及简单要素类属性字段 |
| static GetDiscreteDataEx( string textFile, int xCol, int yCol, int zCol ) | Dots3D 成功 / 失败 : 多点 / 多点个数为 0 | 重载 获取离散多点信息 | textFile: 文本数据源 xCol: x 值对应的列 yCol: y 值对应的列 zCol: z 值对应的列 |
| static GetDiscreteDataEx( SFeatureCls sfCls, string fieldNameX, string fieldNameY, string fieldNameZ ) | Dots3D 成功 / 失败 : 多点 / 多点个数为 0 | 重载 获取离散多点信息 | sfCls: 点、线简单要素类 fieldNameX: 可为 "x" 以及简单要素类属性字段 fieldNameY: 可为 "y" 以及简单要素类属性字段 fieldNameZ: 可为 "z" 以及简单要素类属性字段 |
| RsDistInsMeshingProc ( string DstRasterURL, DemInfoStrcT_Stru DemInfo, SearchDatStrcT_Stru SearchParam, DistInsStrcT_Stru DistParam ) | Int32 成功 / 失败 1/0 | 离散数据网格化 - 距离幂函数反比加权网格化 | DstRasterURL ：输出栅格数据集 URL DemInfo ：网格高程数据信息结构 SearchParam ：离散数据搜索结构 DistParam ：离散点距离幂反比结构 |
| RsDistInsMQSMeshingProc( string DstRasterURL, DemInfoStrcT_Stru DemInfo, SearchDatStrcT_Stru SearchParam ) | Int32 成功 / 失败 1/0 | 离散数据网格化 - 距离幂函数反比加权网格化 | DstRasterURL ：输出栅格数据集 URL DemInfo ：网格高程数据信息结构 SearchParam ：离散数据搜索结构 |
| RsKringMeshingProc( string DstRasterURL, DemInfoStrcT_Stru DemInfo, SearchDatStrcT_Stru SearchParam, KringParmStrcT_Stru KringParam ) | Int32 成功 / 失败 1/0 | 离散数据网格化 -Kring 泛克立格法网格化 | DstRasterURL ：输出栅格数据集 URL DemInfo ：网格高程数据信息结构 SearchParam ：离散数据搜索结构 KringParam ：克立金插值模型参数结构 |
| RsMbMdDisMeshingProc( string DstRasterURL, DemInfoStrcT_Stru DemInfo, SearchDatStrcT_Stru SearchParam ) | Int32 成功 / 失败 1/0 | 离散数据网格化 - 稠密数据高斯距离权法网格化 | DstRasterURL ：输出栅格数据集 URL DemInfo ：网格高程数据信息结构 SearchParam ：离散数据搜索结构 |
| RsMbMidMeshingProc( string DstRasterURL, DemInfoStrcT_Stru DemInfo ) | Int32 成功 / 失败 1/0 | 离散数据网格化 - 稠密数据中值选取法网格化 | DstRasterURL ：输出栅格数据集 URL DemInfo ：网格高程数据信息结构 |
| RsMulBSPlineMeshingProc ( string DstRasterURL, DemInfoStrcT_Stru DemInfo, MBSplineParamStrcT_Stru MBSplineParam ) | Int32 成功 / 失败 1/0 | 离散数据网格化 - 多层 B 样条法网格化 | DstRasterURL ：输出栅格数据集 URL DemInfo ：网格高程数据信息结构 MBSplineParam ：离散数据搜索结构 |
| ShowProgressBar( bool showProgressBar ) | 无 | 进度条 | showProgressBar ：是否显示进度条 |

### 示例

#### ClearDots 方法示例

| C# |
| --- |
| //x 坐标 double x =Convert.ToDouble( this .jumpx.Text); //y 坐标 double y = Convert.ToDouble( this .jumpy.Text); //z 坐标 double z = Convert.ToDouble( this .jumpz.Text); // 目标点的方位角 double tarHead = Convert.ToDouble( this .jumpTarHead.Text); // 视点距离 double dist = Convert.ToDouble( this .jumpDist.Text); // 目标点的高度角 double tarTilt = Convert.ToDouble( this .jumpTarTilt.Text); if ( this .sc!= null ){ // 实现跳转 this .sc.Jump(x,y,z,tarHead,dist,tarHead); } |

#### GetDiscreteData(String,Int32,Int32,Int32) 方法示例

| C# |
| --- |
| using MapGIS.RasAnalysis; // 定义离散点列表 List<Dot3D> dotList = new List<Dot3D>(); // 获取离散点信息 dotList = RasInterpolation.GetDiscreteData( @"F:\pointAdd.txt" , 1, 2, 3); if (dotList!= null ) { MessageBox.Show( " 成功获取离散点信息 " ); } else { MessageBox.Show( " 没有获取离散点信息 " ); } |

备注

注 : 文本中 x,y,z 值用英文逗号隔开。

#### RsDistInsMeshingProc 方法示例

| C# |
| --- |
| using MapGIS.RasAnalysis; using MapGIS.GeoDataBase.GeoRaster; using MapGIS.RasCommonObj; using MapGIS.GeoDataBase; // 插值分析对象 RasInterpolation rasInter = new RasInterpolation(); // 打开目的简单要素类 SFeatureCls sfcls = new SFeatureCls(); sfcls.Open( @"GDBP://MapGisLocal/ 示例数据 /ds/ 世界地图 /sfcls/ 首都 " ); // 获取三维点集 List<Dot3D> dots = RasInterpolation.GetDiscreteData(sfcls, "X" , "Y" , "Z" ); // 将三维点集添加到插值分析对象中 rasInter.AddDots(dots); // 设置网格高程数据信息结构 DemInfoStrcT_Stru DemInfo = new DemInfoStrcT_Stru(); DemInfo.nx = 500; // 列数 DemInfo.ny = 500; // 行数 DemInfo.xmax = 200; //x 最大值 DemInfo.xmin = 0; //x 最小值 DemInfo.ymax = 100; //y 最大值 DemInfo.ymin = 0; //y 最小值 // 设置离散数据搜索结构对象 SearchDatStrcT_Stru SearchParam = new SearchDatStrcT_Stru(); SearchParam.fRadius = 100; // 最大搜索圆半径 SearchParam.nDotPerSec = 24; // 每扇区使用的最多点数 SearchParam.nMaxNullSec = 1; // 最多允许的空扇区 ( 无效扇区 ) 数 SearchParam.nMinAllDot = 5; // 允许最少使用的总点数 ( 少于设定点数该点无效 ) SearchParam.nSeekWay = 2; // 搜索方式 (1\2\3\4--> 所有点 \K- 临近 \ 四方向 \ 八方向 ) // 离散数据搜索结构 DistInsStrcT_Stru DistParam = new DistInsStrcT_Stru(); DistParam.fAngl = 0; // 数据几何各向异性之长轴与 X 轴向夹角 (360 度制、度为单位 )(0) DistParam.fRatio = 1; // 数据几何各向异性之长短轴比率 (1) DistParam.fSmooth = 0; // 距离幂反比插值时的光滑参数 ( 缺省为 0) DistParam.nPower = 2; // 距离幂次数 ( 缺省为 2) // 幂函数反比加权法 int rtn = rasInter.RsDistInsMeshingProc( @"gdbp://MapGisLocal/ 示例数据 /ras/DisplineDS" ,DemInfo, SearchParam, DistParam); if (rtn > 0) MessageBox.Show( " 分析成功 " ); else MessageBox.Show( " 分析失败 " ); return ; |

#### RsMulBSPlineMeshingProc 方法示例

| C# |
| --- |
| using MapGIS.RasAnalysis; using MapGIS.GeoDataBase.GeoRaster; using MapGIS.RasCommonObj; using MapGIS.GeoDataBase; // 插值分析对象 RasInterpolation rasInter = new RasInterpolation(); // 打开目的简单要素类 SFeatureCls sfcls = new SFeatureCls(); sfcls.Open( @"GDBP://MapGisLocal/ 示例数据 /ds/ 世界地图 /sfcls/ 首都 " ); // 获取三维点集 List<Dot3D> dots = RasInterpolation.GetDiscreteData(sfcls, "X" , "Y" , "Z" ); // 将三维点集添加到插值分析对象中 rasInter.AddDots(dots); // 设置网格高程数据信息结构 DemInfoStrcT_Stru DemInfo = new DemInfoStrcT_Stru(); DemInfo.nx = 500; DemInfo.ny = 500; DemInfo.xmax = 200; DemInfo.xmin = 0; DemInfo.ymax = 100; DemInfo.ymin = 0; // 设置多层 B-Spline 控制参数结构 MBSplineParamStrcT_Stru mbSpline = new MBSplineParamStrcT_Stru(); mbSpline.nLayerNum = 5; mbSpline.nXCtrlNum = 8; mbSpline.nYCtrlNum = 8; mbSpline.bIsCalInValidCtrlPnt = false ; // 多层 B 样条法 int rtn = rasInter.RsMulBSPlineMeshingProc( @"gdbp://MapGisLocal/ 示例数据 /ras/MBSplineDS" , DemInfo, mbSpline); if (rtn > 0) MessageBox.Show( " 分析成功 " ); else MessageBox.Show( " 分析失败 " ); return ; |

## RasMosaic类

- Kind: `class`
- API name: `RasMosaic`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasMosaic%E7%B1%BB.htm
- Content checksum: `3abc8c1ad38af4b0b3f64d8fe7e81b8e7159128833c9d4ed3d5289bfce888797`

## RasMosaic 类

影像镶嵌

构造函数： public RasMosaic();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddImgs( RasterDataSet [] ImgArray ) | Int32 成功 / 失败 1/0 | 添加多个影像 | ImgArray ：要添加的影像列表 |
| AddOneImg( RasterDataSet RasImg ) | Int32 成功 / 失败 1/0 | 添加一个影像 | RasImg ：要添加的影像 |
| ClearCutLine( int pos, Dot FirstPoint, Dot LastPoint ) | Int32 成功 / 失败 1/0 | 清除一条接缝线 | pos ：影像序号 FirstPoint ：要清除的接缝线首点 LastPoint ：要清除的接缝线尾点 |
| ClearCutLines( int pos ) | Int32 成功 / 失败 1/0 | 清除所有接缝线 | pos ：影像序号 |
| ColorCor( int pos, string RasImgURL, bool bAllImg ) | Int32 成功 / 失败 1/0 | 色调均衡 | pos ：影像序号 RasImgURL ：参照色调影像 URL bAllImg ： false- 相交区色调均衡， true- 整幅影像色调均衡 |
| DeleteAllImgs() | Int32 成功 / 失败 1/0 | 清空镶嵌影像列表 | 无 |
| DeleteOneImg( int pos ) | Int32 成功 / 失败 1/0 | 删除一个影像 | pos ：要删除的影像序号 |
| GetCorssPolygons( int pos, out GeoPolygons CrossPolygon ) | Int32 成功 / 失败 1/0 | 得到影像相交区域 | pos ：影像序号 CrossPolygon ：相交区域多多边形 |
| GetCrossPoints( int pos, int polygonID, Dot dot1, Dot dot2 ) | Int32 成功 / 失败 1/0 | 影像相交区域的相交点 | pos ：影像序号 polygonID ：当前选择的相交区多边形中区 ID dot1 ：第一个相交点 dot2 ：第二个相交点 |
| GetCutLines( int pos, out GeoLines CutLine ) | Int32 成功 / 失败 1/0 | 得到接缝线 | pos ：影像序号 CutLine ：接缝线 |
| GetImg( int pos, out RasterDataSet RasImg ) | Int32 成功 / 失败 1/0 | 获得影像 | pos ：影像序号 RasImg ：影像 |
| GetImgBoundary( int pos, out GeoPolygon BoundPolygon ) | Int32 成功 / 失败 1/0 | 得到影像边界 | pos ：影像序号 BoundPolygon ：边界 |
| GetImgsCount( ref int ImgNums ) | Int32 成功 / 失败 1/0 | 得到镶嵌的影像数目 | ImgNums ：镶嵌的影像数目 |
| GetMosaicMethod( int pos, ref RasMosaicMethod MosaicMehhod ) | Int32 成功 / 失败 1/0 | 得到镶嵌方法 | pos ：影像序号 MosaicMehhod ：镶嵌方法 |
| HasColorCor( int pos, ref bool bCor ) | Int32 成功 / 失败 1/0 | 是否色调均衡 | pos ：影像序号 bCor ：是否已经设置了色调均衡 |
| InsertOneImg( int pos, RasterDataSet RasImg ) | Int32 成功 / 失败 1/0 | 插入一个影像 | pos ：插入序号 RasImg ：要插入的影像 |
| Load( string prjfileName ) | Int32 成功 / 失败 1/0 | 影像镶嵌功能保存的 .prj 文件 | prjfileName |
| Mosaic( string DstURL, RasDataType DstDataType, double XSize, double YSize, double dDstNullValue, bool bSetNullValue ) | Int32 成功 / 失败 1/0 | 镶嵌 | DstURL ：输出镶嵌结果影像 URL DstDataType ：结果影像类型 XSize ：结果影像 x 方向分辨率 YSize ：结果影像 y 方向分辨率 dDstNullValue ：用户设定的结果影像无效值 bSetNullValue ：是否设置结果影像无效值 |
| MoveDownImg( int pos ) | Int32 成功 / 失败 1/0 | 将影像向下移动一个位置 | pos ：移动影像序号 |
| MoveImgToBottom( int pos ) | Int32 成功 / 失败 1/0 | 将影像置底 | pos ：移动影像序号 |
| MoveImgToTop( int pos ) | Int32 成功 / 失败 1/0 | 将影像置顶 | pos ：移动影像序号 |
| MoveUpImg( int pos ) | Int32 成功 / 失败 1/0 | 将影像向上移动一个位置 | pos ：移动影像序号 |
| ReleaseMosaic() | Int32 成功 / 失败 1/0 | 释放 | 无 |
| Save( string prjfileName ) | Int32 成功 / 失败 1/0 | 保存工程 | prjfileName |
| SetCutLine( int pos, GeoVarLine CutLine ) | Int32 成功 / 失败 1/0 | 设置一条接缝线 | pos ：影像序号 CutLine ：接缝线 |
| SetCutLines( int pos, GeoLines CutLines ) | Int32 成功 / 失败 1/0 | 设置接缝线 | pos ：影像序号 CutLines ：接缝线 |
| SetMosaicMethod( int pos, RasMosaicMethod MosaicMehhod ) | Int32 成功 / 失败 1/0 | 设置镶嵌方法 | pos ：影像序号 MosaicMehhod ：镶嵌方法 |
| SetMosaicPolygon( GeoPolygon BoundPolygon ) | Int32 成功 / 失败 1/0 | 设置镶嵌结果范围 | BoundPolygon ：镶嵌结果范围 |

## RasOIFInfo类

- Kind: `class`
- API name: `RasOIFInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasOIFInfo%E7%B1%BB.htm
- Content checksum: `7289a1d4fd7c02f081c0d3703bfe143be6fc686d1987576199c6858634a2c857`

## RasOIFInfo 类

最佳组合因子

构造函数： public RasOIFInfo();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| dOIF | double |  |
| lBand1 | int | 波段 R 值 |
| lBand2 | int | 波段 G 值 |
| lBand3 | int | 波段 B 值 |

## RasReproject类

- Kind: `class`
- API name: `RasReproject`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasReproject%E7%B1%BB.htm
- Content checksum: `06fca2dc8727be3e2474c47c5296b2fb6f6d529a0a97b74c2fd3290616b2e2a0`

## RasReproject 类

投影变换

构造函数： public RasReproject(RasterDataSet hRsDataSet,SRefData SrcPrjRef);

| 参数 | 描述 |
| --- | --- |
| hRsDataSet | 栅格数据集 |
| SrcPrjRef | 空间参考系对象 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RsPrecisePntProject( string DstURL, SRefData pDstPrjRef, ElpTransParam ElpParam, sbyte chResmpType, double dDstResX, double dDstResY ) | Int32 成功 / 失败 1/0 | 单点精确投影变换 | DstURL: 结果文件 ( 像元类型不变 ) pDstPrjRef: 目的参照系 ElpParam: 投影参数 chResmpType: 重采样方式 dDstResX: 结果影像 X 分辨率 dDstResY: 结果影像 Y 分辨率 |
| RsProjectByPnt( string DstURL, SRefData pDstPrjRef, ElpTransParam ElpParam, sbyte chResmpType, double dDstResX, double dDstResY ) | Int32 成功 / 失败 1/0 | 逐点投影变换 | DstURL ：结果文件 ( 像元类型不变 ) pDstPrjRef ：目的参照系 ElpParam ：投影参数 chResmpType ：重采样方式 dDstResX ：结果影像 X 分辨率 dDstResY ：结果影像 Y 分辨率 |
| RsQuickProject ( string DstURL, SRefData pDstPrjRef, ElpTransParam ElpParam, sbyte chResmpType, double dDstResX, double dDstResY ) | Int32 成功 / 失败 1/0 | 逐块投影变换 ( 快速 ) | DstURL ：结果文件 ( 像元类型不变 ) pDstPrjRef ：目的参照系 ElpParam ：投影参数 chResmpType ：重采样方式 dDstResX ：结果影像 X 分辨率 dDstResY ：结果影像 Y 分辨率 |

### 示例

#### RsQuickProject 方法示例

| C# |
| --- |
| using MapGIS.GeoObjects.SpatialRef; using MapGIS.GeoDataBase.GeoRaster; using MapGIS.RasAnalysis; RasterDataSet rasDataSet = new RasterDataSet(); bool rtn = rasDataSet.Open( "gdbp://MapGisLocal/TestDB/ras/china 西安 80" , RasAccessType.RasAccessType_ReadOnly); if (rtn) { // 获取源影像投影 SRefData srefda = rasDataSet.GetProj(); RasterDataSet rasDataSet1 = new RasterDataSet(); bool t=rasDataSet1.Open( "gdbp://MapGisLocal/TestDB/ras/chinaWGS84" , RasAccessType.RasAccessType_ReadOnly); if (!t) return ; // 设置目的参考系 SRefData desSRS = rasDataSet1.GetProj(); ElpTransParam param = null ; // 投影变换 RasReproject rasproject = new RasReproject(rasDataSet, srefda); // 执行转换 int i = rasproject.RsQuickProject( "gdbp://MapGisLocal/TestDB/ras/china 投影转换结果 2" , desSRS, param, 1, 0, 0); rasDataSet1.Close(); } rasDataSet.Close(); |

## RasResample类

- Kind: `class`
- API name: `RasResample`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasResample%E7%B1%BB.htm
- Content checksum: `e5fc7b7833e995db991d5ae1da657306c750f96015b90e89c2cc2b45938bf7fc`

## RasResample 类

重采样

构造函数： public RasResample();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| ReSampleLayer( RasterDataSet hRsDataSet, RasResampleType lInterpolate, double dXScale, double dYScale, double dXOff, double dYOff, RasDataType eRsDataType, string DstURL ) | Int32 成功 / 失败 1/0 | 重采样 | hRsDataSet ：源栅格数据集 lInterpolate ：重采样方式： 0 最邻近， 1 双线性 2 双线性 dXScale ： X 方向网格分辨率 dYScale ： Y 方向网格分辨率 dXOff ： X 方向起点坐标 dYOff ： Y 方向起点坐标 eRsDataType DstURL ：输出栅格数据集 url |
| RotateLayer( RasterDataSet hRsDataSet, RasResampleType lInterpolate, double dRotateAngle, double dXRotateCenter, double dYRotateCenter, string DstURL ) | Int32 成功 / 失败 1/0 | 影像旋转 | hRsDataSet ：源栅格数据集 lInterpolate ：重采样方式： 0 最邻近， 1 双线性 2 双线性 dRotateAngle ：旋转角度 ( 单位度 ) ，备注输入角度为正值时逆时针旋转，负值时为顺时针 dXRotateCenter ：旋转中心点 X 坐标 ( 地理坐标 ) dYRotateCenter ：旋转中心点 Y 坐标 ( 地理坐标 ) DstURL ：输出栅格数据集 url |

## RasSurfaceAnalysis类

- Kind: `class`
- API name: `RasSurfaceAnalysis`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasSurfaceAnalysis%E7%B1%BB.htm
- Content checksum: `397610a69b489e0e7aa97c62fb1bba1c81850c7c5294c17901a794aac3144f91`

## RasSurfaceAnalysis 类

表面分析

构造函数： public RasSurfaceAnalysis();

构造函数： public RasSurfaceAnalysis(RasterDataSet Data,int nBandNo);

| 参数 | 描述 |
| --- | --- |
| Data | 栅格数据集 |
| nBandNo | 波段号 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RsCalHollowOrRidge( string DstURL, int RectWidth, int RectHeight, double dSoa, int IsHollow ) | Int32 成功 / 失败 1/0 | 地形特征提取 | DstURL ：输出数据 URL RectWidth ：统计窗口的宽度 RectHeight ：统计窗口的高度 dSoa ：坡向变率的阈值，初始化可以为 70 IsHollow ：提取山谷或者山脊 ,IsHollow=1: 山谷 ;IsHollow=0: 山脊 |
| RsCalLinSurfaceLength( Dots PntSet, ref double dHorzLen, ref double dInvaHorzLen, ref double dSlopeLen, ref double dSurfLen ) | Int32 成功 / 失败 1/0 | 表面距离计算 | PntSet ：输入线的点集 dHorzLen ：输入线的水平距离 dInvaHorzLen ：输入线在无效 / 空白区的距离 dSlopeLen ：输入线的斜坡距离 dSurfLen ：输入线的表面距离 |
| RsCalPntTerrainFacter( Dot Pnt, ref double zValue, ref double Slope, ref double Aspect ) | Int32 成功 / 失败 1/0 | 单点坡度 / 坡向 / 计算 ( 在外部打开金字塔 ) | Pnt ：输入点 zValue ： Z 值 Slope ：坡度 Aspect ：坡向 |
| RsCalSurfaceAreaByClassValueLayer( RasterDataSet RsDataSetCls, int nBandIdCls, double dzFactor, bool bIsUpHeight, double dHeight, int nOutWay, out long[] TresList, out double[] SurfaceAreaList, out double[] PlaneAreaList, string pszResName ) | Int32 成功 / 失败 1/0 | 根据分类影像计算表面积和平面面积 | RsDataSetCls ：分类影像 nBandIdCls ：分类影像波段号 dzFactor ：值缩放因子 bIsUpHeight ：计算该指定高度的方式： IsUpHeight = TRUE- 计算平面以上， IsUpHeight = FALSE- 计算平面以下 dHeight ：指定计算的平面高度 nOutWay ：输出计算结果的方式： 0- 输出到数组中， 1- 输出到文本中， 2- 输出到数组和文本中 TresList ：所有区的要素 SurfaceAreaList ：所有区域地表面积指针 PlaneAreaList ：所有区的平面面积 pszResName ：输出的结果文本文件绝对路径名称 |
| RsCalSurfaceAreaByPolygon( GeoPolygon Polygon, double dzFactor, bool bIsUpHeight, double dHeight, ref double dPlaneArea, ref double dSurfaceArea ) | Int32 成功 / 失败 1/0 | 表面积造区计算 | Polygon ：记录输入区的数据点集 dzFactor ：值缩放因子 bIsUpHeight ：计算该指定高度的方式： IsUpHeight = TRUE- 计算平面以上， IsUpHeight = FALSE- 计算平面以下 dHeight ：指定计算的平面高度 dPlaneArea ：所造区域投影面积 dSurfaceArea ：所造区域地表面积 |
| RsCalSurfaceAreaBySFCls( SFeatureCls RegSfcls, double dzFactor, bool IsUpHeight, double dHeight, int nOutWay, out long[] TresList, out double[] SurfaceAreaList, out double[] PlaneAreaList, string pszResName ) | Int32 成功 / 失败 1/0 | 根据所有区批量计算表面面积和平面面积 | RegSfcls ：简单区要素类 dzFactor ：值缩放因子 IsUpHeight ：计算该指定高度的方式 : IsUpHeight = TRUE- 计算平面以上， IsUpHeight = FALSE- 计算平面以下 dHeight ：指定计算的平面高度 nOutWay ：输出计算结果的方式： 0- 输出到数组中， 1- 输出到文本中， 2- 输出到数组和文本中 TresList ：所有区的要素 SurfaceAreaList ：所有区域地表面积指针 PlaneAreaList ：所有区的平面面积 pszResName ：输出的结果文本文件绝对路径名称 |
| RsCalTerrainFacter( string DstURL, sbyte CallType, double ZFactor ) | Int32 成功 / 失败 1/0 | 坡度 / 坡向 / 粗糙度 / 坡度百分比 / 曲率 / 沟脊值 | DstURL ：输出数据 URL CallType ： CallType = 0/1/2/3/4/5, 坡度 / 坡向 / 粗糙度 / 坡度百分比 / 曲率 / 沟脊值 ZFactor ：缩放因子 |
| RsCalVolumeByClassValueLayer( RasterDataSet RsDataSetCls, int nBandIdCls, sbyte chCellMethodNo, double dzFactor, double dCalDensity, double dCalHeight, int nOutWay, out long[] TresList, out CalVolume_Stru [] CalVolStru, string pszResName ) | Int32 成功 / 失败 1/0 | 根据分类影像计算土方量 | RsDataSetCls ：分类数据集句柄 nBandIdCls ：分类数据集波段号 chCellMethodNo ： 0- 双线性插值 ; 1- 三角剖分法 dzFactor ： Z 值放大因子 dCalDensity ：物质密度 dCalHeight ：计算高度 nOutWay ：输出计算结果的方式： 0- 输出到数组中 ;1- 输出到文本中 ;2- 输出到数组和文本中 ; TresList ：结果序列 CalVolStru ：计算土方量结果 pszResName ：输出的结果文本文件绝对路径名称 |
| RsCalVolumeByPolygon( GeoPolygon Polygon, sbyte chCellMethodNo, double dzFactor, double dCalDensity, double dCalHeight, ref CalVolume_Stru CalVolStru, string OutRasURL ) | Int32 成功 / 失败 1/0 | 根据区利用网格法计算对应的土方量 | Polygon ：填挖区域 chCellMethodNo ： 0- 双线性插值 ; 1- 三角剖分法 dzFactor ： Z 值放大因子 dCalDensity ：物质密度 dCalHeight ：计算高度 CalVolStru ：计算土方量结果 OutRasURL ：挖填结果栅格 URL( 无效值 -0; CUT-1; FILL-2; NO CHANGE-3.) |
| RsCalVolumeBySFCls( SFeatureCls RegSfcls, sbyte chCellMethodNo, double dzFactor, double dCalDensity, double dCalHeight, out long[] TresList, out CalVolume_Stru [] CalVolStruArray ) | Int32 成功 / 失败 1/0 | 根据区要素利计算对应的土方量 | RegSfcls ：填挖区域 chCellMethodNo ： 0- 双线性插值 ; 1- 三角剖分法 ; 2- 直接差值法 dzFactor ： Z 值放大因子 dCalDensity ：物质密度 dCalHeight ：计算高度 TresList ： CalVolStruArray ：计算土方量结果 |
| RsCalVolumeBySubLayer( RasterDataSet RsDataSetAfter, int nBandIdAfter, double dzFactor, double dCalDensity, double dCalHeight, ref CalVolume_Stru CalVolStru, string OutRasURL ) | Int32 成功 / 失败 1/0 | 差值法计算土方量 | RsDataSetAfter ：填挖后数据集句柄 nBandIdAfter ：填挖后数据集波段号 dzFactor ： Z 值放大因子 dCalDensity ：物质密度 dCalHeight ：计算高度 CalVolStru ：计算土方量结果 OutRasURL ：挖填结果栅格 URL( 无效值 -0; CUT-1; FILL-2; NO CHANGE-3.) |
| RsGetDefaultSectionParams( Dots PntSet, ref TraceSection_Stru TraceSectionParam ) | Int32 成功 / 失败 1/0 | 获取剖面线默认参数 | PntSet ：输入剖面线的数据点集 TraceSectionParam ：剖面线参数 |
| RsMultiPntVisibility( string OrgFileName, TextFormat_Stru TextFormat, string ResFileName ) | Int32 成功 / 失败 1/0 | 连线可视性分析 - 文本数据 | OrgFileName ：多点通视分析源文件名 TextFormat ：导入的多点通视源文件格式 ResFileName ：通视分析结果文件名 |
| RsSunShade( string DstRasURL, string DstGrayRasURL, string DstColorRasURL, int SunType, double dfHeiAngle, double dfDirAngle, double dxTap, double dyTap ) | Int32 成功 / 失败 1/0 | 规则网日照晕渲图绘制 - 指定网格间距 | DstRasURL ：日照图 URL DstGrayRasURL ：灰度图 URL DstColorRasURL ：彩色图 URL SunType ：日照处理方式 dfHeiAngle ：太阳高度角 dfDirAngle ：太阳方位角 dxTap ：计算时使用的 x 方向间距 dyTap ：计算时使用的 y 方向间距 |
| RsTraceSectionLine( Dots PntSet, TraceSection_Stru TraceSectionParam, SFeatureCls LineScls, SFeatureCls RegScls, SFeatureCls DstLine, AnnotationCls DstAcls ) | Int32 成功 / 失败 1/0 | 追踪剖面线 | PntSet ：记录输入剖面线的数据点集 TraceSectionParam ：剖面线参数 LineScls ：相交线 RegScls ：相交区 DstLine ：输出剖面线 DstAcls ：输出剖面线注记 |
| RsTwoPntVisibility( ViewPnt_Stru ViewPnt, ViewPnt_Stru TargetPnt, Rect AnalyzeRect, ref int bVisibility ) | Int32 成功 / 失败 1/0 | 连线可视性分析 ( 两点通试 )-DYNTACS 算法 | ViewPnt ：通视中观察点 TargetPnt ：目标点相关信息指针 AnalyzeRect ：视域范围 bVisibility ：是否可视 (0- 不可视， 1- 可视， -1- 不在可视范围 ) |
| RsViewRange( string DstRsURL, SFeatureCls DstScls, ViewPnt_Stru [] ViewPntArray, ViewPnt_Stru [] TargetPntArray, ViewLineRectParam_Stru ViewLineParam ) | Int32 成功 / 失败 1/0 | 视线范围分析 | DstRsURL ：输出结果栅格数据 URL DstScls ：输出的观察点或者视点对应的简单要素类 URL( 可以为空 ) ViewPntArray ：视点集合 TargetPntArray ：观察点集合 ViewLineParam ：视锥参数指针 |
| RsVisibleByLOS( string DstRsURL, SFeatureCls DstScls, ViewPnt_Stru [] ViewPntArray ) | Int32 成功 / 失败 1/0 | 全局的视场分析 - 观察点是点序列 | DstRsURL ：分析结果栅格 DstScls ：输出观察点简单点要素类 , 输出是个三维点，空中高度写入到指定的属性字段 AirHeight 中，可以为空 ViewPntArray ：通视中观察点序列 |
| SetData( RasterDataSet Data, int nBandNo ) | 无 | 栅格数据 | Data ：分析用栅格数据 nBandNo ：波段号 |
| ShowProgressBar( bool showProgressBar ) | 无 | 进度条 | showProgressBar ：是否显示进度条 |

## RasTerrainData类

- Kind: `class`
- API name: `RasTerrainData`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasTerrainData%E7%B1%BB.htm
- Content checksum: `8ad204e558017852b515cdfb1ffe6c914161dbc399c01c93485ec1c867cc1864`

## RasTerrainData 类

地形数据

构造函数： public RasTerrainData();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Attach( RasterDataSet RsDataSet, bool bImg ) | Int32 成功 / 失败 1/0 | 附加数据 | RsDataSet ：源影像 bImg ：此数据是否为影像数据 |
| CallOffDynamicProj() | 无 | 取消动态投影 | 无 |
| CloseAllPyLayer() | 无 |  | 无 |
| GetAltitudeData( int nDotNum, ref List< Dot3D > pD_3Dot ) | Int32 成功 / 失败 1/0 | 批量取指定点高程数据 | nDotNum ：点个数 pD_3Dot ：输入 x/y 坐标输出结果 |
| GetBandMinMax( short BandNo, ref double minvalue, ref double maxvalue, bool bImg ) | Int32 成功 / 失败 1/0 | 获取最值 | BandNo ：波段号 minvalue ：最小值 maxvalue ：最大值 bImg ：是否是影像图层， 1/0- 影像 / 地形 |
| GetDemBandNo( ref int RsBandNo ) | Int32 成功 / 失败 1/0 | 获取高程数据波段号 | RsBandNo ：波段号 |
| GetDemDataByRange( Rect pUserRange, int xSample, int ySample, out double[] DemBufList ) | Int32 成功 / 失败 1/0 | 获取高程数据 | pUserRange ：高程数据范围 xSample ：列数 ySample ：行数 DemBufList ：数据值 |
| GetDemInvalidData( ref double dInvalidData ) | Int32 成功 / 失败 1/0 | 获取数据的无效部分为数据本身的无效值 | dInvalidData ：无效值 |
| GetDemRange( ref Rect demRange, bool bDynamicProj ) | Int32 成功 / 失败 1/0 | 获取高程数据范围 | demRange ：高程数据范围 bDynamicProj ：是否是动态投影之后的范围 |
| GetDynamicProjParam( ref SRefData srsInfo, ref bool bDynamicProj ) | Int32 成功 / 失败 1/0 | 获取动态投影参数 | srsInfo ：投影参数 bDynamicProj ：是否动态投影 |
| GetImgBandNo( ref int RsRBandNo, ref int RsGBandNo, ref int RsBBandNo ) | Int32 成功 / 失败 1/0 | 获取影像数据波段号 | RsRBandNo ： r 波段号 RsGBandNo ： g 波段号 RsBBandNo ： b 波段号 |
| GetImgDataByRange( Rect pUserRange, int xSample, int ySample, out sbyte[] ImgBufList ) | Int32 成功 / 失败 1/0 | 获取影像数据 | pUserRange ：影像数据范围 xSample ：列数 ySample ：行数 ImgBufList ：数据值 |
| GetImgRange( ref Rect imgRange, bool bDynamicProj ) | Int32 成功 / 失败 1/0 | 获取高程数据范围 | imgRange ：影像数据范围 bDynamicProj ：是否是动态投影之后的范围 |
| GetMapRange( ref Rect mapRange ) | Int32 成功 / 失败 1/0 | 获取地图范围 | mapRange ：地图范围 |
| Open( string fileNameurl, bool bImg ) | Int32 成功 / 失败 1/0 | 打开地形数据，包括影像数据和高程数据 | fileNameurl ：数据 url ，本地数据为绝对路径， gdb 数据位 gdb 中 url bImg ：此数据是否为影像数据 |
| SetDemBandNo( int RsBandNo ) | Int32 成功 / 失败 1/0 | 设置高程数据波段号 | RsBandNo ：波段号 |
| SetDemInvalidData( double dInvalidData ) | Int32 成功 / 失败 1/0 | 设置无效值，如不设置则获取数据的无效部分为数据本身的无效值 | dInvalidData ：无效值 |
| SetDynamicProjParam( SRefData srsInfo ) | Int32 成功 / 失败 1/0 | 设置动态投影参数 | srsInfo ：投影参数 |
| SetImgBandNo( int RsRBandNo, int RsGBandNo, int RsBBandNo ) | Int32 成功 / 失败 1/0 | 设置影像数据波段号 | RsRBandNo ： r 波段号 RsGBandNo ： g 波段号 RsBBandNo ： b 波段号 |

## RasTinAnalysis类

- Kind: `class`
- API name: `RasTinAnalysis`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasTinAnalysis%E7%B1%BB.htm
- Content checksum: `c2feeaee04850b05f8c4d37a30e64b37a1c1416d7cca9e3032fc1a96f0c90d8b`

## RasTinAnalysis 类

Tin 分析

构造函数： public RasTinAnalysis();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static RsAppendPntsToTin( SFeatureCls TinObj, List< Dot3D > DotList, bool IsSaveAs, SFeatureCls OutTinObj ) | Int32 成功 / 失败 1/0 | 重载 . 插入点集局部构网 | TinObj ： TIN 对象 DotList ：要插入的点集 IsSaveAs ：是否将生成三维要素类另外存储 OutTinObj ：生成结果三维要素类，若不另存则为 NULL |
| static RsAppendPntsToTin( SFeatureCls TinObj, SFeatureCls PntSFCls, string FieldName, bool IsSaveAs, SFeatureCls OutTinObj ) | Int32 成功 / 失败 1/0 | 重载 . 插入点集局部构网 | TinObj ： TIN 对象 PntSFCls ：插入的简单点要素类 FieldName ：高程属性字段序号 IsSaveAs ：是否将生成三维要素类另外存储 OutTinObj ：生成结果三维要素类，若不另存则为 NULL |
| static RsAppendPntsToTin( List< Dot3D > OriDotList, List<uint> OriTriList, List<uint> OriTriInfoList, List< Dot3D > InsertDotList, out List< Dot3D > NewDotList, out List<uint> NewTriangleList, out List<uint> NewTriInfoList ) | Int32 成功 / 失败 1/0 | 重载 . 插入点集局部构网 | OriDotList ：原始三角网中的点序列 OriTriList ：原始三角网的三角形序列 OriTriInfoList ：原始三角网三角形拓扑关系序列 InsertDotList ：插入的点序列 NewDotList ：输出三角网中的点序列 NewTriangleList ：输出的三角形序列 NewTriInfoList ：输出的三角形拓扑关系序列 |
| static RsBatchCalVolume( SFeatureCls TinObj, double zFactor, double Height, bool IsUpHeight, double CalDensity, SFeatureCls RegSFCls, int OutWay, out List< CalVolume_Stru > VolumeStruList, out List<int> TresList, string ResName ) | Int32 成功 / 失败 1/0 | 表面积、土方量计算 | TinObj ： TIN 对象 zFactor ： Z 值放大因子 , 无变形为 1 Height ：指定计算的平面高度 IsUpHeight ：计算该指定高度的方式： IsUpHeight = TRUE- 计算平面以上， IsUpHeight = FALSE- 计算平面以下 CalDensity ：区域密度 RegSFCls ：区域简单要素类 OutWay: ：计算结果的方式： 0- 输出到数组中， 1- 输出到文本中， 2- 输出到数组和文本中 VolumeStruList ：区域土方量列表 TresList ：所有区的要素 ID 序列 ResName ：输出的结果文本文件绝对路径名称 |
| static RsBatchLineVisibleAnalyze( SFeatureCls TinObj, Rect Range, string OrgFileName, TextFormat_Stru TextFormat, string ResFileName ) | Int32 成功 / 失败 1/0 | 批量连线可视性分析 | TinObj ： TIN 对象 Range ：输入的矩形范围 ( 如果传空，默认为 TIN 的外包矩形 ) OrgFileName ：导入可视点和目标点数据文件名 TextFormat ：文件格式信息 ResFileName ：导出结果文件名 |
| static RsBatchQueryPntToSFCls( SFeatureCls TinObj, string InFileName, SFeatureCls PntFcls, PntInfo info ) | Int32 成功 / 失败 1/0 | 高程值坐标查询 - 查询结果输出到简单要素类中 | TinObj ： TIN 对象 InFileName ：输入的文本文件绝对路径名称 PntFcls ：输出查询结果为简单点要素类 info ：简单点要素图形参数 |
| static RsBatchQueryPntToTxt( SFeatureCls TinObj, string InFileName, string OutFileName ) | Int32 成功 / 失败 1/0 | 高程值坐标查询 - 查询结果输出到文本文件中 | TinObj ： TIN 对象 InFileName ：输入的文本文件绝对路径名称 OutFileName ：输出的查询结果文本文件的绝对路径名称 |
| static RsCalAllTriangleAspect( SFeatureCls TinObj, out List<double> TinAspectList, out List<int> TriNoList ) | Int32 成功 / 失败 1/0 | 计算三维要素类的坡度，输出到 buff 中 | TinObj ： TIN 对象 TinAspectList ：计算得到的坡向值 TriNoList ：三角形号序列 |
| static RsCalAllTriangleSlope( SFeatureCls TinObj, out List<double> TinSlopeList, out List<int> TriNoList ) | Int32 成功 / 失败 1/0 | 计算三维要素类的坡度，输出到 buff 中 | TinObj ： TIN 对象 TinSlopeList ：计算得到的坡度值 TriNoList ：三角形号序列 |
| static RsCalSurfaceLength( SFeatureCls TinObj, Dots Line, ref double HorzLength, ref double FaceLength, ref double InvaHorzLength, ref double SlopeLength ) | Int32 成功 / 失败 1/0 | TIN 线表面长度计算 | TinObj ： TIN 对象 Line ：输入的坡向范围的下限 HorzLength ：输入的坡向范围的上限 FaceLength ：坡向分类信息 InvaHorzLength ：输出计算的坡元制图后的简单线要素类 SlopeLength ：输出计算的坡元制图后的简单区要素类 |
| static RsCalVolume( SFeatureCls TinObj, double zFactor, double Height, bool IsUpHeight, double CalDensity, GeoPolygon Polygon, out CalVolume_Stru VolumeStru ) | Int32 成功 / 失败 1/0 | 表面积、土方量计算 | TinObj ： TIN 对象 zFactor ： Z 值放大因子 , 无变形为 1 Height ：指定计算的平面高度 IsUpHeight ：计算该指定高度的方式： IsUpHeight = TRUE- 计算平面以上， IsUpHeight = FALSE- 计算平面以下 CalDensity ：区域密度 Polygon ：多边形 VolumeStru ：多边形区域土方量，面积数据 |
| static RsDeleteEdge( SFeatureCls TinObj, Dot Pnt, out List< Dot > DelEdge ) | Int32 成功 / 失败 1/0 | 删除指定点对应的边 | TinObj ： TIN 对象 Pnt ：输入的点坐标 DelEdge ：输出的该点对应的需要删除的原始边 |
| static RsDeleteEdgesInRect( SFeatureCls TinObj, Rect Range ) | Int32 成功 / 失败 1/0 | 删除三角剖分网边 -- 删除范围内的多边 . | TinObj ： TIN 对象 Range ：输入的需要删除的范围 |
| static RsDelInvalidTinNet( SFeatureCls TinObj ) | Int32 成功 / 失败 1/0 | 删除无效三角形 | TinObj ： TIN 对象 |
| static RsGetDefaultPostMapInfo( SFeatureCls TinObj, SFeatureCls RegSFcls, out PostMapInfo_Stru PostInfo ) | Int32 成功 / 失败 1/0 | 初始化标注信息 | TinObj ： TIN 对象 RegSFcls ：输入的等值区简单要素类，可以为 NULL PostInfo ：输出高程点标注制图参数的结构 |
| static RsGetSlopeCellGraph( SFeatureCls TinObj, double MinAspect, double MaxAspect, TraceInfo_Stru [] TinClassInfo, SFeatureCls OutLinSFcls, SFeatureCls OutRegSFcls, AnnotationCls OutACls ) | Int32 成功 / 失败 1/0 | 计算三维要素类的坡元输出 - 对输入的坡元分级数据进行分级输出 ( 简单要素类 ) | TinObj ： TIN 对象 MinAspect ：输入的坡向范围的下限 MaxAspect ：输入的坡向范围的上限 TinClassInfo ：坡向分类信息 OutLinSFcls ：输出计算的坡元制图后的简单线要素类 OutRegSFcls ：输出计算的坡元制图后的简单区要素类 OutACls ：输出计算的坡元制图后的注记类 |
| static RsGetSlopeGraph( SFeatureCls TinObj, short sValueType, List<double> TinSlopeList, List<int> TriNoList, TraceInfo_Stru [] TinClassInfo, SFeatureCls OutLinSFcls, SFeatureCls OutRegSFcls, AnnotationCls OutACls, string FieldName ) | Int32 成功 / 失败 1/0 | 计算三维要素类的地形因子输出 - 对输入的地形因子数据和分级数据进行分级输出 | TinObj ： TIN 对象 sValueType ：制图输出的类型 -sValueType=0 表示坡度， sValueType=1 表示坡向 TinSlopeList ：地形因子值集合，可以为 NULL ，则计算所有三角形信息 TriNoList ：地形因子对应的三角形号序列，可以为 NULL ，则计算所有三角形信息 TinClassInfo ：地形因子分类 OutLinSFcls ：输出计算的地形因子制图后的简单线要素类 OutRegSFcls ：输出计算的地形因子制图后的简单区要素类 OutACls ：输出计算的地形因子制图后的注记类 FieldName ：输出的地形因子分类区域的属性字段名称 |
| static RsGetTinBorderLine( SFeatureCls TinObj, SFeatureCls LineSFCls, SFeatureCls RegSFCls ) | Int32 成功 / 失败 1/0 | 重载 . 根据三维要素类追踪边界，结果输出到简单要素类中，可以输出边界线也可以输出区 | TinObj ： TIN 对象 LineSFCls ：输出的边界简单线要素类，可以为空 RegSFCls ：输出的边界简单区要素类，可以为空 |
| static RsGetTinBorderLine( SFeatureCls TinObj, out List<int[]> BorderInfo ) | Int32 成功 / 失败 1/0 | 重载 . 根据三维要素类对象，追踪边界输出到 buf 中 | TinObj ： TIN 对象 BorderInfo ：边界信息集合 |
| static RsGetTinBorderLine( List<uint> Triangle, List<uint> TriangleTop, out List<int[]> BorderInfo ) | Int32 成功 / 失败 1/0 | 重载 . 根据三角形和拓扑信息，追踪三角网内外边界，结果保存到 buf 中 | Triangle ：三角形信息 TriangleTop ：三角形拓扑信息 BorderInfo ：边界信息集合 |
| static RsGetTinConvexHull( SFeatureCls TinObj, SFeatureCls LineSFCls, SFeatureCls RegSFCls ) | Int32 成功 / 失败 1/0 | 根据三维要素类计算凸包，结果输出到简单要素类中，可以输出边界线也可以输出区 | TinObj ： TIN 对象 LineSFCls ：输出的边界简单线要素类，可以为空 RegSFCls ：输出的边界简单区要素类，可以为空 |
| static RsLineVisibleAnalyze( SFeatureCls TinObj, Rect Range, ViewPnt_Stru Eye, ViewPnt_Stru Target, ref bool bVisible ) | Int32 成功 / 失败 1/0 | 连线可视性分析 | TinObj ： TIN 对象 Range ：输入的矩形范围 ( 如果传空，默认为 TIN 的外包矩形 ) Eye ：观察者所在点信息 Target ：目标所在点信息 bVisible ：可视性分析结果 |
| static RsMakeTinVoronoi( SFeatureCls TinObj, Rect Range, SFeatureCls OutRegSFCls ) | Int32 成功 / 失败 1/0 | 形成泰森多边形 | TinObj ： TIN 对象 Range ：输入的矩形范围 ( 如果传空，默认为 TIN 的外包矩形 ) OutRegSFCls ：泰森多边形的区简单要素类 |
| static RsSwapEdge( SFeatureCls TinObj, Dot Pnt, out Dot [] OrgEdgePnt, out Dot [] NewEdgePnt ) | Int32 成功 / 失败 1/0 | 交换邻接三角形构成的四边形的对角边 | TinObj ： TIN 对象 Pnt ：输入的点坐标 OrgEdgePnt ：输出该点对应的原始边 NewEdgePnt ：输出该点交换后的边 |
| static RsTinPostGraph( SFeatureCls TinObj, SFeatureCls RegSFcls, PostMapInfo_Stru PostInfo, SFeatureCls OutLineSFCls, SFeatureCls OutPntSFCls, AnnotationCls OutNoteACls ) | Int32 成功 / 失败 1/0 | 高程点标注制图 | TinObj ： TIN 对象 RegSFcls ：输入的等值区简单要素类，可以为 NULL PostInfo ：制图参数结构 OutLineSFCls ：输出的制图结果线简单要素类 OutPntSFCls ：输出的简单点要素类 OutNoteACls ：输出的注记要素类 |
| static RsTinPostGraphByClass( SFeatureCls TinObj, PostMapInfo_Stru PostInfo, SFeatureCls OutLineSFCls, SFeatureCls OutPntSFCls, AnnotationCls OutNoteACls ) | Int32 成功 / 失败 1/0 | 高程点分类标注制图 | TinObj ： TIN 对象 PostInfo ：制图参数结构 OutLineSFCls ：输出的制图结果线简单要素类 OutPntSFCls ：输出的简单点要素类 OutNoteACls ：输出的注记要素类 |
| static RsTraceSectionLine( SFeatureCls TinObj, Dots Line, TraceSection_Stru SectionParam, SFeatureCls LineSFCls, SFeatureCls RegSFCls, SFeatureCls OutLineSFCls, AnnotationCls OutACls ) | Int32 成功 / 失败 1/0 | 追踪剖面线，输出结果到简单要素类中 | TinObj ： TIN 对象 Line ：输入剖面线的数据点集 SectionParam ：剖面分析参数结构 LineSFCls ：求交的线简单要素类，没有则为 NULL RegSFCls ：求交的区简单要素类 , 没有则为 NULL OutLineSFCls ：输出的剖面线 OutACls ：输出的点注记 |
| static RsTrimTinNet( SFeatureCls TinObj, float LimitAngle, short LimitMultiple ) | Int32 成功 / 失败 1/0 | 整理三角网 | TinObj ： TIN 对象 LimitAngle ：输入的限制内角 LimitMultiple ：输入的限制倍数 |

## RasTinBaseOperate类

- Kind: `class`
- API name: `RasTinBaseOperate`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasTinBaseOperate%E7%B1%BB.htm
- Content checksum: `4cedae37e1c971cc57197e84854cf59f404c0c6bc56c51692c99c1e0ae58074f`

## RasTinBaseOperate 类

Tin 基本操作

构造函数： public RasTinBaseOperate();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static RsAppendCtlLineToCtlSFCls( SFeatureCls LineSFCls, Dots3D Line, sbyte BorderFlag ) | Int32 成功 / 失败 1/0 | 重载 . | LineSFCls ：高程特征数据线要素类 Line ：三维线 BorderFlag ： 0 ：普通约束线， 1 ：外边界多边形 ( 取其内部三角形 ) ， 2 ：内边界多边形 ( 取其外部三角形 ) ， 3 ：类似沟谷、山脊、断层等特征约束线、约束多边形 |
| static RsAppendCtlLineToCtlSFCls( SFeatureCls LineSFCls, SFeatureCls CountourLinCls, string ElvFldName, Dots3D Line, sbyte BorderFlag, sbyte MaxCurvFlag ) | Int32 成功 / 失败 1/0 | 重载 . | LineSFCls ：特征数据线要素类 CountourLinCls ：等高线 ElvFldName ：高程字段名称 Line ：三维线 BorderFlag ： 0 ：普通约束线， 1 ：外边界多边形 ( 取其内部三角形 ) ， 2 ：内边界多边形 ( 取其外部三角形 ) ， 3 ：类似沟谷、山脊、断层等特征约束线、约束多边形 MaxCurvFlag ： 0/1 ，直接采用交点 / 采用交点附件最大曲率点 |
| static RsAppendCtlPntToCtlSFCls( SFeatureCls PntSFCls, List< Dot3D > DotList ) | Int32 成功 / 失败 1/0 | 添加特征点简单要素类中 | PntSFCls ：高程特征数据混合要素类 DotList ：特征点坐标序列 |
| static RsAppendHoleToCtlSFCls( SFeatureCls CtlSFCls, List< Dot3D > DotList ) | Int32 成功 / 失败 1/0 | 向简单要素类中添加空洞点 | CtlSFCls ：高程特征数据混合要素类 DotList ：空洞点坐标序列 |
| static RsConv6xDetToTin( string Det6xName, SFeatureCls TinObj, bool bConstructNet ) | Int32 成功 / 失败 1/0 | 将 TIN 文件转换到 6x 中的 det 文件中 | Det6xName ： 6x 中的 det 文件路径 TinObj ：结果 TIN 要素类对象 bConstructNet ：是否构网 |
| static RsConv6xToTin( string Tin6xName, SFeatureCls TinObj ) | Int32 成功 / 失败 1/0 | 将 6x 中的 tin 文件转换为 TIN 要素类 | Tin6xName ： 6x 中的 tin 文件名称 TinObj ：结果 TIN 对象 |
| static RsConvPntSFClsToTin( SFeatureCls PntSFCls, string FieldName, SFeatureCls TinObj, bool bConstructNet ) | Int32 成功 / 失败 1/0 | 将简单点要素类文件转换为 Tin 要素类 | PntSFCls ：输入的简单点要素 FieldName ：要素类属性字段名称，可以为空，若为空则是三维点 TinObj ：输输出的结果 TIN 数据对象 bConstructNet ：是否构网 |
| static RsConvTinTo6x( SFeatureCls TinObj, string Tin6xName ) | Int32 成功 / 失败 1/0 | 将 TIN 要素类转换为 6x 中的 tin 文件 | TinObj ：结果 TIN 对象 Tin6xName ： 6x 中的 tin 文件名称 |
| static RsConvTinTo6xDet( SFeatureCls TinObj, string Det6xName ) | Int32 成功 / 失败 1/0 | 将 TIN 文件转换到 6x 中的 det 文件中 | TinObj ： Tin 要素类对象 Det6xName ： 6x 中的 det 文件路径 |
| static RsConvTinToPntSFCls( SFeatureCls TinObj, SFeatureCls PntSFCls, string FieldName, PntInfo info ) | Int32 成功 / 失败 1/0 | 将 Tin 要素类转换为简单点要素类 | TinObj ：输入的 TIN 要素类指针 PntSFCls ：结果简单要素类点对象 FieldName ：输出点要素类属性字段名称，可以为空，若为空则是三维点 info ：输出的简单点要素类的图形参数 , 为 NULL 时则取系统默认 |
| static RsCreateCtlSFCls( DataBase LineDataBase, string LineName, DataBase PntDataBase, string PntName, out SFeatureCls LineSFCls, out SFeatureCls PntSFCls ) | Int32 成功 / 失败 1/0 | 创建高程特征简单要素类 | LineDataBase ：线数据所在 GDB LineName ：线数据名字 PntDataBase ：点数据所在 GDB PntName ：点数据名字 LineSFCls ：创建的线简单要素类 ( 外面关闭 ) PntSFCls ：创建的点简单要素类 ( 外面关闭 ) |
| static RsCreateDelaunayTin( List< Dots3D > CtlLines, List<int> CtlLinesCode, List< Dot3D > CtlPntList, List< Dot > HolePositionList, bool IsConvex, ref List< Dot3D > TriPntList, ref List<uint> TriList, ref List<uint> TriTopoList ) | Int32 成功 / 失败 1/0 | 重载 . 由特征线数据及控制点数据构造 D_ 三角网处理函数 - 内存版 | CtlLines ：特征线数据 BUF, 无则传 NULL CtlLinesCode ：特征线的内外边界标识 (1- 外边界、 2- 内边界 ), 无则传 NULL CtlPntList ：已知控制点数据 BUF, 无则传 NULL HolePositionList ：在存在封闭边界的情况下指明空洞的位置 , 无则传 NULL IsConvex ：是否约束外凸壳以避免删除 TriPntList ：三角网顶点序列 TriList ：三角形序列 TriTopoList ：三角形拓扑序列 |
| static RsCreateDelaunayTin( List< Dots3D > InnerLines, List< Dots3D > OuterLines, List< Dot3D > CtlPntList, List< Dot > HolePositionList, bool IsConvex, ref List< Dot3D > TriPntList, ref List<uint> TriList, ref List<uint> TriTopoList ) | Int32 成功 / 失败 1/0 | 重载 . 由特征线数据及控制点数据构造 D_ 三角网处理函数 - 内存版 | InnerLines ：内边界特征线数据 BUF ，无则传 NULL OuterLines ：外边界特征线数据 BUF ，无则传 NULL CtlPntList ：已知控制点数据 BUF ，无则传 NULL HolePositionList ：在存在封闭边界的情况下指明空洞的位置 , 无则传 NULL IsConvex ：是否约束外凸壳以避免删除 TriPntList ：三角网顶点序列 TriList ：三角形序列 TriTopoList ：三角形拓扑序列 |
| static RsCreateDelaunayTin( List< Dot3D > CtlPntList, int[] SegArray, List< Dot > HolePositionList, bool IsConvex, ref List< Dot3D > TriPntList, ref List<uint> TriList, ref List<uint> TriTopoList ) | Int32 成功 / 失败 1/0 | 重载 . 由内存控制点及约束线构造 D_ 三角网处理函数 | CtlPntList ：已知控制点数据 BUF( 无则传 NULL) SegArray ：高程特征点 (2d 点 ), 无则传 null HolePositionList ：高程特征点数据高程属性字段号 , 无则传 null IsConvex ：是否约束外凸壳以避免删除 TriPntList ：三角网顶点序列 TriList ：三角形序列 TriTopoList ：三角形拓扑序列 |
| static RsCreateLineGridAI( SFeatureCls CountourLinCls, string FieldName, ref IntPtr LineGridHand ) | Int32 成功 / 失败 1/0 | 创建栅格化工作区 | CountourLinCls ：等高线 FieldName ：高程属性字段号 LineGridHand ：返回 LinGridAI 对象 |
| static RsDeleteLineGridAI( IntPtr LineGridHand ) | Int32 成功 / 失败 1/0 | 删除栅格化工作区 | LineGridHand ： LinGridAI 对象 |
| static RsExportTo6xFromSFCls( SFeatureCls SrcCtlLine, SFeatureCls SrcCtlPnt, string DstCtlFileName ) | Int32 成功 / 失败 1/0 | 导出特征线数据到 6x 的 ctl 文件中 | SrcCtlLine ：源简单要素类线对象 SrcCtlPnt ：源简单要素类点对象 DstCtlFileName ： 6x 特征文件 (.ctl) 数据绝对路径文件名 |
| static RsGetElv( SFeatureCls TinObj, List< Dot > DotList, out List<double> ZValueList, out List<double> SlopeList, out List<double> AspectList ) | Int32 成功 / 失败 1/0 | 高程点查询插值 | TinObj ： TIN 简单要素类 DotList ：计算高程点坐标序列 ZValueList ：插值得到的高程值序列 SlopeList ：插值得到的坡度值序列 AspectList ：插值得到的坡向值序列 |
| static RsGetElvByCountour( IntPtr LineGridHand, sbyte NumbFlg, Dot Pnt, ref double ZValue ) | Int32 成功 / 失败 1/0 | 获取单点高程值 | LineGridHand ： LinGridAI 对象 NumbFlg ：剖面差值类型 (8: 八剖面 ;4: 四剖面 ) Pnt ：计算高程点坐标 ZValue ：单点高程值 |
| static RsImportFrom6xToSFCls( string CtlFileName, SFeatureCls DstCtlLine, SFeatureCls DstCtlPnt ) | Int32 成功 / 失败 1/0 | 导入 6.x 特征文件到简单混合要素类中 | CtlFileName ： 6x 特征文件 (.ctl) 数据绝对路径文件名 DstCtlLine ：结果简单要素类线对象 DstCtlPnt ：结果简单要素类点对象 |
| static RsTinDataGriding ( SFeatureCls TinObj, int Method, int LineCells, int Lines, RasDataType DataType, string DstRasURL ) | Int32 成功 / 失败 1/0 | TIN 转为通用栅格数据 | TinObj ： TIN 对象 Method ：网格化方法 (0 为三角网内插网格化， 1 为离散点三角网格化 ) LineCells ：输出栅格列值 Lines ：输出栅格行值 DataType ：输出栅格像元类型 DstRasURL ：输出栅格 URL |

### 示例

#### RsTinDataGriding 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.RasAnalysis; // 创建 tin 简单要素类 SFeatureCls tinSfcls = new SFeatureCls(); bool tinresult = tinSfcls.Open( "gdbp://MapGisLocal/sample/sfcls/TIN" ); // 打开 TIN 类型简单要素类 if (tinresult) { string demUrl = "gdbp://MapGisLocal/sample/ras/TIN_DEM" ; // 生成的 DEM 栅格数据集路径 // 将 tin 转换为 dem 数据 // 参数依次为，参与转换的 TIN ， 网格化方法 (0 为三角网内插网格化， 1 为离散点三角网格化 ) ，输出栅格列值，输出栅格行值，输出栅格像元类型 ( 必须为 64 位 ), 输出栅格 URL int flag = RasTinBaseOperate.RsTinDataGriding(tinSfcls, 0, 500, 500, RasDataType.RasDataType_Float64, demUrl); if (flag == 1) { MessageBox.Show( " 成功 " ); } else { MessageBox.Show( " 失败 " ); } } |

## RasTraceContour类

- Kind: `class`
- API name: `RasTraceContour`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasTraceContour%E7%B1%BB.htm
- Content checksum: `22b19879e0653bd1eb0a9fc1ddcbf67204e803e4df5d9b9a8477594457e60ad2`

## RasTraceContour 类

等值线追踪

构造函数： public RasTraceContour(SFeatureCls TinSfCls);

构造函数 ( 不规则网等值线追踪 )

| 参数 | 描述 |
| --- | --- |
| TinSfCls | 简单要素类 |

构造函数： public RasTraceContour(DemInfoStrcT_Stru DemInfo,double[] Data,double NullValue);

构造函数 ( 内存数据等值线追踪 )

| 参数 | 描述 |
| --- | --- |
| DemInfo | 网格高程数据信息结构 |
| Data |  |
| NullValue |  |

构造函数： public RasTraceContour(RasterDataSet RsDataSet,int RsBandNo);

构造函数 ( 规则网等值线追踪 )

| 参数 | 描述 |
| --- | --- |
| RsDataSet | 源影像 |
| RsBandNo | 要处理的影像波段 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| GetBlkRowCol() | Int32 成功 / 失败 分块大小 /0 | 平面等值线时分块的大小 | 无 |
| GetDefalutContourParam( out ContourParamStrcT_Stru ContourParam ) | Int32 成功 / 失败 1/0 | 获取等值线追踪默认参数 | ContourParam ：输出等值线追踪默认参数 |
| RsMakeColScale( ZVelStrcT_Stru [] ValueBuff, ContourNoteParam_Stru NoteParam, SFeatureCls SLinFcls, SFeatureCls SRegFcls, AnnotationCls NoteACls, double Xoffset, double Yoffset, double Xsize ) | Int32 成功 / 失败 1/0 | 生成等值线色阶函数 | ValueBuff ：等值层 NoteParam ：注记参数 SLinFcls ：简单线要素类 SRegFcls ：简单区要素类 NoteACls ：注记类 Xoffset ：最小包络矩形的 x 最小值 Yoffset ：最小包络矩形的 y 最小值 Xsize ：制图数据 X 向幅面宽度 |
| RsTraceContour ( ContourParamStrcT_Stru ContourParam, SFeatureCls SLinFcls, SFeatureCls SSlopeFcls, SFeatureCls SRegFcls, AnnotationCls NoteACls, int TraceBlkRowCol, bool IsTrans, bool bClipLine ) | Int32 成功 / 失败 1/0 | 规则网平面等值线追踪 | ContourParam ：等值线追踪参数 SLinFcls ：输出等高线简单要素类 SSlopeFcls ：输出的示坡线简单要素类，可以为空 SRegFcls ：输出的区简单要素类，可以为空 NoteACls ：输出的注记类，可以为空 TraceBlkRowCol ：分块追踪的每一块大小 , 初始化可设置为 1024 IsTrans ：是否将输出平移到原点，初始化可设置为 False bClipLine ：生成注记时是否剪断线 ,bClipLine=TRUE 表示剪断， False 表示不剪断 |
| RsTraceGridEdge( SFeatureCls EdgeSLinFcls, SFeatureCls EdgeSRegFcls ) | Int32 成功 / 失败 1/0 | 边界追踪 | EdgeSLinFcls ：输出边界线 ( 可以为空 ) EdgeSRegFcls ：输出边界区 ( 可以为空 ) |
| SetBlkRowCol( int lTraceBlkRowCol ) | 无 | 平面等值线时分块的大小 | lTraceBlkRowCol ：分块的大小 |
| ShowProgressBar( bool ShowProgress ) | 无 | 是否显示进度条 | ShowProgress ：是否显示进度条 |

### 示例

#### RsTraceContour 方法示例

| C# |
| --- |
| using MapGIS.RasAnalysis; using MapGIS.GeoDataBase.GeoRaster; using MapGIS.RasCommonObj; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Info; // 打开影像数据集 RasterDataSet rs = new RasterDataSet(); rs.OpenByURL( @"gdbp://MapGisLocal/ 示例数据 /ras/world" , RasAccessType.RasAccessType_ReadOnly); // 创建影像追踪对象 RasTraceContour ras = new RasTraceContour(rs, 1); // 设置等值线结构体参数 (ContourParamStrcT_Stru 类 ) ； ContourParamStrcT_Stru paraStrc = new ContourParamStrcT_Stru(); ras.GetDefalutContourParam( out paraStrc); // 取默认参数 paraStrc.IsSaveEdge = true ; paraStrc.IsSaveFrame = true ; paraStrc.bShowSlin = true ; // 设置等值线层结构 LinInfo info = new LinInfo(); // 设置线的图形信息 int [] outcl = new int [3]; outcl[0] = 7; float [] outpen = new float [3]; outpen[0] = 8; info.OutClr = outcl; info.OutPenW = outpen; ZVelStrcT_Stru[] velStruArray = new ZVelStrcT_Stru[2]; velStruArray[0] = new ZVelStrcT_Stru(); velStruArray[0].fZdem = 10; velStruArray[0].mskOn = 1; velStruArray[0].linf = info; velStruArray[1] = new ZVelStrcT_Stru(); velStruArray[1].fZdem = 10; velStruArray[1].mskOn = 0; velStruArray[1].linf = info; // 等值线追踪层数据 BUF paraStrc.SetZVelBuf(velStruArray); // 创建结果线简单要素类 SFeatureCls linSFCls = new SFeatureCls(); linSFCls.Create( @"gdbp://MapGisLocal/ 示例数据 /sfcls/LinSFCls" , MapGIS.GeoObjects.GeomType.Lin); // 执行栅格分析中等值线追踪分析 int rtn = ras.RsTraceContour(paraStrc, linSFCls, null , null , null , 1024, false , true ); if (rtn > 0) MessageBox.Show( " 分析成功 " ); else MessageBox.Show( " 分析失败 " ); return ; |

## RasTrans类

- Kind: `class`
- API name: `RasTrans`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasAnalysis/1-RasTrans%E7%B1%BB.htm
- Content checksum: `fc10948fd55fd779a63e36cc63c577644a9d04c60dc99c07a4aabb925d8fdb87`

## RasTrans 类

数据转换

构造函数： public RasTrans();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Convert6xDemToRasDataSet( string SrcUrl, string DstUrl ) | Int32 成功 / 失败 1/0 | 导入 6.7 版本 Dem 库 | SrcUrl ：输入栅格数据集 URL DstUrl ：输出 dem 数据 URL |
| Convert6xImgToRasCatalog( string SrcUrl, string DstUrl ) | Int32 成功 / 失败 1/0 | 导入 6.7 版本影像库 | SrcUrl ：输入栅格数据集 URL DstUrl ：输出 dem 数据 URL |
| ConvertArcDEMToRasDataSet( string SrcUrl, string DstUrl, int lSrID ) | Int32 成功 / 失败 1/0 | 重载 Arc/Info DEM(*.adf)--> 栅格数据集 . | SrcUrl: Arc/Info DEM(*.adf) 文件路径 DstUrl: 输出栅格数据集路径，为 GDB 中数据，不能是本地文件 lSrID ： |
| ConvertArcDEMToRasDataSet( string SrcUrl, string DstUrl ) | Int32 成功 / 失败 1/0 | 重载 Arc/Info DEM(*.adf)--> 栅格数据集 . | SrcUrl: Arc/Info DEM(*.adf) 文件路径 DstUrl: 输出栅格数据集路径，为 GDB 中数据，不能是本地文件 |
| ConvertArcGridToRasDataSet( string SrcUrl, string DstUrl, RasDataType rasDataType ) | Int32 成功 / 失败 1/0 | 重载 Arc/Info 明码 Grid(*.txt)--> 栅格数据集 . | SrcUrl: Arc/Info DEM(*.adf) 文件路径 DstUrl: 输出栅格数据集路径，为 GDB 中数据，不能是本地文件 rasDataType ： |
| ConvertArcGridToRasDataSet( string SrcUrl, string DstUrl ) | Int32 成功 / 失败 1/0 | 重载 Arc/Info 明码 Grid(*.txt)--> 栅格数据集 . | SrcUrl: Arc/Info DEM(*.adf) 文件路径 DstUrl: 输出栅格数据集路径，为 GDB 中数据，不能是本地文件 |
| ConvertBilToRasDataSet( string SrcUrl, InBILParam_Stru pBilParam, string DstUrl ) | Int32 成功 / 失败 1/0 | 重载 BIL 数据 (*.bil)--> 栅格数据集 | SrcUrl ： BIL 数据 URL pBilParam ：导入 BIL 信息结构信息 ( 此参数做废 ) DstUrl ：输出栅格数据集，为 GDB 中数据，不能是本地文件 |
| ConvertBilToRasDataSet( string SrcUrl, string DstUrl ) | Int32 成功 / 失败 1/0 | 重载 BIL 数据 (*.bil)--> 栅格数据集 | SrcUrl ： BIL 数据 URL DstUrl ：输出栅格数据集，为 GDB 中数据，不能是本地文件 |
| ConvertDemToRasDataSet( string SrcUrl, string DstUrl ) | Int32 成功 / 失败 1/0 | DEM 数据 (*.dem)--> 栅格数据集 | SrcUrl ： *.dem 数据 URl DstUrl ：输出栅格数据集，为 GDB 中数据，不能是本地文件 |
| ConvertGrdToRasDataSet( string SrcUrl, string DstUrl ) | Int32 成功 / 失败 1/0 | Surfer Grid 数据 (*.grd)--> 栅格数据集 | SrcUrl ： Grd 数据 URL DstUrl ：输出栅格数据集，为 GDB 中数据，不能是本地文件 |
| ConvertRasDataSetToArcGrid( string SrcUrl, int PyLayerNo, string DstUrl ) | Int32 成功 / 失败 1/0 | 重载 栅格数据集 -->Arc/Info 明码 Grid(*.txt). | SrcUrl ： GDB 中栅格数据集 URl PyLayerNo ：金字塔号 DstUrl ： Arc/Info Grid 文件路径 |
| ConvertRasDataSetToArcGrid( string SrcUrl, string DstUrl ) | Int32 成功 / 失败 1/0 | 重载 栅格数据集 -->Arc/Info 明码 Grid(*.txt). | SrcUrl ： GDB 中栅格数据集 URl DstUrl ： Arc/Info Grid 文件路径 |
| ConvertRasDataSetToBil( string SrcUrl, int PyLayerNo, OutBILParam_Stru pBilParam, string DstUrl ) | Int32 成功 / 失败 1/0 | 重载 栅格数据集 -->BIL 数据 (*.bil) | SrcUrl ：输入栅格数据集 URL ， GDB 中数据 PyLayerNo ：金子塔层 pBilParam ：导出 BIL 信息结构信息 DstUrl ：输出 BIL 数据 URL |
| ConvertRasDataSetToBil( string SrcUrl, string DstUrl ) | Int32 成功 / 失败 1/0 | 重载 栅格数据集 -->BIL 数据 (*.bil) | SrcUrl ：输入栅格数据集 URL ， GDB 中数据 DstUrl ：输出 BIL 数据 URL |
| ConvertRasDataSetToDem( string SrcUrl, int PyLayerNo, string DstUrl ) | Int32 成功 / 失败 1/0 | 重载 栅格数据集 -->DEM 数据 (*.dem) | SrcUrl ：输入栅格数据集 URL ， GDB 中数据 PyLayerNo ：金子塔层 DstUrl ：输出 dem 数据 URL |
| ConvertRasDataSetToDem( string SrcUrl, string DstUrl ) | Int32 成功 / 失败 1/0 | 重载 栅格数据集 -->DEM 数据 (*.dem) | SrcUrl ：输入栅格数据集 URL ， GDB 中数据 DstUrl ：输出 dem 数据 URL |
| ConvertRasDataSetToGrd( string SrcUrl, int PyLayerNo, string DstUrl ) | Int32 成功 / 失败 1/0 | 重载 栅格数据集 -->Surfer Grid 数据 (*.grd) | SrcUrl ：输入栅格数据集 URL ， GDB 中数据 PyLayerNo ：金子塔层 DstUrl ：输出 Grd 数据 URL |
| ConvertRasDataSetToGrd( string SrcUrl, string DstUrl ) | Int32 成功 / 失败 1/0 | 重载 栅格数据集 -->Surfer Grid 数据 (*.grd) | SrcUrl ：输入栅格数据集 URL ， GDB 中数据 DstUrl ：输出 Grd 数据 URL |
| ConvertRasDataSetToPolygon( RasterDataSet SrcDataSet, int BandNo, SFeatureCls OutSFCls, LogEventReceiver pCallBack ) | Int32 成功 / 失败 1/0 | 栅格数据转为矢量数据使用 GDAL 新算法效率优化新增接口 | SrcDataSet: 栅格数据 BandNo: 波段号 OutSFCls: 输出区简单要素类 |
| ConvertRasDatasetToRasRegion( RasterDataSet SrcDataSet, int BandNo, string DstURL ) | Int32 成功 / 失败 1/0 | 栅格数据转换区 , 输出栅格转换成矢量数据的区标识 | SrcDataSet: 栅格数据 BandNo: 波段号 DstURL: 输出栅格转换区结果影像 |
| ConvertRasDataSetToVector ( RasterDataSet SrcDataSet, int BandNo, int MaxCellNumOfSmallReg, bool IsMakeTopo, double Tolerence, SFeatureCls OutSFCls, string DstURL ) | Int32 成功 / 失败 1/0 | 栅格数据转为矢量数据 | SrcDataSet ：栅格数据 BandNo ：波段号 MaxCellNumOfSmallReg ：组成微小区的最大像元数 IsMakeTopo ：是否建立区拓扑 Tolerence ：拓扑重建平差半径 ( 在 IsMakeTopo=true 时可用 ) OutSFCls ：输出区简单要素类 DstURL ：输出栅格路径 ( 不输出为 null) |
| ConvertVectorToRasDataSet ( SFeatureCls SFCls, VecToRasPARAM_Stru VRParam, bool IsUseLookup, LOOKUPTBLPAD_Stru LutPad, LOOKUPTBLSTRU_Stru [] LutLst, string DstURL ) | Int32 成功 / 失败 1/0 | 矢量数据转为栅格数据 | SFCls ：矢量数据 VRParam ：栅格化参数 IsUseLookup ：是否使用查找表 LutPad ：查找表的控制值 ( 在 IsUseLookup=true 时可用 ) LutLst ：查找表数组 ( 在 IsUseLookup=true 时可用 ) DstURL ：输出路径 |
| static ReadLUKFile( string SrcLUKFile, out LOOKUPTBLPAD_Stru LutPad, out LOOKUPTBLSTRU_Stru [] LukLst ) | Int32 成功 / 失败 1/0 | 读 luk 文件 | SrcLUKFile ： luk 文件路径 LutPad ：查找表的控制值 LukLst ：查找表数组 |
| RsImgTrans( string SrcUrl, string DstUrl, string DstFormat ) | Int32 成功 / 失败 1/0 | 影像转换 | SrcUrl ：原始文件的全路径名或 GDB 中的 URL DstUrl ：结果文件的全路径名或 GDB 中的 URL DstFormat ：结果文件驱动格式 , 如本地 msi 为 MAPGISMSI,GDB 中数据集为 MAPGIS7MSI |
| SetTransPara( RSImgTrans_Stru ImgTransoutSet ) | 无 | 影像转换 | ImgTransoutSet ：结果文件输出设置，具体见 RSImgTrans_Stru 定义 |

### 示例

#### ConvertRasDataSetToVector 方法示例

本示例为示例数据数据库中的中国晕眩图转成示例数据数据库中的矢量数据。

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.RasAnalysis; // 定义变量 DataBase gdb = null ; Server svr = new Server(); // 连接数据源，打开数据库 bool rtnCon = svr.Connect( "MapGisLocal" , "" , "" ); gdb = svr.OpenGDB( " 示例数据 " ); if (gdb != null ) { // 打开栅格数据 RasterDataSet _RasterDataSet = new RasterDataSet(gdb); rtn = _RasterDataSet.Open( " 中国晕眩图 " , RasAccessType.RasAccessType_ReadOnly); if (rtn == true ) { RasTrans rasTrans = new RasTrans(); // 波段号 int bandNo = 1; // 组成微小区的最大像元数 int maxCellNumOfSmallReg = 10; // 是否建立区拓扑 bool IsMakeTopo = true ; // 拓扑重建平差半径 ( 在 IsMakeTopo=true 时可用 ) Double tolerence = 0.001; SFeatureCls destSfcls = new SFeatureCls(); int id = destSfcls.Create( "gdbp://MapGisLocal/ 示例数据 /sfcls/ 中国 sfcls" , MapGIS.GeoObjects.GeomType.Reg); int rtnRaster = rasTrans.ConvertRasDataSetToVector(_RasterDataSet, bandNo, maxCellNumOfSmallReg, IsMakeTopo, tolerence, destSfcls, null ); if (rtnRaster > 0) { MessageBox.Show( " 转为矢量数据成功 !" ); } else { MessageBox.Show( " 转为矢量数据失败 !" ); } // 关闭数据集 _RasterDataSet.Close(); } else { MessageBox.Show( " 打开栅格文件失败 !" ); } gdb.Close(); } else { MessageBox.Show( " 打开地理数据库失败 !" ); } svr.DisConnect(); |

#### ConvertVectorToRasDataSet 方法示例

本示例为矢量数据转为栅格数据。

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoDataBase.GeoRaster; using MapGIS.RasAnalysis; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /sfcls/ 省级行政区 " ); if (rtn) { VecToRasPARAM_Stru param = new VecToRasPARAM_Stru(); // 栅格化矢量数据 X 起始坐标 param.XMin = -644.705486804541; // 栅格化矢量数据 X 终止坐标 param.XMax = 523.013530082135; // 栅格化矢量数据 Y 起始坐标 param.YMin = 591.776586449319; // 栅格化矢量数据 Y 终止坐标 param.YMax = 1596.33007251995; // 矢量数据栅格化行数 param.Row = 221; // 矢量数据栅格化列数 param.Col = 256; // 栅格化矢量数据 X 向步长 param.XStep = 4.56140240971358; // 栅格化矢量数据 Y 向步长 param.YStep = 4.56140240971358; //code 字段的序号， codeFldNo 小于 0 的时候，利用图元的颜色 param.CodeFldNo = 1; // 在转换区的时候，孤立边界小格子保留所需要的比率（该设置是只要相交就保留） param.MinRate = VectorToRasMinRate.REG_ZERO_PART; // 图象文件的背景值 param.BkCode = 0; // 图像象元数据类型 ( 仅支持 8 、 16 、 32 位整数及单精度和双精度浮点型数据 ) param.CellType = RasDataType.RasDataType_Float64; // 创建栅格数据转换 RasTrans rasTrans = new RasTrans(); // 栅格数据转矢量数据 int rtnRaster = rasTrans.ConvertVectorToRasDataSet(sfcls, param, false , null , null , "gdbp://MapGisLocal/ 示例数据 /ras/china 栅格 " ); sfcls.Close(); } else { MessageBox.Show( " 打开简单要素类失败 " ); } |
