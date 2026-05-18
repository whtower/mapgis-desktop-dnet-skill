# MapGIS.RasStatistic

- Assembly: `05-MapGIS.RasAnalysis`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.RasStatistic命名空间

- Kind: `namespace`
- API name: `MapGIS.RasStatistic`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasStatistic/0-MapGIS.RasStatistic%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `7a4957e1a28aa3e30f1e645e68917a4a28cfe06097d404e559af283e2b022e23`

# MapGIS.RasStatistic 命名空间

空间统计

| 类 | 说明 |
| --- | --- |
| RasReClass | 重分类 |
| RasSpatialStatistic | 空间统计 |
| RasStatistic | 栅格影像统计 |

| 枚举 | 说明 |
| --- | --- |
| RasAnalyzeType | 多层叠加统计方式 |
| RasCompareType | 比较统计方式 |
| RasStatisticType | 频率统计类型 |

## RasReClass类

- Kind: `class`
- API name: `RasReClass`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasStatistic/1-RasReClass%E7%B1%BB.htm
- Content checksum: `e1722562710bef2d4bf7809675732ca20e565be7f8cfbe9008ad218f2690af41`

## RasReClass 类

重分类

构造函数： public RasReClass(RasterDataSet RsDataSet,int lBandNo);

| 参数 | 描述 |
| --- | --- |
| RsDataSet | 输入栅格数据 |
| lBandNo | 波段号 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BandNo | int | 可读写，波段号 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RsReClassDemToNewLayer( string pFieldName, TraceInfo_Stru [] pClassInfo, string DstURL, int IsNoData ) | Int32 成功 / 失败 1/0 | 重分类输出到栅格数据 | pFieldName ： VAT 属性字段 ( 没有时传 "DemValue") pClassInfo ：分类区间信息指针 DstURL ：输出文本路径 IsNoData ：是否设置缺省值为无效值， 0- 不设置， 1- 设置 |
| RsReClassDemToTxt( string pFieldName, TraceInfo_Stru [] pClassInfo, string pTextFileName, int IsNoData ) | Int32 成功 / 失败 1/0 | 重分类输出到文本 | pFieldName ： VAT 属性字段 ( 没有时传 "DemValue") pClassInfo ：分类区间信息指针 pTextFileName ：分类区间信息指针 IsNoData ：是否设置缺省值为无效值， 0- 不设置， 1- 设置 |
| ShowProgressDlg( bool bIsProg ) | 无 | 是否显示进度条 | bIsProg ：是否显示进度条 |

## RasSpatialStatistic类

- Kind: `class`
- API name: `RasSpatialStatistic`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasStatistic/1-RasSpatialStatistic%E7%B1%BB.htm
- Content checksum: `1b2167c78d903a272ec1119f1c96787ad57b5d1a6c4bed6c294d1af9ef73087f`

## RasSpatialStatistic 类

空间统计

