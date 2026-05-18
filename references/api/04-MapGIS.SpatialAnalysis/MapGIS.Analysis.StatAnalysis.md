# MapGIS.Analysis.StatAnalysis

- Assembly: `04-MapGIS.SpatialAnalysis`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.Analysis.StatAnalysis命名空间

- Kind: `namespace`
- API name: `MapGIS.Analysis.StatAnalysis`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/0-MapGIS.Analysis.StatAnalysis%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `e74c3b9bb3c3fbb3b20edcf245d08676ccba7b7580adb9bb3009d88f85730866`

# MapGIS.Analysis.StatAnalysis 命名空间

统计分析，主要实现对属性及空间信息进行各种类型统计方法的分析。

| 类 | 说明 |
| --- | --- |
| AttributeStatistic | 属性统计类 |
| ClassifyInfo | 字段分类信息 |
| ClusterRes | 聚类分析结果对象 |
| CompCorrelationRes | 复相关分析结果对象 |
| CorrelationRes | 相关分析结果对象 |
| PartCorrelationRes | 偏相关分析结果对象 |
| RegressionRes | 回归分析结果对象 |
| SectionInfo | 分类分段信息 |
| StatAnalysis | 统计分析类 |
| StatisticInfo | 统计字段信息 |
| StatSubTable | 统计分析数据子表对象 |
| StatTable | 统计分析数据表对象 |
| SummaryInfo | 字段汇总信息 |
| TreadSurfaceRes | 趋势面分析结果对象 |

| 枚举 | 说明 |
| --- | --- |
| ClusterDistanceType | 聚类分析距离计算方式 |
| ClusterType | 聚类分析方式 |
| CorrelationType | 相关分析类型 |
| DateStatClassMode | 日期统计分类方式 |
| RegressType | 回归分析类型 |
| StatAnaType | 空间统计分析类型 |
| StatClassMode | 属性统计分析分类模式 |
| StatInParamType | 空间统计分析分析参数类型 |
| StatOutParamType | 空间统计分析结果类型 |
| StatStyle | 属性统计分析统计模式 |
| TimeSequenceSeasonCycType | 季节性预测循环方式 |
| TimeSequenceType | 时间序列分析方式 |

## AttributeStatistic类

- Kind: `class`
- API name: `AttributeStatistic`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/1-AttributeStatistic%E7%B1%BB.htm
- Content checksum: `b45bc9fe82e7346c3c4e4454c61e2d088639c73099984e0e1f88751a23a41946`

## AttributeStatistic 类

属性统计类

