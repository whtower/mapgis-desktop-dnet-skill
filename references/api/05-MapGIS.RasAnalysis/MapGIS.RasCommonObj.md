# MapGIS.RasCommonObj

- Assembly: `05-MapGIS.RasAnalysis`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.RasCommonObj命名空间

- Kind: `namespace`
- API name: `MapGIS.RasCommonObj`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/0-MapGIS.RasCommonObj%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `e50a8cfe5dbf265772caf11e65eb5d3dc841fe73dbef177f548678d628b019ff`

# MapGIS.RasCommonObj 命名空间

影像分析

| 类 | 说明 |
| --- | --- |
| CalVolume_Stru | 土方计算信息结构 |
| ClassInfo_Stru | 高程点分类结构 |
| ClassSta_Stru | 分类统计结构 |
| ContourNoteParam_Stru | 等值线注记参数结构 |
| ContourParamStrcT_Stru | 等值线追踪参数结构 |
| DefaultSymbolInfo_Stru | 缺省符号信息 |
| DemInfoStrcT_Stru | 网格高程数据信息结构 |
| DistInsStrcT_Stru | 离散数据搜索结构 |
| ErrorCheckSet_Stru | 错误检查设置信息 |
| ErrorDesctbl_Stru | 错误描述表 |
| FloodAnalyze_Stru | 淹没分析参数 |
| Graph3DParam_Stru | 三维渔网立体图参数 |
| InBILParam_Stru | 导入 BIL 信息结构 |
| KringParmStrcT_Stru | 克立金插值模型参数 |
| LabelFont_Stru | 高程注记用字体数据结构 |
| LabelFormat_Stru | 高程注记用格式数据结构 |
| LOOKUPTBLPAD_Stru | 查找表参数开关 |
| LOOKUPTBLSTRU_Stru | 查找表的数据结构 |
| MathFuncOBJ | 数学函数运算表达式类 |
| MBSplineParamStrcT_Stru | 多层 B-Spline 控制参数结构 |
| MeshingParamStrcT_Stru | 网格化处理参数结构 |
| MsClassInfo_Stru | 分类信息 |
| OutBILParam_Stru | 导出 BIL 信息结构 |
| PostMapInfo_Stru | 总标注信息 |
| RSImgTrans_Stru | 栅格数据转换输出参数 |
| ScaleInfo_Stru | 符号比例缩放 |
| SearchDatStrcT_Stru | 离散数据搜索结构 |
| SEPRATORSTRU_Stru | 分隔符 |
| SlopLinParam_Stru | 示坡线线型参数结构 |
| StaShape_Stru | 邻域形状参数结构 |
| TextFormat_Stru | 导入文本格式 |
| TraceInfo_Stru | 分类追踪区间 |
| TraceSection_Stru | 剖面分析制图结构 |
| VecToRasPARAM_Stru | 矢量转栅格的信息 |
| ViewLineParam_Stru | 通视中线参数 |
| ViewLineRectParam_Stru | 视线范围参数 |
| ViewPnt_Stru | 通视中观察点 / 视点参数 |
| ZVelStrcT_Stru | 等值线层结构 |

| 枚举 | 说明 |
| --- | --- |
| MathMorphologyType |  |
| MatrixFeatureParamType | 共生矩阵纹理分析 纹理特征参数 |
| MatrixGrayPressType | 共生矩阵纹理分析 灰度级压缩等级 |
| RasColorCombineType | 色彩模型合成方式 |
| RasColorSlipType | 色彩模型分解方式 |
| RasColorTransType | 色彩模型变换方式 |
| RasCoordsysType | 坐标系统类型 |
| RasFilterEnumType | 滤波类型 |
| RasFTFilterEnumType | FT 滤波类型 |
| RasFusionAssessedType | 融合质量评价指标 |
| RasFusionType | 融合方法 |
| RasGeoCorrectMode | 几何校正模型 |
| RasMeshingMethod | 离散数据网格化方法 |
| RasMosaicMethod |  |
| RasPolyTransform | 多项式变换方式 |
| RsEnhanceType | 直方图拉伸方式 |
| RsJDClassType | 监督分类方式 |
| VectorToRasMinRate |  |

## CalVolume_Stru类

- Kind: `class`
- API name: `CalVolume_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-CalVolume_Stru%E7%B1%BB.htm
- Content checksum: `efad6bfae632cecffbda04911c70d8571109a2740259a1dcfd8187105d9d857c`

## CalVolume_Stru 类

土方计算信息结构

构造函数： public CalVolume_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CalDensity | double | 可读写，计算密度 |
| CalHeight | double | 可读写，计算高程 |
| DrugVolume | double | 可读写，挖方 |
| FillVolume | double | 可读写，填方 |
| HorzDrugArea | double | 可读写，水平挖面积 |
| HorzFillArea | double | 可读写，水平填面积 |
| HorzInvaArea | double | 可读写，水平无效面积 |
| HorzPlaneArea | double | 可读写，水平平面 (z=0) 面积 |
| TerrDrugArea | double | 可读写，地表挖面积 |
| TerrFillArea | double | 可读写，地表填面积 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | CalVolume_Stru 返回新的 土方计算信息结构对象 | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## ClassInfo_Stru类

- Kind: `class`
- API name: `ClassInfo_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-ClassInfo_Stru%E7%B1%BB.htm
- Content checksum: `63000cb0a8ba15444e5403bc55ba990f4e11d0d214935fadc9b519819d7eb7b7`

## ClassInfo_Stru 类

高程点分类结构

构造函数： public ClassInfo_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| MaxValue | double | 可读写，上限 |
| MinValue | double | 可读写，下限 |
| Number | int | 可读写，数目 |
| Percent | double | 可读写，占总数的百分比 |
| SymbolInfo | DefaultSymbolInfo_Stru | 可读写，符号信息 |
| SymbolSize | double | 可读写，符号尺寸 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | ClassInfo_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## ClassSta_Stru类

- Kind: `class`
- API name: `ClassSta_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-ClassSta_Stru%E7%B1%BB.htm
- Content checksum: `7a494c94e78406725f32d2e32fc32c39ef817e17b675ab79fdc13ae117b24391`

## ClassSta_Stru 类

分类统计结构

构造函数： public ClassSta_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Area | double | 可读写，分类区域面积 |
| ClassValue | int | 可读写，分类值 |
| Max | double | 可读写，分类区域最大高程 |
| Mean | double | 可读写，分类区域高程平均值 |
| Min | double | 可读写，分类区域最小高程 |
| PntNum | int | 可读写，高程点个数 |
| Range | double | 可读写，分类区域高程范围 |
| Std | double | 可读写，分类区域标准差 |
| Sum | double | 可读写，分类区域高程和 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | ClassSta_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## ContourNoteParam_Stru类

- Kind: `class`
- API name: `ContourNoteParam_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-ContourNoteParam_Stru%E7%B1%BB.htm
- Content checksum: `b85e54fe6fc5881ca0cc7d89218538f7312667e2ea0189abfeed3eb91185f67e`