构造函数： public RasSpatialStatistic();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| RsSpatialAvgNearNeibAly( Dot3D [] DotArray, int Method, double ExpectedArea, ref double AvgDistance, ref double ExpectedMeanDistance, ref double StandardError ) | Int32 成功 / 失败 1/0 | 平均最近邻接距离 | DotArray ：点集 Method ：距离计算方法 ExpectedArea ：期望面积 AvgDistance ：平均最邻近距离 ExpectedMeanDistance ：期望平均距离 StandardError ： Z Score 标准差 |
| RsSpatialCentralFeatureAly( Dot3D [] DotArray, double[] Atts, int DistMethod, ref Dot3D CentralDot ) | Int32 成功 / 失败 1/0 | 局部 Gearys C 统计量 | DotArray ：点集 Atts ：属性值 ( 无属性传 null) DistMethod ：距离计算方式 (0: 欧式距离 ;1: 曼哈顿距离 ) CentralDot ：中心点 |
| RsSpatialData( SFeatureCls SFCls, string ClassFieldName, string FieldName, out Dot3D [][] DotArrays, out Double[][] AttArrays ) | Int32 成功 / 失败 1/0 | 获取简单要素类信息 | SFCls ：简单要素类 ClassFieldName ：分类属性 ( 可以为 null) FieldName ：属性列表 ( 可以为 null) DotArrays ：输出点 AttArrays ：输出属性值 |
| RsSpatialExpGearysCALy( Dot3D [] DotArray, double[] Atts, double[] Weights, RasterDataSet RasDataSet, ref double GearysC, ref double ExpGearysC, ref double GearysVari, ref double GearysZScore ) | Int32 成功 / 失败 1/0 | 预测 Geary's C 比率 | DotArray ：点集 Atts ：属性值 ( 无属性传 null) Weights ：权值 (Weights 和 RasDataSet 传其一 ) RasDataSet ：权值栅格数据集 (Weights 和 RasDataSet 传其一 ) GearysC ： Geary's C 比率 ExpGearysC ：预测 Geary's 比率 GearysVari ：预测方差 GearysZScore ：预测 ZScore 值 |
| RsSpatialExpGenerGAly( Dot3D [] DotArray, double[] Atts, double[] Weights, RasterDataSet RasDataSet, ref double GeneralG, ref double ExpGeneralG, ref double GeneralVari, ref double GeneralZScore ) | Int32 成功 / 失败 1/0 | 全局 General G 统计量 | DotArray ：点集 Atts ：属性值 ( 无属性传 null) Weights ：权值 (Weights 和 RasDataSet 传其一 ) RasDataSet ：权值栅格数据集 (Weights 和 RasDataSet 传其一 ) GeneralG ： General G 统计量 ExpGeneralG ：预测 General G 统计量 GeneralVari ： General G 方差 GeneralZScore ： Z Score 值 |
| RsSpatialExpMoransIAly( Dot3D [] DotArray, double[] Atts, double[] Weights, RasterDataSet RasDataSet, ref double MoranI, ref double ExpMoranI, ref double MoranVari, ref double MoranZScore ) | Int32 成功 / 失败 1/0 | 全局 Moran I 统计量 | DotArray ：点集 Atts ：属性值 ( 无属性传 null) Weights ：权值 (Weights 和 RasDataSet 传其一 ) RasDataSet ：权值栅格数据集 (Weights 和 RasDataSet 传其一 ) MoranI ： Moran I 统计量 ExpMoranI ：预测 Moran I 统计量 MoranVari ： Moran I 方差 MoranZScore ： Z Score 值 |
| RsSpatialExpRipleysKAly( Dot3D [] DotArray, int SpatialDistNum, int ConfidEnv, double[] Atts, double BeginDist, double DistIncrem, int BoundMethod, int StudyAreaMethod, out double[] Distances, out double[] LDistances, out double[] LowConfEnvs, out double[] HightConfEnvs ) | Int32 成功 / 失败 1/0 | 多距离空间聚类分析 | DotArray ：点集 SpatialDistNum ：距离个数 ConfidEnv ：置信区间 (0- 无置信区间， 1- 置信度为 90 ， 2- 置信度为 99 ， 3- 置信度为 99.9%) Atts ：属性值 ( 无属性值传 null) BeginDist ：起始距离 DistIncrem ：距离间距 BoundMethod ：边界计算方式 (0- 无， 1-simulate outer boundary values ， 2-Ripley's 边缘校正 ) StudyAreaMethod ：研究区域方法 (0- 最小包围矩形， 1- 导入研究区域要素类 ) Distances ：距离 LDistances ： L 距离 LowConfEnvs ：下包迹线 HightConfEnvs ：上包迹线 |
| RsSpatialGetisOrdGiAly( Dot3D [] DotArray, double[] Atts, double[] Weights, RasterDataSet RasDataSet, out double[] GiValues ) | Int32 成功 / 失败 1/0 | 局部 Gearys C 统计量 | DotArray ：点集 Atts ：属性值 ( 无属性传 null) Weights ：权值 (Weights 和 RasDataSet 传其一 ) RasDataSet ：权值栅格数据集 (Weights 和 RasDataSet 传其一 ) GiValues ：局部 Gi 统计量 |
| RsSpatialLinearDirMeanAly( SFeatureCls LineSFCls, ref Dot StartDot, ref Dot EndDot, ref Dot CenterDot, ref double LineDirMean, ref double LineAngle, ref double LineCirVar, ref double LineAveLen ) | Int32 成功 / 失败 1/0 | 线性方向均值计算 | LineSFCls ：线简单要素类 StartDot ：始点 EndDot ：尾点 CenterDot ：中心点 LineDirMean ：线长 LineAngle ：线角度 LineCirVar ：线方差 LineAveLen ：线平均长度 |
| RsSpatialLocalGearysCAly( Dot3D [] DotArray, double[] Atts, double[] Weights, RasterDataSet RasDataSet, out double[] GearysCs, out double[] GearysZScores ) | Int32 成功 / 失败 1/0 | 局部 Gearys C 统计量 | DotArray ：点集 Atts ：属性值 ( 无属性传 null) Weights ：权值 (Weights 和 RasDataSet 传其一 ) RasDataSet ：权值栅格数据集 (Weights 和 RasDataSet 传其一 ) GearysCs ：局部 Gearys C 统计量 GearysZScores ：局部 Z Score 值 |
| RsSpatialLocalMoransIAly( Dot3D [] DotArray, double[] Atts, double[] Weights, RasterDataSet RasDataSet, out double[] MoranIs, out double[] MoranZScores ) | Int32 成功 / 失败 1/0 | 局部 Moran I 统计量 | DotArray ：点集 Atts ：属性值 ( 无属性传 null) Weights ：权值 (Weights 和 RasDataSet 传其一 ) RasDataSet ：权值栅格数据集 (Weights 和 RasDataSet 传其一 ) MoranIs ：局部 Moran I 统计量 MoranZScores ：局部 Z Score 值 |
| RsSpatialMeanCenterAly( Dot3D [] DotArray, double[] Atts, Dot3D Center ) | Int32 成功 / 失败 1/0 | 均值中心 | DotArray ：点集 Atts ：属性值 ( 无属性传 null) Center ：中心点 |
| RsSpatialMoranScatterAly( Dot3D [] DotArray, double[] Atts, double[] Weights, RasterDataSet RasDataSet, ref double a, ref double b, out double[] ZScatters, out double[] WZScatters ) | Int32 成功 / 失败 1/0 | 局部 Gearys C 统计量 | DotArray ：点集 Atts ：属性值 ( 无属性传 null) Weights ：权值 (Weights 和 RasDataSet 传其一 ) RasDataSet ：权值栅格数据集 (Weights 和 RasDataSet 传其一 ) a ： y=ax+b 中的 a b ： y=ax+b 中的 b ZScatters ：散点图中 x 方向值 WZScatters ：散点图中 y 方向值 |
| RsSpatialStandDeviEllipAly( Dot3D [] DotArray, double[] Atts, int ElliSize, ref Dot3D EllipCentral, ref double EllipXRange, ref double EllipYRange, ref double Rotation ) | Int32 成功 / 失败 1/0 | 方向性分布分析 | DotArray ：点集 Atts ：属性值 ( 无属性传 null) ElliSize ：椭球大小 (1- 一倍标准方差距离， 2- 二倍标准方差距离， 3- 三倍标准方差距离 ) EllipCentral ：椭球中心点 EllipXRange ：椭球 x 轴半径 EllipYRange ：椭球 y 轴半径 Rotation ：椭球旋转角度 |
| RsSpatialStandDistAly( Dot3D [] DotArray, int CircleSize, double[] Atts, ref Dot3D Center, ref double CircleRange ) | Int32 成功 / 失败 1/0 | 计算标准距离 | DotArray ：点集 CircleSize ：圆大小 (1- 一倍标准方差距离， 2- 二倍标准方差距离， 3- 三倍标准方差距离 ) Atts ：属性值 ( 无属性传 null) Center ：中心点 CircleRange |
| RsSpatialWeight( Dot3D [] DotArray, int WeightMethod, SFeatureCls RegCls, int DistMethod, int StandardMethod, double DistThreshold, string DstURL ) | Int32 成功 / 失败 1/0 | 重载 . 统计权值和属性值 | DotArray ：点集 WeightMethod ：权值计算方式 (0- 距离反比， 1- 距离平方反比， 2- 固定距离阀值， 3- 区域距离反比， 4- 多边形空间邻接 ) RegCls ：区简单要素类 ( 只有 WeightMethod=4 时会用到此参数 ) DistMethod ：平均最邻近距离 StandardMethod ：是否标准化 (0: 否 ; 1: 标准化 ) DistThreshold ：空间距离阀值 DstURL ：权值栅格路径 |
| RsSpatialWeight( Dot3D [] DotArray, int WeightMethod, SFeatureCls RegCls, int DistMethod, int StandardMethod, double DistThreshold, out double[] Weights, ref double WeigthSum ) | Int32 成功 / 失败 1/0 | 重载 . 统计权值和属性值 | DotArray ：点集 WeightMethod ：权值计算方式 (0- 距离反比， 1- 距离平方反比， 2- 固定距离阀值， 3- 区域距离反比， 4- 多边形空间邻接 ) RegCls ：区简单要素类 ( 只有 WeightMethod=4 时会用到此参数 ) DistMethod ：平均最邻近距离 StandardMethod ：是否标准化 (0: 否 ; 1: 标准化 ) DistThreshold ：空间距离阀值 Weights ：权值 WeigthSum ：权值和 |

## RasStatistic类

- Kind: `class`
- API name: `RasStatistic`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasStatistic/1-RasStatistic%E7%B1%BB.htm
- Content checksum: `8c90ef5c564a8106dab7a01dae8fb6a5da3625001447b0519afe2175972b965c`

## RasStatistic 类

栅格影像统计

构造函数： public RasStatistic();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static RsAggregateLayerStatistic( RasterDataSet SrcRas, int SrcRasBandNo, RasAnalyzeType StatisticType, short RectWidth, short RectHeight, sbyte BlockType, sbyte IgnoreNullValue, string DstURL ) | Int32 成功 / 失败 1/0 | 像元聚集统计 | SrcRas ：输入栅格数据 SrcRasBandNo ：输入栅格数据的波段 StatisticType ：统计方式 RectWidth ：分块统计宽度 RectHeight ：分块统计高度 BlockType ：分块处理方式 IgnoreNullValue ：标识是否忽略无效值 DstURL ：输出栅格 URL |
| static RsCellAccumStatistic( RasterDataSet SrcRas, int SrcRasBandNo, string Expression, sbyte AccumType, ref double OutValue ) | Int32 成功 / 失败 1/0 结果数据溢出： MS_OVERFLOW_OUTPUT_DATA(10400704L) | 像元累计计算 | SrcRas ：输入栅格数据 SrcRasBandNo ：输入栅格数据波段 Expression ：操作表达式字符串指针 AccumType ：累积操作类型 1/2/3/4 累加 / 累减 / 累乘 / 累除 OutValue ：输出计算的值 |
| static RsClassStatistic( RasterDataSet SrcRas, int SrcRasBandNo, SFeatureCls RefSFCls, string FieldName, RasAnalyzeType StatisticItem, sbyte OutFileType, string OutFile ) | Int32 成功 / 失败 1/0 | 重载 . 通过区简单要素类进行像元分类统计 | SrcRas ： SrcRas SrcRasBandNo ：原始栅格数据波段号 RefSFCls ：区简单要素类 FieldName ： StatisticItem ：统计方式 (0x0001 / 0x0002 / 0x0004 / 0x0008 / 0x0010 / 0x0020 平均值 / 最小值 / 最大值 / 高程范围 / 高程和 / 高程标准差 ) OutFileType ：输出文件类型 (TEXTFILE = 0,EXCELFILE = 1) OutFile ：输出文件路径 |
| static RsClassStatistic( RasterDataSet SrcRas, int SrcRasBandNo, RasterDataSet ClassRas, int ClassRasBandNo, RasAnalyzeType StatisticItem, sbyte OutFileType, string OutFile ) | Int32 成功 / 失败 1/0 | 重载 . 通过分类影像进行像元分类统计 | SrcRas ： SrcRas SrcRasBandNo ：原始栅格数据波段号 ClassRas ：分类栅格数据 ClassRasBandNo ：分类栅格波段号 StatisticItem ：统计方式 OutFileType ：输出文件类型 (TEXTFILE = 0,EXCELFILE = 1) OutFile ：输出文件路径 |
| static RsClassStatisticToBuffer( RasterDataSet SrcRas, int SrcRasBandNo, RasterDataSet ClassRas, int ClassRasBandNo, RasAnalyzeType StatisticItem, out ClassSta_Stru [] ClassStaticStru, bool bIsProg ) | Int32 成功 / 失败 1/0 | 通过分类影像进行像元分类统计 - 输出到内存中 | SrcRas: 原始栅格数据 SrcRasBandNo: 原始栅格数据波段号 ClassRas: 分类栅格数据 ClassRasBandNo: 分类栅格波段号 StatisticItem: 统计方式 ( 支持 : 平均值 / 最小值 / 最大值 / 高程范围 / 高程和 / 高程标准差 ) ClassStaticStru: 计算分类数据结果 bIsProg: 是否显示进度条 |
| static RsDataCompare( RasterDataSet SrcRas, int SrcRasBandNo, RasterDataSet TargetRas, int TargetRasBandNo, RasCompareType CompareItems, string OutFilePath ) | Int32 成功 / 失败 1/0 | 栅格数据比较 | SrcRas ：原始栅格数据 SrcRasBandNo ：原始栅格数据波段号 TargetRas ：目标栅格数据 TargetRasBandNo ：目标栅格数据波段号 CompareItems ：比较项目 OutFilePath ：输出文件路径 |
| static RsFocalRegStatistic( RasterDataSet SrcRas, int SrcRasBandNo, StaShape_Stru Shape, RasAnalyzeType StatisticType, sbyte IgnoreNullValue, string DstURL ) | Int32 成功 / 失败 1/0 | 数据层像元邻域统计 | SrcRas ：原始栅格数据 SrcRasBandNo ：邻域统计方式 Shape ：统计区域窗口参数， nStatShape=0/1/2/3: 矩形 / 圆形 / 楔形 / 环形 StatisticType ：邻域统计类型 IgnoreNullValue ：标识是否忽略无效值 DstURL ：输出栅格 URL |
| static RsFrequencyStatistic( RasterDataSet [] RasObjArray, int[][] lBandNoArray, RasStatisticType StatisticType, double FrequencyNum, string DstURL ) | Int32 成功 / 失败 1/0 | 重载 . 按值频率统计 | RasObjArray: 输入栅格数据数组 lBandNoArray: 栅格数据的波段数组 StatisticType: 统计类型 FrequencyNum: 参照值 DstURL: 输出影像 URL |
| static RsFrequencyStatistic( RasterDataSet [] RasObjArray, int[][] lBandNoArray, RasStatisticType StatisticType, RasterDataSet FrequencyRas, int lFrequencyBandNo, string DstURL ) | Int32 成功 / 失败 1/0 | 重载 . 按数据层频率统计 | RasObjArray: 输入栅格数据数组 lBandNoArray: 栅格数据的波段数组 StatisticType: 统计类型 FrequencyRas: 参照栅格数据 lFrequencyBandNo: 参照栅格数据波段 DstURL: 输出影像 URL |
| static RsMultiLayersStatistic( RasterDataSet [] SrcRasArray, int[][] BandNoArray, RasAnalyzeType StatisticType, string DstURL ) | Int32 成功 / 失败 1/0 | 多层叠加统计 | SrcRasArray: 输入栅格数据数组 BandNoArray: 栅格数据的波段 StatisticType: 统计方式 DstURL: 输出栅格 URL |
| static RsPolygonStatistic( RasterDataSet SrcRas, int SrcRasBandNo, IGeometry Reg, ref int CellNum, ref double MinValue, ref Dot MinValuePosition, ref double MaxValue, ref Dot MaxValuePosition, ref double MeanValue, ref double StdValue ) | Int32 成功 / 失败 1/0 | 矢量区统计 ( 统计区域内像元个数、最小值、最小值位置、最大值、最大值位置、平均值、标准差 ) | SrcRas ：原始栅格数据 SrcRasBandNo ：原始栅格数据波段号 Reg ：矢量区 ( 支持单区和多区 ) CellNum ：像元个数 MinValue ：最小值 MinValuePosition ：最小值位置 MaxValue ：最大值 MaxValuePosition ：最大值位置 MeanValue ：平均值 StdValue ：标准差 |
| static RsSFClsStatistic( RasterDataSet SrcRas, int SrcRasBandNo, SFeatureCls RegSFCls, string ResultFileName, string DstURL ) | Int32 成功 / 失败 1/0 | 区要素像元统计 | SrcRas ：输入栅格数据 SrcRasBandNo ：输入栅格数据波段 RegSFCls ：区简单要素类 ResultFileName ：统计结果文本文件名 DstURL ：输出栅格 ( 可以为空不输出 ) |
| static RsZonalStatistic( RasterDataSet SrcRas, int SrcRasBandNo, sbyte StatisticType, double MaxThickness, string DstURL ) | Int32 成功 / 失败 1/0 | 区域几何统计 | SrcRas ：输入栅格数据 SrcRasBandNo ：输入栅格数据的波段 StatisticType ： ( 面积 / 周长 / 质心 / 厚度四种 ) MaxThickness ：厚度统计时才有效，其值为最大厚度 DstURL ：输出栅格 URL |

## RasAnalyzeType枚举

- Kind: `enum`
- API name: `RasAnalyzeType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasStatistic/4-RasAnalyzeType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `27a3a6519cfa1ee0906bd6cb9f7c4037719801b431ae973ddf61eb0760e3ecd7`

## RasAnalyzeType 枚举

多层叠加统计方式

### 成员

| 成员 | 说明 |
| --- | --- |
| RsMajority | 多数值 |
| RsMax | 最大值 |
| RsMean | 平均值 |
| RsMedian | 中值 |
| RsMin | 最小值 |
| RsMinority | 少数值 |
| RsRange | 高程范围 |
| RsStd | 高程标准差 |
| RsSum | 高程和 |

## RasCompareType枚举

- Kind: `enum`
- API name: `RasCompareType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasStatistic/4-RasCompareType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `edf95b3746868a23202f88ebebf1a4a4555fa38b417fd7ffadec33bdfee63c7b`

## RasCompareType 枚举

比较统计方式

### 成员

| 成员 | 说明 |
| --- | --- |
| RsDataType | 数据类型 |
| RsGeoRange | 地理范围 |
| RsImgRange | 图像范围 |
| RsInvalidValue | 无效值 |
| RsPyramidNum | 金字塔层数 |
| RsResolution | 分辨率 |
| RsStatistics | 统计信息 |

## RasStatisticType枚举

- Kind: `enum`
- API name: `RasStatisticType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasStatistic/4-RasStatisticType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `b48043d2103214cf4b04fa24fb3f5903195d17b7c87ab09fe6ad21ba77e38c06`

## RasStatisticType 枚举

频率统计类型

### 成员

| 成员 | 说明 |
| --- | --- |
| RsEqualToRef | 相等的频率 |
| RsGreaterThanRef | 大于的频率 |
| RsHighestPos | 最高的位置 |
| RsLowestPos | 最低的位置 |
| RsPopuRef | 普及度 |
| RsRankRef | 等级 |
| RsSmallerThanRef | 小于的频率 |