构造函数： public AttributeStatistic();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AppendClassifyInfo( ClassifyInfo info ) | int 成功返回分类字段索引大于等于 0 ，失败返回小于 0 | 本函数用来添加分类字段。 说明：不可重复添加同一字段 | info ：指定分类字段分类信息。 |
| AppendStatisticInfo( StatisticInfo info ) | int 成功返回所添加统计信息的索引大于等于 00 ，失败返回小于 0 | 本函数用来添加统计信息。 | info ：指定所有添加统计信息，可以添加重复的统计。 |
| AutoClassifyField( string name, int num ) | ClassifyInfo 成功返回分段信息对象，失败返回 null | 本函数用来对指定字段进行自动分段操作。 | name ：指定进行自动分段的字段名称。 num ：指定分段的段数，当 num=0 时表示采用默认 5 等分段。 |
| CalcSingleValue( string name, int num ) | List<object> 成功返回单值信息列表对象，失败返回 null | 本函数用来对属性记录中的指定字段进行单值统计。 | name ：指定进行单值统计的字段名称。 num ：指定对前 num 条属性记录进行单值统计，当 num=0 时表示对所有属性记录进行单值统计。 |
| ClearClassifyInfos() | bool 成功返回 true ，失败返回 false | 本函数用来清空所有分类字段。 | 无 |
| ClearStatisticInfos() | bool 成功返回 true ，失败返回 false | 本函数用来清空所有统计信息。 | 无 |
| DeleteClassifyInfo( string name ) | bool 成功返回 true ，失败返回 false | 重载 . 本函数用来删除分类字段。 | name ：指定要删除分类字段的名称。 |
| DeleteClassifyInfo( int index ) | bool 成功返回 true ，失败返回 false | 重载 . 本函数用来删除分类字段。 | index ：指定要删除分类字段的索引， index 大于等于 0 。 |
| DeleteStatisticInfo( int index ) | bool 成功返回 true ，失败返回 false | 本函数用来删除指定索引的统计信息。 | index ：指定要删除统计信息的索引， index 大于等于 0 。 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetClassifyInfo( int index ) | ClassifyInfo 成功返回字段分类信息对象，失败返回 null | 本函数用来根据索引获取分类字段的分类信息。 | index ：指定分类字段的索引， index 大于等于 0 。 |
| GetClassifyInfosCount() | int 成功返回大于等于 0 ，失败返回小于 0 | 本函数返回用来获取分类的个数。 | 无 |
| GetStatisticInfo( int index ) | StatisticInfo 成功返回统计信息结构体对象，失败返回 null | 本函数用来获取指定索引的统计信息。 | index ：指定需要获取的统计信息的索引大于等于 0 |
| GetStatisticInfosCount() | int 成功返回大于等于 0 ，失败返回小于 0 | 本函数用来获取统计信息的个数。 | 无 |
| GetStatisticRecord( int index ) | Record 成功返回统计记录，失败返回 null | 本函数用来获取统计结果表的记录。 | index ：指定所以获取记录的索引 |
| GetStatisticRecordCount() | int 成功返回大于等于 0 ，失败返回小于 0 | 本函数用来获取统计结果表的记录数。 | 无 |
| GetStatisticStru() | Fields 成功返回统计结果表的表结构对象，失败返回 null | 本函数用来获取统计结果表的表结构。 | 无 |
| GetSummaryInfo( string name, int num ) | SummaryInfo 成功返回汇总信息结构体对象，失败返回 null | 本函数用来对属性记录中的指定字段进行汇总统计。 | name ：指定进行汇总统计的字段名称。 num ：指定对前 num 条属性记录进行汇总统计，当 num=0 时表示对所有属性记录记录进行汇总统计。 |
| Init( IVectorCls vectorCls, ObjectIDs oIDs ) | bool 成功返回 true ，失败返回 false | 重载 . 本函数用来初始化 AttributeStatistic 类，在新建该类后必须调用三个初始化函数中的其一进行初始化。 | vectorCls ：指定进行属性统计的类对象。 oIDs ：指定进行属性统计记录的 OID 列表，本类将对 OID 列表中指定的属性记录进行属性统计。 |
| Init( IVectorCls vectorCls, string strWhere ) | bool 成功返回 true ，失败返回 false | 重载 . 本函数用来初始化 AttributeStatistic 类，在新建该类后必须调用三个初始化函数中的其一进行初始化。 | vectorCls ：指定进行属性统计的类对象。 strWhere ：指定条件过滤语句，本类将对满足条件过滤语句的属性记录进行属性统计。 |
| Init( RecordSet recordSet ) | bool 成功返回 true ，失败返回 false | 重载 . 本函数用来初始化 AttributeStatistic 类，在新建该类后必须调用三个初始化函数中的其一进行初始化。 | recordSet ：指定进行属性统计的查询结构集对象。 |
| Statistic() | bool 成功返回 true ，失败返回 false | 本函数用来进行统计计算，只有执行了该函数后，才可以获取统计结果。并且该函数调用一次就已经把统计结果计算结束，不需要重复调用。统计结果生成了一张统计结果表，该表的记录数可以通过 GetStatisticRecordCount() 获取，该表的表头可用通过 GetStatisticStru() 获取，该的每一条记录通过 GetStatisticRecord() 获取。示例如下： 如下是需要进行属性统计的记录集： | 年份 | 省份 |GDP | |-----|-----|----| |97 |AA |10 | |97 |BB |11 | |98 |AA |13 | |98 |BB |12 | 添加如下分类信息： | 分类字段名 | 分类模式 | |-----------|---------| | 年份 | 一值一类 | | 省份 | 一值一类 | 并添加如下统计信息： | 统计字段名称 | 统计模型 | |-------------|---------| |GDP | 计数 | 执行属性统计后生产的统计结果表如下所示： | 年份 | 省份 |GDP( 计数 ) | |-------------|-------------|-----------| |97 |AA |1 | |98 |AA |1 | |97 |BB |1 | |98 |BB |1 | | 无 |
| UpdateClassifyInfo( ClassifyInfo info ) | int 成功返回所更新分类字段的索引大于等于 0 ，失败返回小于 0 | 本函数用来对指定分类字段名称的分类字段进行更新。如果指定更新的字段不存在，则添加该字段。 | info ：指定需要更新字段的分类信息。 |
| UpdateStatisticInfo( int index, StatisticInfo info ) | int 成功返回所更加统计信息的索引大于等于 0 ，失败返回小于 0 | 本函数用来更新指定所以的统计信息。 | index ：指定要更新统计信息的同索引， index 大于等于 0 。 info ：指定要更新的统计统计信息。 |

## ClassifyInfo类