## ContourNoteParam_Stru 类

等值线注记参数结构

构造函数： public ContourNoteParam_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| LabelFmt | LabelFormat_Stru | 可读写，注记格式 |
| LabelFnt | LabelFont_Stru | 可读写，注记字体参数 |
| LineWidth | float | 可读写，注记等值线线宽 ( 缺省 0.05mm) |
| MaxAngle | float | 可读写，注记的最大倾角 |
| MaxLayer | int | 可读写，注记最大层数 |
| MinDist | float | 可读写，注记间最小允许距离 |
| NoteFreq | int | 可读写，注记频度 |
| StartLayer | int | 可读写，注记起始层 ( 缺省第 0 层 ). |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | ContourNoteParam_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## ContourParamStrcT_Stru类

- Kind: `class`
- API name: `ContourParamStrcT_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-ContourParamStrcT_Stru%E7%B1%BB.htm
- Content checksum: `bc2a52b3588abe5cd64b9f3730711229e85880b3a5e5ef7490ec59366ef081b7`

## ContourParamStrcT_Stru 类

等值线追踪参数结构

构造函数： public ContourParamStrcT_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| bCpsProc | bool | 可读写，是否等值线光滑处理 (TRUE/FALSE: 是光滑 / 不光滑 ) |
| bMakeReg | bool | 可读写，是否等值线套区 (TRUE/FALSE: 套区 / 不套区 ). |
| bMapNote | bool | 可读写，是否生成制图注记 (TRUE/FALSE: 是生成 / 不生成 ). |
| bShowSlin | bool | 可读写，是否生成示坡线 |
| bXyScalOut | bool | 可读写，是否需要轴向标尺 |
| Colscl | sbyte | 可读写，是否绘制色阶 |
| FrmHeight | double | 可读写， Y 向制图数据高度 (yl) |
| FrmWidth | double | 可读写， X 向制图数据宽度 (xl) |
| IsSaveEdge | bool | 可读写，是否保留边界线 (TRUE/FALSE: 保留 / 不保留 ) |
| IsSaveFrame | bool | 可读写 |
| nMapWay | short | 可读写，制图方法 (0/1/2/3 : 自动检测设置 / 原始数据范围 / 数据投影变换 / 用户自定义 ) |
| nNotDir | short | 可读写，制图注记的方向 (1/2/3: 斜坡上方 / 斜坡下方 / 图幅上方 ). |
| pContourNoteParam | ContourNoteParam_Stru | 可读写，注记参数 |
| pSlopLinParm | SlopLinParam_Stru | 可读写，示坡线线型参数 |
| pTs | int | 可读写，对原始数据投影用投影类对象指针 ( 系统已用 ). |
| SmoothGrade | short | 可读写，光滑等级 ( 小于 1/1/2/ 大于等于 3: 禁止 / 低度 / 中度 / 高度 光滑 ) |
| VelNum | short | 可读写，标尺级数 ( 追踪等值层数 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | ContourParamStrcT_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetZVelBuf() | ZVelStrcT_Stru [] | 获取等值线缓冲层 | 无 |
| SetZVelBuf( ZVelStrcT_Stru[] ValueBuff ) | 无 | 设置等值线缓冲层 | ZVelStrcT_Stru[] ：等值线层结构 |

## DefaultSymbolInfo_Stru类

- Kind: `class`
- API name: `DefaultSymbolInfo_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-DefaultSymbolInfo_Stru%E7%B1%BB.htm
- Content checksum: `a48a5569ddc71d798530da6e5ea5d040fdfce33256e4fe6cff4ff5e570c295d7`

## DefaultSymbolInfo_Stru 类

缺省符号信息

构造函数： public DefaultSymbolInfo_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ColorNo | int | 可读写，符号颜色号 |
| SymbolNo | int | 可读写，符号子图号 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | DefaultSymbolInfo_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## DemInfoStrcT_Stru类

- Kind: `class`
- API name: `DemInfoStrcT_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-DemInfoStrcT_Stru%E7%B1%BB.htm
- Content checksum: `1263944d31dc776a3c8514466957a6c53c4926960c3725da4e73d803a0efa63e`

## DemInfoStrcT_Stru 类

网格高程数据信息结构

构造函数： public DemInfoStrcT_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| nx | int | 可读写，列数 |
| ny | int | 可读写，行数 |
| xmax | double | 可读写， x 最大值 |
| xmin | double | 可读写， x 最小值 |
| ymax | double | 可读写， y 最大值 |
| ymin | double | 可读写， y 最小值 |
| zmax | double | 可读写， z 最大值 |
| zmin | double | 可读写， z 最小值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | DemInfoStrcT_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## DistInsStrcT_Stru类

- Kind: `class`
- API name: `DistInsStrcT_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-DistInsStrcT_Stru%E7%B1%BB.htm
- Content checksum: `d5ec3a9978f30898e47d32d7757577b4019ed97f7fc26f9614c79ca8ca9164bb`

## DistInsStrcT_Stru 类

离散数据搜索结构

构造函数： public DistInsStrcT_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| fAngl | double | 可读写，数据几何各向异性之长轴与 X 轴向夹角 (360 度制、度为单位 )(0). |
| fRatio | double | 可读写，数据几何各向异性之长短轴比率 (1). |
| fSmooth | double | 可读写，距离幂反比插值时的光滑参数 ( 缺省为 0).. |
| nPower | short | 可读写，距离幂次数 ( 缺省为 2) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | DistInsStrcT_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## ErrorCheckSet_Stru类

- Kind: `class`
- API name: `ErrorCheckSet_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-ErrorCheckSet_Stru%E7%B1%BB.htm
- Content checksum: `64b9e7b9509fe2acf5f926d8dd3aa23f32f2b1125174853ac105d50ac0fcda93`

## ErrorCheckSet_Stru 类

错误检查设置信息

构造函数： public ErrorCheckSet_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CheckError | double | 可读写，错误阈值 |
| ClosedCheck | sbyte | 可读写，封闭性检查 |
| ErrorValueCheck | sbyte | 可读写，高程赋值错检查 |
| FieldNo | short | 可读写，高程字段 |
| InterCheck | sbyte | 可读写，与其他线段相交检查 |
| JumpValueCheck | sbyte | 可读写，高程跳跃值检查 |
| OwnerInterCheck | sbyte | 可读写，自相交检查 |
| SaveCheckResult | sbyte | 可读写，保存检查结果 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | ErrorCheckSet_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## ErrorDesctbl_Stru类

- Kind: `class`
- API name: `ErrorDesctbl_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-ErrorDesctbl_Stru%E7%B1%BB.htm
- Content checksum: `5110a2c8d6c3e1b7a16d32ec9d05ad3e8ffea708d4a4fd1cda7264bc58a4e830`