- Kind: `class`
- API name: `ClassifyInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/1-ClassifyInfo%E7%B1%BB.htm
- Content checksum: `2db45d8373e47ad15f608884b0e17c4fa50c9d95897f3e900c95e34bb3a67c6a`

## ClassifyInfo 类

字段分类信息

构造函数： public ClassifyInfo(

string name,

FieldType type,

StatClassMode mode

);

| 参数 | 描述 |
| --- | --- |
| name | 指定分类字段名称 |
| type | 指定分类字段类型 |
| mode | 指定分类字段模型 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，字段分类个数属性。 |
| Name | string | 只读，分类字段名称属性。 |
| StatClassMode | StatClassMode | 可读写，字段分类模式属性。当前对象只能是一种分类模式，默认分类模式是 ONEVALUE ，如果中途更改分类模式，之前的分段信息或单值信息将被清空。 |
| Type | FieldType | 只读，分类字段类型属性。 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append( object oneValue ) | int 成功返回所添加分类值的索引大于等于 0 ，失败返回小于 0 | 重载 . 本函数用来添加一值一类分类值。只有当前分类模式是 ONEVALUE 的时候，此函数才有效。 | oneValue ：指定分类值 |
| Append( SectionInfo sectInfo ) | int 成功返回分段信息索引大于等于 0 ，失败返回小于 0 | 重载 . 本函数用来添加分段分类信息。只有当前分类模式是 SECTION 的时候，此函数才有效。 | sectInfo ：指定要添加的分段分类信息 |
| Clear() | bool 成功返回 true ，失败返回 false | 本函数用来清空分类字段分类信息。 | 无 |
| Delete( int index ) | bool 成功返回 true ，失败返回 false | 本函数用来删除指定索引的分类信息。 | index ：指定分类信息的索引， index 大于 0 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetOneValeInfo( int index ) | object 成功返回分类值，失败返回 null | 本函数用来根据指定索引获取的分类值。只有当前分类模式是 ONEVALUE 的时候，此函数才有效。 | index ：指定要获取分类值的索引 |
| GetSectionInfo( int index ) | SectionInfo 成功返回返回分段信息结构体对象，失败返回 null | 本函数用来获取分段分类信息。 | index ：指定需要获取分类信息的索引 |
| Update( int index, object oneValue ) | int 成功返回所更新分类值的索引大于 0 ，失败返回小于 0 | 重载 . 本函数用来更新一值一类分类值。只有当前分类模式是 ONEVALUE 的时候，此函数才有效。 | index ：指定要更新分类值的索引 oneValue ：指定要更新的分类值 |
| Update( int index, SectionInfo sectInfo ) | int 成功返回分段信息索引大于等于 0 ，失败返回小于 0 | 重载 . 本函数用来更新分段分类信息。只有当前分类模式是 SECTION 的时候，此函数才有效。 | index ：指定要更新分段分类信息的索引。 sectInfo ：指定要更新的分段分类信息。 |

## ClusterRes类

- Kind: `class`
- API name: `ClusterRes`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/1-ClusterRes%E7%B1%BB.htm
- Content checksum: `d8867479951739cf2003c63bb35cf03d92f1486682e78e5bf9eb6200d38c71e7`

## ClusterRes 类

聚类分析结果对象

构造函数： public ClusterRes();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Distance | double | 聚类距离 |
| EntityIDs | List<int> | 实体记录索引列表（归并到当前分类的实体列表，已排序） |
| LChild | int | 左孩子类型标识 |
| RChild | int | 右孩子类型标识 |
| TypeID | int | 类别标识 :>=1; 当 typeID<N 时 ,typeID 标识记录索引 (N 标识记录数目 ) |

### 示例

#### ClusterRes 类示例

| C# |  |
| --- | --- |
| using MapGIS.Analysis.StatAnalysis; using MapGIS.GeoDataBase; // 定义变量 ObjectCls objCls = null ; StatAnalysis statAnalysis = null ; StatTable statTable = null ; // 初始化 statAnalysis = new StatAnalysis(); objCls = new ObjectCls(); statTable = new StatTable(); // 打开对象类 objCls.Open( @"gdbp://MapGisLocal/ 统计分析示例数据库 /ocls/ 聚类分析数据 ( 农业生态经济系统 )" ); // 设置统计数据对象 statTable.Initialize(1); statTable.SetOCls(objCls, objCls.Fields); // 聚类分析 statAnalysis.StatType = StatAnaType.Cluster; // 分析方法采用最远距离聚类 statAnalysis.AddInParam(StatInParamType.ClusterType, ClusterType.MaxDistance); // 样本距离选择采用绝对距离 statAnalysis.AddInParam(StatInParamType.ClusterDistanceType, ClusterDistanceType.Abs); // 设置聚类数量 statAnalysis.AddInParam(StatInParamType.ClusterNum, 5); // 聚类分析 statAnalysis.Run(statTable); // 结果保存为 CSV bool rtn = statAnalysis.Save( @"C:\ 聚类分析结果 .csv" ); objCls.Close(); |  |

## CompCorrelationRes类

- Kind: `class`
- API name: `CompCorrelationRes`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/1-CompCorrelationRes%E7%B1%BB.htm
- Content checksum: `d96aa84eea270211132d9e23c0de1f0ded9ea80f58f6af7b7a854c66db4d2148`

## CompCorrelationRes 类

复相关分析结果对象

示例：请参考 CorrelationRes 类示例

构造函数： public CompCorrelationRes();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Coef | double | 相关系数 |
| Entiries | List<string> | 从实体标识符 |
| Entity | string | 主实体标识符 |
| Maxr | double | 最大可信度 |

## CorrelationRes类

- Kind: `class`
- API name: `CorrelationRes`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/1-CorrelationRes%E7%B1%BB.htm
- Content checksum: `855d09adeb2e13425b2c614dacab2a97b28feb6fb363978178dd20cb2630f2f2`

## CorrelationRes 类

相关分析结果对象

构造函数： public CorrelationRes();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Coef | double | 相关系数 |
| Entity0 | string | 两相关实体标识符一 |
| Entity1 | string | 两相关实体标识符二 |
| Maxr | double | 最大可信度 |

### 示例

#### CorrelationRes 类示例

| C# |  |
| --- | --- |
| using MapGIS.Analysis.StatAnalysis; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; Server srv = new Server(); srv.Connect( "mapgislocal" , "" , "" ); // 连接数据源 DataBase db = srv.OpenGDB( " 统计分析演示数据库 " ); // 打开数据库 // 定义变量 ObjectCls objCls = null ; StatAnalysis statAnalysis = null ; StatTable statTable = null ; objCls = db.GetXClass(XClsType.OCls) as ObjectCls; objCls.Open( "GDBP://MapGISLocal/ 统计分析演示数据库 /ocls/ 相关分析数据 ( 两个要素之间 )" ); statAnalysis = new StatAnalysis(); statTable = new StatTable(); // 相关分析 statAnalysis.StatType = StatAnaType.Correlation; // 分析方法采用简单相关分析 statAnalysis.AddInParam(StatInParamType.CorrelationType,CorrelationType.Simple); // 初始化子表个数 statTable.Initialize(2); // 设置统计字段 statTable.AppendFieldToSubTalbe(0, " 月份 " ); statTable.AppendFieldToSubTalbe(1, " 月平均气温 " ); // 设置统计数据对象以及统计字段 statTable.SetOCls(objCls, null ); // 统计分析 statAnalysis.Run(statTable); // 结果保存为 CSV statAnalysis.Save( "c:\\1.csv" ); object objCorr = null ; statAnalysis.GetOutValue(StatOutParamType.CorrelationSimple, null , out objCorr); objCls.Close(); db.Close(); srv.DisConnect(); |  |

## PartCorrelationRes类

- Kind: `class`
- API name: `PartCorrelationRes`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/1-PartCorrelationRes%E7%B1%BB.htm
- Content checksum: `1ad74ad04a19b980f274dcae47c9e5731634f115fd05771a37782a410519e36b`

## PartCorrelationRes 类

偏相关分析结果对象

示例：请参考 CorrelationRes 类示例

构造函数： public PartCorrelationRes() ；

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Coef | double | 相关系数 |
| ConstEntiries | List<string> | 常数实体标志符序列 |
| Entity0 | string | 两相关实体标识符一 |
| Entity1 | string | 两相关实体标识符二 |
| Maxr | double | 最大可信度 |

## RegressionRes类

- Kind: `class`
- API name: `RegressionRes`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/1-RegressionRes%E7%B1%BB.htm
- Content checksum: `66e9cdb16048663c3fe02da69e7170b01043a1001e04854a9278e1b85b9727f3`

## RegressionRes 类

回归分析结果对象

构造函数： public RegressionRes();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Coef | List<double> | 回归方程系数值 ( 第一项为常数项 , 往后是自变量字段系数，顺序与 StatTable 中的字段顺序相同 ) 说明 : 例如多元线性回归方程，这里以二元为例： Y=b0+b1X1+b2X2 ， Coef 的 List 中的值是 b0,b1,b2 ，而 b1 与 b2 的先后顺序与 StatTable 中调用方法 AppendFieldToSubTalbe （添加属性字段名称到子表）时的顺序一致。 |
| EDf | int | 残差 df |
| ESqrSum | double | 残差平方和 |
| F | double | F 值 |
| MaxR | double | 可靠性 , 最大可信度 |
| RDf | int | 回归 df |
| RSqrSum | double | 回归平方和 |

### 示例

#### RegressionRes 类示例

这里以一元线性回归分析为例，介绍回归分析。

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Analysis.StatAnalysis; // 定义变量 ObjectCls objCls = null ; StatAnalysis statAnalysis = null ; StatTable statTable = null ; // 初始化 objCls = new ObjectCls(); statAnalysis = new StatAnalysis(); statTable = new StatTable(); // 打开对象类 objCls.Open( @"GDBP://MapGISLocal/ 统计分析示例数据 /ocls/ 线性回归分析数据 " ); // 初始化子表个数 statTable.Initialize(2); // 设置统计字段 int index = statTable.AppendFieldToSubTalbe(0, " 公共交通营运额 y" ); // 待预测因子 index = statTable.AppendFieldToSubTalbe(1, " 人口数 x1" ); // 影响因子 // 设置统计数据对象 statTable.SetOCls(objCls, objCls.Fields); // 回归分析 statAnalysis.StatType = StatAnaType.Regress; // 分析参数 statAnalysis.AddInParam(StatInParamType.RegressType, RegressType.Unitary); statAnalysis.SetOutParam(StatOutParamType.RegressFlag, 1); // 统计分析 statAnalysis.Run(statTable); // 结果保存为 CSV statAnalysis.Save( "C:\\ 一元线性回归分析结果 .csv" ); statAnalysis.OutputImg( "C:\\ 线性回归分析 .jpg" , 300, 200); List< string > strList = null ; object paraValue = null ; statAnalysis.GetOutValue(StatOutParamType.RegressOparam, strList, out paraValue); List<RegressionRes> resList = paraValue as List<RegressionRes>; objCls.Close(); |  |

## SectionInfo类

- Kind: `class`
- API name: `SectionInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/1-SectionInfo%E7%B1%BB.htm
- Content checksum: `c6f0b6b3de37fde2ce095ba1e409ac226e052b3a49eea9e7228e16675a3b3b56`

## SectionInfo 类

分类分段信息

构造函数： public SectionInfo();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| bContainEV | bool | 是否包含分段终止值 |
| bContainSV | bool | 是否包含分段起始值 |
| endValue | object | 分段终止值 |
| stratValue | object | 分段起始值 |

## StatAnalysis类

- Kind: `class`
- API name: `StatAnalysis`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/1-StatAnalysis%E7%B1%BB.htm
- Content checksum: `e9c4b7f750ec161d7fa2c02f5418fe1017e359862f2a6971d273e48457f29f2f`

## StatAnalysis 类

统计分析类

构造函数： public StatAnalysis();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| StatType | StatAnaType | 可读写，空间统计分析类型，必须设置。 例如设置回归分析 StatAnaType.Regress |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddInParam( StatInParamType paramName, object paramValue ) | bool 成功返回 true ，失败返回 false | 添加统计参数设置 | paramName ：分析参数类型，例如设置为回归分析 StatInParamType.RegressType 。 paramValue ：对应于 paramName 参数的值，例如设置回归分析类型中的一元线性回归 RegressType.Unitary 。 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetOutValue( StatOutParamType paramName, List<string> stateList, out object paramValue ) | bool 成功返回 true ，失败返回 false | 获取空间统计分析结果 说明：获取的结果是 object 类型，根据具体的分析类型，可以转换为相应结果类型结果对象。例如分析类型为线性回归，则得到的结果即为回归分析结果对象（ RegressionRes 类型）。 | paramName ：空间统计分析结果类型。 stateList ：可置空 NULL 。 paramValue ：对应结果对象。 |
| OutputImg( string imgPath, int wid, int hei ) | bool 成功返回 true ，失败返回 false | 保存分析图谱 | imgPath ：图片路径 ( 绝对路径 ), 支持 *.jpg,*.bmp,*.gif,*.png wid ：图片宽度 hei ：图片高度 |
| Run ( StatTable statTable ) | bool 成功返回 true ，失败返回 false | 执行分析 | statTable ：数据表对象 |
| Save( string xclsurl ) | bool 成功返回 true ，失败返回 false | 保存分析结果 示例：请参考 Run 方法示例 | xclsurl ：结果类 URL ，例如 "c:\\ 分析结果 .csv" 。 |
| SaveAsCls( SFeatureCls sfPnt, SFeatureCls sfLin, SFeatureCls sfReg, AnnotationCls anncls ) | bool 成功返回 true ，失败返回 false | 保存数据 | sfPnt ：点简单要素类 sfLin ：线简单要素类 sfReg ：区简单要素类 anncls ：注记类 |
| SetOutParam( StatOutParamType paramName, object paramValue ) | bool 成功返回 true ，失败返回 false | 设置结果输出参数 示例：请参考 Run 方法示例 | paramName ：空间统计分析结果类型，例如回归分析传出参数 StatOutParamType.RegressOparam 。 paramValue ：指定的结果类型对应的参数值，例如对应于回归分析传出参数，这里 paramValue 值给 1 。 |