## ErrorDesctbl_Stru 类

错误描述表

构造函数： public ErrorDesctbl_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| cErrorType | sbyte | 可读写，错误类型 |
| CrossLinNo | int | 可读写，所交线号 .( 仅在 INERTLINE 有意义 ) |
| CrossPnt | Dot | 可读写，错误交点 .( 仅在 OWNERINTER 或 INERTLINE 有意义 ) |
| LinNo | int | 可读写，线号 |
| MultipleGap | short | 可读写，是原始等高距的倍数 .( 仅在 VALUEJUMP 有意义 ) |
| nErrorCode | int | 可读写，错误代码 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | ErrorDesctbl_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## FloodAnalyze_Stru类

- Kind: `class`
- API name: `FloodAnalyze_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-FloodAnalyze_Stru%E7%B1%BB.htm
- Content checksum: `2905559cc4b748a29ae86280af57cac5a0ae54528c47323be0fa5d9d5f572850`

## FloodAnalyze_Stru 类

淹没分析参数

构造函数： public FloodAnalyze_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BstFileName | string | 可读写，需溃口分析 ( 如无需溃口分析 , 可以传空字符串 ) |
| DikFileName | string | 可读写，堤防文件名 |
| HydFileName | string | 可读写，水文观测数据 |
| HydHeight | double | 可读写，指定水位 |
| IsHydAnalyze | bool | 可读写， true: 水漫分析 ; false: 简单淹没 . |
| IsSmoothReg | bool | 可读写，输出是否光滑 |
| IsTraceWaterShed | bool | 可读写，是否追踪水域 |
| MergeColNo | int | 可读写，淹没区域颜色号 |
| NoMergeColNo | int | 可读写，未淹没区域颜色号 |
| WaterColNo | int | 可读写，水域颜色号 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | FloodAnalyze_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## Graph3DParam_Stru类

- Kind: `class`
- API name: `Graph3DParam_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-Graph3DParam_Stru%E7%B1%BB.htm
- Content checksum: `8a5077b50508059fce75dd459ae3b5601399c201328ae3cfe68d4a2791a34f35`

## Graph3DParam_Stru 类

三维渔网立体图参数

构造函数： public Graph3DParam_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| GraType | short | 可读写，立体图类型 |
| PrjType | short | 可读写，立体图投影类型 |
| XyStNo | short | 可读写，步长号 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | Graph3DParam_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetF3dPar() | double[] | 获取立体图参数 | 无 |
| SetF3dPar( double[] newVal ) | 无 | 设置立体图参数 | double[] |

## InBILParam_Stru类

- Kind: `class`
- API name: `InBILParam_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-InBILParam_Stru%E7%B1%BB.htm
- Content checksum: `47a0b9e3ce672a3a5e4e36d71ec88ec61c788c66fd642c2b05fd090bd203a9be`

## InBILParam_Stru 类

导入 BIL 信息结构

构造函数： public InBILParam_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| EnlargeCeff | float | 可读写，高程放大因子 ( 缺省可赋 0) |
| MoveCeff | float | 可读写，高程偏移因子 ( 缺省可赋 0) |
| PixelType | sbyte | 可读写，像元类型 ( 0: 无符号整数 (16 或 32 位 );1: 有符号整数 (16 或 32 位 );2:32 位浮点数 ;3: 64 位浮点数 ;) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | InBILParam_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## KringParmStrcT_Stru类

- Kind: `class`
- API name: `KringParmStrcT_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-KringParmStrcT_Stru%E7%B1%BB.htm
- Content checksum: `bada4c62861cefd17df22e62ca359adad85255dad5bda41683edd963238e105b`

## KringParmStrcT_Stru 类

克立金插值模型参数

构造函数： public KringParmStrcT_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| dfAngle | double | 可读写，异向性参数 : 主轴与 X 轴向夹角 ( 缺省为 0). |
| dfcValue | double | 可读写，基台值 ( 缺省设为高程数据的总变差即 :(Z-Z 均值 ) 的平方和 ). |
| dferrValue | double | 可读写，测量误差效应值 ( 缺省为 0). |
| dfmErrValue | double | 可读写，微结构误差效应值 ( 缺省为 0). |
| dfRatio | double | 可读写，数据各向几何异性之比率 ( 缺省为 1 表示数据各向同性 ). |
| dfRaudisA | double | 可读写，变程数据值 (A 缺省设为数据点最小包围矩形对角线的一半长度 ). |
| nDrift | short | 可读写，漂移次数 (0/1/2/3 有效 )( 缺省为 0). |
| nKringTyp | short | 可读写，克立金插值模型 (0/1/2: 幂指数 / 线性 / 球状模型 ). |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | KringParmStrcT_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## LabelFont_Stru类

- Kind: `class`
- API name: `LabelFont_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-LabelFont_Stru%E7%B1%BB.htm
- Content checksum: `faa5365e75409c71530b1bcc5ef8b494392d9a4668e12f69ce642bd17a8e6c7d`

## LabelFont_Stru 类

高程注记用字体数据结构

构造函数： public LabelFont_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ColorNo | int | 可读写，颜色号 |
| FixSize | float | 可读写，尺寸 |
| FontNo | short | 可读写，字体号 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | LabelFont_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## LabelFormat_Stru类

- Kind: `class`
- API name: `LabelFormat_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-LabelFormat_Stru%E7%B1%BB.htm
- Content checksum: `4c208f48d1199d627226e2f6a1208a07969454be65be35a1ecb178a5ed458493`

## LabelFormat_Stru 类

高程注记用格式数据结构

构造函数： public LabelFormat_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AbsFlag | bool | 可读写，绝对值标志 |
| CommaFlag | bool | 可读写，采用千位分隔符号 |
| DigitNum | short | 可读写，数据小数位数 |
| FormatNo | int | 可读写，格式标号 (0/1/2: 定点 / 科学 / 通常 ) |
| LogFlag | int | 可读写，取对数标志 (0/1/2: 未取对数 /10 为底 / 自然对数 ) |
| Prefix | string | 可读写，前缀符号 |
| Suffix | string | 可读写，后缀符号 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | LabelFormat_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## LOOKUPTBLPAD_Stru类

- Kind: `class`
- API name: `LOOKUPTBLPAD_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-LOOKUPTBLPAD_Stru%E7%B1%BB.htm
- Content checksum: `95df6296fb20ba6b6c70a016f45ab2e79d4f9b5949743eef6c284718c5b1d993`

## LOOKUPTBLPAD_Stru 类

查找表参数开关

构造函数： public LOOKUPTBLPAD_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DefWeight | double | 可读写，缺省权值 |
| RealCode | sbyte | 可读写， 0/1, 查找表支持转换 Code 标志 . |
| Weight | sbyte | 可读写， 0/1, 查找表支持权重标志 . |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | LOOKUPTBLPAD_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## LOOKUPTBLSTRU_Stru类

- Kind: `class`
- API name: `LOOKUPTBLSTRU_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-LOOKUPTBLSTRU_Stru%E7%B1%BB.htm
- Content checksum: `7e180dd934baae3cbd36b96fc672634de5082530d6a61d4e09872f570d99f459`