### 示例

#### Run 方法示例

这里以一元线性回归分析为例，介绍统计分析方法。

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.Analysis.StatAnalysis; // 定义变量 ObjectCls objCls = null ; StatAnalysis statAnalysis = null ; StatTable statTable = null ; // 初始化 objCls = new ObjectCls(); statAnalysis = new StatAnalysis(); statTable = new StatTable(); // 打开对象类 objCls.Open( @"GDBP://MapGISLocal/ 统计分析示例数据 /ocls/ 线性回归分析数据 " ); // 初始化子表个数 statTable.Initialize(2); // 设置统计字段 int index = statTable.AppendFieldToSubTalbe(0, " 公共交通营运额 y" ); // 待预测因子 index = statTable.AppendFieldToSubTalbe(1, " 人口数 x1" ); // 影响因子 // 设置统计数据对象 statTable.SetOCls(objCls, objCls.Fields); // 回归分析 statAnalysis.StatType = StatAnaType.Regress; // 分析参数 statAnalysis.AddInParam(StatInParamType.RegressType, RegressType.Unitary); statAnalysis.SetOutParam(StatOutParamType.RegressFlag, 1); // 统计分析 statAnalysis.Run(statTable); // 结果保存为 CSV statAnalysis.Save( "C:\\ 一元线性回归分析结果 .csv" ); statAnalysis.OutputImg( "C:\\ 线性回归分析 .jpg" , 300, 200); List< string > strList = null ; object paraValue = null ; statAnalysis.GetOutValue(StatOutParamType.RegressOparam, strList, out paraValue); List<RegressionRes> resList = paraValue as List<RegressionRes>; objCls.Close(); |

## StatisticInfo类

- Kind: `class`
- API name: `StatisticInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/1-StatisticInfo%E7%B1%BB.htm
- Content checksum: `75abd3db326268badcd46a183e78aa948264b611726b2f3159398003d9652c45`

## StatisticInfo 类

统计字段信息

构造函数： public StatisticInfo();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| name | string | 统计字段名称 |
| statMode | StatStyle | 统计模式 |

## StatSubTable类

- Kind: `class`
- API name: `StatSubTable`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/1-StatSubTable%E7%B1%BB.htm
- Content checksum: `551d7867a1e088905d2dc09ba71d166a6f9861cbf31f4a04d677c55e8f8c8b77`

## StatSubTable 类

统计分析数据子表对象

构造函数： public StatSubTable();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| FieldCount | int | 只读，字段数 |
| Name | string | 只读，子表名 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetField( int index, out string name, out List<double> fldval ) | bool 成功返回 true ，失败返回 false | 获取字段信息 | index ：子表序号 name ：返回字段名称 fldval ：返回字段值的列表 |

## StatTable类

- Kind: `class`
- API name: `StatTable`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/1-StatTable%E7%B1%BB.htm
- Content checksum: `5732fbd3b863d686010d41f0762e082590346b4aaa24932faa2c6128cc440a82`

## StatTable 类

统计分析数据表对象

构造函数： public StatTable();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| RecordCount | int | 只读，记录数 |
| TableCount | int | 只读，子表数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AppendFieldToSubTalbe( int subTable, string fldName ) | int 成功返回大于 0 ，失败返回小于等于 0 | 添加属性字段名到子表中 说明：添加属性字段名称到指定子表 , 有顺序之别 , 第 0 个子表对应的字段是待预测因子 ( 因变量 ) ，后续子表添加的应是影响因子。 | subTable ：子表序号（从 0 开始） fldName ：待添加到子表中的属性字段名称 |
| AppendRecordToTable( Record rcd ) | bool 成功返回 true ，失败返回 false | 添加属性记录到表中 | rcd ：属性记录 |
| AppendSubTable( string name ) | int 成功返回子表序号 | 添加子表 | name ：表名 |
| Clear( string name ) | bool 成功返回 true ，失败返回 false | 清空表 | name ：表名 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetSubTable( int index ) | StatSubTable 成功返回子表对象 | 获取子表 | index ：子表序号 |
| Initialize( int count ) | bool 成功返回 true ，失败返回 false | 初始化数据表 示例：请参考 StatAnalysis 类的 Run 方法示例 | count ：子表数 |
| SetCellValue( int subTable, object fld, int row, double val ) | bool 成功返回 true ，失败返回 false | 设置指定的单元的值 | subTable ：子表序号 fld ：字段名 / 字段序号 row ：行序号 val ：值 |
| SetOCls( ObjectCls ocls, Fields flds ) | bool 成功返回 true ，失败返回 false | 绑定分析数据 示例：请参考 StatAnalysis 类的 Run 方法示例 | ocls ：对象类 flds ：属性结构 , 回归分析时可置空 NULL. |
| SetOSet( RecordSet oset, Fields flds ) | bool 成功返回 true ，失败返回 false | 绑定分析数据 | oset ：对象记录集 flds ：属性结构 |

## SummaryInfo类

- Kind: `class`
- API name: `SummaryInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/1-SummaryInfo%E7%B1%BB.htm
- Content checksum: `38fdc5789efaa3b172a5394a9f6b190956a7a0f20bc23ce34d3c8ef2cad4cf95`

## SummaryInfo 类

字段汇总信息

构造函数： public SummaryInfo() ；

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| average | object | 平均值信息 |
| max | object | 最大值信息 |
| min | object | 最小值信息 |
| sum | object | 总和信息 |

## TreadSurfaceRes类

- Kind: `class`
- API name: `TreadSurfaceRes`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/1-TreadSurfaceRes%E7%B1%BB.htm
- Content checksum: `18bd02b540df9be25184cfd4e33c0d6307c8b33f8aab7e75ae4d0e4dbb2c8432`

## TreadSurfaceRes 类

趋势面分析结果对象

构造函数： public TreadSurfaceRes() ；

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Coef | List<double> | 回归方程系数值 |
| F | double | 逐次检验 F 值 |
| Maxr | double | 显著性检验 , 最大可信度 |
| R2 | double | 拟合适度的 R2 检验值 ( 拟合适度系数 ) |

### 示例

#### TreadSurfaceRes 类示例

| C# |
| --- |
| using MapGIS.Analysis.StatAnalysis; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Att; using MapGIS.GeoObjects.Info; using MapGIS.GeoObjects; // 创建统计分析数据表对象，绑定分析数据 StatTable statTable = new StatTable(); SFeatureCls sfcls = new SFeatureCls(); RecordSet rset = null ; sfcls.Open( @"GDBP://MapGISLocal/ 统计分析示例数据 /sfcls/ 趋势面数据 " ); if (sfcls.HasOpen()) { // 初始化子表个数 statTable.Initialize(2); // 添加子表 statTable.AppendFieldToSubTalbe(0, " 降水量 " ); statTable.AppendFieldToSubTalbe(1, "x" ); statTable.AppendFieldToSubTalbe(1, "y" ); QueryDef def = new QueryDef(); def.WithSpatial = true ; def.Filter = "" ; rset = sfcls.Select(def); if (rset != null && rset.Count > 0) { rset.MoveFirst(); IGeometry geom = null ; Record rcd = null ; GeomInfo info = null ; Rect rect = null ; for ( int i = 0; i < rset.Count; i++) { rset.Get( out geom, out rcd, info); if (geom.Type != GeometryType.Point && geom.Type != GeometryType.Points) { continue ; } GeoPoints pnts = geom as GeoPoints; statTable.AppendRecordToTable(rcd); if (pnts.Count > 1) { rect = pnts.CalRect(); statTable.SetCellValue(1, 0, i, (rect.XMax - rect.XMin) / 2); statTable.SetCellValue(1, 1, i, (rect.YMax - rect.YMin) / 2); } else { statTable.SetCellValue(1, 0, i, pnts.GetItem(0).X); statTable.SetCellValue(1, 1, i, pnts.GetItem(0).Y); } rset.MoveNext(); } } } // 设置分析参数 StatAnalysis statAnalysis = new StatAnalysis(); statAnalysis.StatType = StatAnaType.Trendface; statAnalysis.AddInParam(StatInParamType.TrendSurfaceDegree, 1); statAnalysis.AddInParam(StatInParamType.TrendSurfaceSteptest, true ); // 设置分析输出参数 statAnalysis.SetOutParam(StatOutParamType.TrendfaceDegree, 1); statAnalysis.SetOutParam(StatOutParamType.TrendfaceRange, sfcls.Range); // 执行分析 statAnalysis.Run(statTable); // 保存分析结果 statAnalysis.Save( @"C:\ 趋势面分析结果 .csv" ); // 将分析结果输出为图片 statAnalysis.OutputImg( @"C:\ 趋势面分析结果图片 .jpg" , 300, 200); List< string > strList = null ; object paraValue = null ; statAnalysis.GetOutValue(StatOutParamType.TrendfaceOparam, strList, out paraValue); statAnalysis.GetOutValue(StatOutParamType.TrendfaceDegree, strList, out paraValue); statAnalysis.GetOutValue(StatOutParamType.TrendfaceRange, strList, out paraValue); sfcls.Close(); |