## LOOKUPTBLSTRU_Stru 类

查找表的数据结构

构造函数： public LOOKUPTBLSTRU_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Code | double | 可读写 |
| RealCode | double | 可读写 |
| Weight | double | 可读写 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | LOOKUPTBLSTRU_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MathFuncOBJ类

- Kind: `class`
- API name: `MathFuncOBJ`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-MathFuncOBJ%E7%B1%BB.htm
- Content checksum: `9287f7993173bdd4a263a8fbbd96b74f5161d0e1b86ca835c942f0691cbf212c`

## MathFuncOBJ 类

数学函数运算表达式类

构造函数： public MathFuncOBJ();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CalValue( ref double datVal ) | double | 由已构建的数学函数运算表达式对象计算给定参数下的表达式值 | datVal |
| Dispose() | 无 | 销毁对象 | 无 |
| Init( string mathStr, string[] varList ) | Int 返回值小于等于 0 失败 | 构建数学函数运算表达式 | mathStr varList |

## MBSplineParamStrcT_Stru类

- Kind: `class`
- API name: `MBSplineParamStrcT_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-MBSplineParamStrcT_Stru%E7%B1%BB.htm
- Content checksum: `79e70ff0c12d50d6ab3bfa323f2fa3cf7e432852b4bdb46b9b69004cd02fef27`

## MBSplineParamStrcT_Stru 类

多层 B-Spline 控制参数结构

构造函数： public MBSplineParamStrcT_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| bIsCalInValidCtrlPnt | bool | 可读写，是否计算无效的控制点 . |
| CalM | int | 可读写，初始 M |
| CalN | int | 可读写，初始 N |
| nLayerNum | short | 可读写，多层 B-Spline 控制层数 . |
| nXCtrlNum | short | 可读写， x 方向初始层控制网格数 . |
| nYCtrlNum | short | 可读写， y 方向初始层控制网格数 . |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MBSplineParamStrcT_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MeshingParamStrcT_Stru类

- Kind: `class`
- API name: `MeshingParamStrcT_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-MeshingParamStrcT_Stru%E7%B1%BB.htm
- Content checksum: `265dac548ab37d302ae11dafc3e4f72ffad3ca23461464ae2a552982e76a431a`

## MeshingParamStrcT_Stru 类

网格化处理参数结构

构造函数： public MeshingParamStrcT_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DemInfo | DemInfoStrcT_Stru | 可读写，网格高程数据信息结构 |
| DistParam | DistInsStrcT_Stru | 可读写，离散数据搜索结构 |
| KringParam | KringParmStrcT_Stru | 可读写，克立金插值模型参数 |
| MBSplineParam | MBSplineParamStrcT_Stru | 可读写，多层 B-Spline 控制参数结构 |
| Method | RasMeshingMethod | 可读写，离散数据网格化方法 |
| SearchParam | SearchDatStrcT_Stru | 可读写，离散数据搜索结构 |
| XCellSize | double | 可读写， X 栅格尺寸大小 |
| YCellSize | double | 可读写， Y 栅格尺寸大小 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MeshingParamStrcT_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MsClassInfo_Stru类

- Kind: `class`
- API name: `MsClassInfo_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-MsClassInfo_Stru%E7%B1%BB.htm
- Content checksum: `396895d94a2c72d55ca1484f23c502b3144d379122956888204b19a0a1c1619c`

## MsClassInfo_Stru 类

分类信息

构造函数： public MsClassInfo_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| B | sbyte | 可读写， RGB 的 B 值 |
| ClsName | string | 可读写，分类名 |
| ClsValue | sbyte | 可读写，分类值 |
| Description | string | 可读写，描述 |
| G | sbyte | 可读写， RGB 的 G 值 |
| R | sbyte | 可读写， RGB 的 R 值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MsClassInfo_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## OutBILParam_Stru类

- Kind: `class`
- API name: `OutBILParam_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-OutBILParam_Stru%E7%B1%BB.htm
- Content checksum: `5c2483cc25e879136844843d7211352b8e5cc0e7c52b66c579312d953f49ae4f`

## OutBILParam_Stru 类

导出 BIL 信息结构