## ClusterDistanceType枚举

- Kind: `enum`
- API name: `ClusterDistanceType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/4-ClusterDistanceType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `7bfe8eb748c3ad1372d5840961d8a95aa59baaae2e7b8bb3b43a9809bf94c4f5`

## ClusterDistanceType 枚举

聚类分析距离计算方式

### 成员

| 成员 | 说明 |
| --- | --- |
| Abs | 绝对距离 |
| Chebi | 切比雪夫 |
| Euclid | 欧式距离 |

## ClusterType枚举

- Kind: `enum`
- API name: `ClusterType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/4-ClusterType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `7607a43fd7910d9202f15292559b3f5a93922ddb7109b7614ad694d4927e2c89`

## ClusterType 枚举

聚类分析方式

### 成员

| 成员 | 说明 |
| --- | --- |
| Direct | 直接聚类 |
| MaxDistance | 最远距离聚类 |
| MinDistance | 最短距离聚类 |

## CorrelationType枚举

- Kind: `enum`
- API name: `CorrelationType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/4-CorrelationType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `3cdbf6131b5bd5509c65a057734fd314100af50f853dbdc71757865613946465`

## CorrelationType 枚举

相关分析类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Complex | 复相关分析 |
| Partial | 偏相关分析 |
| Rank | 秩相关分析 |
| Simple | 简单相关分析 |

## DateStatClassMode枚举

- Kind: `enum`
- API name: `DateStatClassMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/4-DateStatClassMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `7961c7f70eac971a156a6c770858a050aa3ab405cee01f868f5fc60afe23a197`

## DateStatClassMode 枚举

日期统计分类方式

### 成员

| 成员 | 说明 |
| --- | --- |
| Class_D | 只按日分类 |
| Class_h | 只按时分类 |
| Class_hm | 按时分分类 |
| Class_hms | 按时 , 分 , 秒分类 |
| Class_m | 只按分分类 |
| Class_M | 只按月分类 |
| Class_MD | 按月 , 日分类 |
| Class_ms | 按分 , 秒分类 |
| Class_s | 只按秒分类 |
| Class_Y | 只按年分类 |
| Class_YM | 按年 , 月分类 |
| Class_YMD | 按年 , 月 , 日分类 |

## RegressType枚举

- Kind: `enum`
- API name: `RegressType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/4-RegressType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `83d549c9b68f38c9c969d747c472a5135955ac3fc1a8de082e4b3eb32ba41d82`

## RegressType 枚举

回归分析类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Exponent | 指数函数回归 |
| Hyperbola | 双曲线回归 |
| Logarithm | 对数函数回归 |
| Multi | 多元线性回归 |
| Negative | 负指数函数回归 |
| Phase | 逐步线性回归 |
| Polynomial | 二元多项式回归 |
| Power | 幂函数回归 |
| Unitary | 一元线性回归 |

## StatAnaType枚举

- Kind: `enum`
- API name: `StatAnaType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/4-StatAnaType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `edac64182533e09411bdb5a62ec999815e1973c49af5b984544d702f3cb0d1dc`

## StatAnaType 枚举

空间统计分析类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Cluster | 聚类分析 |
| Correlation | 相关分析 |
| Difference | 判别分析 |
| Grads | 梯度分析 |
| Markov | 马尔可夫分析 |
| PCA | 主成分分析 |
| Regress | 回归分析 |
| TimeSeq | 时间序列分析 |
| Trendface | 趋势面分析 |

## StatClassMode枚举

- Kind: `enum`
- API name: `StatClassMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/4-StatClassMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `690326f217e977595dc7035fa1e21fe624ef5d9b0ed82a5a2ac8bac2d77689fd`

## StatClassMode 枚举

属性统计分析分类模式

### 成员

| 成员 | 说明 |
| --- | --- |
| Class_OneVal | 一值一类 |
| Class_Sect | 分段分类 |

## StatInParamType枚举

- Kind: `enum`
- API name: `StatInParamType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/4-StatInParamType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `c6ed8955d2579ce993013c28d51635d29e6e3262a3d5e61d1c213f7b2dc243f7`

## StatInParamType 枚举

空间统计分析分析参数类型

### 成员

| 成员 | 说明 |
| --- | --- |
| ClusterDistanceType | 聚类分析距离计算方式 , 对应参数值参见枚举类型 ClusterDistanceType |
| ClusterNum | 聚类数量 |
| ClusterType | 聚类方式 , 对应参数值参见枚举类型 ClusterType |
| CorrelationType | 相关分析方式 |
| MarkovPredictionTime | 马尔可夫分析预测时间段 |
| RegressPhaseSignificance | 显著性水平 ( 只有逐步回归分析有 ) |
| RegressPolynomialDegree | 多项式次数 ( 只有二元多项式回归有 ) |
| RegressType | 回归分析方式 , 对应参数值参见枚举类型 RegressType |
| TimeSequenceAutoRegressionStageNum | 自回归预测阶数 |
| TimeSequenceExponentSmoothWeights | 权系数 ( 只有指数平滑方法需要设置 ) |
| TimeSequenceMoveAverageMaxNum | 最大移动平均时段数 ( 只有一次移动平均 / 二次移动平均需要设置 ) |
| TimeSequencePredictionTime | 预测时间段 |
| TimeSequenceSeasonCycType | 季节性预测循环方式 , 对应参数值参见枚举类型 TimeSequenceSeasonCycType |
| TimeSequenceType | 时间序列分析方式 , 对应参数值参见枚举类型 TimeSequenceType |
| TrendSurfaceDegree | 趋势面分析多项式次数 |
| TrendSurfaceSteptest | 趋势面分析是否进行逐次检验标志 |

## StatOutParamType枚举

- Kind: `enum`
- API name: `StatOutParamType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/4-StatOutParamType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `3b1d200b6cffaee9988d799a1f9e2cb888397d728c6af7195234ed3c17846c53`

## StatOutParamType 枚举

空间统计分析结果类型

### 成员

| 成员 | 说明 |
| --- | --- |
| ClusterOparam | 聚类多集合 |
| ClusterRecord | 返回分组样本的组号 |
| CorrelationComplex | 复相关系数输出参数 |
| CorrelationPartial | 偏相关系数输出参数 |
| CorrelationRank | 秩相关系数输出参数 |
| CorrelationSimple | 相关系数输出参数 |
| GradsGradient | 梯度分析梯度序列值 |
| MarkovProb | 马尔可夫状态概率矩阵 |
| PcaInfoContent | 主成分信息含量 |
| PcaLoadMatrix | 主成分载荷矩阵 |
| PcaScoreMatrix | 主成分得分矩阵 |
| RegressDegree | 二元多项式回归分析多项式次数 |
| RegressFlag | 决定线性回归分析模式 |
| RegressOparam | 回归分析传出参数 |
| TimeFittingValue | 时间序列分析拟合值 |
| TimeMaxtime | 最大预测时段数 |
| TimePredictedValue | 时间序列分析预测序列值 |
| TimeShowStyle | 决定时间序列分析显示方式 |
| TimeSmoothTwoMaxtime | 二次移动最大滑动平均时段数 |
| TimeSmoothWeights | 一次移动最大滑动平均时段数 |
| TimeVariance | 时间序列分析均方差 |
| TrendfaceDegree | 多项式次数 |
| TrendfaceOparam | 趋势面分析传出参数 |
| TrendfaceRange | 显示趋势面图形时需要的范围 |

## StatStyle枚举

- Kind: `enum`
- API name: `StatStyle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/4-StatStyle%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `6dc7f7086942e14971b22426547946b5f5e9fe643237dbf23ad706b99a53e100`

## StatStyle 枚举

属性统计分析统计模式

### 成员

| 成员 | 说明 |
| --- | --- |
| Average | 平均值 |
| Count | 计数 |
| Expression | 表达式 ( 求和 ) |
| Frequency | 频率 ( 比例 %) |
| Max | 最大值 |
| Min | 最小值 |
| SDeviation | 标准差 |
| Sum | 求和 |
| Variance | 方差 |

## TimeSequenceSeasonCycType枚举

- Kind: `enum`
- API name: `TimeSequenceSeasonCycType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/4-TimeSequenceSeasonCycType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `c677eb1c064c500087cc0431b650379642a2cf10b2b49e0c09fa4b308d552996`

## TimeSequenceSeasonCycType 枚举

季节性预测循环方式

### 成员

| 成员 | 说明 |
| --- | --- |
| Month | 按月循环 |
| Quarter | 按季度循环 |

## TimeSequenceType枚举

- Kind: `enum`
- API name: `TimeSequenceType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.StatAnalysis/4-TimeSequenceType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `4a9dca98185899ba89ceaa76821e83d817e6e50766cb9a632f630ef01401df35`

## TimeSequenceType 枚举

属性统计分析统计模式

### 成员

| 成员 | 说明 |
| --- | --- |
| Autoregression | 自回归预测 |
| ExponentSmoothOne | 一次指数平滑 |
| ExponentSmoothThree | 三次指数平滑 |
| ExponentSmoothTwo | 二次指数平滑 |
| MoveAverageOne | 一次移动平均 |
| MoveAverageTwo | 二次移动平均 |
| Season | 季节性预测 |
| Trendline | 趋势线预测 |