构造函数： public OutBILParam_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ByteOrderNo | sbyte | 可读写，字节顺序 ( 取值 0/1, Intel/Motorola) |
| EnlargeCeff | float | 可读写，高程放大因子 ( 缺省可赋 0) |
| InvalidZValue | float | 可读写，高程无效值 ( 缺省可赋 0) |
| MoveCeff | float | 可读写，高程偏移因子 ( 缺省可赋 0) |
| PixelBits | sbyte | 可读写，像元位数 ( 取值 8,16,32,64) |
| PixelType | sbyte | 可读写，像元类型 ( 同导入结构 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | OutBILParam_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## PostMapInfo_Stru类

- Kind: `class`
- API name: `PostMapInfo_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-PostMapInfo_Stru%E7%B1%BB.htm
- Content checksum: `92f255e16e94a09c573c94338eb8ae567f02dff9d2625fe0522d62e0308e68bc`

## PostMapInfo_Stru 类

总标注信息

构造函数： public PostMapInfo_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AngleColNo | int | 可读写， angle (0,1,2,3--NULL) |
| ClassColNo | int | 可读写，分类号 (0,1,2) |
| ClassInf | ClassInfo_Stru [] | 可读写，分类信息 ( 最大不超过 30) |
| ClassMethod | int | 可读写，分类方法标号 .(0,1,2) |
| ClassNum | int | 可读写，分类数 |
| DefSymAngle | double | 可读写，缺省角度 |
| DefSymInf | DefaultSymbolInfo_Stru | 可读写，缺省符号信息 |
| FixSize | double | 可读写，固定尺寸 |
| LabelAngle | double | 可读写， Label Angle |
| LabelColNo | int | 可读写， Label (0,1,2,3--NULL) |
| LabelExtremumFlag | bool | 可读写，是否标识等值区内极值 |
| LabelFmt | LabelFormat_Stru | 可读写，标注格式信息 |
| LabelFnt | LabelFont_Stru | 可读写，标注字体信息 |
| LabelPosType | int | 可读写，位置类型 (0--5) |
| LabelXMove | double | 可读写， X Move |
| LabelYMove | double | 可读写， Y Move |
| OutputToAttrFlag | bool | 可读写，是否输出标注至属性字段 |
| PostXInterval | int | 可读写， X 方向间隔 |
| PostYInterval | int | 可读写， Y 方向间隔 |
| ScaleSizeInf | ScaleInfo_Stru | 可读写，缩放信息 |
| ShowLegendFlag | bool | 可读写，显示图例 |
| SizeType | int | 可读写，尺寸类型 .(0,1) |
| SymbolColNo | int | 可读写， Symbol(0,1,2,3--NULL) |
| XCoorColNo | int | 可读写， X Coor(0,1,2) |
| YCoorColNo | int | 可读写， Y Coor(0,1,2) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | PostMapInfo_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## RSImgTrans_Stru类

- Kind: `class`
- API name: `RSImgTrans_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-RSImgTrans_Stru%E7%B1%BB.htm
- Content checksum: `92c2386eed11b5beae18587ee52b604896b89b2cbc8d7a2bbdddc5dd0b421871`

## RSImgTrans_Stru 类

栅格数据转换输出参数

构造函数： public RSImgTrans_Stru();

### 字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| BlockXSize | int | 分块 X 大小 缺省为 128 |
| BlockYSize | int | 分块 Y 大小 缺省为 128 |
| CompressQuality | int | 压缩质量 缺省为 75 |
| CompressType | string | 压缩方式 NONE/JPEG/LZW/PACKBITS/DEFLATE 缺省为 NONE |
| InterLeave | string | 文件字节顺序 只针对 RAW 和 ENVI 格式 BIL/BIP/BSQ 缺省为 BSQ |
| Interpolate | int | 金字塔重采样方式 0-- 最临近 1-- 双线性 2-- 双三次 |
| IsBuildPyraid | bool | 是否建立金字塔 缺省为 true ， true-- 是 false-- 否 |
| IsCalStatasics | bool | 是否计算统计信息 缺省为 true ， true-- 是 false-- 否 |
| StaSampleRate | int | 计算统计信息间隔 缺省为 1 |
| TopPyraidColSize | int | 顶层金字塔列值 缺省为 255 |
| TopPyraidRowSize | int | 顶层金字塔行值 缺省为 255 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | RSImgTrans_Stru | 克隆对象 | 无 |

## ScaleInfo_Stru类

- Kind: `class`
- API name: `ScaleInfo_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-ScaleInfo_Stru%E7%B1%BB.htm
- Content checksum: `05e397d7171001fa5decd8d7b69f48aba19482ea93ec9acad3f790c1c69eb6f2`

## ScaleInfo_Stru 类

符号比例缩放

构造函数： public ScaleInfo_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| HeightColumnNo | int | 可读写，高程数据列编号 .(0,1,2) |
| MaxSize | double | 可读写，尺寸最大值 |
| MaxZValue | double | 可读写，高程最大值 |
| MinSize | double | 可读写，尺寸最小值 |
| MinZValue | double | 可读写，高程最小值 |
| ScaleMethod | int | 可读写，缩放方法标号 .(0,1) |
| UseLimitFlag | bool | 可读写，使用最值标志 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | ScaleInfo_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## SearchDatStrcT_Stru类

- Kind: `class`
- API name: `SearchDatStrcT_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-SearchDatStrcT_Stru%E7%B1%BB.htm
- Content checksum: `6db3c117eff88b3a85d99e4033ad10e0774b7eb770389c54633ffb8eff70b858`

## SearchDatStrcT_Stru 类

离散数据搜索结构

构造函数： public SearchDatStrcT_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| fRadius | double | 可读写，最大搜索圆半径 ( 初始可以为数据点最小包围矩形对角线的一半长度 ). |
| nDotPerSec | short | 可读写，每扇区使用的最多点数 . |
| nMaxNullSec | short | 可读写，最多允许的空扇区 ( 无效扇区 ) 数 . |
| nMinAllDot | short | 可读写，允许最少使用的总点数 ( 少于设定点数该点无效 ). |
| nSeekWay | short | 可读写，搜索方式 (1\2\3\4--> 所有点 \K- 临近 \ 四方向 \ 八方向 ). |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | SearchDatStrcT_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## SEPRATORSTRU_Stru类

- Kind: `class`
- API name: `SEPRATORSTRU_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-SEPRATORSTRU_Stru%E7%B1%BB.htm
- Content checksum: `0c434241b4e0fce72a31426901b6a28e0fe8b60003109a12de0a2a66310f354d`

## SEPRATORSTRU_Stru 类

分隔符

构造函数： public SEPRATORSTRU_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ch | sbyte | 可读写，其他符号 |
| comma | bool | 可读写，逗号 |
| other | bool | 可读写，其他 |
| semi | bool | 可读写，分号 |
| space | bool | 可读写，空格 |
| suc | bool | 可读写，连续分分隔符号参与分隔 |
| tab | bool | 可读写， TAB 键 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | SEPRATORSTRU_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## SlopLinParam_Stru类

- Kind: `class`
- API name: `SlopLinParam_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-SlopLinParam_Stru%E7%B1%BB.htm
- Content checksum: `b4fdf46ee2a78208d33d574bacabce22704286cd9673cb35d969cc9625e6abfb`

## SlopLinParam_Stru 类

示坡线线型参数结构

构造函数： public SlopLinParam_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| fxScal | float | 可读写， X 系数 |
| fyScal | float | 可读写， Y 系数 |
| nSltp | short | 可读写，线型 |
| nSubSltp | sbyte | 可读写，辅助线型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | SlopLinParam_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## StaShape_Stru类

- Kind: `class`
- API name: `StaShape_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-StaShape_Stru%E7%B1%BB.htm
- Content checksum: `2f6598235c16ffad51f5adc19c1a43952b86827d2ff2790aca069f39107da228`

## StaShape_Stru 类

邻域形状参数结构

构造函数： public StaShape_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnnulusGRadius | double | 可读写，环形外半径 |
| AnnulusLRadius | double | 可读写，环形内半径 |
| CircleRadius | double | 可读写，圆形半径 |
| nStatShape | short | 可读写，邻域形状 0/1/2/3: 矩形 / 圆形 / 楔形 / 环形 |
| RectHeight | double | 可读写，矩形高度 |
| RectWidth | double | 可读写，矩形宽度 |
| WedgeBegAngle | double | 可读写，楔形起始角度 |
| WedgeEndAngle | double | 可读写，楔形终止角度 |
| WedgeRadius | double | 可读写，楔形半径 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | StaShape_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## TextFormat_Stru类

- Kind: `class`
- API name: `TextFormat_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-TextFormat_Stru%E7%B1%BB.htm
- Content checksum: `c2f5127785ca6dd5ce6a741195a11d12fa2549883305c143f2edf56394ccadff`

## TextFormat_Stru 类

导入文本格式

构造函数： public TextFormat_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BegColNo | short | 可读写，导入起始列号 ( 从 1 开始 ) |
| BegRowNo | short | 可读写，导入起始行号 ( 从 1 开始 ) |
| SepStru | SEPRATORSTRU_Stru | 可读写，分隔符 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | TextFormat_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## TraceInfo_Stru类

- Kind: `class`
- API name: `TraceInfo_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-TraceInfo_Stru%E7%B1%BB.htm
- Content checksum: `1a6960c3539d2b8c13068cd4007e584a60b24d7f8cfadd170859a9f85e769f06`

## TraceInfo_Stru 类

分类追踪区间

构造函数： public TraceInfo_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Code | int | 可读写，分类编码 ( 从 1 开始 ,0 预留为无效值或非区间内点 ) |
| FieldSetName | string | 可读写， VAT 属性字段名称集合 |
| lRegColorNo | int | 可读写，制图输出区域颜色号 |
| MaxValue | double | 可读写，最大值 |
| MinValue | double | 可读写，最小值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | TraceInfo_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## TraceSection_Stru类

- Kind: `class`
- API name: `TraceSection_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-TraceSection_Stru%E7%B1%BB.htm
- Content checksum: `2f018c6809167792929f7caf6a1fc32f09b04d4b368289a06c63766429d07691`

## TraceSection_Stru 类

剖面分析制图结构

构造函数： public TraceSection_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| m_bCLabelOut | bool | 可读写，转折点坐标标注 |
| m_bDatAscIIOut | bool | 可读写，插值数据存盘 |
| m_cAxisPrm | LinInfo | 可读写，转折点轴线参数 |
| m_cLabelFmt | LabelFormat_Stru | 可读写，转折点标注格式 |
| m_cLabelFnt | LabelFont_Stru | 可读写，转折点标注字体 |
| m_FileName | string | 可读写，存盘文件名 |
| m_InsDlt | double | 可读写，剖面插值步距值 |
| m_OpTypeCod | short | 可读写，处理类型 (1: 与区求交 .2: 与线求交 .3: 仅处理剖面 ) |
| m_xAxisPrm | LinInfo | 可读写， X 轴线参数 |
| m_xDeltVal | double | 可读写， X 轴间距 |
| m_xDirScal | double | 可读写， X 向缩放比例 |
| m_xDistVal | double | 可读写， X 向距离 |
| m_xEndVal | double | 可读写， X 轴终点 |
| m_xLabelFmt | LabelFormat_Stru | 可读写， X 轴标注格式 |
| m_xLabelFnt | LabelFont_Stru | 可读写， X 轴标注字体 |
| m_xStartVal | double | 可读写， X 轴起点 |
| m_yAxisPrm | LinInfo | 可读写， Y 轴线参数 |
| m_yDeltVal | double | 可读写， Y 轴间距 |
| m_yEndVal | double | 可读写， Y 轴终点 |
| m_yLabelFmt | LabelFormat_Stru | 可读写， Y 轴标注格式 |
| m_yLabelFnt | LabelFont_Stru | 可读写， Y 轴标注字体 |
| m_yStartVal | double | 可读写， Y 轴起点 |
| m_zDirScal | double | 可读写， Z 向缩放比例 |
| m_zHeghtVal | double | 可读写， Z 向高度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## VecToRasPARAM_Stru类

- Kind: `class`
- API name: `VecToRasPARAM_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-VecToRasPARAM_Stru%E7%B1%BB.htm
- Content checksum: `35602cc8d78080abb2e9a37ca65ea3e080a32f8c3d7438bca0c86ad8ff1cce57`

## VecToRasPARAM_Stru 类

矢量转栅格的信息

构造函数： public VecToRasPARAM_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BkCode | double | 可读写，图象文件的背景色 |
| CellType | RasDataType | 可读写，图像象元数据类型 ( 仅支持 8 、 16 、 32 位整数及单精度和双精度浮点型数据 ) |
| CodeFldNo | short | 可读写， code 字段的序号 ,codeFldNo 小于 0 的时候 , 利用图元的颜色 |
| Col | int | 可读写，矢量数据栅格化列数 |
| IsOneBite | bool | 可读写，是否进行 2 值化 |
| MinRate | VectorToRasMinRate | 可读写，在转换区的时候，孤立边界小格子保留所需要的比率 |
| Row | int | 可读写，矢量数据栅格化行数 |
| XMax | double | 可读写，栅格化矢量数据 X 终止坐标 |
| XMin | double | 可读写，栅格化矢量数据 X 起始坐标 |
| XStep | double | 可读写，栅格化矢量数据 X 向步长 |
| YMax | double | 可读写，栅格化矢量数据 Y 终止坐标 |
| YMin | double | 可读写，栅格化矢量数据 Y 起始坐标 |
| YStep | double | 可读写，栅格化矢量数据 Y 向步长 . |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | VecToRasPARAM_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## ViewLineParam_Stru类

- Kind: `class`
- API name: `ViewLineParam_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-ViewLineParam_Stru%E7%B1%BB.htm
- Content checksum: `1c26106228f2016193d92661def182d106f86e9f2fe733a806a7c7dafc043306`

## ViewLineParam_Stru 类

通视中线参数

构造函数： public ViewLineParam_Stru();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | ViewLineParam_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## ViewLineRectParam_Stru类

- Kind: `class`
- API name: `ViewLineRectParam_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-ViewLineRectParam_Stru%E7%B1%BB.htm
- Content checksum: `0ac5288d7161752a65ada2b09f3fdd06c0b1899ec2efcb50792f789453061eab`

## ViewLineRectParam_Stru 类

视线范围参数

构造函数： public ViewLineRectParam_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| dAngle | double | 可读写，视张角 |
| dFar | double | 可读写，远平面 |
| dNear | double | 可读写，近平面 |
| dResPect | double | 可读写，宽高比 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | ViewLineRectParam_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## ViewPnt_Stru类

- Kind: `class`
- API name: `ViewPnt_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-ViewPnt_Stru%E7%B1%BB.htm
- Content checksum: `c8ef6680dcb5e4bc7bef47b3ba78c11b911b0afcaa2e382961ec23bbf6506773`

## ViewPnt_Stru 类

通视中观察点 / 视点参数

构造函数： public ViewPnt_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Azimuth | double | 可读写，方位角 [0,360] |
| Height | double | 可读写，高度 |
| Obliquity | double | 可读写，倾角 [0,90] |
| Offset | double | 可读写，偏移 |
| Pnt | Dot | 可读写，点平面坐标 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | ViewPnt_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## ZVelStrcT_Stru类

- Kind: `class`
- API name: `ZVelStrcT_Stru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/1-ZVelStrcT_Stru%E7%B1%BB.htm
- Content checksum: `4c43388dff9a8ada08840486480e4734da5f9e97c16bb84cbe101757df755265`

## ZVelStrcT_Stru 类

等值线层结构

构造函数： public ZVelStrcT_Stru();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| fZdem | double | 可读写，等值线层值 |
| linf | LinInfo | 可读写，等值线图形参数 |
| mskOn | sbyte | 可读写，该层注记开关 . |
| rinf | RegInfo | 可读写，填充区图形参数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | ZVelStrcT_Stru | 克隆对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MathMorphologyType枚举

- Kind: `enum`
- API name: `MathMorphologyType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-MathMorphologyType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `bcbe5d52acc3a86ea97301bfd9ca0dcc6aa6a4d9ea38312e879ae853ed541fbe`

## MathMorphologyType 枚举

### 成员

| 成员 | 说明 |
| --- | --- |
| CLOSING_OPERATION | 闭运算 |
| CORRODE_OPERATION | 腐蚀运算 |
| EXPAND_OPERATION | 膨胀运算 |
| GRADIENT_CHECK | 梯度检测 |
| INNERBOUNDARY_CHECK | 内边界检测 |
| OPENING_OPERATION | 开运算 |
| OUTERBOUNDARY_CHECK | 外边界检测 |
| SEQTHINNING_OPERATION | 序贯同伦形态细化 |
| SHAPEFASTKEEPTHINNING_OPERATION | 保形快速形态细化 |
| SHAPEFASTTHINNING_OPERATION | 快速形态细化 |
| SHAPEKEEPTHINNING_OPERATION | 保形形态细化 |
| THINNING_OPERATION | 细化运算 |

## MatrixFeatureParamType枚举

- Kind: `enum`
- API name: `MatrixFeatureParamType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-MatrixFeatureParamType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `041caf18bbed4daeb7b8e67d02069ec3e406688493e325b41741a4e8033687b1`

## MatrixFeatureParamType 枚举

共生矩阵纹理分析 纹理特征参数

### 成员

| 成员 | 说明 |
| --- | --- |
| MatrixAsm | 角二矩阵 |
| MatrixContrast | 对比度 |
| MatrixCorrelation | 相关性 |
| MatrixDissimilarity | 非相似度 |
| MatrixEntropy | 熵 |
| MatrixGLDVAsm | GLDV 角二矩阵 |
| MatrixGLDVContrast | GLDV 对比度 |
| MatrixGLDVEntropy | GLDV 熵 |
| MatrixGLDVMean | GLDV 均值 |
| MatrixHomogeneity | 同质度 |
| MatrixMean | 均值 |
| MatrixStdv | 标准偏差 |

## MatrixGrayPressType枚举

- Kind: `enum`
- API name: `MatrixGrayPressType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-MatrixGrayPressType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `6fc12191f50c2cae689ca937441645a2867282e592a8ed33f88d38ff425cc4b8`

## MatrixGrayPressType 枚举

共生矩阵纹理分析 灰度级压缩等级

### 成员

| 成员 | 说明 |
| --- | --- |
| MatrixNonePress | 灰度级不压缩 |
| MatrixPressTo128 | 灰度级压缩为 128 |
| MatrixPressTo16 | 灰度级压缩为 16 |
| MatrixPressTo256 | 灰度级压缩为 256 |
| MatrixPressTo32 | 灰度级压缩为 32 |
| MatrixPressTo64 | 灰度级压缩为 64 |
| MatrixPressTo8 | 灰度级压缩为 8 |

## RasColorCombineType枚举

- Kind: `enum`
- API name: `RasColorCombineType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-RasColorCombineType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `f1742bf836e1972f88f694678383009fcc6d0fb120b6a01532583267dbe7a426`

## RasColorCombineType 枚举

色彩模型合成方式

### 成员

| 成员 | 说明 |
| --- | --- |
| RsHLSCombine | HLS 分解 |
| RsHSVCombine | HSV 分解 |
| RsRGBCombine | RGB 分解 |

## RasColorSlipType枚举

- Kind: `enum`
- API name: `RasColorSlipType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-RasColorSlipType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `bd2d8fa9a90a89771d01d08e0c27fd95cede2dcc935dea5489e9752412f6e32a`

## RasColorSlipType 枚举

色彩模型分解方式

### 成员

| 成员 | 说明 |
| --- | --- |
| RsHSVSlip | HSV 分解 |
| RsIHSSlip | IHS 分解 |
| RsRGBSlip | RGB 分解 |

## RasColorTransType枚举

- Kind: `enum`
- API name: `RasColorTransType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-RasColorTransType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `67e133f21636aef6d5edd29b1513a7ab645138c78e51a9887422a8452734f413`

## RasColorTransType 枚举

色彩模型变换方式

### 成员

| 成员 | 说明 |
| --- | --- |
| RsIHStoRGB | RsIHStoRGB |
| RsPaltoRGB | RsPaltoRGB |
| RsRGBtoIHS | RsRGBtoIHS |
| RsRGBtoPal | RsRGBtoPal |

## RasCoordsysType枚举

- Kind: `enum`
- API name: `RasCoordsysType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-RasCoordsysType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `c5d966347445dee92957c13f300f0187d0111d64fcdd0f31191fee5d9e1e3715`

## RasCoordsysType 枚举

坐标系统类型

### 成员

| 成员 | 说明 |
| --- | --- |
| RsIMGCoordType | 图像方式 |
| RsMAPcoordType | 图形方式 |

## RasFilterEnumType枚举

- Kind: `enum`
- API name: `RasFilterEnumType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-RasFilterEnumType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `770b0e5e1a2c28d1709a501168d89d5f70d282893b857e8da8dfbd4e03b1a9bc`

## RasFilterEnumType 枚举

滤波类型

### 成员

| 成员 | 说明 |
| --- | --- |
| BIBUN1H | 横向微分 |
| BIBUN1V | 纵向微分 |
| BIBUN2 | 双向微分 |
| CMEDIA33 | 十字中值 3x3 滤波 |
| FILE33 | 均值 3x3 滤波 |
| FILE55 | 均值 5x5 滤波 |
| FRCHEN | FRCHEN 滤波 |
| KIRSCH | KIRSCH 滤波 |
| LAPLAC1 | LAPLAC1 |
| LAPLAC2 | LAPLAC2 |
| MAXMODIFIL33 | 最大值 3x3 滤波 |
| MEDIAN33 | 中值 3x3 滤波 |
| MEDIAN55 | 中值 5x5 滤波 |
| MINMODIFIL33 | 最小值 3x3 滤波 |
| NJIB1 | 二次微分 1 |
| NJIB2 | 二次微分 2 |
| NJIB3 | 二次微分 3 |
| PREWITT | PREWITT 滤波 |
| ROBERTS | ROBERTS 滤波 |
| ROBINS | ROBINS 滤波 |
| SELAVR | 局域平滑滤波 |
| SOBEL | SOBEL 滤波 |

## RasFTFilterEnumType枚举

- Kind: `enum`
- API name: `RasFTFilterEnumType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-RasFTFilterEnumType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `0a85f62b056fe32805fd487a19093d781c664e63cacc6748244f8598bf526869`

## RasFTFilterEnumType 枚举

FT 滤波类型

### 成员

| 成员 | 说明 |
| --- | --- |
| HighPass | 高通滤波 |
| LowPass | 低通滤波 |
| StripPass | 带通滤波 |
| StripRestrain | 带阻滤波 |

## RasFusionAssessedType枚举

- Kind: `enum`
- API name: `RasFusionAssessedType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-RasFusionAssessedType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `252a97d209551c261d384e944e0a8e7296cb7ba6ec029b6605686c0a494bc1ff`

## RasFusionAssessedType 枚举

融合质量评价指标

### 成员

| 成员 | 说明 |
| --- | --- |
| RsCorCoefficient | 相关系数 |
| RsDevExponent | 偏差指数 |
| RsEntropy | 信息熵 |
| RsMeanGrad | 平均梯度 |
| RsMeanValue | 平均值 |
| RsStdDeviation | 标准差 |

## RasFusionType枚举

- Kind: `enum`
- API name: `RasFusionType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-RasFusionType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `6f2f88fee86d173f1fb9fb749c6210800d551326fc110ddbb5d44074d86c12db`

## RasFusionType 枚举

融合方法

### 成员

| 成员 | 说明 |
| --- | --- |
| RsIHSFusion | IHS 融合 |
| RsPCAFusion | 主成分融合 |
| RsTrousFusion | 小波特征融合 |
| RsTrousIHS | PCA 融合 |
| RsWeightFusion | 小波 IHS 融合 |

## RasGeoCorrectMode枚举

- Kind: `enum`
- API name: `RasGeoCorrectMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-RasGeoCorrectMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `e1b87e227a413cd9d54ce359f5d74ab7b8d0db1b28d706204260f1483ed58d97`

## RasGeoCorrectMode 枚举

几何校正模型

### 成员

| 成员 | 说明 |
| --- | --- |
| MDDULE_SPOT_P_CCD_MODE | SPOT-PAN 变换 |
| MODULE_AFFINE_MODE | 仿射变换 |
| MODULE_CBERS_CCD_MODE | CBRES-CCD 变换 |
| MODULE_DLT_MODE | DLT 变换 |
| MODULE_FRAME_MODE | 框幅影像变换 |
| MODULE_IKONOS_RPC_MODE | IKONOS-RPC 变换 |
| MODULE_P5_RPC_MODE | CARTOSAT-RPC 变换 |
| MODULE_POLY_MODE | 多项式变换 |
| MODULE_QUICKBIRD_RPC_MODE | QUICK 变换 BIRD-RPC |
| MODULE_SPOT_M_CCD_MODE | SPOT-MSS 变换 |
| TIANHUI_RPC_MODE | 天绘 -RPC 变换 |
| WORLDVIEW2_RPC_MODE | WORLDVIEW2-RPC 变换 |

## RasMeshingMethod枚举

- Kind: `enum`
- API name: `RasMeshingMethod`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-RasMeshingMethod%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `103ca544a59df5d3e459ca9b302e9137a6f1d089280c78acd5d110072c4020a7`

## RasMeshingMethod 枚举

离散数据网格化方法

### 成员

| 成员 | 说明 |
| --- | --- |
| DIST_INS_WEIGHT_METHOD | 距离幂函数反比加权网格化 |
| DIST_INS_WEIGHT_MQS_METHOD | 距离幂反比 MQS 加权网格化 |
| KRIGING_METHOD | Kring 泛克立格法网格化 |
| MBDATA_DIST_WEIGHT_METHOD | 稠密数据高斯距离权网格化 |
| MBDATA_MID_METHOD | 稠密数据中值选取网格化 |
| MUTIL_BSPLINE_METHOD | 多层 B 样条网格化 |
| TIN_TRIANGLE_METHOD | TIN 三角网法网格化 |

## RasMosaicMethod枚举

- Kind: `enum`
- API name: `RasMosaicMethod`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-RasMosaicMethod%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `4fed69707d45f570dcbf3bd4e9505019a1d6dd57a1db8dddcf762e5e6eb9f2fb`

## RasMosaicMethod 枚举

### 成员

| 成员 | 说明 |
| --- | --- |
| CUTLINE_FUNC_CUT_METHOD | 剪切 |
| CUTLINE_FUNC_CUTFEA_METHOD | 剪切并羽化 |
| OVERLAY_FUNC_AVR_METHOD | 平局值 |
| OVERLAY_FUNC_MAX_METHOD | 最小值 |
| OVERLAY_FUNC_MIN_METHOD | 最大值 |
| OVERLAY_FUNC_TOP_METHOD | 覆盖 |

## RasPolyTransform枚举

- Kind: `enum`
- API name: `RasPolyTransform`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-RasPolyTransform%E6%9E%9A%E4%B8%BE.htm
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

## RsEnhanceType枚举

- Kind: `enum`
- API name: `RsEnhanceType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-RsEnhanceType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `6bda2b25f3643594037d709e1590a913af21c9e0ce58b5eab17aec229ebcee03`

## RsEnhanceType 枚举

直方图拉伸方式

### 成员

| 成员 | 说明 |
| --- | --- |
| RsAdaptive | 自适应显示 |
| RsEqualize | 均衡化显示 |
| RsInvert | 反转显示 |
| RsLinear | 线性显示 |
| RsNone | 默认显示 |
| RsNormalize | 正规化显示 |
| RsRoot | 平方根显示 |
| RsSquare | 平方显示 |

## RsJDClassType枚举

- Kind: `enum`
- API name: `RsJDClassType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-RsJDClassType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `3f6c770b26671c504c707cd5e3e46d50b955096d0b54d630231f8f00f60e5731`

## RsJDClassType 枚举

监督分类方式

### 成员

| 成员 | 说明 |
| --- | --- |
| RsBox | 监督的平行六面体分类 |
| RsBPNN | BP 神经网络监督分类 |
| RsGYDist | 监督的广义最小距离分类 |
| RsHRBPNN | 高阶神经网络监督分类 |
| RsLinearDecom | 线性波谱像元分解 |
| RsLVQ2NN | LVQ2 神经网络监督分类 |
| RsMaxLiklihood | 最大似然法监督分类 |
| RsMiniDist | 监督的最小距离分类 |
| RsRBFNN | RBF 神经网络监督分类 |

## VectorToRasMinRate枚举

- Kind: `enum`
- API name: `VectorToRasMinRate`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.RasCommonObj/4-VectorToRasMinRate%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `e543875d139fa349a0ea766589fdc06cb0ba4f5a24bee90a196ee53d50cf8951`

## VectorToRasMinRate 枚举

### 成员

| 成员 | 说明 |
| --- | --- |
| REG_FOUR_PART | 占满格子才保留 |
| REG_ONE_PART | >=25% 就保留 |
| REG_THREE_PART | >=75% 就保留 |
| REG_TWO_PART | >=50% 就保留 |
| REG_ZERO_PART | 只要相交就保留 |
