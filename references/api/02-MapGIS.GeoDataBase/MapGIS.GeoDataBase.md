# MapGIS.GeoDataBase

- Assembly: `02-MapGIS.GeoDataBase`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoDataBase命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoDataBase`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/0-MapGIS.GeoDataBase%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `967eaf358d3e0afeeed17cc9ee34defd9ad3bf1484a4ed399b7d21bfebbefe72`

# MapGIS.GeoDataBase 命名空间

矢量空间数据管理组件，提供了基本的类和数据集以及相关对象的定义及操作

| 类 | 说明 |
| --- | --- |
| AClsInfo | 注记类信息对象 |
| AnnotationCls | 注记类对象 |
| AttIndexInfo | 属性索引信息 |
| DataBase | 地理数据库对象 |
| DataStore | 数据存储桶对象 |
| DBFileInfo | 数据库文件信息 |
| DBInfo | 数据库所有信息 |
| DomainMng | 域集管理对象 |
| FDsInfo | 要素数据集类信息对象 |
| FileExtendInfo | 文件扩展信息对象 |
| GDBCreateParam | 地理数据库创建信息 |
| GDBSysInfo | 地理数据库系统信息 |
| GNetClsInfo | 几何网络类信息对象 |
| HistoryMng | 历史管理对象 |
| ImageInfo | 瓦片信息 |
| ImgFile | 栅格瓦片存储对象 |
| MPGDBRegisterXClsInfo | 注册要素类信息 |
| ObjectCls | 对象类对象 |
| OClsInfo | 对象类信息 |
| Precision | 矢量坐标数值精度 |
| QueryDef | 查询对象类 |
| RecordSet | 记录集 |
| RelationCls | 关系类 |
| RelRule | 关系规则对象 |
| S57ChartAgency | S-57 中的机构 |
| S57ChartAttribute | S-57 属性字段信息结构 |
| S57ChartDataset | S-57 海图数据集 |
| S57ChartExpectedValue | S-57 属性字段值域信息结构 |
| S57ChartObject | S-57 物标对象基本信息 |
| S57ChartObjectField | S-57 物标对象关联字段信息 |
| S57ChartObjectGroup | S-57 物标分组信息 |
| S57CreateProperty | 创建 S-57 海图数据属性 |
| S57ModelItemInfo | S57 元数据管理模型信息 |
| S57RelateSeq | 海图数据关联的序列信息 |
| S57Seq | 海图数据关联的序列信息 |
| S57SequenceItem | S-57 序列 ID 获取器 |
| S57Sequences | S-57 序列管理器 |
| SecurityMng | 安全管理对象 |
| SelectToClsOption | 查询选项 |
| Server | 地理数据源 |
| SFClsInfo | 简单要素类信息类 |
| SFeatureCls | 简单要素类对象 |
| SpaRule | 空间规则对象 |
| SpatialRefMng | 空间参考系管理对象 |
| STOID |  |
| SvcInfo | 数据源信息对象 |
| TileHeadInfo | 瓦片头信息对象 |
| TileLevelInfo | 瓦片分级信息 |
| TopoRule | 拓扑规则对象 |
| UpdateBuff | 批量更新属性缓存对象 |
| UpdateBuffer | 用于批量更新部分属性字段 |

| 接口 | 说明 |
| --- | --- |
| IBasCls | 地理类对象基类接口 |
| ISIndex | 索引接口 |
| IVectorCls | 矢量类对象基类接口 |
| IXClsInfo | 地理类信息基类接口 |

| 枚举 | 说明 |
| --- | --- |
| AttIndexType | 属性索引类型 |
| BatchType | 批量操作类型 |
| ConnectType | 数据源连接类型 |
| DBSFileIDType | IDF 标识类型 |
| FileExtendMode | 数据文件的增长类型 |
| FileExtendUnit | 数据文件的增长单位 |
| HDFType | HDF 文件类型 |
| InvalidCharType | 非法字符类型 |
| LogType | 日志类型 |
| MPGDBCapability | 数据源支持的功能 |
| ProgressStatus | 进度条 |
| RelCardType | 关系映射类型 |
| RelNotifyType | 关系通知类型 |
| RelType | 关系类型常量 |
| RuleType | 规则类型 |
| S57ChartAttributeGroupType | S-57 物标属性分组 |
| S57ChartAttributeType | S-57 属性值类型 |
| S57ChartFeatureType | S-57 物标分类 |
| S57DatasetType | S-57 海图物标要素数据集类型 |
| S57ENCDataState | ENC 数据状态 |
| S57ENCDataTopoState | ENC 数据拓扑状态 |
| S57ObjectGeomType | S-57 物标对象几何类型 |
| S57SeqType | 海图序列类型 |
| SelToClsType | 查询要素类选项类型 |
| SetCursorType | 记录集游标类型。主要分为向前向后游标和只向前游标，只有向前游标才能缓存数据。 |
| SIndexType | 空间索引类型 |
| SpaQueryMode | 空间查询模式 |
| SRefClass | 空间参照系类别 |
| StatisticalType | 获取某个字段的统计信息方法 |
| TopoRuleType | 拓扑规则类型 |
| VerAccessType | 版本访问级别类型 |
| XClsEnumType | 类枚举类型 |
| XClsType | 地理数据类类型 |

## AClsInfo类

- Kind: `class`
- API name: `AClsInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-AClsInfo%E7%B1%BB.htm
- Content checksum: `06a5255a1988c87bc2f562120493723818260f0e88c3bc3f562a27ecfcbee10f`

## AClsInfo 类

注记类信息对象

| 父类 | 描述 |
| --- | --- |
| IXClsInfo | 地理类信息基类接口 |

构造函数： public AClsInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AliasName | string | 可读写，别名 ； |
| AnnType | AnnType | 只读，注记类型 |
| CreateTime | DateTime | 可读写，创建时间； |
| DsID | int | 可读写，所属要素数据集 ID ； |
| Guid | ValueType | 只读， 全球唯一标识符； |
| ID | virtual int | 只读， 注记类 ID ； |
| ModelName | string | 可读写，模式名； |
| ModifyTime | DateTime | 可读写，最后修改时间； |
| Name | string | 可读写，注记类名称； |
| Owner | string | 可读写，所有者； |
| SrID | int | 可读写，所引用的空间参考系 ID ； |
| SubTypeField | string | 可读写，子类型字段名； |
| Type | XClsType | 只读 ，类类型 |
| XScale | double | 可读写， X 方向显示比； |
| YScale | double | 可读写， Y 方向显示比； |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| Load(byte[] b) | Bool 成功 / 失败； true/false | 用二进制字节流初始化注记类信息对象 | b ：二进制字节流数组 |
| Save() | Byte[] 成功 / 失败；二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |

## AnnotationCls类

- Kind: `class`
- API name: `AnnotationCls`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-AnnotationCls%E7%B1%BB.htm
- Content checksum: `3aa8aa5a07c8b4ae8f2205944441d8166678511b70820a25ac36ae331c85ae6b`

## AnnotationCls 类

注记类对象

| 接口 | 描述 |
| --- | --- |
| IBasCls | 地理类对象基类接口 |
| IVectorCls | 矢量类对象基类接口 |

构造函数： public AnnotationCls();

构造函数： public AnnotationCls(DataBase gdb);

| 参数 | 描述 |
| --- | --- |
| gdb | 地理数据库对象 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AliasName | string | 可读写，别名 |
| AttIndexList | List< AttIndexInfo > | 只读，属性索引列表 |
| ClsID | int | 只读，获取类 ID |
| ClsInfo | IXClsInfo | 只读，获取类信息 |
| ClsName | string | 可读写，类名 |
| ClsType | XClsType | 只读，获取类类型 |
| Count | int | 只读，类中对象的个数 |
| DefaultSubTypeCode | int | 可读写，子类型缺省值 |
| DsID | int | 可读写，所属要素数据集 ID |
| Fields | Fields | 可读写，属性结构 |
| GDataBase | DataBase | 只读，获取地理数据库 |
| HasSubType | bool | 只读，是否有子类型 |
| ModelName | string | 可读写，模型名称 |
| Range | Rect | 只读，数据范围 |
| Relations | List<int> | 只读，参与的关系列表 |
| ScaleX | double | 可读写， X 方向符号比 |
| ScaleY | double | 可读写， Y 方向符号比 |
| SrID | int | 可读写，引用空间参考系 ID |
| SubTypeFieldIndex | int | 只读，子类型字段索引 |
| SubTypeFieldName | string | 可读写，子类型字段名称 |
| SubTypes | SubTypes | 只读，子类型信息管理对象 |
| URL | string | 只读，获取类 URL |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddSet ( RecordSet xset ) | bool 成功 / 失败 ; true/false | 追加集 | Xset: 结果集对象 |
| AnchorDotToFiled( int fldIdxX, double xOffSet, int fldIdxY, double yOffSet, string strWhere, out int count, LogEventReceiver logEvtRcvr ) | int 成功大于 0; 失败小于等于 0 | 将注记类的二维坐标信息保存到属性字段中 | fldIdxX ： X 坐标所保存的字段序号 xOffSet ： X 偏移 fldIdxY ： Y 坐标所保存的字段序号 yOffSet ： Y 偏移 strWhere ：条件表达式 count ：返回所处理的要素个数 logEvtRcvr ：回调机制 ( 可以传 null) |
| AnnToField ( int fldIndex, string strWhere, out int count, LogEventReceiver logEvtRcvr ) | int 成功大于 0 ；失败小于等于 0 | 重载 . 将注记类的显示信息保存到属性字段中 | fldIndex ：保存的字段序号 strWhere ：条件表达式 count ：返回所处理的要素个数 logEvtRcvr ：回调机制 ( 可以传 null) |
| AnnToField ( int fldIndex, string whereClause ) | bool 成功 / 失败； true/false | 重载 . 注释赋为属性 | fldIndex ：字段序号 , 从 1 开始 whereClause ：字段表达式 |
| Append( AnnotationCls acls ) | bool 成功 / 失败； true/false | 重载 . 添加注记类 | acls ：注记类 |
| Append( AnnotationCls acls, int batNum ) | bool 成功 / 失败； true/false | 重载 . 添加注记类 | acls: 注记类 batNum: 匹数 |
| Append ( IGeometry geom, Record rcd, GeomInfo info ) | long 成功返回新添加的对象 OID ，失败返回小于等于 0 | 重载 . 添加注记对象 | Geom ：几何信息 Rcd ：属性信息 Info ：图形信息 ( 无意义 , 注记类的图形信息都在 geom 参数中 ) |
| AppendSubType ( SubType item ) | bool 成功 / 失败； true/false | 添加子类型 | Item ：子类型信息 |
| static Archive( DataBase ptGDB, int id ) | bool 成功 / 失败； true/false | 重载 . 归档 | ptGDB: 地理数据库对象 id: 类 ID |
| static Archive( DataBase ptGDB, string name ) | bool 成功 / 失败； true/false | 重载 . 归档 | ptGDB: 地理数据库对象 name: 类名 |
| BatUpdateAtt( short[] fldinds ) | UpdateBuffer 成功返回类引用，失败返回 NULL | 构造用于批量更新部分属性字段的 UpdateBuffer 类，仅适用于简单要素类、注记类、对象类 | fldinds: 待更新字段的序号数组 |
| BeginBatch( BatchType type ) | bool 成功 / 失败； true/false | 开始批量操作标志 说明： 1 - type 为 UpdateAtt 表示批量修改属性； Append 表示批量添加要素。 2 - 一次批量操作，只能针对批量修改与 Append 的一种进行操作，不能两者同时进行。 3 - 在批量操作完成后需调用 EndBatch() 函数。 4 - 在 BeginBatch() 调用成功后，在调用 UpdateAtt 函数或者 Append 函数时，它们内部会进行 批量操作；如果未调用 BeginBatch() 或者调用失败，在调用 UpdateAtt 函数或者 Append 函数时， 它们内部会进行普通的操作（非批量）。 5 - 一次批量操作以 BeginBatch 表示开始， EndBatch 表示结束，中间只能针对一种批量操作函数。 | type ： |
| CalRange () | bool 成功 / 失败； true/false | 重算范围 | 无 |
| Clear () | bool 成功 / 失败； true/false | 清空数据 | 无 |
| Close () | bool 成功 / 失败； true/false | 关闭类 | 无 |
| CopySet ( RecordSet xset ) | bool 成功 / 失败； true/false | 复制集 | xset ：结果集对象 |
| Create ( string url ) | int 成功返回类 ID | 重载 . 创建注记类 根据 URL 创建类 | url ：格式以本地数据源： gdbp://MapGisLocal/ 数据库名称 /acls/ 注记类图层名 |
| Create ( string name, AnnType type, int dsID, int srID, Fields flds ) | int 成功返回类 ID | 重载 . 创建注记类 根据类名创建类 | name ：类名 type ：注记类型 dsID ：所属的要素数据集 ID srID ：引用的空间参考系 ID flds ：属性结构 |
| CreateAttIndex ( string indexName, List<string> indexFieldList, AttIndexType indexType, bool isClustered, bool isPad, int fillFactor, out string error ) | bool 成功 / 失败； true/false | 重载 . 创建属性索引 根据索引名称创建属性索引 | indexName ：索引名称 indexFieldList ：索引字段列表 indexType ：索引类型 isClustered ：是否聚合 isPad ：是否填充 fillFactor ：填充系数 error ：返回错误信息 |
| CreateAttIndex ( List<string> fldNames, bool isUnique, bool isClustered ) | bool 成功 / 失败； true/false | 重载 . 创建属性索引 根据索引字段列表创建属性索引 | fldNames ：索引字段名称列表 isUnique ：是否唯一 isClustered ：是否聚合 |
| CreateSIndex ( ISIndex indexInfo ) | int 成功返回 >0 失败返回 <=0 | 创建空间索引 | indexInfo ：空间索引信息 |
| Delete ( long oid ) | bool 成功 / 失败； true/false | 重载 删除对象 | oid ：对象 OID |
| Delete( List<long> OIDs ) | bool 成功 / 失败； true/false | 重载 批量删除对象 | OIDs: 对象 OID 列表 |
| DelSubType ( int code ) | bool 成功 / 失败； true/false | 删除子类型 | code ：编码值 |
| Dispose () | 无 | 销毁对象 | 无 |
| DropAttIndex ( string indexName, out string error ) | bool 成功 / 失败； true/false | 删除属性索引 | indexName 要删除的索引的名称 error 错误信息 |
| DropSIndex ( SIndexType type ) | bool 成功 / 失败； true/false | 移除索引类型 | type 要删除的索引类型对象 |
| EndBatch() | bool 成功 / 失败； true/false | 批量操作标志关闭 说明： 1 - 只有在调用 BeginBatch() 成功后，该函数才有效。 2 - 在批量操作完成后需调用 EndBatch() 函数。 3 - 一次批量操作以 BeginBatch 表示开始， EndBatch 表示结束，中间只能针对一种批量操作函数。 | 无 |
| Get ( long oid, out IGeometry geom, out Record rcd, out GeomInfo info ) | bool 成功 / 失败； true/false | 获取对象信息 | oid ：对象 OID geom ：几何信息【 out 】 rcd ：属性信息【 out 】 info ：图形信息【 out 】 ( 无意义 , 注记类的图形信息都在 geom 参数中 ) |
| GetAtt ( long oid ) | Record 成功返回对象属性信息 | 获取对象属性信息 | oid ：对象 OID |
| GetDefValBySubType( int code, string fldName ) | Object 返回子类型的缺省值 | 获得子类型对应的非子类型字段的缺省值 | code ：子类型编码值 fldName ：属性字段名称 |
| GetDmnBySubType( int code, string fldName ) | int 成功返回子类型域 ID ，失败返回小于等于 0 | 获得子类型对应的非子类型字段的域 ID | code ：子类型编码值 fldName ：属性字段名称 |
| GetGeometry ( long oid ) | IGeometry 成功返回对象几何信息 | 获取对象几何信息 | oid ：对象 OID |
| GetInfo( long oid ) | GeomInfo 成功返回对象图形信息 | 取对象图形信息 | oid: 对象 OID |
| GetMetadata ( bool isSync ) | GeoMetadata 返回元数据类 | 获取元数据 | isSync ：是否先同步再获取元数据 |
| GetRect ( long oid ) | Rect 成功返回对象外包矩形 | 获取对象外包矩形 | oid ：对象 OID |
| GetSIndexType () | SIndexType 成功返回当前索引类型 | 获取当前空间索引类型 | 无 |
| GetSubTypeName ( int code ) | string 返回子类型名称 | 获取子类型名称 | code ：子类型编码值 |
| HasOpen () | bool 打开 / 未打开 true/false | 类是否已打开 | 无 |
| HasSIndex ( SIndexType type ) | bool 成功 / 失败； true/false | 是否建立了某种空间索引 | type ：索引类型 |
| static IsArchive( DataBase ptGDB, int id ) | bool 成功 / 失败； true/false | 重载 判断类是否归档 | ptGDB: 地理数据库对象 id: 类 ID |
| static IsArchive( DataBase ptGDB, string name ) | bool 成功 / 失败； true/false | 重载 判断类是否归档 | ptGDB: 地理数据库对象 name: 类名 |
| Open ( string url ) | bool 成功 / 失败； true/false | 重载 . 打开类 通过 URL 打开注记类 | url 格式以本地数据源： gdbp://MapGisLocal/ 数据库名称 /acls/ 注记类图层名 |
| Open ( string name, int verID ) | bool 成功 / 失败； true/false | 重载 . 打开类 通过注记类图层名打开 | name ：类名 verID ：版本编号 |
| Open ( int id, int verID ) | bool 成功 / 失败； true/false | 重载 . 打开类 通过注记类 ID 打开 | id ：类 ID verID ：版本编号 |
| ProjTrans ( SRefData sref ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | sref ：目的空间参考系 |
| ProjTrans ( SRefData srcSref, SRefData desSref ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | srcSref ：源空间参考系 desSref ：目的空间参考系 |
| ProjTrans ( SRefData sref, ElpTransParam param ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | sref ：目的空间参考系 param ：椭球投影转换参数对象 |
| ProjTrans ( SRefData srcSref, SRefData desSref, ElpTransParam param ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | srcSref ：源空间参考系 desSref ：目的空间参考系 param ：坐标系转换参数对象 |
| ProjTrans ( SRefData sref, AnnotationCls acls, ElpTransParam param ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | sref ：目的空间参考系 acls ：注记类对象 param ：椭球投影转换参数对象 |
| ProjTrans ( SRefData srcSref, SRefData desSref, AnnotationCls acls, ElpTransParam param ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | srcSref ：源空间参考系 desSref ：目的空间参考系 acls ：目标注记类 param ：坐标系转换参数对象 |
| ProjTransEx( SRefData sref, bool isRotateSymbol ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | sref: 目的空间参考系 isRotateSymbol: 是否对于投影后的角度进行偏转 |
| ProjTransEx( SRefData srcSref, SRefData desSref, bool isRotateSymbol ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | srcSref: 源空间参考系 desSref: 目的空间参考系 isRotateSymbol: 是否对于投影后的角度进行偏转 |
| ProjTransEx( SRefData sref, ElpTransParam param, bool isRotateSymbol ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | sref: 目的空间参考系 param: 坐标系转换参数对象 isRotateSymbol: 是否对于投影后的角度进行偏转 |
| ProjTransEx( SRefData srcSref, SRefData desSref, ElpTransParam param, bool isRotateSymbol ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | srcSref: 源空间参考系 desSref: 目的空间参考系 param: 坐标系转换参数对象 isRotateSymbol: 是否对于投影后的角度进行偏转 |
| ProjTransEx( SRefData sref, AnnotationCls acls, ElpTransParam param, bool isRotateSymbol ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | sref: 目的空间参考系 acls: 目标注记类 param: 坐标系转换参数对象 isRotateSymbol: 是否对于投影后的角度进行偏转 |
| ProjTransEx( SRefData srcSref, SRefData desSref, AnnotationCls acls, ElpTransParam param, bool isRotateSymbol ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | srcSref: 源空间参考系 desSref: 目的空间参考系 acls: 目标注记类 param: 坐标系转换参数对象 isRotateSymbol: 是否对于投影后的角度进行偏转 |
| Query( QueryDef def ) | RecordSet 成功返回查询结果集 | 查询 | def: 查询条件对象 |
| Remove ( DataBase ptGDB, string name ) | bool 成功 / 失败； true/false | 重载 . 删除类 据类名删除类 | ptGDB ：地理数据库对象 name ：类名 |
| Remove ( DataBase ptGDB, int id ) | bool 成功 / 失败； true/false | 重载 . 删除类 根据类 ID 删除类 | ptGDB ：地理数据库对象 id ：类 ID |
| Select ( QueryDef def ) | RecordSet 成功返回查询结果集 | 查询 | def ：查询条件对象 |
| SelectToCls ( QueryDef def, IVectorCls destCls, SelectToClsOption seloption ) | bool 成功 / 失败； true/false | 对象提取 | def ：提取条件 destCls ：目的注记类 seloption ：查询类型参数 |
| SetDefValBySubType ( int code, string fldName, object obj ) | bool 成功 / 失败； true/false | 设置子类型对应的非子类型字段的缺省值 | code ：子类型编码值 fldName ：属性字段名称 obj ：缺省值 |
| SetDmnBySubType ( int code, string fldName, int dmnID ) | bool 成功 / 失败； true/false | 设置子类型对应的非子类型字段的域 ID | code ：编码 fldName ：属性字段名称 dmnID ：域 ID |
| SetMetadata ( GeoMetadata metadata ) | bool 成功 / 失败； true/false | 设置元数据 | metadata ：元数据类 |
| SubSet ( RecordSet xset ) | bool 成功 / 失败； true/false | 减去集 | xset ：结果集对象 |
| SyncMetadata () | bool 成功 / 失败； true/false | 同步元数据 | 无 |
| Transfrom ( TransParams params, Dot oriDot, bool chgParam ) | bool 成功 / 失败； true/false | 图形变换 | params ：图形变换对象 oriDot ：原始坐标点 chgParam ：是否变换 |
| static UnArchive( DataBase ptGDB, int id, bool bRev ) | bool 成功 / 失败； true/false | 重载 取消归档 | ptGDB: 地理数据库对象 id: 类 ID bRev: 是否归档数据 |
| static UnArchive( DataBase ptGDB, string name, bool bRev ) | bool 成功 / 失败； true/false | 重载 取消归档 | ptGDB: 地理数据库对象 name: 类名 bRev: 是否归档数据 |
| Update ( long oid, IGeometry geom, Record rcd, GeomInfo info ) | bool 成功 / 失败； true/false | 更新对象 | oid ：对象 OID geom ：几何信息 rcd ：属性信息 ( 可传入 null, 表示不更新属性信息 ) info ：图形信息 ( 无意义 , 注记类的图形信息都在 geom 参数中 ) |
| UpdateAtt ( long oid, Record rcd ) | bool 成功 / 失败； true/false | 更新注记对象属性信息 ( 支持批量更新 ) 说明： 1 - 在调用 BeginBatch() 成功后 , 并且批量操作类型是 UpdateAtt ， 该函数内部会执行批量更新操作；否则会执行普通更新操作 2 - 只有在调用 EndBatch() 成功后，才会保证要更新的所有数据才会更新完毕。 3 - 在批量更新属性时，不会在支持其它批量操作。 4 - 在批量更新时，不支持对二进制数据的更新 | oid ：对象 OID rcd ：属性信息 |
| UpdateFields ( Fields newVal ) | int >0: 属性结构设置成功 0: 属性结构设置失败 -14501 : 该类被打开多次，为保证数据安全，不允许执行该操作 -1506: 字段必须支持 NULL ，原记录集中该字段存在 NULL 值 -1505: 不能更新字段类型，因为该字段下设置了域值 -1504: 不能更新字段名，因为该字段下设置了域值 -1501: 字段不能被删除，因为该字段存在子类型 | 设置属性结构 | newVal ：新字段 |
| UpdateSIndex () | bool 成功 / 失败； true/false | 更新当前空间索引类型 | 无 |

### 示例

#### AddSet 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开源注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 测试注记图层 " )) { // 创建新的注记类图层 AnnotationCls desancls = new AnnotationCls(); if (desancls.Create( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " ) <= 0) { MessageBox.Show( " 创建失败！请检查是否有同名图层 " ); return ; } // 查询源注记图层中所有要素 RecordSet rcdset= ancls.Select( new QueryDef()); // 添加记录集 if (desancls.AddSet(rcdset)) { MessageBox.Show( " 添加成功！ " ); } else { MessageBox.Show( " 添加失败！ " ); } // 关闭注记类 ancls.Close(); desancls.Close(); } |

#### AnnToField 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; AnnotationCls _AnnotationCls = null ; // 变量初始化 _GDBServer = new Server(); // 连接数据源，打开数据库 bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (rtn) { // 此处打开的示例数据库的名称 , 实际数据库根据需求来打开 GDB = _GDBServer.OpenGDB( "DevelopDB" ); if (GDB == null ) { MessageBox.Show( " 打开数据库失败 " ); return ; } _AnnotationCls = new AnnotationCls(GDB); // 此处打开示例数据库中的注记类 , 实际注记类根据需求来打开 rtn = _AnnotationCls.Open( "R_Dsmt1.wt" , 0); if (rtn) { // 将属性条件满足 "test='2010'" 对象注记转为属性字段索引为 1 的字段中 // 若是所有对象注记转属性，第二个参数设为 null rtn = _AnnotationCls.AnnToField(1, "test='2010'" ); if (rtn) { MessageBox.Show( " 注记转属性成功 " ); } else { MessageBox.Show( " 注记转属性失败 " ); } // 关闭类、数据库、断开数据源 _AnnotationCls.Close(); GDB.Close(); _GDBServer.DisConnect(); } } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### AnnToField(Int32,String) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Info; Server svr = null ; IVectorCls VectorCls = null ; LinInfo _LinInfo = null ; // 变量初始化 svr = new Server(); _LinInfo = new LinInfo(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); VectorCls = new SFeatureCls(gdb); rtn = VectorCls.Open( " 中心线 " , 0); if (rtn) { // 给 ID 为 2 的对象更新信息 long Int = 2; // 图形信息设置 int [] clr = new int [3]; clr[0] = 7; _LinInfo.OutClr = clr; // 补充：如果第三步打开的简单要素类为点类型， UpdateInfo 第二个参数传入的类型应为 PntInfo ；如果第三步打开的简单要素类为区类型， //UpdateInfo 第二个参数传入的类型应为 RegInfo rtn = VectorCls.UpdateInfo(Int, _LinInfo); if (rtn) { MessageBox.Show( " 更新信息成功 " ); } else { MessageBox.Show( " 更新信息失败 " ); } // 关闭类、数据库、断开数据源 VectorCls.Close(); gdb.Close(); svr.DisConnect(); } } |

#### Append(IGeometry,Record, GeomInfo ) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; // 注记类对象 AnnotationCls _AnnotationCls = null ; Dot dot = null ; // 文本注记对象 TextAnno text = null ; // 文本注记格式对象 TextAnnInfo annInfo = null ; _AnnotationCls= new AnnotationCls(); // 通过 url 打开注记类图层 int clID = _AnnotationCls.Create( "gdbp://MapGisLocal/DevelopDB/acls/TestAnn.wt" ); if (clID>0) { // 初始化对象 text= new TextAnno(); // 设置坐标点 dot= new Dot(100,200); // 设置注记对象的定位点 text.AnchorDot=dot; // 设置文本内容 text.Text= " 中地 " ; // 设置文本格式信息 annInfo= new TextAnnInfo(); annInfo.Angle = 30; // 字串角度 annInfo.Height = 30; // 高度 annInfo.Width = 30; // 宽度 text.SetAnnInfo(annInfo); // 添加对象，返回对象 ID long id= _AnnotationCls.Append(text, null , null ); _AnnotationCls.Close(); } |  |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### AppendSubType 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { SubType subType = new SubType(); subType.Code = 3; subType.name = "3" ; // 设置子类型 if (ancls.AppendSubType (subType)) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败 " ); ancls.Close(); } |  |

#### CalRange 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { if (ancls.CalRange()) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); ancls.Close(); } |

#### Clear 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 清空数据 if (ancls.Clear()) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); ancls.Close(); } |  |

#### Close 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 关闭数据 if (ancls.Close()) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); } |  |

#### CopySet 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 查询所有要素 RecordSet rcdset = ancls.Select( new QueryDef()); AnnotationCls desancls = new AnnotationCls(); if (desancls.Create( "gdbp://MapGisLocal/ 测试数据库 /acls/ 注记 " )<0) return ; // 关闭数据 if (desancls.CopySet(rcdset)) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); ancls.Close(); desancls.Close(); } |  |

#### Create(String) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; AnnotationCls ancls = new AnnotationCls(); // 创建注记类 if (ancls.Create( "gdbp://MapGisLocal/ 测试数据库 /acls/ 注记 " ) > 0) MessageBox.Show( " 创建成功！ " ); else MessageBox.Show( " 创建失败！ " ); ancls.Close(); |  |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Create(String,AnnType,Int32,Int32,Fields) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; // 注记类对象 AnnotationCls _AnnotationCls = null ; bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (rtn) { // 打开的是示例数据库 , 实际数据库应根据自己需求来打开 GDB = _GDBServer.OpenGDB( "DevelopDB" ); // 初始化注记类 _AnnotationCls = new AnnotationCls(GDB); // 创建一个新的注记类图层 Random d = new Random(); int ID = _AnnotationCls.Create( "Ann" + d.Next(1000), AnnType.Text, 0, 0, null ); } |  |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### CreateAttIndex(String,List< String >,AttIndexType,Boolean,Boolean,Int32,String) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { List < string >fldname= new List< string > (); // 添加属性字段 fldname.Add( "X" ); fldname.Add( "Y" ); string error= "" ; if (ancls.CreateAttIndex( "" , fldname,AttIndexType .Normal, true , true , 6, out error)) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); ancls.Close(); } |  |

#### CreateAttIndex(List<String>, Boolean ,Boolean) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { List< string > fldname = new List< string >(); // 添加属性字段 fldname.Add( "XX" ); fldname.Add( "YY" ); if (ancls.CreateAttIndex(fldname , true , true )) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); } |  |

#### CreateSIndex 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { //R 树索引 RTreeIndex RTreeeIndex = new RTreeIndex(); // 创建 R 树索引 int i= ancls.CreateSIndex(RTreeeIndex); if (i > 0) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); ancls.Close(); } |  |

#### Delete 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 删除 oid 为 1 的要素 if (ancls.Delete(1)) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); ancls.Close(); } |  |

#### DelSubType 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 根据子类型编码删除子类型 if (ancls.DelSubType(1)) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); ancls.Close(); } |  |

#### Dispose() 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 关闭注记类 ancls.Close(); // 销毁对象 ancls.Dispose(); } |  |

#### DropAttIndex 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://sa:sa@WUJIABEI-PC/ 数据库版本测试 /acls/ 结果注记 " )) { // 获取属性索引信息 List<AttIndexInfo> attIndexInfo = ancls.AttIndexList; if (attIndexInfo.Count <= 0 || attIndexInfo == null ) return ; string error= " 删除失败！ " ; if (ancls.DropAttIndex(attIndexInfo[0].IndexName, out error)) MessageBox.Show( " 删除成功！ " ); else MessageBox.Show( " 删除失败！ " ); ancls.Close(); } |  |

#### DropSIndex 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 移除 R 树索引 if (ancls.DropSIndex(SIndexType.RTree)) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); ancls.Close(); } |  |

#### Get 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; using MapGIS.GeoObjects.Att; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { IGeometry geom = null ; Record Record = new Record(); GeomInfo GeomInfo = null ; // 根据 OID ，获取注记类的要素信息 if (ancls.Get(2, out geom, out Record, out GeomInfo)) { switch (geom.Type) { case GeometryType.Anno : TextAnno textAnno = geom as TextAnno; // 获取注记文本信息 string text = textAnno.Text; break ; } } ancls.Close(); } |  |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetAtt 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; AnnotationCls ancls = new AnnotationCls(); Record Record = new Record(); Fields Filds = new Fields(); Field Field = new Field(); // 获取对象 ID 为 2 的对象信息 long OID = 2; // 打开注记类 if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 获取属性信息 Record = ancls.GetAtt(OID); // 获取属性结构 Filds = Record.Fields; // 获取对象具体属性记录信息的 int num = Filds.Count; for ( short i = 0; i < num; i++) { Field = Filds.GetItem(i); string name = Field.FieldName; FieldType type = Field.FieldType; // 根据字段类型获取相应值 switch (type) { case FieldType.FldBinary: object val = null ; val = Record.get_FldVal(name); break ; case FieldType.FldBlob: break ; case FieldType.FldByte: break ; case FieldType.FldString: break ; //....... //....... case FieldType.FldMap: object val1 = null ; // 获取对应字段值 val1 = Record.get_FldVal(name); break ; } } // 关闭类、数据库、断开数据源 ancls.Close(); } |  |

备注 1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetGeometry 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; using MapGIS.GeoObjects.Att; using MapGIS.GeoObjects; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; AnnotationCls _AnnotationCls = null ; IGeometry geom = null ; Record _Record = null ; GeomInfo _GeomInfo = null ; TextAnno TextAnno = null ; ArcAnno ArcAnno = null ; CircleAnno CircleAnno = null ; HtmlAnno HtmlAnno = null ; TextAnnInfo TextFormat = null ; ImageAnno ImageAnno = null ; Dot Dot = null ; // 变量初始化 _GDBServer = new Server(); _Record = new Record(); // 连接数据源，打开数据库 bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (!rtn) { MessageBox.Show( " 数据源连接失败 " ); return ; } // 打开的为示例数据库 GDB = _GDBServer.OpenGDB( "DevelopDB" ); _AnnotationCls = new AnnotationCls(GDB); // 此处打开的是示例数据库中的注记类 rtn = _AnnotationCls.Open( "R_Dsmt1.wt" , 0); // 获取对象 ID 为 2 的对象信息 long OID = 2; geom = _AnnotationCls.GetGeometry(OID); // 获取几何对象的类型 GeometryType type = geom.Type; switch (type) { case GeometryType.Point: break ; //.................. // 具体的类型详见枚举 meGeometryType //.................. case GeometryType.Anno: TextAnno = geom as TextAnno; ArcAnno = geom as ArcAnno; CircleAnno = geom as CircleAnno; ImageAnno = geom as ImageAnno; if (TextAnno != null ) { // 获取注记对象的定位点 Dot = TextAnno.AnchorDot; double x = Dot.X; double y = Dot.Y; // 获取注记类型，具体有哪些类型详见枚举 meAnnType AnnType AnnTye = TextAnno.AnnType; // 获取文本内容 string Text = TextAnno.Text; // 获取文本格式信息 TextFormat = (TextAnnInfo)TextAnno.GetAnnInfo(); double height = TextFormat.Height; // 高度 double angle = TextFormat.Angle; // 字串角度 int clr = TextFormat.Color; // 颜色 MessageBox.Show( " 对象位置为（ " + x + "," + y + ")" ); } // 其它几种注记类型，获取其相关信息与上面类似 //................ break ; case GeometryType.Unknown: break ; } // 关闭类、数据库、断开数据源 _AnnotationCls.Close(); GDB.Close(); _GDBServer.DisConnect(); |  |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetMetadata 方法 示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase;] using MapGIS.GeoObjects.Metadata; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 获取元数据 GeoMetadata metadata = ancls.GetMetadata( true ); if (metadata != null ) MessageBox.Show( " 成功！ " ); ancls.Close(); } |  |

#### GetRect 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 获取对象外包矩形 Rect rect= ancls.GetRect(2); if (rect != null ) MessageBox.Show( " 成功获取到外包矩形！ " ); else MessageBox.Show( " 获取失败！ " ); ancls.Close(); } |  |

#### GetSIndexType 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { SIndexType indexType = ancls.GetSIndexType(); ancls.Close(); } |  |

#### GetSubTypeName 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 获取子类型名字 string name=ancls.GetSubTypeName(1); ancls.Close(); } |  |

#### HasOpen 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 判断注记类是否打开 if (ancls.HasOpen()) MessageBox.Show( " 该类已打开 " ); else MessageBox.Show( " 该类未打开！ " ); ancls.Close(); } |  |

#### HasSIndex 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 判断注记类是否建立 R 树索引 if (ancls.HasSIndex(SIndexType.RTree)) MessageBox.Show( " 该类已建立 R 树索引 " ); else MessageBox.Show( " 该类未建立 R 树索引！ " ); ancls.Close(); } |  |

#### Open(String) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 通过 URL 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { ancls.Close(); } |  |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Open(String,Int32) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 连接数据源 Server svr = new Server(); svr.Connect( "MapGISLocal" , "" , "" ); // 打开数据库 DataBase gdb = svr.OpenGDB( " 测试数据库 " ); if (gdb != null ) { AnnotationCls ancls = gdb.GetXClass(XClsType.ACls) as AnnotationCls; if (ancls.Open( " 结果注记 " , 0)) { MessageBox.Show( " 打开成功！ " ); ancls.Close(); } else { MessageBox.Show( " 打开失败！ " ); } gdb.Close(); } svr.DisConnect(); |  |

#### Open(Int32,Int32) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 连接数据源 Server svr = new Server(); svr.Connect( "MapGISLocal" , "" , "" ); // 打开数据库 DataBase gdb = svr.OpenGDB( " 测试数据库 " ); if (gdb != null ) { AnnotationCls ancls = gdb.GetXClass(XClsType.ACls) as AnnotationCls; if (ancls.Open(73,0)) { MessageBox.Show( " 打开成功！ " ); ancls.Close(); } else { MessageBox.Show( " 打开失败！ " ); } gdb.Close(); } svr.DisConnect(); |  |

#### ProjTrans(SRefData, SRefData ,AnnotationCls,ElpTransParam) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.SpatialRef; // 待投影转换注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 获取源空间参考系 ID int SrID = ancls.SrID; // 打开数据库，获取源空间参考对象 DataBase gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 测试数据库 " ); if (gdb == null ) return ; SRefData sreData = gdb.SpatialRefMng.Get(SrID); // 空间参考注记类 AnnotationCls SfclsSr = new AnnotationCls(); if (SfclsSr.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /acls/ 省名注记 " )) { DataBase db = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); // 目的参考系 ID int desSrId = SfclsSr.SrID; // 目的参考系 SRefData desSreData = db.SpatialRefMng.Get(desSrId); AnnotationCls desancls = new AnnotationCls(); // 创建投影转换结果注记类 if (desancls.Create( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " ) <= 0) return ; // 执行投影转换 if (ancls.ProjTrans(sreData, desSreData, desancls, null )) { MessageBox.Show( " 转换成功！ " ); } SfclsSr.Close(); } ancls.Close(); } |  |

#### ProjTrans(SRefData, AnnotationCls ,ElpTransParam) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.SpatialRef; // 待投影转换注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 打开数据库，获取源空间参考对象 DataBase gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb == null ) return ; // 空间参考注记类 AnnotationCls SfclsSr = new AnnotationCls(); if (SfclsSr.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /acls/ 省名注记 " )) { DataBase db = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); // 目的参考系 ID int desSrId = SfclsSr.SrID; // 目的参考系 SRefData desSreData = db.SpatialRefMng.Get(desSrId); AnnotationCls desancls = new AnnotationCls(); // 创建投影转换结果注记类 if (desancls.Create( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 1" ) <= 0) return ; // 执行投影转换 if (ancls.ProjTrans(desSreData, desancls, null )) { MessageBox.Show( " 转换成功！ " ); } SfclsSr.Close(); } ancls.Close(); } |  |

#### ProjTrans(SRefData,SRefData,ElpTransParam) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.SpatialRef; // 待投影转换注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 获取源空间参考系 ID int SrID = ancls.SrID; // 打开数据库，获取源空间参考对象 DataBase gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb == null ) return ; SRefData sreData = gdb.SpatialRefMng.Get(SrID); // 空间参考注记类 AnnotationCls SfclsSr = new AnnotationCls(); if (SfclsSr.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /acls/ 省名注记 " )) { DataBase db = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); // 目的参考系 ID int desSrId = SfclsSr.SrID; // 目的参考系 SRefData desSreData = db.SpatialRefMng.Get(desSrId); // 执行投影转换 if (ancls.ProjTrans(sreData, desSreData, null )) { MessageBox.Show( " 转换成功！ " ); } SfclsSr.Close(); } ancls.Close(); } |  |

#### ProjTrans(SRefData, ElpTransParam ) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.SpatialRef; // 待投影转换注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 打开数据库，获取源空间参考对象 DataBase gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb == null ) return ; // 空间参考注记类 AnnotationCls SfclsSr = new AnnotationCls(); if (SfclsSr.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /acls/ 省名注记 " )) { DataBase db = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); // 目的参考系 ID int desSrId = SfclsSr.SrID; // 目的参考系 SRefData desSreData = db.SpatialRefMng.Get(desSrId); ElpTransParam para = new ElpTransParam(); // 执行投影转换 if (ancls.ProjTrans(desSreData, para)) { MessageBox.Show( " 转换成功！ " ); } SfclsSr.Close(); } ancls.Close(); } |  |

#### ProjTrans(SRefData, SRefData ) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.SpatialRef; // 待投影转换注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 获取源空间参考系 ID int SrID = ancls.SrID; // 打开数据库，获取源空间参考对象 DataBase gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb == null ) return ; SRefData sreData = gdb.SpatialRefMng.Get(SrID); // 空间参考注记类 AnnotationCls SfclsSr = new AnnotationCls(); if (SfclsSr.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /acls/ 省名注记 " )) { DataBase db = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); // 目的参考系 ID int desSrId = SfclsSr.SrID; // 目的参考系 SRefData desSreData = db.SpatialRefMng.Get(desSrId); ElpTransParam para = new ElpTransParam(); // 执行投影转换 if (ancls.ProjTrans(sreData, desSreData)) { MessageBox.Show( " 转换成功！ " ); } SfclsSr.Close(); } ancls.Close(); } |  |

#### ProjTrans(SRefData) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.SpatialRef; // 待投影转换注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 打开数据库，获取源空间参考对象 DataBase gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 测试数据库 " ); if (gdb == null ) return ; // 空间参考注记类 AnnotationCls SfclsSr = new AnnotationCls(); if (SfclsSr.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /acls/ 省名注记 " )) { DataBase db = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); // 目的参考系 ID int desSrId = SfclsSr.SrID; // 目的参考系 SRefData desSreData = db.SpatialRefMng.Get(desSrId); ElpTransParam para = new ElpTransParam(); // 执行投影转换 if (ancls.ProjTrans(desSreData)) { MessageBox.Show( " 转换成功！ " ); } SfclsSr.Close(); } ancls.Close(); } |  |

#### Remove(DataBase,String) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; Server svr = new Server(); if (svr.Connect( "MapGISLocal" , "" , "" )) { // 打开数据库 DataBase gdb = svr.OpenGDB( " 测试数据库 " ); // 根据类名，删除注记类 if (AnnotationCls.Remove(gdb, " 结果注记 " )) { MessageBox.Show( " 删除成功 " ); } else { MessageBox.Show( " 删除失败 " ); } gdb.Close(); } |  |

#### Remove(DataBase,Int32) 方法 示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; Server svr = new Server(); if (svr.Connect( "MapGISLocal" , "" , "" )) { // 打开数据库 DataBase gdb = svr.OpenGDB( " 测试数据库 " ); // 根据类 ID ，删除注记类 if (AnnotationCls.Remove(gdb, 73)) { MessageBox.Show( " 删除成功 " ); } else { MessageBox.Show( " 删除失败 " ); } gdb.Close(); } |  |

#### Select 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 设置属性查询条件 QueryDef def= new QueryDef (); def.Filter = " 序号 =2" ; // 执行查询 RecordSet rcdset = ancls.Select(def); if (rcdset == null || rcdset.Count == 0) { MessageBox.Show( " 未查询到结果！ " ); } ancls.Close(); } |  |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### SelectToCls 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; using MapGIS.GeoObjects; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 设置属性查询条件 QueryDef def = new QueryDef(); def.Filter = " 序号 =2" ; AnnotationCls destancls = new AnnotationCls(); if (destancls.Create( "gdbp://MapGisLocal/ 测试数据库 /acls/ 注记查询结果 " ) <= 0) return ; // 设置查询类型 SelectToClsOption selectToClsOption = new SelectToClsOption(); selectToClsOption.SetOption(SelToClsType.HasInfo, 1); // 执行查询 if (ancls.SelectToCls(def, destancls, selectToClsOption)) { MessageBox.Show( " 成功！ " ); } else { MessageBox.Show( " 失败！ " ); } ancls.Close(); } |  |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### SetDefValBySubType 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 设置子类型对应的非子类型字段的缺省值 if (ancls.SetDefValBySubType(1, "X" , " 第一级 " )) { MessageBox.Show( " 成功！ " ); } else { MessageBox.Show( " 失败！ " ); } ancls.Close(); } |  |

#### SetDmnBySubType 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 设置子类型对应的非子类型字段的域 ID if (ancls.SetDefValBySubType(1, "X" , "111" )) { MessageBox.Show( " 成功！ " ); } else { MessageBox.Show( " 失败！ " ); } ancls.Close(); } |  |

#### SetMetadata 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 获取元数据 GeoMetadata matadata = ancls.GetMetadata( false ); // 设置元数据 if (ancls.SetMetadata(matadata)) { MessageBox.Show( " 成功！ " ); } else { MessageBox.Show( " 失败！ " ); } ancls.Close(); } |  |

#### SubSet 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开源注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 测试注记图层 " )) { // 设置查询条件 QueryDef def = new QueryDef(); def.Filter = " 序号 =1" ; // 查询源注记图层中满足条件的记录集 RecordSet rcdset = ancls.Select(def); // 减去记录集 if (ancls.SubSet(rcdset)) { MessageBox.Show( " 成功！ " ); } else { MessageBox.Show( " 失败！ " ); } // 关闭注记类 ancls.Close(); } |  |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### SyncMetadata 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 结果注记 " )) { // 同步元数据 ancls.SyncMetadata(); ancls.Close(); } |  |

#### Transfrom 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 测试注记图层 " )) { // 设置图形变换的类型列表，图形变换时按顺序变换 TransType[] transLst = new TransType[1]; // 设置图形变换的类型：角度变换 transLst[0] = TransType.Rotate; TransParams TransParams = new TransParams(); Dot dot = new Dot(114.5, 30.7); // 设置图形变换类型 if (!TransParams.SetTransTypes(transLst)) return ; // 设置角度变换的值 TransParams.Angle = 30; // 图形转换 if (ancls.Transfrom(TransParams, dot, true )) MessageBox.Show( " 转换成功！ " ); else MessageBox.Show( " 转换失败！ " ); ancls.Close(); |  |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Update 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Info; using MapGIS.GeoObjects.Geometry; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 测试注记图层 " )) { // 设置注记的几何信息，本示例为文本注记，修改注记的文本 TextAnno textAnno = new TextAnno(); textAnno.Text = " 更新注记文本信息测试 " ; TextAnnInfo textInfo = new TextAnnInfo(); textInfo.Color = 6; textInfo.Height = 3; textInfo.Width = 5; // 设置注记参数信息 textAnno.SetAnnInfo(textInfo); // 设置注记文本的坐标 Dot dot = new Dot(-50, 107); textAnno.AnchorDot = dot; if (ancls.Update(2, textAnno, null , null )) MessageBox.Show( " 更新成功！ " ); else MessageBox.Show( " 更新失败！ " ); ancls.Close(); } |  |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### UpdateAtt 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Att; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 测试注记图层 " )) { // 设置注记的属性信息 Record rcd = ancls.GetAtt(2); rcd.SetValue( " 序号 " , 22); if (ancls.UpdateAtt(2,rcd)) MessageBox.Show( " 更新成功！ " ); else MessageBox.Show( " 更新失败！ " ); ancls.Close(); } |  |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### UpdateFields 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 测试注记图层 " )) { // 获取注记类源属性结构 Fields fields = ancls.Fields; // 设置新增属性字段信息（字段名、字段类型、长度） Field field = new Field(); field.FieldName = " 编号 " ; field.FieldLength = 15; field.MskLength = 15; field.FieldType = FieldType.FldInt64; if (fields.AppendField(field) > 0) MessageBox.Show( " 添加成功！ " ); else MessageBox.Show( " 添加失败 " ); ancls.Fields = fields; ancls.Close(); } |

#### UpdateSIndex 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开注记类 AnnotationCls ancls = new AnnotationCls(); if (ancls.Open( "gdbp://MapGisLocal/ 测试数据库 /acls/ 测试注记图层 " )) { // 更新控件索引 ancls.UpdateSIndex(); ancls.Close(); } |

## AttIndexInfo类

- Kind: `class`
- API name: `AttIndexInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-AttIndexInfo%E7%B1%BB.htm
- Content checksum: `e451ceb40cb874cef59fb0328b5b4446d31087b1c6a2de0d8240b037b25e9693`

## AttIndexInfo 类

属性索引信息

构造函数： public AttIndexInfo();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Desicribe | string | 描述信息 |
| IndexKeys | string | 索引关键字段 |
| IndexName | string | 索引名称 |
| TableName | string | 数据库中表名 |
| TableOwner | string | 数据库中表的所有者名称 |

## DataBase类

- Kind: `class`
- API name: `DataBase`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-DataBase%E7%B1%BB.htm
- Content checksum: `cd2fde6e11ee33ba3c72d726f10a05ca1458eb9cc2671aec7f2471ace96b99ee`

## DataBase 类

地理数据库对象

构造函数： public DataBase();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DomainMng | DomainMng | 只读，获取域集管理对象 |
| HasOpened | bool | 只读，数据库是否已打开 |
| HistoryMng | HistoryMng | 只读，获取历史管理对象 |
| ID | int | 只读，获取数据库 ID |
| IsInEditting | bool | 只读，是否处于编辑状态 |
| LogMng | LogMng | 只读，获取日志管理对象 |
| Name | string | 只读，获取当前打开的数据库的名称 |
| OptionItem | List< ConfigOption > | 可读写，地理数据库的配置项 |
| ReplicaMng | int | 只读，获取离线编辑管理对象 |
| RuleMng | Fields | 只读，获取规则管理对象 |
| SecurityMng | DataBase | 只读，获取安全管理对象 |
| Server | bool | 只读，获取数据源 |
| SpatialRefMng | string | 只读，获取空间参考系管理对象 |
| URL | Rect | 只读，获取数据库 URL |
| VersionMng | List<int> | 只读，获取版本管理对象 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| BatUpdateAtt( IVectorCls cls, UpdateBuff attbuf ) | bool 成功 / 失败 true/false | 批量属性更新 | cls: 矢量类 attbuf: 批量更新属性对象 |
| BeginEdit() | Int32 成功 / 失败 1/ 小于等于 0 | 开始编辑 | 无 |
| Close () | bool 成功 / 失败 true/false | 关闭数据库 | 无 |
| Compress() | bool 成功 / 失败 true/false | 压缩 | 无 |
| CreateFds ( string name, int srID ) | Int 成功返回要素数据集 ID ，失败返回小于等于 0 | 创建要素数据集 | name ：要素数据集名称 srID ：空间参考系 ID |
| Dispose() | 无 | 释放数据库 | 无 |
| Encrypt ( string key ) | bool 成功 / 失败 true/false | 数据库加密 , 对本地文件数据库有效 | key ：密码 |
| EndEdit( bool bIsSave ) | Int32 成功 / 失败 1/ 小于等于 0 | 结束编辑 | bIsSave: 是否保存编辑内容 |
| FdsSyncMetadata ( int dsID ) | bool 成功 / 失败 true/false | 同步要素数据集元数据 | dsID ：要素数据集 ID |
| FreeTempDB ( DataBase gdb ) | bool 成功 / 失败 true/false | 释放临时库 | gdb ：地理数据库对象 |
| GetDBInfo( HDFType hdfType ) | List< DBInfo > 返回 DBInfo 列表 | 获取数据库数据文件信息，只支持本地数据源。 | hdfType ： HDF 文件类型 |
| GetDefaultPrecision( int srID, Precision precision ) | Int32 成功 / 失败 1/ 小于等于 0 | 获取默认的数据精度。 | srID: 参照系 ID precision: 数据精度 |
| GetXClass ( XClsType type ) | IBasCls 成功返回类对象 | 初始化类对象 | type ：要获取的对象类型：简单要素类、 CAD 类、注记类等 |
| GetXclses ( XClsType type, int dsID ) | List<int> 成功指定数据集类 ID 列表 | 指定数据集类 ID 列表 | type ：类类型 dsID ：要素数据集 ID |
| GetXclses ( XClsType type, int dsID, XClsEnumType enumType, bool isSortByName ) | List<int> 成功指定数据集类 ID 列表 | 指定数据集类 ID 列表 | type ：类类型 dsID ：要素数据集 ID enumType ：枚举类型 isSortByName ：是否按名称排序 |
| GetXclsInfo ( XClsType type, int xclsID ) | IXClsInfo 成功返回类信息对象 | 获取指定类 ID 的类的信息 | type ：类类型 xclsID ：指定类的 ID 号 |
| GetXclsInfoList ( XClsType type, int dsID, XClsEnumType enumType, bool isSortByName ) | IXClsInfo 成功返回类信息对象 | 批量取类信息 | type ：类类型 dsID ：要素数据集 ID enumType isSortByName ：是否按类名称排序 |
| GetXClsMetadata ( int xclsID ) | GeoMetadata 成功返回类的元数据，失败返回空指针 | 获取类的元数据 | xclsID ：类 ID |
| GetXclsName ( XClsType type, int xclsID ) | String 成功返回类名称 | 获取指定类型和类 ID 的类的名字 | type ：类类型 xclsID ：类 ID |
| GetXclsNum ( XClsType type, int dsID ) | int 成功返回类个数 | 获取指定数据集下类的个数 | type ：类类型 dsID ：数据集或类的 ID |
| OpenByURL ( string url ) | DataBase 地理数据库 | 通过 url 打开地理数据库 | url ：数据库 URL |
| OpenTempDB () | DataBase 地理数据库 | 获取临时库 | 无 |
| RegisterXCls( List< MPGDBRegisterXClsInfo > clsInfos, LogEventReceiver logEvtRcvr ) | Int32 成功 / 失败 1/ 小于等于 0 | 注册数据到地理数据库 | clsInfos: 注册数据信息 |
| RemoveFds ( int dsID ) | bool 成功 / 失败 true/false | 删除要素数据集 | dsID ：要素数据集 ID |
| SaveEdit() | Int32 成功 / 失败 1/ 小于等于 0 | 保存编辑 | 无 |
| SetCryptKey ( string key ) | bool 成功 / 失败 true/false | 设置数据库加密密码 | key ：加密密码 |
| SetXClsMetadata ( int xclsID, GeoMetadata metadata ) | bool 成功 / 失败 true/false | 设置类的元数据 | xclsID ：类 ID metadata ：类的元数据 |
| UnEncrypt () | bool 成功 / 失败 true/false | 取消数据库加密 , 对本地文件数据库有效 | 无 |
| UpdateFds ( int dsID, string name, int srID ) | bool 成功 / 失败 true/false | 更新要素数据集 | dsID ：指定要素数据集 ID name ：更新的名称 srID ：更新的空间参考系 ID |
| Upgrade( LogEventReceiver logEvtRcvr ) | Int32 成功 / 失败 1/ 小于等于 0 | 升级地理数据库 | logEvtRcvr: 对调对象 |
| XClsIsExist ( XClsType type, string name ) | int 成功返回类 ID | 判断指定的类是否存在 | type ：类类型 name ：类名称 |

### 示例

#### Close 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; Server svr = new Server(); // 连接本地数据源 bool rtn = svr.Connect( "MapGisLocal" , "" , "" ); if (rtn) { // 打开数据库 gdb = svr.OpenGDB( "sample" ); if (gdb != null ) { // 关闭数据库 if (gdb.Close()) { MessageBox.Show( " 关闭数据库成功！ " ); } else { MessageBox.Show( " 关闭数据库失败！ " ); } } else { MessageBox.Show( " 打开地理数据库失败！ " ); } // 断开数据源连接 svr.DisConnect(); } else { MessageBox.Show( " 连接数据源不成功！ " ); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### CreateFds 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; Server svr = new Server(); // 连接本地数据源 bool rtn = svr.Connect( "MapGisLocal" , "" , "" ); if (rtn) { // 打开数据库 gdb = svr.OpenGDB( "myCSdb" ); if (gdb != null ) { // 压缩数据库 if (gdb.Compress()) { MessageBox.Show( " 压缩数据库成功！ " ); } else { MessageBox.Show( " 压缩数据库失败！ " ); } // 关闭数据库 gdb.Close(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } // 断开数据源连接 svr.DisConnect(); } else { MessageBox.Show( " 连接数据源不成功！ " ); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Encrypt 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; DataBase gdb = null ; gdb = DataBase.OpenByURL( "GDBP://MapGISLocal/ 中国地图 " ); if (gdb != null ) { bool isSuccess=gdb.Encrypt( "key" ); if (isSuccess) { MessageBox.Show( " 加密成功！ " ); } else { MessageBox.Show( " 加密失败！ " ); } gdb.Close(); gdb.Dispose(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### FdsSyncMetadata 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { //id 为 36 表示要素数据集：世界地图 if (gdb.FdsSyncMetadata(36)) { MessageBox.Show( " 同步要素数据集元数据成功！ " ); } else { MessageBox.Show( " 同步要素数据集元数据失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### FreeTempDB 方法示例

释放临时库 : 临时库保存在 Mapgis 安装目录的 temp 目录下 , 释放 不会从物理上删除临时库文件 , 只有应用程序退出会自动删除

| C# |
| --- |
| using MapGIS.GeoDataBase; DataBase gdb=DataBase.OpenTempDB(); if (gdb != null ) { bool rtn=DataBase.FreeTempDB(gdb); if (rtn) { MessageBox.Show( " 释放临时库成功 " ); } else { MessageBox.Show( " 释放临时库失败 " ); } } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetXClass 方法示例

获取简单要素类对象，只有首先获取了该类对象，才可以根据名称或 ID 来打开该类

| C# |
| --- |
| using MapGIS.GeoDataBase; DataBase gdb = null ; // 通过 URL 打开数据库 gdb = DataBase.OpenByURL( "GDBP://MapGISLocal/world" ); if (gdb != null ) { // 获取数据：设置要获取的数据类型 SFeatureCls sfcls= gdb.GetXClass(XClsType.SFCls) as SFeatureCls; if (sfcls != null ) { MessageBox.Show( " 获取类对象成功 !" ); } else { MessageBox.Show( " 获取类对象失败！ " ); } gdb.Close(); gdb.Dispose(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetXclses(XClsType,Int32) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 第一种：不指定数据集 ID ，即为 0 时，获取数据库中指定类型数据的 ID 列表。 Server svr = new Server(); bool r = svr.Connect( "MapGISLocal" , "" , "" ); DataBase gdb = svr.OpenGDB( "world" ); if (gdb != null ) { List< int > idlist = null ; idlist = gdb.GetXclses(XClsType.SFCls, 0); if (idlist != null ) { MessageBox.Show( " 该数据库下共有简单要素类 " + idlist.Count + " 个！ " ); } else { MessageBox.Show( " 该数据库下没有简单要素类 " ); } gdb.Close(); gdb.Dispose(); } // 第二种：获取指定数据集 ID 中的指定数据类型 ID 列表 Server svr = new Server(); bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); DataBase gdb = svr.OpenGDB( "world" ); if (gdb != null ) { // 获取要素数据集 ID 为 34 中的简单要素类 ID 列表 List< int > idlist= gdb.GetXclses(XClsType.SFCls,34) ; if (idlist.Count > 0) { MessageBox.Show( " 指定数据集中存在简单要素类 " ); } else { MessageBox.Show( " 指定数据集中不存在简单要素类 " ); } gdb.Close(); gdb.Dispose(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetXclses(XClsType,Int32, XClsEnumType ,Boolean) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; // 定义变量 DataBase gdb = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { List< int > idlist = gdb.GetXclses(XClsType.SFCls, 4, XClsEnumType.All, false ); if (idlist != null ) { MessageBox.Show( " 该数据库下共有简单要素类 " + idlist.Count + " 个！ " ); } else { MessageBox.Show( " 该数据库下没有简单要素类 " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### GetXclsInfo 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; Server svr = new Server(); bool r = svr.Connect( "MapGISLocal" , "" , "" ); DataBase gdb = svr.OpenGDB( "world" ); if (gdb != null ) { //ID=257 代表了 GDBP://MapGISLocal/ 示例数据 /sfcls/ 省会城市 IXClsInfo clsInfo = gdb.GetXclsInfo(XClsType.SFCls, 257); if (clsInfo != null ) { MessageBox.Show( " 类名： " + clsInfo.Name); } else { MessageBox.Show( " 获取类信息失败 !" ); } gdb.Close(); gdb.Dispose(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetXclsInfoList 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { //ID=4 代表了要素数据集：兰伯特 ( 全国 )_400 万 List<IXClsInfo> clsInfo = gdb.GetXclsInfoList(XClsType.SFCls, 4, XClsEnumType.All, true ); if (clsInfo != null ) { //MessageBox.Show(" 类名： " + clsInfo.Name); } else { MessageBox.Show( " 获取类信息失败 !" ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### GetXClsMetadata 方法示例

| C# |
| --- |
| using MapGIS.GeoObjects.Metadata ； using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { //id=11 代表的是 “gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /sfcls/ 主要公路 ” GeoMetadata geoMetadata = gdb.GetXClsMetadata(11); if (geoMetadata != null ) { MessageBox.Show( " 获取类的元数据成功！ " ); } else { MessageBox.Show( " 获取类的元数据失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### GetXclsName 方法示例

获取指定类的名称

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { //id=11 代表的是 “gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /sfcls/ 主要公路 ” string name = gdb.GetXclsName(XClsType.SFCls, 11); if (name != "" ) { MessageBox.Show( " 类名： " + name); } else { MessageBox.Show( " 获取类信息失败 !" ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetXclsNum 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { //id=4 代表的是 “gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 ” 要素数据集 int count = gdb.GetXclsNum(XClsType.SFCls, 4); if (count != 0) { MessageBox.Show( " 类个数： " + count); } else { MessageBox.Show( " 获取类信息失败 !" ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### OpenByURL 方法示例

通过 URL 直接打开地理数据库

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { MessageBox.Show( " 打开地理数据库成功 , 数据库 ID 为： " + gdb.ID); // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### OpenTempDB 方法示例

获取临时库：临时库保存在 Mapgis 安装目录的 temp 目录下，应用程序退出会自动删除

| C# |
| --- |
| using MapGIS.GeoDataBase; DataBase gdb=DataBase.OpenTempDB(); if (gdb != null ) { MessageBox.Show( " 获取临时库成功，数据库名： " +gdb.Name); gdb.Close(); } else { MessageBox.Show( " 获取临时库失败 " ); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### RemoveFds 方法示例

在地理数据库中删除要素数据集

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { int fdsId = gdb.XClsIsExist(XClsType.Fds, " 测试要素数据集 " ); if (fdsId > 0) { bool isSuccess = gdb.RemoveFds(fdsId); if (isSuccess) { MessageBox.Show( " 删除要素数据集成功！ " ); } else { MessageBox.Show( " 删除要素数据集失败！ " ); } } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### SetCryptKey 方法示例

| C# |
| --- |
| // 数据库加密 , 对本地文件数据库有效 using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { bool isSuccess = DataBase.SetCryptKey( "key" ); if (isSuccess) { MessageBox.Show( " 加密成功！ " ); } else { MessageBox.Show( " 加密失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### SetXClsMetadata 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/myCSdb" ); if (gdb != null ) { GeoMetadata geoMetadata = new GeoMetadata(); Fields fields = new Fields(); Field fild = new Field(); // 设置要添加的字段 fild.FieldName = " 中地数码 " ; // 字段长度 fild.FieldLength = 255; // 字段类型 fild.FieldType = FieldType.FldString; // 可编辑 fild.Editable = 1; // 字段字符长度，必须设置 fild.MskLength = 15; // 添加一个属性字段，字段名为：中地数码 fields.AppendField(fild); geoMetadata.Fields = fields; //id 为 4 表示要素数据集：世界地图 if (gdb.SetXClsMetadata(4, geoMetadata)) { MessageBox.Show( " 设置元数据成功！ " ); } else { MessageBox.Show( " 设置元数据失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### UnEncrypt 方法示例

解密地理数据库

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { bool isSuccess = gdb.UnEncrypt(); if (isSuccess) { MessageBox.Show( " 解密成功！ " ); } else { MessageBox.Show( " 解密失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### UpdateFds 方法示例

更新 ID 为 273 的要素数据集的名称

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { //ID=36 代表了 gdbp://MapGisLocal/ 示例数据 /ds/ 世界地图，名称为 ds 数据集的 ID 号 // 更行其名称为 “ 测试要素数据集更新 ” bool rtn = gdb.UpdateFds(36, " 测试要素数据集更新 " , 0); if (rtn) { MessageBox.Show( " 更新成功 " ); } else { MessageBox.Show( " 更新失败 !" ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### XClsIsExist 方法示例

判断是否存在指定名称的类

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { if (gdb.XClsIsExist(XClsType.SFCls, " 省会城市 " ) > 0) { MessageBox.Show( " 存在指定名称的类！ " ); } else { MessageBox.Show( " 不存在指定名称的类！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

## DataStore类

- Kind: `class`
- API name: `DataStore`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-DataStore%E7%B1%BB.htm
- Content checksum: `334f9af702d0277802f5847b3a68ba7626f5c70b052c321343cc9b1d45d0dfab`

## DataStore 类

数据存储桶对象

构造函数： public DataStore();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| HDFCount | int | 只读，获取存储桶中 HDF 文件数 |
| LogFlag | bool | 可读写，日志桶标志 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append ( string path, long size, FileExtendInfo info ) | bool 成功 / 失败 true/false | 向存储桶内添加 HDF 文件（将在磁盘中创建一个 HDF 文件） | path ： HDF 文件磁盘存储路径 size ：初始 HDF 文件大小 info ： HDF 文件增长信息 |
| Close () | bool 成功 / 失败 true/false | 关闭存储桶 | 无 |
| Create ( string path, long size, FileExtendInfo info, bool isOpen ) | bool 成功 / 失败 true/false | 创建存储桶 | path ：文件存储路径 size ：文件大小 info ：文件增长信息 isOpen ：创建成功后 , 是否打开 |
| DelHDFile ( string hdfName ) | bool 成功 / 失败 true/false | 根据地理数据库名称，删除存储桶中的 HDF 文件 | hdfName ：地理数库名称 |
| DelHDFile( int hdfNo ) | bool 成功 / 失败 true/false | 根据地理数据库编号，删除存储桶中的 HDF 文件 | hdfNo ：地理数据库编号 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetGlobalIDFID( DBSFileIDType type ) | List<Int32> 成功返回 ID 列表 | 获取全局 IDF 文件号列表 | type ： IDF 标识类型 |
| GetHDFExtendInfo ( int hdfNo, out FileExtendInfo info ) | bool 成功 / 失败 true/false | 获取存储桶中 HDF 文件的扩展信息 | hdfNo ：编号 info ： HDF 文件扩展信息对象 |
| GetHDFName ( int hdfNo ) | String HDF 文件名称 | 获取存储桶中 HDF 文件名称 | hdfNo ：编号 |
| GetHDFSpace ( int hdfNo, out uint totalPageNum, out uint freePageNum ) | bool 成功 / 失败 true/false | 获取存储桶中 HDF 文件的空间信息 | hdfNo ：编号 totalPageNum ：总页数 freePageNum ：空闲页数 |
| GetIDFIDList() | List<UInt32> 成功返回 ID 列表 | 获取 IDF 编号列表 | 无 |
| GetIDFNum( out uint IDFNum, out uint IDFLogNum ) | bool 成功 / 失败 true/false | 获取 IDF 文件数 | IDFNum ： IDF 文件数 IDFLogNum ： IDF 文件日志数 |
| GetServiceID() | uint32 成功返回编号，失败返回小于等于 0 | 获取服务编号 | 无 |
| GetSpace( out uint totalPageNum, out uint freePageNum ) | bool 成功 / 失败 true/false | 获取存储桶的空间信息 ( 总页数、空闲页数 ) | totalPageNum ：总页数 freePageNum ：空闲页数 |
| Open ( string path ) | bool 成功 / 失败 true/false | 打开存储桶 | path ：文件存储路径 |
| PutGlobalIDFID ( DBSFileIDType type, List<int> IDFIDLst ) | bool 成功 / 失败 true/false | 设置 IDF 列表 | type ： IDF 标识类型 IDFIDLst ：设置的 IDF 的 ID 列表 |
| ReadPage( uint hdfNo, uint pageNo, uint pageOff, out byte[] buf ) | uint32 成功返回读取数据的长度，失败返回小于等于 0 | 存储桶打开的前提下，读取存储桶中的数据页 | hdfNo ： HDF 文件序号 pageNo ： HDF 文件中的页号 pageOff ：页面偏移值 buf ：数据流 |
| Remove() | bool 成功 / 失败 true/false | 删除存储桶 | 无 |
| SetHDFExtendInfo( int hdfNo, FileExtendInfo info ) | bool 成功 / 失败 true/false | 设值存储桶 HDF 文件的扩展信息（在存储桶打开的前提下） | hdfNo ：编号 info ：文件扩展信息对象 |
| WritePage( uint hdfNo, uint pageNo, uint pageOff, byte[] buf ) | uint32 成功返回写入数据的长度，失败返回小于等于 0 | 写存储桶中的数据页 | hdfNo ： HDF 文件序号 pageNo ： HDF 文件中的页号 pageOff ：页面偏移值 buf ：数据流 |

### 示例

#### Append 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 文件增长信息 FileExtendInfo msg = new FileExtendInfo(); // 存储对象 DataStore dataStore = new DataStore(); bool rtn = false ; // 指定添加 hdf 的相关参数 msg.MaxFileSize = 0; msg.IsExtendable = true ; msg.ExtendMode = 1; msg.ExtendSize = 10; // 增长 10% string hdfName = "datastore" + ".hdf" ; string hdfPath = @"D:\" + hdfName; // 添加文件 rtn = dataStore.Append(hdfPath, 100, msg); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Close 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 首先在 D 盘下有相应文件 bool rtn = false ; DataStore dataStore = new DataStore(); string hdfName = "datastore" + ".hdf" ; string hdfPath = @"D:\" + hdfName; rtn = dataStore.Open(hdfPath); rtn=dataStore.Close(); if (rtn) { MessageBox.Show( " 关闭成功 " ); } else { MessageBox.Show( " 关闭失败 " ); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Create 方法示例

创建瓦片文件，保存在磁盘中

| C# |
| --- |
| using MapGIS.GeoDataBase; FileExtendInfo msg = new FileExtendInfo(); bool openFlag = true ; bool rtn = false ; DataStore dataStore = new DataStore(); // 指定创建 hdf 的相关参数 msg.MaxFileSize = 0; msg.IsExtendable = true ; msg.ExtendMode = FileExtendMode.Percentage; msg.ExtendSize = 10; // 增长 10% string hdfName = "datastore" + ".hdf" ; string hdfPath = @"D:\" + hdfName; rtn = dataStore.Create(hdfPath, 100, msg, openFlag); if (rtn) { MessageBox.Show( " 创建成功 " ); } else { MessageBox.Show( " 创建失败 " ); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### DelHDFile(String) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; bool rtn = false ; // 存储桶对象 DataStore dataStore = new DataStore(); string hdfName = "datastore" + ".hdf" ; string hdfPath = @"D:\" + hdfName; // 删除对象 rtn = dataStore.DelHDFile(hdfName); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetHDFExtendInfo 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; DataStore dataStore = new DataStore(); bool rtn = false ; string hdfName = "datastore1" + ".hdf" ; string hdfPath = @"D:\" + hdfName; //1 、打开存储桶 rtn = dataStore.Open(hdfPath); //2 、获取 hdf 的扩展信息 FileExtendInfo msg; rtn= dataStore.GetHDFExtendInfo(0, out msg); if (rtn) { MessageBox.Show( " 获取数据成功 " ); } else { MessageBox.Show( " 获取数据失败 " ); } //3 、关闭存储桶 dataStore.Close(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetHDFName 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; DataStore dataStore = new DataStore(); bool rtn = false ; string hdfName = "datastore1" + ".hdf" ; string hdfPath = @"D:\" + hdfName; rtn = dataStore.Open(hdfPath); hdfPath = @"D:\" + "datastore.hdf" ; //hdf 文件的编号，是当前 open 的存储桶名称，编号即为 0. string n = dataStore.GetHDFName(0); MessageBox.Show(n); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetHDFSpace 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; DataStore dataStore = new DataStore(); bool rtn = false ; string hdfName = "datastore1" + ".hdf" ; string hdfPath = @"D:\" + hdfName; //1 、打开存储桶 rtn = dataStore.Open(hdfPath); //2 、获取 hdf 的页面信息 uint tpage,freePage; rtn = dataStore.GetHDFSpace(0, out tpage, out freePage); if (rtn) { MessageBox.Show( " 获取数据成功 " ); } else { MessageBox.Show( " 获取数据失败 " ); } //3 、关闭存储桶 dataStore.Close(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Open 方法示例

打开 @D:\datastore.hdf 的 HDF 文件

| C# |
| --- |
| using MapGIS.GeoDataBase; DataStore dataStore = new DataStore(); // 首先在 D 盘下有相应文件 string hdfName = "datastore" + ".hdf" ; string hdfPath = @"D:\" + hdfName; bool rtn = dataStore.Open(hdfPath); if (rtn) { MessageBox.Show( " 打开成功 " ); } else { MessageBox.Show( " 打开失败 " ); } dataStore.Close(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### PutGlobalIDFID 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; DataStore target = new DataStore(); // 定义储存桶对象 string path = @"E:\MyDocuments\temp\testGDB.HDF" ; // TODO: 初始化为适当的值 bool actual; actual = target.Open(path); MapGIS.GeoDataBase.DBSFileIDType type = MapGIS.GeoDataBase.DBSFileIDType.XClsDir; // TODO: 初始化为适当的值 System.Collections.Generic.List< int > IDFIDLst = null ; // TODO: 初始化为适当的值 actual = target.PutGlobalIDFID(type, IDFIDLst); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

## DBFileInfo类

- Kind: `class`
- API name: `DBFileInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-DBFileInfo%E7%B1%BB.htm
- Content checksum: `418672c680f3962286d23c1ca94d8f9339197c1817b3944b63b681265ad1b0e3`

## DBFileInfo 类

数据库文件信息

构造函数： public DBFileInfo();

### 属性

| 字段 | 类型 | 描述 |
| --- | --- | --- |
| ExtendInfo | FileExtendInfo | 文件增长信息 |
| FilePath | string | 地理数据库物理文件名称（包含全路径） |
| InitSize | uint | 地理数据库物理文件初始大小（单位： MB ） |

## DBInfo类

- Kind: `class`
- API name: `DBInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-DBInfo%E7%B1%BB.htm
- Content checksum: `1bde51951b213935bdecba039f545e1df07ac0183025f6214b4429aafb78ff52`

## DBInfo 类

数据库所有信息

构造函数： public DBInfo();

### 字段

| 字段 | 类型 | 描述 |
| --- | --- | --- |
| DataBaseFileInfo | DBFileInfo | 数据库文件信息 |

## DomainMng类

- Kind: `class`
- API name: `DomainMng`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-DomainMng%E7%B1%BB.htm
- Content checksum: `3b33ad9b0fea48325410e9013e8c08862d210382c59376a0c6f3f74bb164e589`

## DomainMng 类

域集管理对象

构造函数： public DomainMng(DataBase gdb);

| 参数 | 描述 |
| --- | --- |
| gdb | 地理数据库对象 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append( IDomain info ) | int 成功返回域集 ID | 添加域 | info: 域集信息 |
| Delete( int oid ) | bool 成功 / 失败 true/false | 删除域 | oid: 域集信息 |
| Get( int oid ) | IDomain 成功返回域集信息 | 取指定域信息 | oid: 域集 ID |
| GetCount( DomainType type ) | int 成功返回域集个数 | 取当前数据库中的域集个数 | type: 域集类型 |
| GetIDByName( string name ) | int 成功返回域集 ID | 根据名称获得 ID | name: 域集名称 |
| GetIDList( DomainType type ) | List<int> 成功返回域集 ID 列表 | 取当前数据库中的域集 ID 列表 | type: 域集类型 |
| Update( int oid, IDomain info ) | bool 成功 / 失败 true/false | 添加域 | oid: 域集 ID info: 域集信息 |

## FDsInfo类

- Kind: `class`
- API name: `FDsInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-FDsInfo%E7%B1%BB.htm
- Content checksum: `7cc0117c8959fb608a64c89c25cb0082e294393bb78824c48cbcc59787f7ffd4`

## FDsInfo 类

要素数据集类信息对象

构造函数： public FDsInfo();

| 父类 | 描述 |
| --- | --- |
| IXClsInfo | 地理类信息基类接口 |

构造函数： public FDsInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DsID | int | 可读写，所属要素数据集 ID, 该属性对数据集无效 |
| ID | int | 只读，要素数据集 ID |
| Name | string | 可读写，要素数据集名称 |
| Owner | string | 可读写，所有者 |
| SrID | int | 可读写，所引用的空间参考系 ID |
| Type | XClsType | 只读，地理数据类类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功 / 失败 true/false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| Save() | Byte[] 成功 / 失败 二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |

## FileExtendInfo类

- Kind: `class`
- API name: `FileExtendInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-FileExtendInfo%E7%B1%BB.htm
- Content checksum: `ef2aaa9b2884eddab90d38ecba7d8c3c556b82f1c67999f58ce2cd65a54b31fa`

## FileExtendInfo 类

文件扩展信息对象

构造函数： public FileExtendInfo();

### 字段

| 字段 | 类型 | 描述 |
| --- | --- | --- |
| ExtendMode | FileExtendMode | 文件增长的模式 |
| ExtendSize | uint | 数据文件的增长大小 【 1 】按（大小）增长时，为增长的绝对量 【 2 】按（百分比）增长时，为增长的百分比分子，取值范围为 1-100 |
| ExtendUnit | FileExtendUnit | 文件增长单位 |
| IsExtendable | bool | 是否自增长（ true 表示增长 ,false 表示不增长） |
| MaxFileSize | uint | 允许增长到的最大文件大小（为 0 表示不受限制） |

## GDBCreateParam类

- Kind: `class`
- API name: `GDBCreateParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-GDBCreateParam%E7%B1%BB.htm
- Content checksum: `9cb910ea316e73009e2f247ce3616c2ffff88ad766031113d6409ca22b120ae3`

## GDBCreateParam 类

地理数据库创建信息

构造函数： public GDBCreateParam();

### 字段

| 字段 | 类型 | 描述 |
| --- | --- | --- |
| DataFileInfos | List< DBFileInfo > | 数据库数据文件信息列表 |
| EncryptKey | string | 地理数据库数据加密秘钥 |
| GDBName | string | 地理数据库名称 |
| GDBOwner | string | 地理数据库用户名称 |
| IndexFileInfo | DBFileInfo | 索引表空间的扩展信息 |
| LogFileInfos | List< DBFileInfo > | 数据库日志文件信息列表 |
| OwnerPsw | string | 数据库用户口令 |

## GDBSysInfo类

- Kind: `class`
- API name: `GDBSysInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-GDBSysInfo%E7%B1%BB.htm
- Content checksum: `a01ea36d9c71290f37b79a76d6833b34fb88066c4abaa3cdcf2ce9b56592743f`

## GDBSysInfo 类

地理数据库系统信息

构造函数： public GDBSysInfo();

### 字段

| 字段 | 类型 | 描述 |
| --- | --- | --- |
| BackupTime | ValueType | 最后一次备份的时间 |
| Category | int | 类别 |
| CreateTime | ValueType | 数据库的创建时间 |
| DataFilePath | string | 数据库存储桶的主数据文件名称 ( 全路径 ) ，即主 HDF 文件名 |
| GlobalID | Guid | 地理数据库全球唯一码 |
| ID | int | 数据库 ID |
| IsSingleProc | bool | 是否单进程库 |
| IsTempDB | bool | 是否为临时数据库 |
| LogFilePath | string | 数据库日志文件路径 |
| Mode | short | 模式 |
| Name | string | 数据库名称 |
| Owner | string | 数据库所有者 |
| Status | int | 表示数据库记录是否被删除 |
| Status2 | int | 0 表示不删除 ,1 表示要删除 . |
| SysID | int | 系统 ID |
| SysVersion | short | 系统版本 |

## GNetClsInfo类

- Kind: `class`
- API name: `GNetClsInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-GNetClsInfo%E7%B1%BB.htm
- Content checksum: `440fd4ed8495283d2c164f4787982df04a3ad5148ce44a23042e92d6b0ec2db8`

## GNetClsInfo 类

几何网络类信息对象

创建几何网络：在同一几何网络中充当结点和边的各种要素类，必须组织到同一要素数据集中。例如：配电网络中，有各种开关、变压器、电缆等 , 它们分别对应点或线类型的要素类，在配电网络建模时 , 我们要将其全部考虑到配电网络对应的几何网络模型中去。

| 父类 | 描述 |
| --- | --- |
| IXClsInfo | 地理类信息基类接口 |

构造函数： public GNetClsInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ChangeGeom | bool | 可读写，是否改变几何信息 |
| DsID | int | 可读写，所属要素数据集 ID |
| ID | int | 只读，几何网络 ID |
| Name | string | 可读写，几何网络名称 |
| Owner | string | 可读写，所有者 |
| Tolerance | double | 可读写，容差半径 |
| TopoNodClsID | int | 可读写，获取拓扑点简单要素类 ID |
| Type | XClsType | 只读，地理数据类类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功 / 失败 true/false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| Save() | byte[] 成功 / 失败 二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |

## HistoryMng类

- Kind: `class`
- API name: `HistoryMng`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-HistoryMng%E7%B1%BB.htm
- Content checksum: `bd5f95b15f5cf9dadd6b1e15bfc6a9c5b3e54f685e7b93f8c65158ad4aed0f2f`

## HistoryMng 类

历史管理对象

构造函数： public HistoryMng(DataBase gdb);

| 参数 | 描述 |
| --- | --- |
| gdb | 地理数据库对象 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ArchiveIDList | List<int> | 只读，获取所有归档对象 ID 列表 |
| HLIDList | List<int> | 只读，获取所有历史对象 ID 列表 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AppendLabel( HistoryLabelInfo hlInfo ) | bool 成功返回 true, 失败返回 false | 添加标签 | hlInfo: 标签信息 |
| DeleteLabel( int hlID ) | bool 成功返回 true, 失败返回 false | 删除标签 | hlID: 标签 ID |
| GetArchiveTime( int clsID ) | DateTime 归档时间 | 获取归档时间 | clsID: 类 ID |
| GetHLInfo( int hlID, out HistoryLabelInfo hlInfo ) | bool 成功 true, 失败 false | 获取标签信息 | hlID: 标签信息 hlInfo: 历史标签信息 |
| UpdateLabel( int hlID, HistoryLabelInfo hlInfo ) | bool 成功 true, 失败 false | 更新标签 | hlID: 标签 ID hlInfo: 标签信息 |

## ImageInfo类

- Kind: `class`
- API name: `ImageInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-ImageInfo%E7%B1%BB.htm
- Content checksum: `39419c108179b0355b12a091d8c77277036687bb9d00bf776d1620dd7e14c1da`

## ImageInfo 类

瓦片信息

构造函数： public ImageInfo();

### 字段

| 字段 | 类型 | 描述 |
| --- | --- | --- |
| Author | string | 作者 |
| Beginfromrow | int | 指定级数（适用于指定级数的起始行裁剪） |
| Beginlevel | int | 起始级数 |
| Begintorow | int | 起始行 |
| BigMapSize | int | 选择的大图大小 |
| Bkcolor | int | 背景色 |
| BPalette | bool | 是否调色板变化 |
| Endlevel | int | 终止级数 |
| Endtorow | int | 终止行 |
| Filetype | int | 瓦片类型 |
| Flag | string | 描述 HDF 版本信息标识字符串 |
| Fontquality | int | 字体质量 |
| GridType | int | 裁剪方式 0/1/2 ：一般裁剪 / 正方形裁剪 / 长方形裁剪；当 ImgHDFVersion==3 时值应该为 1 或 2 。 |
| ImgFormat | int | 图像格式 |
| ImgHDFVersion | int | 栅格瓦片 HDF 版本 0/1/2/3 ： 6x 文件夹转换获取的版本 / 旧版本 HDF/ 新版本 HDF/ 地球影像裁剪 HDF |
| Jpgrate | int | JPG 压缩比 |
| Keyword | string | 关键字 |
| Label | string | 标签 |
| LastfileID | int | 终止的页面编号 |
| LastOpt | int | 最后一次操作类型 1-- 裁剪 2-- 续裁 3-- 局部更新 |
| Pageheigth | int | 高 |
| Pagesizeindex | int | 大图序号 |
| Pagewidth | int | 宽 |
| Remark | string | 备注 |
| Sort | string | 类别 |
| StartfileID | int | 开始的页面编号 |
| Subject | string | 主题 |
| Title | string | 标题 |
| Version | string | 版本 |
| XMax | double | 当前裁图范围 XMAX |
| XMin | double | 当前裁图范围 XMIN |
| YMax | double | 当前裁图范围 YMAX |
| YMin | double | 当前裁图范围 YMIN |

## ImgFile类

- Kind: `class`
- API name: `ImgFile`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-ImgFile%E7%B1%BB.htm
- Content checksum: `b0da803ba52ef2ac5d663f1c60ed350c66a82b61031ee3077db77d967033ac14`

## ImgFile 类

栅格瓦片存储对象

构造函数： public ImgFile();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| BuildLevelIndex ( long size ) | bool 成功 / 失败 true/false | 建立等级索引 | size ：占用空间大小 |
| Close () | bool 成功 / 失败 true/false | 关闭 | 无 |
| Compress() | bool 成功 / 失败 true/false | 数据压缩 | 无 |
| Create ( DataStore ds ) | Int 成功返回对象序号 | 创建栅格瓦片 | ds ：存储桶对象 |
| CreateVerTile( DataStore ds ) | Int32 成功返回对象序号 | 创建 | ds ：存储桶对象 |
| Delete( long id ) | bool 成功 / 失败 true/false | 删除图像数据 | id ：瓦片序号，获取瓦片序号请参考本类的 Update 方法示例。 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetBlankImg () | byte[] 成功返回图像数据 | 获取空白图像 | 无 |
| GetImg( long id ) | byte[] 成功返回图像数据 | 获取图像 | id ：瓦片序号，获取瓦片序号请参考本类的 Update 方法示例。 |
| GetIndexByRowCol( int lLevel, int lRow, int lCol ) | long 成功返回瓦片序号 | 根据级别、行列号获取图形索引 | lLevel ：级数 lRow ：行号 lCol ：列号 |
| GetInfo() | ImageInfo 成功返回瓦片信息 | 获取瓦片信息 | 无 |
| GetLastRecordNo() | long 成功返回记录号 | 返回最后记录号 | 无 |
| GetTileHeadInfo() | TileHeadInfo 成功返回瓦片头信息对象 | 获取瓦片头信息 | 无 |
| IsTileHDFVersion() | bool 是 / 否 true/false | 判断是否是 TileHDF 版本 | 无 |
| Open( DataStore ds ) | bool 成功 / 失败 true/false | 打开存储桶对象 | ds ：存储桶对象 |
| SaveBlankImg( byte[] data ) | bool 成功 / 失败 true/false | 保存空白图像 | data ：图像数据 |
| SaveImg( long id, byte[] data ) | bool 成功 / 失败 true/false | 保存图像 | id ：瓦片序号，根据坐标以及地图范围计算，获取瓦片序号请参考此类的 Update 方法示例。 data ：图像数据 使用请参考此类的 Update 方法。 |
| SaveInfo( ImageInfo info ) | bool 成功 / 失败 true/false | 保存信息 | info ：对象信息 |
| SetTileHeadInfo( TileHeadInfo info ) | bool 成功 / 失败 true/false | 设置瓦片头信息 | info ：瓦片头信息 |

### 示例

#### BuildLevelIndex 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; ImgFile target = new ImgFile(); // 打开数据桶 DataStore ds = new DataStore(); // TODO: 初始化为适当的值 string path = @"E:\MyDocuments\temp\a.HDF" ; bool flag = ds.Open(path); // 打开 ImgFile long size = 0; // TODO: 初始化为适当的值 bool actual; actual = target.Open(ds); actual = target.BuildLevelIndex(size); // 关闭 ImgFile, 数据桶 target.Close(); ds.Close(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Close 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; ImgFile target = new ImgFile(); // 打开数据桶 DataStore ds = new DataStore(); // TODO: 初始化为适当的值 string path = @"E:\MyDocuments\temp\a.HDF" ; bool flag = ds.Open(path); // 打开 ImgFile bool actual; actual = target.Open(ds); // 关闭 ImgFile, 数据桶 target.Close(); ds.Close(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Create 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; FileExtendInfo msg = new FileExtendInfo(); bool openFlag = true ; bool rtn = false ; DataStore dataStore = new DataStore(); // 指定创建 hdf 的相关参数 msg.MaxFileSize = 0; msg.IsExtendable = true ; msg.ExtendMode = FileExtendMode.Percentage; msg.ExtendSize = 10; // 增长 10% // 文件存储路径 string hdfName = "datastore" + ".hdf" ; string hdfPath = @"D:\" + hdfName; rtn = dataStore.Create(hdfPath, 100, msg, openFlag); ImgFile imgFile = new ImgFile(); // 初始化对象 int rtn1 = imgFile.Create(dataStore); // 创建对象 if (rtn1 < 1) { MessageBox.Show( " 创建 ImgFile 失败 !" ); dataStore.Close(); dataStore = null ; } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetBlankImg 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; ImgFile target = new ImgFile(); // 打开数据桶 DataStore ds = new DataStore(); // TODO: 初始化为适当的值 string path = @"E:\MyDocuments\temp\a.HDF" ; bool flag = ds.Open(path); // 打开 ImgFile int index = 2; // TODO: 初始化为适当的值 byte [] actual; target.Open(ds); actual = target.GetBlankImg(); // 关闭 ImgFile, 数据桶 target.Close(); ds.Close(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

## MPGDBRegisterXClsInfo类

- Kind: `class`
- API name: `MPGDBRegisterXClsInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-MPGDBRegisterXClsInfo%E7%B1%BB.htm
- Content checksum: `2bd16fc74a4717880c0bc4cb880f01d49fa98137d82060e4e2c8ec3d4d2edeb1`

## MPGDBRegisterXClsInfo 类

注册要素类信息

构造函数： public MPGDBRegisterXClsInfo();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| clsType | XClsType | 要注册成什么要素类 |
| fdsName | string | 要注册的到哪个要素数据集 |
| physicalName | string | 要注册的数据的物理表名 |
| regCols | List< MPGDBRegCol > | 要注册的字段信息数组 |
| schemaName | string | 要注册的数据的所有者 |

## ObjectCls类

- Kind: `class`
- API name: `ObjectCls`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-ObjectCls%E7%B1%BB.htm
- Content checksum: `4237a46776bb889c220d7867b3d12e48072f95b3f3a988b5becded826f878b5b`

## ObjectCls 类

对象类对象

| 接口 | 描述 |
| --- | --- |
| IBasCls | 地理类对象基类接口 |
| IVectorCls | 矢量类对象基类接口 |

构造函数： public ObjectCls();

构造函数： public ObjectCls(DataBase gdb)

| 参数 | 描述 |
| --- | --- |
| gdb | 地理数据库对象 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AliasName | string | 可读写，别名 |
| AttIndexList | List< AttIndexInfo > | 只读，属性索引列表 |
| ClsID | int | 只读，获取类 ID |
| ClsInfo | IXClsInfo | 只读，获取类信息 |
| ClsName | string | 可读写，类名 |
| ClsType | XClsType | 只读，获取类类型 |
| Count | int | 只读，包含数据记录数 |
| DefaultSubTypeCode | int | 可读写，子类型的缺省编码值 |
| DsID | int | 可读写，所属要素数据集 ID |
| Fields | Fields | 可读写，属性结构 |
| GDataBase | DataBase | 只读，获取地理数据库 |
| HasSubType | bool | 只读，是否有子类型 |
| ModelName | string | 可读写，模式名 |
| Range | Rect | 只读，数据范围 |
| Relations | List<int> | 只读，参与的关系列表 |
| ScaleX | double | 可读写， X 方向符号比 , 该属性对对象类无效 |
| ScaleY | double | 可读写， Y 方向符号比 , 该属性对对象类无效 |
| SrID | int | 可读写，空间参考系 ID |
| SubTypeFieldIndex | int | 只读，子类型字段索引号 |
| SubTypeFieldName | int | 可读写，子类型字段名称 |
| SubTypes | SubTypes | 只读，子类型 |
| URL | string | 只读，获取类 URL |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddSet ( RecordSet xset ) | bool 成功 / 失败 true/false | 追加集 | xset ：结果集对象 |
| Append( ObjectCls ocls ) | bool 成功 / 失败 true/false | 重载 添加对象类 | ocls ：对象类 |
| Append( ObjectCls ocls, int batNum ) | bool 成功 / 失败 true/false | 重载 添加对象类 | ocls: 对象类 batNum: 匹数 |
| Append ( IGeometry geom, Record rcd, GeomInfo info ) | int 成功返回新添加的对象 OID | 重载 添加对象 ( 支持批量添加 ) 说明： 1 - 在调用 BeginBatch() 成功后 , 并且批量操作类型是 Append ， 该函数内部会执行批量添加操作；否则会执行普通添加操作 2 - 只有在调用 EndBatch() 成功后，才会保证要更新的所有数据才会添加完毕。 3 - 在批量添加数据时，不会在支持其它批量操作。 | geom ：几何信息（此属性对对象类无效） rcd ：属性信息 info ：图形信息（此属性对对象类无效） |
| AppendSubType( SubType item ) | bool 成功 / 失败 true/false | 添加子类型 | item ：子类型信息 |
| static Archive( DataBase ptGDB, int id ) | bool 成功 / 失败； true/false | 重载 . 归档 | ptGDB: 地理数据库对象 id: 类 ID |
| static Archive( DataBase ptGDB, string name ) | bool 成功 / 失败； true/false | 重载 . 归档 | ptGDB: 地理数据库对象 name: 类名 |
| BatUpdateAtt( short[] fldinds ) | UpdateBuffer | 构造用于批量更新部分属性字段的 UpdateBuffer 类，仅适用于简单要素类、注记类、对象类 | fldinds: 待更新字段的序号数组 |
| BeginBatch( BatchType type ) | bool 成功 / 失败 true/false | 开启批量操作 说明： 1 - type 为 UpdateAtt 表示批量修改属性； Append 表示批量添加要素。 2 - 一次批量操作，只能针对批量修改与 Append 的一种进行操作，不能两者同时进行。 3 - 在批量操作完成后需调用 EndBatch() 函数。 4 - 在 BeginBatch() 调用成功后，在调用 UpdateAtt 函数或者 Append 函数时，它们内部会进行 批量操作；如果未调用 BeginBatch() 或者调用失败，在调用 UpdateAtt 函数或者 Append 函数时， 它们内部会进行普通的操作（非批量）。 5 - 一次批量操作以 BeginBatch 表示开始， EndBatch 表示结束，中间只能针对一种批量操作函数。 | type ：批量操作类型 |
| Clear () | bool 成功 / 失败 true/false | 清空数据 | 无 |
| Close () | bool 成功 / 失败 true/false | 关闭类 | 无 |
| CopySet ( RecordSet xset ) | bool 成功 / 失败 true/false | 复制集 | xset ：结果集对象 |
| Create ( string url, Fields flds ) | int 成功返回类 ID | 创建类 | url ： URL flds ：属性结构 |
| Create ( string name, int dsID, int srID, Fields flds ) | int 成功返回类 ID | 通过名称创建 | name ：类名 dsID ：数据集的 ID ： dsID=0 表示不属于任何要素数据集， dsID>0 表示属于 ID 对应的要素数据集 srID ：引用的空间参考系（无效，传 0 即可） flds ：属性结构 |
| CreateAttIndex( string indexName, List<string> indexFieldList, AttIndexType indexType, bool isClustered, bool isPad, int fillFactor, out string error ) | bool 成功 / 失败， true/false | 创建属性索引 | indexName ：索引名称 indexFieldList ：索引字段列表 indexType ：属性索引类型 isClustered ：是否聚合 isPad ：是否填充 fillFactor ：填充系数 error ：错误信息 |
| CreateAttIndex( List<string> fldNames, bool isUnique, bool isClustered ) | bool 成功 / 失败， true/false | 创建属性索引 | fldNames ：字段名称列表 isUnique ：是否唯一 isClustered ：是否聚合 |
| Delete ( long oid ) | bool 成功 / 失败， true/false | 重载 删除对象 | oid ：对象 OID |
| Delete( List<long> OIDs ) | bool 成功 / 失败， true/false | 重载 批量删除对象 | OIDs: 对象 OID 列表 |
| DelSubType( int code ) | bool 成功 / 失败， true/false | 删除子类型 | code ：子类型的编码值 |
| Dispose() | 无 | 销毁对象 | 无 |
| DropAttIndex( string indexName, out string error ) | bool 成功 / 失败， true/false | 删除属性索引 | indexName ：要删除的索引的名称 error ：错误信息 |
| EndBatch() | bool 成功 / 失败， true/false | 关闭批量操作标志 说明： 1 - 只有在调用 BeginBatch() 成功后，该函数才有效。 2 - 在批量操作完成后需调用 EndBatch() 函数。 3 - 一次批量操作以 BeginBatch 表示开始， EndBatch 表示结束，中间只能针对一种批量操作函数。 | 无 |
| Get ( long oid, out IGeometry geom, out Record rcd, out GeomInfo info ) | bool 成功 / 失败， true/false | 获取对象信息 | oid ：对象 OID geom ：几何信息，无效，为 null rcd ：属性信息【 out 】 info ：图形信息，无效，为 null |
| GetAtt ( long oid ) | Record 成功返回对象属性信息 | 获取对象属性信息 | oid ：对象 OID |
| GetDefValBySubType( int code, string fldName ) | object 返回缺省值 | 获得子类型对应的非子类型字段的缺省值 | code ：子类型编码值 fldName ：属性字段名称 |
| GetDmnBySubType( int code, string fldName ) | int 返回域 ID ，失败返回小于等于 0 | 获得子类型对应的非子类型字段的域 ID | code ：子类型编码值 fldName ：属性字段名称 |
| GetMetadata ( bool isSync ) | GeoMetadata 返回元数据类 | 获取元数据 | isSync ：是否先同步再获取元数据 |
| GetSubTypeName( int code ) | string 返回子类型名称 | 通过子类型编码获得子类型名称 | code ：子类型的编码值 |
| HasOpen () | bool 打开 / 未打开 true/false | 类是否已打开 | 无 |
| Open ( string url ) | bool 成功 / 失败 true/false | 根据对象类 Url 打开对象类 | url ：对象类 URl , 格式 ( 本地数据源 ):gdbp://MapGisLocal/ 数据库名 /ocls/ 对象类名 例如 :gdbp://MapGisLocal/ 示例数据 /ocls/ 订单 |
| Open ( string name, int verID ) | bool 成功 / 失败 true/false | 根据对象类名称打开 | name ：类名称 verID ：版本编号，默认为 1 |
| Open ( int id, int verID ) | bool 成功 / 失败 true/false | 根据对象类 ID 打开 | id ：类 ID verID ：版本编号，默认为 1 |
| Query( QueryDef def ) | RecordSet 成功返回查询结果集 | 查询 | def: 查询条件对象 |
| Remove ( DataBase gdb, string name ) | bool 成功 / 失败 true/false | 根据类名删除类 | gdb ：地理数据库对象 name ：类名 |
| Remove ( DataBase gdb, int id ) | bool 成功 / 失败 true/false | 根据类 ID 删除类 | gdb ：地理数据库对象 id ：类 ID |
| Select ( QueryDef def ) | RecordSet 成功返回查询结果集 | 查询 | def ：查询条件对象 |
| SelectToCls ( QueryDef def, ObjectCls destCls ) | bool 成功 / 失败 true/false | 对象提取 | def ：提取条件 destCls ：目的对象类 |
| SetDefValBySubType( int code, string fldName, object obj ) | bool 成功 / 失败 true/false | 设置子类型对应的非子类型字段的缺省值 | code ：子类型的编码值 fldName ：属性字段名称 obj ：缺省值 |
| SetDmnBySubType( int code, string fldName, int dmnID ) | bool 成功 / 失败 true/false | 设置子类型对应的非子类型字段的域 ID | code ：子类型的编码值 fldName ：属性字段名称 dmnID ：域 ID |
| SetMetadata ( GeoMetadata metadata ) | bool 成功 / 失败 true/false | 设置元数据 | metadata ：元数据类句柄 |
| StatisticalField ( string fldName, StatisticalType valType, string strWhere, out double dVal ) | int 成功大于 0 ，失败小于等于 0 | 获取某个字段的统计信息（包括最大、最小、求和、平均、最大 OID 等） | fldName ：字段名称 , 其中当 StatisticalType 为 FUNCTION_MAX_OID 或者 FUNCTION_COUNT 时，该参数无效，可以传 null valType ： StatisticalType 枚举，计算方法种类 strWhere ：条件表达式 dVal ：获取计算值 |
| SubSet ( RecordSet xset ) | bool 成功 / 失败 true/false | 减去集 | xset ：结果集对象 |
| SyncMetadata () | bool 成功 / 失败 true/false | 同步元数据 | 无 |
| Update ( long oid, IGeometry geom, Record rcd, GeomInfo info ) | bool 成功 / 失败 true/false | 更新对象 | oid ：对象 OID geom ：几何信息，无效，赋 null 即可。 rcd ：属性信息 info ：图形信息，无效，赋 null 即可。 |
| UpdateAtt ( long oid, Record rcd ) | bool 成功 / 失败 true/false | 更新对象属性信息 ( 支持批量更新 ) 说明： 1 - 在调用 BeginBatch() 成功后 , 并且批量操作类型是 UpdateAtt ， 该函数内部会执行批量更新操作；否则会执行普通更新操作 2 - 只有在调用 EndBatch() 成功后，才会保证要更新的所有数据才会更新完毕。 3 - 在批量更新属性时，不会在支持其它批量操作。 4 - 在批量更新时，不支持对二进制数据的更新 | oid ：对象 OID rcd ：属性信息 |
| UpdateFields ( Fields newVal ) | int >0: 属性结构设置成功 0: 属性结构设置失败 -14501 : 该类被打开多次，为保证数据安全，不允许执行该操作 -1506: 字段必须支持 NULL ，原记录集中该字段存在 NULL 值 -1505: 不能更新字段类型，因为该字段下设置了域值 -1504: 不能更新字段名，因为该字段下设置了域值 -1501: 字段不能被删除，因为该字段存在子类型 | 设置属性结构 | newVal ：新字段 |

### 示例

#### AddSet 方法示例

通过本方法，可以将查询记录集中的内容添加到同类型的类中。要求记录集和类的属性结构相同。

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; ObjectCls obcls = new ObjectCls(); if (obcls.Open( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 省级行政区对象类 " )) { // 设置查询条件 QueryDef def = new QueryDef(); def.Filter = " 面积 >=1147320000000" ; RecordSet rcdset= obcls.Select(def); // 创建新的对象类 ObjectCls destObcls = new ObjectCls(); if (destObcls.Create( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 对象类结果 " , obcls.Fields) <= 0) return ; if (destObcls.AddSet(rcdset)) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); obcls.Close(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Append(IGeometry,Record,GeomInfo) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 打开对象类 ObjectCls obcls = new ObjectCls(); if (obcls.Open( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 对象类结果 " )) { // 获取对象类属性结构 Fields fields = obcls.Fields; Field field = new Field(); field.FieldName = " 编号 " ; field.FieldLength = 15; field.MskLength = 15; field.FieldType = FieldType.FldInt64; if (fields.AppendField(field) <= 0) return ; Record rcd = new Record(); rcd.Fields = fields; obcls.Fields = fields; if (!rcd.SetValue( " 编号 " , 1)) return ; if (obcls.Append( null , rcd, null ) > 0) MessageBox.Show( " 添加成功！ " ); else MessageBox.Show( " 添加失败！ " ); obcls.Close(); } |

备注

1. 对象类添加时只需要设置属性信息即可；不必设置几何信息与图形信息。

2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，为 MapGIS.GeoDataBase.dll 。

3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Clear 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开对象类 ObjectCls obcls = new ObjectCls(); if (obcls.Open( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 对象类结果 " )) { if (obcls.Clear()) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); obcls.Close(); } |

#### Close 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开对象类 ObjectCls obcls = new ObjectCls(); if (obcls.Open( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 对象类结果 " )) { if (obcls.Close()) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); } |

#### CopySet 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; ObjectCls obcls = new ObjectCls(); if (obcls.Open( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 省级行政区对象类 " )) { // 设置查询条件 QueryDef def = new QueryDef(); def.Filter = " 面积 >=1147320000000" ; RecordSet rcdset = obcls.Select(def); // 创建新的对象类 ObjectCls destObcls = new ObjectCls(); if (destObcls.Create( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 对象类结果 " , obcls.Fields) <= 0) return ; // 复制集 if (destObcls.CopySet(rcdset)) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); obcls.Close(); } |

#### Create(String,Fields) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 创建新的对象类 ObjectCls destObcls = new ObjectCls(); // 设置对象类属性结构 Fields fields = new Fields(); Field field = new Field(); field.FieldName = " 编号 " ; field.FieldLength = 15; field.MskLength = 15; field.FieldType = FieldType.FldInt64; if (fields.AppendField(field) <= 0) return ; // 根据 URL 创建 if (destObcls.Create( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 对象类结果 1" , fields) > 0) MessageBox.Show( " 创建成功！ " ); else MessageBox.Show( " 创建失败！ " ); |

#### Create(String,Int32,Int32,Fields) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 连接数据源 Server svr = new Server(); if (svr.Connect( "MapGISLocal" , "" , "" )) { // 打开数据库 DataBase gdb = svr.OpenGDB( " 测试数据库 " ); if (gdb == null ) return ; ObjectCls obcls = new ObjectCls(gdb); // 设置对象类属性结构 Fields fields = new Fields(); Field field = new Field(); field.FieldName = " 编号 " ; field.FieldLength = 15; field.MskLength = 15; field.FieldType = FieldType.FldInt64; if (fields.AppendField(field) <= 0) return ; if (obcls.Create( " 对象类 1" , 0, 0, fields) > 0) MessageBox.Show( " 创建成功！ " ); else MessageBox.Show( " 创建失败！ " ); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Delete 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开对象类 ObjectCls obcls = new ObjectCls(); if (obcls.Open( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 省级行政区对象类 " )) { // 删除 oid 为 1 的要素 if (obcls.Delete(1)) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); obcls.Close(); } |

#### Get 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; // 打开对象类 ObjectCls obcls = new ObjectCls(); if (obcls.Open( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 省级行政区对象类 " )) { Record rcd = new Record(); IGeometry Geometry = null ; GeomInfo geomInfo = null ; // 获取 OID 为 1 的要素属性信息，对象类的没有几何信息和图形信息 if (obcls.Get(1, out Geometry, out rcd, out geomInfo)) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); obcls.Close(); } |

备注

1. 对象类没有几何信息以及图形信息，故此方法的出口参数里只有第二个有效；

2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetAtt 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 定义变量 ObjectCls objectCls = null ; // 对象类 Record record = null ; // 属性记录对象 Fields fields = null ; Field field = null ; // 初始化源对象类 objectCls = new ObjectCls(); // 打开源对象类图层 bool rtn = objectCls.Open( "gdbp://MapGisLocal/DevelopDB/ocls/ 马尔可夫预测数据 1" ); if (rtn) { // 给 ID 赋值 long ID = 4; // 获取 ID 为 4 的对象的信息，对象类没有几何信息以及图形信息，故此方法的出口参数里只有第二个有效 record = objectCls.GetAtt(ID); if (record != null ) { // 取得属性结构对象中的字段数目 fields = record.Fields; int num = fields.Count; // 取每个字段的值 for ( int i = 0; i < num; i++) { field = fields.GetItem(i); string name = field.FieldName; FieldType type = field.FieldType; switch (type) { case FieldType.FldBinary: object val = null ; val = record.get_FldVal(name); break ; case FieldType.FldBlob: break ; case FieldType.FldByte: break ; case FieldType.FldString: break ; //....... //....... case FieldType.FldMap: object val1 = null ; val1 = record.get_FldVal(name); break ; } } MessageBox.Show( " 取属性成功 " ); } else { MessageBox.Show( " 取属性失败 " ); } objectCls.Close(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetMetadata 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Metadata; // 打开对象类 ObjectCls obcls = new ObjectCls(); if (obcls.Open( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 省级行政区对象类 " )) { GeoMetadata Metadata = obcls.GetMetadata( true ); if (Metadata != null ) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); obcls.Close(); } |

#### HasOpen 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开对象类 ObjectCls obcls = new ObjectCls(); if (obcls.Open( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 省级行政区对象类 " )) { if (obcls.HasOpen ()) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); obcls.Close(); } |

#### Open(String) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 ObjectCls objectCls = null;// 对象类 // 初始化源对象类 objectCls = new ObjectCls(); // 打开源对象类图层 bool rtn = objectCls.Open("gdbp://MapGisLocal/DevelopDB/ocls/ 马尔可夫预测数据 1"); |

#### Open(String,Int32) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 Server svr = null ; // 数据源服务 DataBase db = null ; // 数据库 ObjectCls objectCls = null ; // 对象类 // 初始化数据 svr= new Server(); bool rtn= svr.Connect( "MapGISLocal" , "" , "" ); db = svr.OpenGDB( "DevelopDB" ); // 打开数据库 objectCls= new ObjectCls(db); // 初始化对象类 // 通过对象名称打开对象类 bool rtn=objectCls.open( " 马尔可夫预测数据 1" , 1); |

#### Open(Int32,Int32) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 Server svr = null ; // 数据源服务 DataBase db = null ; // 数据库 ObjectCls objectCls = null ; // 对象类 // 初始化数据 svr= new Server(); bool rtn= svr.Connect( "MapGISLocal" , "" , "" ); db = svr.OpenGDB( "DevelopDB" ); // 打开数据库 objectCls= new ObjectCls(db); // 初始化对象类 // 通过对象名称打开对象类 bool rtn=objectCls.open(42, 1); |

#### Remove(DataBase,String) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开数据库 DataBase gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 测试数据库 " ); if (gdb == null ) return ; // 根据对象类的 ID ，删除对象类 if (ObjectCls.Remove(gdb, " 对象类结果 " )) MessageBox.Show( " 删除成功！ " ); else MessageBox.Show( " 删除失败！ " ); gdb.Close(); |

#### Remove(DataBase,Int32) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开数据库 DataBase gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 测试数据库 " ); if (gdb == null ) return ; // 根据对象类的 ID ，删除对象类 if (ObjectCls.Remove(gdb, 36)) MessageBox.Show( " 删除成功！ " ); else MessageBox.Show( " 删除失败！ " ); gdb.Close(); |

#### Select 方法示例

对象类只支持属性查询

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 定义变量 ObjectCls objectCls = null ; // 对象类 QueryDef query = null ; // 查询条件 RecordSet record = null ; // 查询结果接收对象 // 初始化源对象类 objectCls = new ObjectCls(); // 打开源对象类图层 bool rtn = objectCls.Open( "gdbp://MapGisLocal/DevelopDB/ocls/ 马尔可夫预测数据 1" ); if (rtn) { query = new QueryDef(); // 设置条件查询要添加的要素集数据 query.Filter = " 序号 >4.000000" ; record = objectCls.Select(query); // 查询结果 } objectCls.Close(); |

备注

1. 对象类支持属性查询；

2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### SelectToCls 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开对象类 ObjectCls obcls = new ObjectCls(); if (obcls.Open( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 省级行政区对象类 " )) { // 设置属性查询条件 QueryDef def = new QueryDef(); def.Filter = " 编号 =2" ; ObjectCls destObcls = new ObjectCls(); if (destObcls.Create( "gdbp://MapGisLocal/ 测试数据库 /acls/ 注记查询结果 " ,obcls .Fields)<=0) return ; // 执行查询 if (obcls.SelectToCls(def, destObcls)) { MessageBox.Show( " 成功！ " ); } else { MessageBox.Show( " 失败！ " ); } obcls.Close(); } |

#### SetMetadata 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开对象类 ObjectCls obcls = new ObjectCls(); if (obcls.Open( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 省级行政区对象类 " )) { GeoMetadata Metadata = obcls.GetMetadata( true ); if (obcls .SetMetadata (Metadata)) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); obcls.Close(); } |

#### StatisticalField 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开对象类 ObjectCls obcls = new ObjectCls(); if (obcls.Open( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 省级行政区对象类 " )) { double val=0; // 获取面积字段的最大值 if (obcls.StatisticalField( " 面积 " , StatisticalType.FUNCTION_MAX, "" , out val) > 0) MessageBox.Show( " 成功获取到面积的最大值 " + val.ToString()); else MessageBox.Show( " 获取失败！ " ); obcls.Close(); } |

#### SubSet 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 打开对象类 ObjectCls obcls = new ObjectCls(); if (obcls.Open( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 省级行政区对象类 " )) { // 设置属性查询条件 QueryDef def = new QueryDef(); def.Filter = " 编号 =2" ; // 执行查询 RecordSet rcdset = obcls.Select(def); if (rcdset == null || rcdset.Count == 0) return ; if (obcls.SubSet(rcdset)) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败 " ); obcls.Close(); } |

#### SyncMetadata 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开对象类 ObjectCls obcls = new ObjectCls(); if (obcls.Open( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 省级行政区对象类 " )) { if (obcls.SyncMetadata()) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); obcls.Close(); } |

#### Update 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 定义变量 ObjectCls objectCls = null ; // 对象类 Record record = null ; // 属性记录对象 // 初始化源对象类 objectCls = new ObjectCls(); // 打开源对象类图层 bool rtn = objectCls.Open( "gdbp://MapGisLocal/DevelopDB/ocls/ 马尔可夫预测数据 1" ); if (rtn) { // 给 ID 赋值 long ID = 2; // 更新对象属性记录 record= objectCls.GetAtt(ID); // 获取 ID 为 2 的对象属性记录信息 record.set_FldVal( " 序号 " , 44.111111); // 更新属性字段为序号的，属性值 // 更新对象信息，对象类只有属性信息，其余设为 null 即可 rtn= objectCls.Update(ID, null , record, null ); if (rtn) { MessageBox.Show( " 更新成功 " ); } else { MessageBox.Show( " 更新失败 " ); } objectCls.Close(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### UpdateAtt 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 定义变量 ObjectCls objectCls = null ; // 对象类 Record record = null ; // 属性记录对象 // 初始化源对象类 objectCls = new ObjectCls(); // 打开源对象类图层 bool rtn = objectCls.Open( "gdbp://MapGisLocal/DevelopDB/ocls/ 马尔可夫预测数据 1" ); if (rtn) { // 给 ID 赋值 long ID = 3; // 更新对象属性记录 record = objectCls.GetAtt(ID); // 获取 ID 为 2 的对象属性记录信息 record.set_FldVal( " 序号 " , 2013); // 更新属性字段为序号的，属性值 // 更新对象信息，对象类只有属性信息，其余设为 null 即可 rtn = objectCls.UpdateAtt(ID,record); objectCls.Close(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### UpdateFields 方法示例 GetHDFExtendInfo 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 打开对象类 ObjectCls obcls = new ObjectCls(); if (obcls.Open( "gdbp://MapGisLocal/ 测试数据库 /ocls/ 省级行政区对象类 " )) { // 设置对象类属性结构 Fields fields = new Fields(); Field field = new Field(); field.FieldName = " 编号 " ; field.FieldLength = 15; field.MskLength = 15; field.FieldType = FieldType.FldInt64; if (fields.AppendField(field) <= 0) return ; if (obcls.UpdateFields(fields) >= 0) MessageBox.Show( " 更新成功！ " ); else MessageBox.Show( " 更新失败！ " ); obcls.Close(); } |

## OClsInfo类

- Kind: `class`
- API name: `OClsInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-OClsInfo%E7%B1%BB.htm
- Content checksum: `f879b8bbf2a4eacff0138d695bf607f2cd788c7e31d514594a362eb9e4b41e5c`

## OClsInfo 类

对象类信息

| 父类 | 描述 |
| --- | --- |
| IXClsInfo | 地理类信息基类接口 |

构造函数： public OClsInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AliasName | string | 可读写，别名 |
| CreateTime | DateTime | 可读写，创建时间 |
| DsID | int | 可读写，所属要素数据集 ID |
| Guid | ValueType | 只读，全球唯一标识码 |
| ID | int | 只读，对象类 ID |
| ModelName | string | 可读写，模式名 |
| ModifyTime | DateTime | 可读写，最后修改时间 |
| Name | string | 可读写，对象类名称 |
| Owner | string | 可读写，所有者 |
| SubTypeField | string | 可读写，子类型字段名 |
| Type | XClsType | 只读，类类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功 / 失败 true/false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| Save() | byte[] 成功 / 失败 二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |

## Precision类

- Kind: `class`
- API name: `Precision`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-Precision%E7%B1%BB.htm
- Content checksum: `865c8e7e0e87d3f946e66a9bdc36dc90b12a315fa342554da54d4ea4035d6b18`

## Precision 类

矢量坐标数值精度

构造函数： public Precision();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| mPrecision | double | 量测值精度 |
| xPrecision | double | x 坐标精度 |
| yPrecision | double | y 坐标精度 |
| zPrecision | double | z 坐标精度 |

## QueryDef类

- Kind: `class`
- API name: `QueryDef`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-QueryDef%E7%B1%BB.htm
- Content checksum: `49ad4ba52c413cbf5fe8aed64140c634b324871fdec20634c161f55f7d3a1246`

## QueryDef 类

查询对象类

构造函数： public QueryDef();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CursorType | SetCursorType | 可读写，设置游标类型 |
| Filter | string | 可读写，属性查询条件 示例参见简单要素类 SFeatureCls 类的 Select 方法：属性查询示例。 |
| GroupField | string | 可读写，分组字段。 |
| InfoFilter | string | 可读写，图形表查询条件 示例参见简单要素类 SFeatureCls 类的 Select 方法：图形信息查询示例。 |
| IsAsc | bool | 可读写，结果集是否升序排列。 该参数和 OrderField 结合使用，为 true 时结果集按 OrderField 字段正序排列， 为 false 时结果集按 OrderField 字段倒序排列，注意没有指定 OrderField 时本标 志无意义，另外目前该参数不会作用在 OrderByFID 属性上，既 FID 只能按正序 排列。 本地数据源时当有空间查询条件时本参数不起作用。 |
| OrderByFID | bool | 可读写，是否根据要素 ID 排序 |
| OrderField | string | 可读写，指定结果集按该字段排序。 该字段可以是属性表中的任何字段（包括或 OID ）或空间表 (MF) 中的任何 字段，可以结合 IsAsc 属性使用。 本地数据源时当有空间查询条件时本参数不起作用。 SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open("gdbp://MapGisLocal/ 示例数据 /ds/ 世界地图 /sfcls/ 海洋陆地 ")) { QueryDef def = new QueryDef(); def.IsAsc = true; // 设置属性表中的属性信息按照某某一字段升序排列 def.OrderField = "mpArea"; RecordSet rcdset = sfcls.Select(def); } |
| SearchOrder | string | 可读写，查询顺序，如先查图形表，或者先查属性表。 |
| SubFields | Fields | 可读写，查询结果字段集的属性结构 |
| SubFields2 | string | 可读写，查询结果字段集的字段名 |
| Tolerance | double | 可读写，查询的容差半径 |
| WithSpatial | bool | 可读写，设置查询时是否查询空间信息 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| FeatureIdBetween( long fromFID, long toFID ) | int | 按一段要素 ID 查询 | fromFID: 开始要素 oid toFID: 结束要素 oid |
| FeatureIdIs( long[] oids ) | int | 按一批要素 ID 查询 | oids: 要素 oid 数组 |
| GetBox( out short mode ) | Rect3D 三维空间范围 | 获取三维矩形 | mode ：查询方式 |
| GetPagination( out long offset, out int lLimit ) | bool 成功 / 失败 true/false | 分页查询 | offset: 页号（从 1 开始） lLimit: 每一页的大小 |
| GetRect( out SpaQueryMode mode ) | Rect 矩形对象类型 | 获取矩形查询条件 | mode ：查询方式 |
| GetSpatial( out SpaQueryMode mode ) | IGeometry 成功返回多边形，失败返回空 | 获取多边形查询条件 | mode ：查询方式 |
| SetBox( Rect3D box, SpaQueryMode mode ) | bool 成功 / 失败 true/false | 设置包围盒 | box ：查询范围 mode ：查询模式 |
| SetDistance( IGeometry geom, double distance ) | bool 成功 / 失败 true/false | 设置距离查询条件 1. 通过传入的要素，根据该要素向外扩展一段距离，在这距离内的要素，就是查询要素； 2. 注意：不包括与该要素相交的要素。 示例参见简单要素类（ SFeatureCls 类）的 Select 方法：距离查询示例。 | geom ：几何对象 distance ：距离 |
| SetNear( Dot dot, double dx, double dy ) | bool 成功 / 失败 true/false | 设置点查询条件。 示例参见简单要素类（ SFeatureCls 类）的 Select 方法：点查询示例。 | dot ：点 dx ： X 方向最大范围偏移量 dy ： Y 方向最大范围偏移量 |
| SetPagination( long offset, int lLimit ) | bool 成功 / 失败 true/false | 分页查询 | offset: 页号（从 1 开始） lLimit: 每一页的大小 |
| SetRect( Rect rc, SpaQueryMode mode ) | bool 成功 / 失败 true/false | 设置矩形查询条件 示例参见简单要素类（ SFeatureCls 类）的 Select 方法：矩形查询示例。 | rc ：矩形范围 mode ：查询模式 |
| SetSpatial( IGeometry geom, SpaQueryMode mode ) | bool 成功 / 失败 true/false | 设置多边形查询条件 示例参见简单要素类（ SFeatureCls 类）的 Select 方法：多边形查询示例。 | geom ：多边形 mode ：查询模式 |

## RecordSet类

- Kind: `class`
- API name: `RecordSet`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-RecordSet%E7%B1%BB.htm
- Content checksum: `e03d6e452bbada2c10801698e7632793bed6562babaa68ccd4de9055cc60576e`

## RecordSet 类

记录集

构造函数： public RecordSet(IBasCls basCls);

| 参数 | 描述 |
| --- | --- |
| basCls | 地理类对象基类接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Att | Record | 只读，当前要素属性 ( 注意返回的属性记录不能调用 Dispose, 且不能修改其中的 Fields) |
| Count | int | 只读，记录数 |
| CurrentID | long | 只读，当前要素 ID |
| CursorPos | int | 可读写，游标位置 |
| CursorTyp | SetCursorType | 只读，获取游标类型 |
| Fields | Fields | 可读写，属性结构 |
| Geometry | IGeometry | 只读，当前要素几何信息 |
| HasAtt | bool | 只读，记录集中是否包含属性 |
| HasGeometry | bool | 只读，记录集中是否包含几何 |
| Info | GeomInfo | 只读，当前要素图形信息 |
| IsBOF | bool | 只读，当前游标是否在开始位置 |
| IsEmpty | bool | 只读，记录集是否为空 |
| IsEOF | bool | 只读，当前游标是否在结束位置 |
| Name | string | 只读，结果集名称 |
| Range | Rect | 只读，范围 |
| Rect | Rect | 只读，当前要素范围 |
| XClsID | int | 只读，获取对象的类 ID |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddSet( RecordSet set ) | bool 成功 / 失败 true/false | 重载 追加记录集 | set: 记录集 |
| AddSet( ObjectIDs oids ) | bool 成功 / 失败 true/false | 重载 追加记录集 | oids: 记录 ID 列表 |
| Attach( IBasCls cls ) | bool 成功 / 失败 true/false | 初始化 | cls: 使用该类对象初始化结果集 |
| CopySet( RecordSet set ) | bool 成功 / 失败 true/false | 重载 复制记录集 | set: 记录集 |
| CopySet( ObjectIDs oids ) | bool 成功 / 失败 true/false | 重载 复制记录集 | oids: 记录 ID 列表 |
| Detach() | bool 成功 / 失败 true/false | 解除绑定 | 无 |
| Dispose() | void | 销毁对象 | 无 |
| Get( out IGeometry geom, out Record att, out GeomInfo info ) | bool 成功 / 失败 true/false | 获取当前要素信息 | geom ：要素几何信息【 out 】 att ：要素属性信息【 out 】 info ：要素图形信息【 out 】 |
| MoveFirst() | bool 成功 / 失败 true/false | 游标移到最前 | 无 |
| MoveLast() | bool 成功 / 失败 true/false | 游标移到最后 | 无 |
| MoveNext() | bool 成功 / 失败 true/false | 游标下移 | 无 |
| MovePrev() | bool 成功 / 失败 true/false | 游标上移 | 无 |
| Select ( QueryDef def ) | RecordSet 成功返回结果集 | 对记录集进行二次查询 | def ：查询条件设置对象 |
| SubSet( RecordSet set ) | bool 成功 / 失败 true/false | 重载 . 减去记录集 | set ：记录集 |
| SubSet( ObjectIDs oids ) | bool 成功 / 失败 true/false | 重载 . 减去记录集 | oids ：记录 ID 列表 |

### 示例

#### Att 属性示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 变量定义 SFeatureCls sFeatureCls = null ; // 简单要素类 QueryDef queryDef = null ; // 查询条件 RecordSet recordSet = null ; // 查询结果存储对象 Record record= null ; // 属性信息对象 Rect rect = null ; // 矩形查询范围对象 Fields fields = new Fields(); Field field = new Field(); // 变量初始化 queryDef = new QueryDef(); // 设置要用来查询的矩形范围 rect = new Rect(114.4, 30.4, 114.5, 30.6); // 打开简单要素类 bool rtn = sFeatureCls.Open( "gdbp://MapGISLocal/world/sfcls/ 行政区 .wp" ); // 矩形范围查询 queryDef.SetRect( rect, SpaQueryMode.Contain); recordSet = sFeatureCls.Select(queryDef); int num = recordSet.Count; // 查询结果个数 rtn = recordSet.MoveFirst(); // 移到第一个位置 fields = recordSet.Fields; while (!recordSet.IsEOF) { // 取一个要素的属性信息 record = recordSet.Att; num = fields.Count; // 取字段个数 // 获取属性信息 for ( int i = 0; i < num; i++) { field = fields.GetItem(i); // 取每一个字段信息 string name = field.FieldName; // 取字段名称 FieldType type = field.FieldType; // 取字段的类型 switch (type) { case FieldType.FldBinary: break ; case FieldType.FldBlob: break ; case FieldType.FldByte: break ; case FieldType.FldString: { object val = null ; val = record.get_FldVal(name); // 根据字段名获取值 break ; } //....... //....... case FieldType.FldMap: object val1 = null ; val1 = record.get_FldVal(name); break ; } } rtn = recordSet.MoveNext(); } // 关闭类 sFeatureCls.Close(); |

备注：

注意返回的属性记录不能调用 Dispose, 且不能修改其中的 Fields

#### Fields 属性示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 矢量数据查询 private void button3_Click( object sender, EventArgs e) { int i = 0; SFeatureCls sfcls = null ; QueryDef queryDef = null ; RecordSet rcdSet = null ; Fields Flds = null ; Field Fld = null ; int num = 0; // 属性字段个数 int objnum = 0; // 目标对象的个数 for (i = 0; i < sc.GetScene(0).LayerCount; i++) { String name = sc.GetScene(0).GetLayer(i).Name; if (name == " 模型数据 " ) { break ; } } ModelLayer lay = (ModelLayer)sc.GetScene(0).GetLayer(i); sfcls = lay.GetData() as SFeatureCls; queryDef = new QueryDef(); queryDef.Filter = "test='19.600000'" ; rcdSet = sfcls.Select(queryDef); // 获取属性结构 Flds = sfcls.Fields; // 属性字段的个数 num = Flds.Count; if (num > 0) listView1.Columns.Add( "OID" , 80, HorizontalAlignment.Center); for ( int k = 0; k < num; k++) { Fld = Flds.GetItem(k); string name = Fld.FieldName; listView1.Columns.Add(name, 80, HorizontalAlignment.Center); } // 目的类对象的个数 objnum = rcdSet.Count; rcdSet.MoveFirst(); for ( int temp = 0; temp < objnum; temp++) { // 取得属性结构对象中的字段数目 if (rcdSet != null ) { Flds = rcdSet.Fields; ListViewItem items = null ; items = listView1.Items.Add((temp + 1).ToString()); object val = null ; // 获取对应属性字段的值 for ( int tt = 0; tt < num; tt++) { Fld = Flds.GetItem(tt); string name = Fld.FieldName; val = rcdSet.Att.get_FldVal(name); if (val != null ) { items.SubItems.Add(val.ToString()); } else { items.SubItems.Add( "" ); } } } } |

#### Geometry 属性示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; using MapGIS.GeoObjects.Geometry; // 变量定义 QueryDef queryDef = null ; // 查询条件 RecordSet recordSet = null ; // 查询结果存储对象 Rect rect = null ; // 矩形查询范围对象 Rect rect1 = null ; // 外包矩形范围对象 IGeometry geometry = null ; // 几何信息对象 GeomInfo geomInfo = null ; // 图形显示信息对象 SFeatureCls sFeatureCls = null ; // 简单要素类 GeoPoints geoPoints = null ; // 几何多点对象 Dot3D dot3 = null ; // 三维点对象 Dot dot = null ; // 二维点 GeoVarLine geoVarLine = null ; // 折线对象 Dots dots = null ; // 二维多点集对象 GeoLines geoLines = null ; // 几何多线对象 IGeoLine iGeoLine = null ; // 几何线对象 GeoPolygons geoPolygons = null ; // 几何多边形集对象 GeoPolygon geoPolygon = null ; // 多边形对象 TextAnno textAnno = null ; //Text 注记对象 ArcAnno arcAnno = null ; // 几何弧注记 对象 CircleAnno circleAnno = null ; // 几何圆注记对象 ImageAnno imageAnno = null ; // 图像注记对象 // 变量初始化 queryDef = new QueryDef(); // 设置要用来查询的矩形范围 rect = new Rect(114.4, 30.4, 114.5, 30.6); // 打开简单要素类 bool rtn = sFeatureCls.Open( "gdbp://MapGISLocal/world/sfcls/ 行政区 .wp" ); // 矩形范围查询 queryDef.SetRect( rect, SpaQueryMode.Contain); recordSet = sFeatureCls.Select(queryDef); int num = recordSet.Count; // 查询结果个数 rtn = recordSet.MoveFirst(); // 移到第一个位置 while (!recordSet.IsEOF) { geometry = recordSet.Geometry; // 获取一个要素的空间信息 rect1 = geometry.CalRect(); // 计算外部矩形 GeometryType type = geometry.Type; // 获取要素的几何约束类型 switch (type) { case GeometryType.Point: break ; case GeometryType.Points: geoPoints = geometry as GeoPoints; int PointNum = geoPoints.Count; for ( int i = 0; i < PointNum; i++) { dot3 = geoPoints.GetItem(i); double x = dot3.X; double y = dot3.Y; double z = dot3.Z; } break ; case GeometryType.VarLine: geoVarLine = geometry as GeoVarLine; dots=geoVarLine.Get2Dots(); int count = dots.Count; for ( int a = 0; a < count; a++) { dot= dots.GetItem(a); double x = dot.X; double y = dot.Y; } break ; case GeometryType.Lines: geoLines = geometry as GeoLines; int num1 = geoLines.Count; for ( int i = 0; i < num1; i++) { iGeoLine=geoLines.get_Item(i); dots = iGeoLine.Get2Dots(); int num2 = dots.Count; for ( int j = 0; j < num2; j++) { dot = dots.GetItem(j); double x = dot.X; double y = dot.Y; } } break ; case GeometryType.Polygons: geoPolygons = geometry as GeoPolygons; int num3 = geoPolygons.Count; for ( int k = 0; k < num3; k++) { geoPolygon= geoPolygons[k]; int CirNnm = geoPolygon.CircleNum; for ( int m = 0; m < CirNnm; m++) { geoLines = geoPolygon.Get(m); int LinNum = geoLines.Count; for ( int n = 0; n < LinNum; n++) { iGeoLine = geoLines.get_Item(n); dots=iGeoLine.Get2Dots(); // 取出各点的方法与上面类似 //.............. //.............. } } } break ; case GeometryType.Polygon: break ; case GeometryType.Cir: break ; case GeometryType.Cir3: break ; case GeometryType.Ellipse: break ; // 解析线还包括：贝塞尔曲线 ...... case GeometryType.Arc: break ; case GeometryType.Arc3: break ; case GeometryType.Rect: break ; case GeometryType.Rect1: break ; case GeometryType.Spline: break ; case GeometryType.Bezier: break ; case GeometryType.Geometrys: break ; case GeometryType.Anno: textAnno = geometry as TextAnno; arcAnno = geometry as ArcAnno; circleAnno = geometry as CircleAnno; imageAnno = geometry as ImageAnno; if (textAnno != null ) { // 获取注记对象的定位点 dot = textAnno.AnchorDot; double x = dot.X; double y = dot.Y; // 获取注记类型，具体有哪些类型详见枚举 AnnType AnnType annTye = textAnno.AnnType; // 获取文本内容 string Text = textAnno.Text; // 获取文本格式信息 AnnInfo annInfo = textAnno.GetAnnInfo(); double height = annInfo.Height; // 高度 double angle = annInfo.Angle; // 字串角度 int clr = annInfo.Color; // 颜色 } // 其它几种注记类型，获取其相关信息与上面类似 //................ break ; case GeometryType.Unknown: break ; } rtn = recordSet.MoveNext(); } // 关闭类 sFeatureCls.Close(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Info 属性示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; // 变量定义 SFeatureCls sFeatureCls = null ; // 简单要素类 QueryDef queryDef = null ; // 查询条件 RecordSet recordSet = null ; // 查询结果存储对象 Rect rect = null ; // 矩形查询范围对象 GeomInfo geomInfo = null ; // 图形显示信息对象 // 变量初始化 queryDef = new QueryDef(); // 设置要用来查询的矩形范围 rect = new Rect(114.4, 30.4, 114.5, 30.6); // 打开简单要素类 bool rtn = sFeatureCls.Open( "gdbp://MapGISLocal/world/sfcls/ 行政区 .wp" ); // 矩形范围查询 queryDef.SetRect( rect, SpaQueryMode.Contain); recordSet = sFeatureCls.Select(queryDef); int num = recordSet.Count; // 查询结果个数 rtn = recordSet.MoveFirst(); // 移到第一个位置 while (!recordSet.IsEOF) { geomInfo= recordSet.Info; rtn = recordSet.MoveNext(); } // 关闭类 sFeatureCls.Close(); |

#### Select 方法示例

此方法是对查询出来的记录集再次进行查询。记录集支持空间、属性查询、空间与属性联合查询。针对二次查询，参考下面代码，取查出的记录集信息，先要设置光标放置的位置，再进行查询。

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Att; // 变量定义 SFeatureCls sFeatureCls = null ; // 简单要素类 QueryDef queryDef = null ; // 查询条件 QueryDef queryDef1 = null ; // 二次查询条件 RecordSet recordSet = null ; // 查询结果存储对象 RecordSet recordSet1 = null ; // 二次查询结果存储对象 Record record = null ; // 属性信息对象 Rect rect = null ; // 矩形查询范围对象 // 变量初始化 queryDef = new QueryDef(); // 设置要用来查询的矩形范围 rect = new Rect(114.4, 30.4, 114.5, 30.6); // 打开简单要素类 bool rtn = sFeatureCls.Open( "gdbp://MapGISLocal/world/sfcls/ 行政区 .wp" ); // 矩形范围查询 queryDef.SetRect(rect, SpaQueryMode.Contain); recordSet = sFeatureCls.Select(queryDef); queryDef1= new QueryDef(); // 设置二次属性查询条件 queryDef1.Filter = "id>3" ; recordSet1 = recordSet.Select(queryDef1); // 二次查询 sFeatureCls.Close(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

## RelationCls类

- Kind: `class`
- API name: `RelationCls`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-RelationCls%E7%B1%BB.htm
- Content checksum: `1083e81177e71000c773b7c5e2417fac6422bd93e9396548d594b3010bc72e8e`

## RelationCls 类

关系类

| 接口 | 描述 |
| --- | --- |
| IBasCls | 地理类对象基类接口 |
| IVectorCls | 矢量类对象基类接口 |

构造函数： public RelationCls();

构造函数： public RelationCls(DataBase gdb);

| 参数 | 描述 |
| --- | --- |
| gdb | 地理数据库对象 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AliasName | string | 可读写，别名 |
| AttIndexList | List< AttIndexInfo > | 只读，属性索引列表 |
| ClsID | int | 只读，获取类 ID |
| ClsInfo | IXClsInfo | 只读，类信息 |
| ClsName | string | 可读写，类名 |
| ClsType | XClsType | 只读，获取类类型 |
| Count | int | 只读，包含数据记录数 |
| DefaultSubTypeCode | int | 可读写，缺省子类型编码 |
| DsID | int | 可读写，所属要素数据集 ID |
| Fields | Fields | 可读写，属性结构 |
| GDataBase | DataBase | 只读，获取地理数据库 |
| HasSubType | bool | 只读，是否有子类型 |
| ModelName | string | 可读写，模式名 |
| Range | Rect | 只读，数据范围 |
| Relations | List<int> | 只读，参与的关系 ID 列表 |
| ScaleX | double | 可读写， X 方向符号比 , 该属性对对象类无效 |
| ScaleY | double | 可读写， Y 方向符号比 , 该属性对对象类无效 |
| SrID | int | 可读写，空间参考系 ID |
| SubTypeFieldIndex | int | 只读，子类型字段索引 |
| SubTypeFieldName | string | 可读写，子类型字段名称 |
| SubTypes | SubTypes | 只读，子类型集 |
| URL | string | 只读，获取类 URL |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddSet ( RecordSet xset ) | bool 成功 / 失败 true/false | 追加集 | xset 结果集对象 |
| Append( IGeometry geom, Record rcd, GeomInfo info ) | long 成功返回新添加的对象 OID ，失败返回小于等于 0 | 添加对象 | geom ：几何信息 rcd ：属性信息 info ：图形信息 |
| Append ( long origID, long destID ) | long 成功返回新添加的对象 OID ，失败返回小于等于 0 | 添加关系 | origID ：源类 OID destID ：目的类 OID |
| AppendSubType( SubType item ) | bool 成功 / 失败 true/false | 添加子类型 | item ：子类型对象 |
| BatAppend ( string origFldName, string destFldName, int origSubType, int destSubType ) | int 成功返回 >=1 的数，失败返回 <1 的数 | 关系批量创建函数 | origFldName ：源类字段名 destFldName ：目的类字段名 origSubType ：源类子类型 destSubType ：目的类子类型 |
| BatUpdateAtt( short[] fldinds ) | UpdateBuffer 成功返回类引用，失败返回 NULL | 构造用于批量更新部分属性字段的 UpdateBuffer 类，仅适用于简单要素类、注记类、对象类 | fldinds: 待更新字段的序号数组 |
| CalRange() | bool 成功 / 失败 true/false | 重算范围 | 无 |
| Clear () | bool 成功 / 失败 true/false | 清空数据 | 无 |
| Close () | bool 成功 / 失败 true/false | 关闭类 | 无 |
| CopySet( RecordSet xset ) | bool 成功 / 失败 true/false | 复制集 | xset ：结果集对象 |
| Create( string url ) | int 成功返回类 ID ，失败返回小于等于 0 | 根据关系类的 URL 创建关系类 | url ：关系类的 URL 地址 |
| Create ( string name, int dsID, RClsInfo info, Fields flds ) | int 成功返回类 ID | 根据关系类名和类信息创建关系类 | name ：类名 dsID ：要素数据集 ID info ：关系类类信息对象 flds ：属性结构 , 不能为空 |
| CreateAttIndex( string indexName, List<string> indexFieldList, AttIndexType indexType, bool isClustered, bool isPad, int fillFactor, out string error ) | bool 成功 / 失败， true/false | 创建属性索引 | indexName ：索引名称 indexFieldList ：索引字段列表 indexType ：属性索引类型 isClustered ：是否聚合 isPad ：是否填充 fillFactor ：填充系数 error ：【输出】错误信息 |
| CreateAttIndex( List<string> fldNames, bool isUnique, bool isClustered ) | bool 成功 / 失败， true/false | 创建属性索引 | fldNames ：索引名称列表 isUnique ：是否唯一 isClustered ：是否聚合 |
| Delete ( long oid ) | bool 成功 / 失败， true/false | 删除关系 | oid ：关系 ID |
| DelSubType( int code ) | bool 成功 / 失败， true/false | 删除子类型 | code ：子类型编码值 |
| Dispose() | 无 | 销毁对象 | 无 |
| DropAttIndex( string indexName, out string error ) | bool 成功 / 失败， true/false | 删除属性索引 | indexName ：要删除的索引的名称 error ：错误信息 |
| Get( long oid, out IGeometry geom, out Record rcd, out GeomInfo info ) | bool 成功 / 失败， true/false | 获取对象信息 | oid ：对象 OID geom ：几何信息【 out 】 rcd ：属性信息【 out 】 info ：图形信息【 out 】 |
| Get ( long oid, out long origID, out long destID ) | bool 成功 / 失败， true/false | 获取关系 | oid ：对象 ID origID ：源类 OID 【 out 】 destID ：目的类 OID 【 out 】 |
| GetAtt ( long oid ) | Record 成功返回对象属性信息 | 获取对象属性信息 | oid ：对象 OID |
| GetDefValBySubType( int code, string fldName ) | object 成功返回缺省值 | 获得子类型对应的非子类型字段的缺省值 | code ：子类型编码值 fldName ：属性字段名称 |
| GetDmnBySubType( int code, string fldName ) | int 成功返回域 ID ，失败返回小于等于 0 | 获得子类型对应的非子类型字段的域 ID | code ：子类型编码值 fldName ：属性字段名称 |
| GetGeometry( long oid ) | IGeometry 成功返回对象几何信息 | 获取对象几何信息 | oid ：对象 OID |
| GetInfo( long oid ) | GeomInfo 成功返回对象图形信息 | 获取对象图形信息 | oid ：对象 OID |
| GetMetadata( bool isSync ) | GeoMetadata 成功返回元数据类，失败返回空 | 获取元数据 | isSync ：是否先同步再获取元数据 |
| GetRect( long oid ) | Rect 成功返回对象外包矩形 | 获取对象外包矩形 | oid ：对象 OID |
| GetRelObjs ( bool byOrig, long oid ) | List<long> 成功返回对象 ID 列表 | 查找相关联的对象集 | byOrig ：是否根据源类 OID 获取目的类 OID 。 true: 从源类获取目的类； false: 从目的类获取源类。 oid ：对象 ID 。当第一个参数为 true 时表示源类 ID ；当第一个参数为 false 时表示目的类 ID 。 |
| GetSubTypeName( int code ) | String 子类型名称 | 通过子类型编码获得子类型名称 | code ：子类型编码值 |
| HasOpen () | bool 打开 / 未打开 true/false | 类是否已打开 | 无 |
| Open( string url ) | bool 成功 / 失败 true/false | 根据类 url 打开类 | url ：类 URL |
| Open( string name, int verID ) | bool 成功 / 失败 true/false | 通过类名打开类 | name ：类名 verID ：版本编号 ( 该参数用于离线编辑，要打开类的版本，同一个类可以有不同的版本以支持 版本编辑，原始版本为 1) |
| Open( int id, int verID ) | bool 成功 / 失败 true/false | 通过类 ID 打开类 | id ：类 ID verID ：版本编号 ( 该参数用于离线编辑，要打开类的版本，同一个类可以有不同的版本以支持 版本编辑，原始版本为 1) |
| Register( DataBase gdb, object xclsVal ) | int 成功返回注册的版本号 | 注册版本 | gdb ：地理数据库对象 xclsVal ：类名 / 类 ID |
| Remove ( DataBase gdb, object xclsVal ) | bool 成功 / 失败 true/false | 删除类 | gdb ：地理数据库对象 xclsVal ：类名 / 类 ID |
| Select ( QueryDef def ) | RecordSet 成功返回查询结果集 | 查询 | def ：查询条件对象 |
| SetDefValBySubType( int code, string fldName, object obj ) | bool 成功 / 失败 true/false | 设置子类型对应的非子类型字段的缺省值 | code ：子类型编码值 fldName ：属性字段值 obj ：缺省值 |
| SetDmnBySubType( int code, string fldName, int dmnID ) | bool 成功 / 失败 true/false | 设置子类型对应的非子类型字段的域 ID | code ：子类型编码值 fldName ：属性字段值 dmnID ：域 ID |
| SetMetadata( GeoMetadata metadata ) | bool 成功 / 失败 true/false | 设置元数据 | metadata ：元数据类句柄 |
| SubSet ( RecordSet xset ) | bool 成功 / 失败 true/false | 减去集 | xset ：结果集对象 |
| SyncMetadata() | bool 成功 / 失败 true/false | 同步元数据 | 无 |
| UnRegister( DataBase gdb, object xclsVal, int verID ) | bool 成功 / 失败 true/false | 反注册版本 | gdb ：地理数据库对象 xclsVal ：类名 / 类 ID verID ：版本编号 |
| Update( long oid, IGeometry geom, Record rcd, GeomInfo info ) | bool 成功 / 失败 true/false | 更新对象 | oid ：对象 OID geom ：几何信息 rcd ：属性信息 info ：图形信息 |
| Update( long oid, long origID, long destID ) | bool 成功 / 失败 true/false | 更新关系 | oid ：对象 ID origID ：源类 OID destID ：目的类 OID |
| UpdateAtt( long oid, Record rcd ) | bool 成功 / 失败 true/false | 更新对象属性信息 | oid ：对象 OID rcd ：属性信息 |
| UpdateFields( Fields newVal ) | int >0: 属性结构设置成功 0: 属性结构设置失败 -14501 : 该类被打开多次，为保证数据安全，不允许执行该操作 -1506: 字段必须支持 NULL ，原记录集中该字段存在 NULL 值 -1505: 不能更新字段类型，因为该字段下设置了域值 -1504: 不能更新字段名，因为该字段下设置了域值 -1501: 字段不能被删除，因为该字段存在子类型 | 设置属性结构 | newVal ：新字段 |
| UpdateInfo( long oid, GeomInfo inf ) | bool 成功 / 失败 true/false | 更新对象图形信息 | oid ：对象 OID inf ：图形信息 |
| ValidateRule( int ruleID ) | List< RuleError > 成功返回错误列表 | 验证该类是否符合指定规则 | ruleID ：规则 ID |

### 示例

#### AddSet 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MapGISLocal" , "" , "" ); if (!flag) { MessageBox.Show( " 连接数据源失败 " ); return ; } DataBase gdb = srv.OpenGDB( "sample" ); // 打开关系类 RelationCls target = (RelationCls)(gdb.GetXClass(XClsType.RCls)); flag = target.Open( " 关联关系类 " , 0); // 查询 QueryDef def = new QueryDef(); def.Filter = "id=1" ; RecordSet xset = target.Select(def); // 追加集 target.AddSet(xset); // 关闭数据库 target.Close(); gdb.Close(); srv.DisConnect(); |

#### Append( long , long ) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源，打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MapGISLocal" , "" , "" ); if (!flag) { MessageBox.Show( " 连接数据源失败 " ); return ; } DataBase gdb = srv.OpenGDB( "sample" ); // 打开类 RelationCls target = (RelationCls)(gdb.GetXClass(XClsType.RCls)); flag = target.Open( " 关联关系类 " , 0); // 添加关系对象 long origID = 2; long destID = 2; target.Append(origID, destID); // 关闭数据库 target.Close(); gdb.Close(); srv.DisConnect(); |

#### BatAppend 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MapGISLocal" , "" , "" ); if (!flag) { MessageBox.Show( " 连接数据源失败 " ); return ; } DataBase gdb = srv.OpenGDB( "sample" ); // 打开关系类 RelationCls target = (RelationCls)(gdb.GetXClass(XClsType.RCls)); flag = target.Open( " 关联关系类 " , 0); // 批量创建 string origFldName = "mpLayer" ; string destFldName = "mpLayer" ; int origSubType = 0; int destSubType = 0; int actual = target.BatAppend(origFldName, destFldName, origSubType, destSubType); // 关闭数据库 target.Close(); gdb.Close(); srv.DisConnect(); |

#### Clear 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MapGISLocal" , "" , "" ); if (!flag) { MessageBox.Show( " 连接数据源失败 " ); return ; } DataBase gdb = srv.OpenGDB( "sample" ); // 打开类 RelationCls target = (RelationCls)(gdb.GetXClass(XClsType.RCls)); flag = target.Open( " 关联关系类 " , 0); // 清空类 bool actual = target.Clear(); // 关闭数据库 target.Close(); gdb.Close(); srv.DisConnect(); |

#### Close 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MapGISLocal" , "" , "" ); if (!flag) { MessageBox.Show( " 连接数据源失败 " ); return ; } DataBase gdb = srv.OpenGDB( "sample" ); // 打开类 RelationCls target = (RelationCls)(gdb.GetXClass(XClsType.RCls)); flag = target.Open( " 关联关系类 " , 0); // 关闭数据库 target.Close(); gdb.Close(); srv.DisConnect(); |

#### Create(String,Int32,RClsInfo, Fields ) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MapGISLocal" , "" , "" ); if (!flag) { MessageBox.Show( " 连接数据源失败 " ); return ; } DataBase gdb = srv.OpenGDB( "sample" ); RelationCls target = (RelationCls)(gdb.GetXClass(XClsType.RCls)); target.Open( " 关联关系类 " , 0); // 设置信息 string name = " 测试关系类 " ; int dsID = 0; RClsInfo info = (RClsInfo)target.ClsInfo; Fields flds = target.Fields; // 创建关系类 RelationCls target1 = (RelationCls)(gdb.GetXClass(XClsType.RCls)); target1.Create(name, dsID, info, flds); // 关闭数据库 gdb.Close(); srv.DisConnect(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Delete 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MapGISLocal" , "" , "" ); if (!flag) { MessageBox.Show( " 连接数据源失败 " ); return ; } // 打开关系类 DataBase gdb = srv.OpenGDB( "sample" ); RelationCls target = (RelationCls)(gdb.GetXClass(XClsType.RCls)); target.Open( " 关联关系类 " , 0); // 删除关系 OID 为 1 的关系 long oid = 1; bool actual = target.Delete(oid); // 关闭数据库 target.Close(); gdb.Close(); srv.DisConnect(); |

#### Get( long , long , long ) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag; flag = srv.Connect( "MapGISLocal" , "" , "" ); if (!flag) { MessageBox.Show( " 连接数据源失败 " ); return ; } DataBase gdb; gdb = srv.OpenGDB( "sample" ); RelationCls target = (RelationCls)(gdb.GetXClass(XClsType.RCls)); flag = target.Open( "test" , 0); long oid = 1; // TODO: 初始化为适当的值 long origID = 0; bool destID = 0; // 获取关系 target.Get(oid, out origID, out destID); // 关闭数据库 target.Close(); gdb.Close(); srv.DisConnect(); |

#### GetAtt 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MapGISLocal" , "" , "" ); if (!flag) { MessageBox.Show( " 连接数据源失败 " ); return ; } DataBase gdb = srv.OpenGDB( "sample" ); RelationCls target = (RelationCls)(gdb.GetXClass(XClsType.RCls)); flag = target.Open( " 关联关系类 " , 0); // 获取 OID=5 的对象属性信息 long oid = 15; Record actual = target.GetAtt(oid); // 关闭数据库 target.Close(); gdb.Close(); srv.DisConnect(); |

#### GetRelObjs 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MapGISLocal" , "" , "" ); if (!flag) { MessageBox.Show( " 连接数据源失败 " ); return ; } DataBase gdb = srv.OpenGDB( "sample" ); RelationCls target = (RelationCls)(gdb.GetXClass(XClsType.RCls)); flag = target.Open( " 关联关系类 " , 0); // 查找相关联的对象集 bool byOrig = true ; long oid = 14; List< long > actual = target.GetRelObjs(byOrig, oid); // 关闭数据库 target.Close(); gdb.Close(); srv.DisConnect(); |

#### HasOpen 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MapGISLocal" , "" , "" ); if (!flag) { MessageBox.Show( " 连接数据源失败 " ); return ; } DataBase gdb = srv.OpenGDB( "sample" ); RelationCls target = (RelationCls)(gdb.GetXClass(XClsType.RCls)); flag = target.Open( " 关联关系类 " , 0); if (target.HasOpen()) { //...... } // 关闭数据库 target.Close(); gdb.Close(); srv.DisConnect(); |

#### Remove 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MapGISLocal" , "" , "" ); if (!flag) { MessageBox.Show( " 连接数据源失败 " ); return ; } DataBase gdb = srv.OpenGDB( "sample" ); // 删除类 flag = RelationCls.Remove(gdb, " 关联关系类 " ); // 关闭数据库 gdb.Close(); srv.DisConnect(); |

#### Select 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MapGISLocal" , "" , "" ); if (!flag) { MessageBox.Show( " 连接数据源失败 " ); return ; } DataBase gdb = srv.OpenGDB( "sample" ); // 打开关系类 RelationCls target = (RelationCls)(gdb.GetXClass(XClsType.RCls)); flag = target.Open( " 关联关系类 " , 0); // 查询关系类 QueryDef def = new QueryDef(); def.Filter = "id=1" ; RecordSet xset = target.Select(def); // 关闭数据库 target.Close(); gdb.Close(); srv.DisConnect(); |

#### SubSet 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MapGISLocal" , "" , "" ); if (!flag) { MessageBox.Show( " 连接数据源失败 " ); return ; } DataBase gdb = srv.OpenGDB( "sample" ); // 打开关系类 RelationCls target = (RelationCls)(gdb.GetXClass(XClsType.RCls)); flag = target.Open( " 关联关系类 " , 0); // 查询结果集 QueryDef def = new QueryDef(); RecordSet xset = target.Select(def); // 减去集 actual = target.SubSet(xset); // 关闭数据库 target.Close(); gdb.Close(); srv.DisConnect(); |

## RelRule类

- Kind: `class`
- API name: `RelRule`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-RelRule%E7%B1%BB.htm
- Content checksum: `14cb9a6438d5fe9a1e921dd104c67ec1f9f9f5d02841c3a289077e423d63cf15`

## RelRule 类

关系规则对象

| 父类 | 描述 |
| --- | --- |
| IRule | 规则基类接口 |

构造函数： public RelRule();

构造函数： public RelRule(RelRule rule);

| 参数 | 描述 |
| --- | --- |
| rule | 关系规则对象 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Category | object | 可读写，保留字段 |
| DestMaxCard | int | 可读写，目的类连接最大映射基数 |
| DestMinCard | int | 可读写，目的类连接最小映射基数 |
| DestSubType | int | 可读写，目的类子类型 |
| HelpString | string | 可读写，规则描述 |
| OrigMaxCard | int | 可读写，原始类连接最大映射基数 |
| OrigMinCard | int | 可读写，原始类连接最小映射基数 |
| OrigSubType | int | 可读写，原始类子类型 |
| Type | RuleType | 只读，返回规则类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁 | 无 |

## S57ChartAgency类

- Kind: `class`
- API name: `S57ChartAgency`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-S57ChartAgency%E7%B1%BB.htm
- Content checksum: `6cf283222163f32406691c717a59eeb44bb40baa38f7318781f3f597b90b51b7`

## S57ChartAgency 类

S-57 中的机构

构造函数： public S57ChartAgency();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Code | uint | 可读写，机构代码 |
| Country | string | 可读写，机构所属国家 |
| CountryToken | string | 可读写，机构国家代码 |
| LocalName | string | 可读写，机构中文名 |
| Name | string | 可读写，机构名称 |
| Token | string | 可读写，机构简称 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## S57ChartAttribute类

- Kind: `class`
- API name: `S57ChartAttribute`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-S57ChartAttribute%E7%B1%BB.htm
- Content checksum: `465651d1214ba73f1882d624e5aac061bf026ee91d154764f37ae711b8cb6682`

## S57ChartAttribute 类

S-57 属性字段信息结构

构造函数： public S57ChartAttribute();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Acronym | string | 可读写，属性字段简称 |
| AttributeType | S57ChartAttributeType | 可读写，字段值类型 |
| Code | uint | 可读写，属性字段编码 |
| Condition | string | 可读写，字段有条件使用说明 |
| Definition | string | 可读写，字段具体描述信息 |
| Example | string | 可读写，属性值举例 |
| Formart | string | 可读写，值格式化的方式，如时间为 CCYYMMDD |
| Indication | string | 可读写，属性指示信息 |
| LocalName | string | 可读写，本地化字段名称 |
| MaxValue | string | 可读写，最大值 |
| MinValue | string | 可读写，最小值 |
| Name | string | 可读写，字段名称 |
| Reference | string | 可读写，字段引用信息 |
| Remarks | string | 可读写，备注 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## S57ChartDataset类

- Kind: `class`
- API name: `S57ChartDataset`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-S57ChartDataset%E7%B1%BB.htm
- Content checksum: `c176fe0bebab7d8790e9e11afef5fc504a9d8b160bbefdc9ee98f8b5fbb2e442`

## S57ChartDataset 类

S-57 海图数据集

| 父类 | 描述 |
| --- | --- |
| ChartDataset | 海图数据集对象基类 |

构造函数： public S57ChartDataset();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ClsID | int | 只读，获取类 ID |
| ClsInfo | IXClsInfo | 只读，类信息 |
| ClsName | string | 可读写，类名 |
| ClsType | XClsType | 只读，获取类型 |
| DataProperty | ChartProperty | 只读，数据属性 |
| DataBase | DataBase | 只读，地理数据库 |
| IsOpen | bool | 只读，数据是否打开 |
| Name | string | 只读，数据名 |
| Range | Rect | 只读，数据范围 |
| Scale | long | 只读，数据比例尺 |
| SRS | SRefData | 只读，数据投影 |
| URL | string | 只读，获取类 URL |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AppendRecord( int lObjCode, S57ObjectGeomType geomType, IGeometry geom, Record rcd ) | long 0: 失败 >0: 成功 ( 返回记录 OID) -1: 传入的物标几何类型不支持 -2: 记录的属性结构与对应物标不一致 -3: 记录中的必要属性值设置或设置错误 -4: 当前物标数据集未创建 | 重载，在 S-57 海图物标数据集对象中添加一条属性记录 | lObjCode: 数据物标 Code geomType: 物标几何类型 geom: 物标几何 rcd: 物标属性记录 |
| AppendRecord( string szAcronym, S57ObjectGeomType geomType, IGeometry geom, Record rcd ) | long 0: 失败 >0: 成功 ( 返回记录 OID) -1: 传入的物标几何类型不支持 -2: 记录的属性结构与对应物标不一致 -3: 记录中的必要属性值设置或设置错误 -4: 当前物标数据集未创建 | 重载，在 S-57 海图物标数据集对象中添加一条属性记录 | szAcronym: 数据物标 ( 名 ) 简称 geomType: 物标几何类型 geom: 物标几何 rcd: 物标属性记录 |
| CalRange() | bool 成功 / 失败 true/false | 重置 S-57 海图数据范围 | 无 |
| Close() | int 成功 / 失败 1/0 | 关闭海图数据集 | 无 |
| Create( DataBase GDB, ChartProperty CreateProp, S57RelateSeq RelateSeq ) | int 成功 / 失败 1/0 | 创建 S-57 海图数据 | GDB: 传入的数据 GDB CreateProp: 数据属性信息 RelateSeq: 数据关联的序列信息 |
| CreateAllTopoDataset() | int 成功 / 失败 1/0 | 创建所有 S-57 海图拓扑数据集对象 | 无 |
| CreateFeatureDataset( int lObjCode, S57ObjectGeomType geomType, out SFeatureCls sfcls ) | int 0: 失败 1: 成功 -1: 当前类型的物标要素数据集已经存在 -2: 当前物标类型不支持此种几何类型 | 重载，创建 S-57 海图物标数据集对象 | lObjCode: 数据物标 Code geomType: 数据的几何类型 sfcls: 返回的物标数据集对象 ( 由内部负责数据集关闭与释放 ) |
| CreateFeatureDataset( string szAcronym, S57ObjectGeomType geomType, out SFeatureCls sfcls ) | int 0: 失败 1: 成功 -1: 当前类型的物标要素数据集已经存在 -2: 当前物标类型不支持此种几何类型 | 重载，创建 S-57 海图物标数据集对象 | szAcronym: 数据物标 ( 名 ) 简称 geomType: 数据的几何类型 sfcls: 返回的物标数据集对象 ( 由内部负责数据集关闭与释放 ) |
| CreateFeatureObject( int lObjCode, S57ObjectGeomType geomType, out ObjectCls ocls ) | int 0: 失败 1: 成功 -1: 当前类型的物标要素数据集已经存在 -2: 当前物标类型不支持此种几何类型 | 重载，创建 S-57 海图属性物标数据集对象 | lObjCode: 数据物标 Code geomType: 数据的几何类型 , 只能传 ObjectGeometryType_N ocls: 返回的属性物标数据集对象 ( 由内部负责数据集关闭与释放 ) |
| CreateFeatureObject( string szAcronym, S57ObjectGeomType geomType, out ObjectCls ocls ) | 0: 失败 1: 成功 -1: 当前类型的物标要素数据集已经存在 -2: 当前物标类型不支持此种几何类型 | 重载，创建 S-57 海图属性物标数据集对象 | szAcronym: 数据物标 ( 名 ) 简称 geomType: 数据的几何类型 , 只能传 ObjectGeometryType_N ocls: 返回的属性物标数据集对象 ( 由内部负责数据集关闭与释放 ) |
| GenerateNewFeatureRecord( int lObjCode, out Record rcd ) | int 成功 / 失败 1/0 | 重载，生成 S-57 海图物标数据集对象默认的属性记录 | lObjCode: 数据物标 Code rcd: 包含物标所有属性结构的属性记录 |
| GenerateNewFeatureRecord( string szAcronym, out Record rcd ) | int 成功 / 失败 1/0 | 重载，生成 S-57 海图物标数据集对象默认的属性记录 | szAcronym: 数据物标 ( 名 ) 简称 rcd: 包含物标所有属性结构的属性记录 |
| GetAllFeatureDatasets( out ObjectCls [] oclsArray ) | int 成功 / 失败 1/0 | 重载，获取所有 S-57 海图属性物标数据集对象 | oclsArray: 返回的属性物标数据集对象数组 |
| GetAllFeatureDatasets( out SFeatureCls [] sfclsArray ) | int 成功 / 失败 1/0 | 重载，获取所有 S-57 海图物标数据集对象 | sfclsArray: 返回的物标数据集对象数组 |
| GetFeatureDataset( int lObjCode, S57ObjectGeomType geomType, out ObjectCls ocls ) | int 成功 / 失败 1/0 | 重载，获取 S-57 海图属性物标数据集对象 | lObjCode: 数据物标 Code geomType: 数据的几何类型，只能传 ObjectGeometryType_N ocls: 返回的属性物标数据集对象 ( 由内部负责数据集关闭与释放 ) |
| GetFeatureDataset( int lObjCode, S57ObjectGeomType geomType, out SFeatureCls sfcls ) | int 成功 / 失败 1/0 | 重载，获取 S-57 海图物标数据集对象 | lObjCode: 数据物标 Code geomType: 数据的几何类型 sfcls: 返回的物标数据集对象 ( 由内部负责数据集关闭与释放 ) |
| GetFeatureDataset( string szAcronym, S57ObjectGeomType geomType, out ObjectCls ocls ) | int 成功 / 失败 1/0 | 重载，获取 S-57 海图属性物标数据集对象 | szAcronym: 数据物标 ( 名 ) 简称 geomType: 数据的几何类型，只能传 ObjectGeometryType_N ocls: 返回的属性物标数据集对象 ( 由内部负责数据集关闭与释放 ) |
| GetFeatureDataset( string szAcronym, S57ObjectGeomType geomType, out SFeatureCls sfcls ) | int 成功 / 失败 1/0 | 重载，获取 S-57 海图物标数据集对象 | szAcronym: 数据物标 ( 名 ) 简称 geomType: 数据的几何类型 sfcls: 返回的物标数据集对象 ( 由内部负责数据集关闭与释放 ) |
| GetFeatureDatasets( int lObjCode, out SFeatureCls [] sfclsArray ) | int 成功 / 失败 1/0 | 重载，获取 S-57 海图物标数据集对象 | lObjCode: 数据物标 Code sfclsArray: 返回的物标数据集对象数组 ( 由内部负责数据集关闭与释放 ) |
| GetFeatureDatasets( string szAcronym, out SFeatureCls [] sfclsArray ) | int 成功 / 失败 1/0 | 重载，获取 S-57 海图物标数据集对象 | szAcronym: 数据物标 ( 名 ) 简称 sfclsArray: 返回的物标数据集对象数组 ( 由内部负责数据集关闭与释放 ) |
| GetFeatureModelItem( int lXclsID, out S57ModelItemInfo modelItem ) | int 成功 / 失败 1/0 | 获取要素数据集管理元数据信息 | lXclsID: 传入要素数据集类 ID modelItem: 返回的管理元数据信息 |
| GetModifyState() | S57ENCDataState 成功 / 失败 修改状态 | 获取 S-57 海图数据集修改状态 | 无 |
| GetRCIDSequence() | string 成功 / 失败 序列名 /"" | 获取 RCID 序列名 | 无 |
| GetTopoDataset( S57DatasetType eS57DataType, out ObjectCls ocls ) | int 成功 / 失败 1/0 | 重载，获取 S-57 海图拓扑数据集对象 | eS57DataType: 拓扑数据集类型 ( 支持 FTFE\FTP\RS) ocls: 返回的拓扑数据集对象 |
| GetTopoDataset( S57DatasetType eS57DataType, out SFeatureCls sfcls ) | int 成功 / 失败 1/0 | 重载，获取 S-57 海图拓扑数据集对象 | eS57DataType: 拓扑数据集类型 ( 支持 VI\VC\VE) sfcls: 返回的拓扑数据集对象 |
| GetTopoState() | S57ENCDataTopoState 成功 / 失败 构建状态 | 获取 S-57 海图数据集拓扑构建状态 | 无 |
| static IsS57Dataset( DataBase GDB, int s57DataID ) | bool 成功 / 失败 true/false | 是否为 S-57 海图数据集 | GDB: 传入的数据 GDB s57DataID: 数据集类 ID |
| Open( DataBase GDB, int s57DataID ) | int 成功 / 失败 1/0 | 重载，打开 S-57 海图数据 | GDB: 传入的数据 GDB s57DataID: 数据的类 ID |
| Open( DataBase GDB, string FDSName ) | int 成功 / 失败 1/0 | 重载，打开 S-57 海图数据 | GDB: 传入的数据 GDB FDSName: 数据名 |
| RemoveAllTopoDataset() | int 成功 / 失败 1/0 | 删除所有 S-57 海图拓扑数据集对象 | 无 |
| static RemoveChartDataset( DataBase GDB, int s57DataID ) | int 0/ 失败 1/ 成功 -1/ 指定 ID 不存在 -2/ 删除数据失败 | 删除海图数据 | GDB: 传入的数据 GDB s57DataID: 数据集类 ID |
| RemoveFeatureDataset( int lObjCode, S57ObjectGeomType geomType ) | int 成功 / 失败 1/0 | 重载，删除 S-57 海图物标数据集对象 | lObjCode: 数据物标 Code geomType: 数据的几何类型 |
| RemoveFeatureDataset( string szAcronym, S57ObjectGeomType geomType ) | int 成功 / 失败 1/0 | 重载，删除 S-57 海图物标数据集对象 | szAcronym: 数据物标 ( 名 ) 简称 geomType: 数据的几何类型 |
| SetModifyState( S57ENCDataState state ) | int 成功 / 失败 1/0 | 设置 S-57 海图数据集修改状态 | state: S-57 海图数据集修改状态 |
| SetTopoState( S57ENCDataTopoState state ) | int 成功 / 失败 1/0 | 设置 S-57 海图数据集拓扑构建状态 | state: S-57 海图数据集拓扑构建状态 |

## S57ChartExpectedValue类

- Kind: `class`
- API name: `S57ChartExpectedValue`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-S57ChartExpectedValue%E7%B1%BB.htm
- Content checksum: `9e98fe83089c913e67a12619f8fc777453718630de8bcd35e1a47ae1a4509d03`

## S57ChartExpectedValue 类

S-57 属性字段值域信息结构

构造函数： public S57ChartExpectedValue();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Definition | string | 可读写，定义信息 |
| ID | short | 可读写，代码 |
| Meaning | string | 可读写，含义 |
| Reference | string | 可读写，引用信息 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## S57ChartObjectField类

- Kind: `class`
- API name: `S57ChartObjectField`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-S57ChartObjectField%E7%B1%BB.htm
- Content checksum: `563d289c25f6c484111d680f4350825060720268390046dc9dea840f1081c6a8`

## S57ChartObjectField 类

S-57 物标对象关联字段信息

构造函数： public S57ChartObjectField ();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Code | uint | 可读写，字段代码 |
| GroupType | S57ChartAttributeGroupType | 可读写，所属字段组别 |
| Name | string | 可读写，字段名简称 |
| Required | char | 可读写，是否为必备字段 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## S57ChartObjectGroup类

- Kind: `class`
- API name: `S57ChartObjectGroup`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-S57ChartObjectGroup%E7%B1%BB.htm
- Content checksum: `c1db97f5099285d871550cb17c18f56b14fb15907a283b347c97bdc6a8fb43ee`

## S57ChartObjectGroup 类

S-57 物标分组信息

构造函数： public S57ChartObjectGroup ();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| LocalName | string | 可读写，分组中文名 |
| Name | string | 可读写，分组名 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## S57ChartObject类

- Kind: `class`
- API name: `S57ChartObject`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-S57ChartObject%E7%B1%BB.htm
- Content checksum: `0b55c4fabda1e57f645def985ca2c003e2b59fd46e75bb8d44d96b36fd3dd602`

## S57ChartObject 类

S-57 物标对象基本信息

构造函数： public S57ChartObject();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Acronym | string | 可读写，物标简称 |
| Definition | string | 可读写，具体描述信息 |
| FeatureCode | uint | 可读写，物标对象编码 |
| FeatureType | S57ChartFeatureType | 可读写，物标类型信息 |
| FullName | string | 可读写，物标完整名称 |
| Geomtype | uint | 可读写，物标对象几何类型 ( 支持 S57ObjectGeometryType 按位或运算 ) |
| LocalName | string | 可读写，本地化物标名称 |
| Reference | string | 可读写，引用信息 |
| Remarks | string | 可读写，备注信息 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## S57CreateProperty类

- Kind: `class`
- API name: `S57CreateProperty`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-S57CreateProperty%E7%B1%BB.htm
- Content checksum: `bf2c275e72a14e712a8ab8d361cda7398e8669abb683e48bea92cc0321e2c4fc`

## S57CreateProperty 类

创建 S-57 海图数据属性

| 父类 | 描述 |
| --- | --- |
| ChartProperty | 海图属性对象基类 |

构造函数： public S57CreateProperty();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| FromXML(string szXML) | bool 成功 / 失败 true/false | 将 XML 字符串转为属性对象 | szXML: 属性对象的 XML 字符串 |
| GetAALL() | ChartVocabularyLevelType 成功 / 失败 数据 ATTF 词汇级 | 获取数据 ATTF 词汇级 | 无 |
| GetAGEN() | int 成功 / 失败 生产责任机构 /0 | 获取数据生产责任机构 | 无 |
| GetCOMF() | ulong 成功 / 失败 数据坐标乘数因子 /0 | 获取数据坐标乘数因子 | 无 |
| GetCOUN() | int 成功 / 失败 数据坐标单位 /0 | 获取数据坐标单位 | 无 |
| GetCSCL() | ulong 成功 / 失败 数据编辑比例尺 /0 | 获取数据编辑比例尺 | 无 |
| GetDescription() | string 成功 / 失败 描述字符串 /"" | 获取数据描述 | 无 |
| GetDSIDCOMT() | string 成功 / 失败 DSID 注释 /"" | 获取数据 DSID 注释 | 无 |
| GetDSNM() | string 成功 / 失败 数据集名称 /"" | 获取数据集名称 | 无 |
| GetDSPMCOMT() | string 成功 / 失败 数据 DSPM 注释 /"" | 获取数据 DSPM 注释 | 无 |
| GetDSTR() | int 成功 / 失败 数据结构 /0 | 获取数据结构 | 无 |
| GetDUNI() | int 成功 / 失败 数据深度测量单位 /0 | 获取数据深度测量单位 | 无 |
| GetEDTN() | string 成功 / 失败 数据集版次 /"" | 获取数据集版次 | 无 |
| GetEXPP() | int 成功 / 失败 交换目的类型 /0 | 获取数据交换目的 | 无 |
| GetHDAT() | int 成功 / 失败 数据水平基准面 /0 | 获取数据水平基准面 | 无 |
| GetHUNI() | int 成功 / 失败 数据高度测量单位 /0 | 获取数据高度测量单位 | 无 |
| GetINTU() | ChartUsageType 成功 / 失败 预期用途 | 获取数据预期用途 | 无 |
| GetISDT() | string 成功 / 失败 发表日期 /"" | 获取数据发表日期 | 无 |
| GetNALL() | ChartVocabularyLevelType 成功 / 失败 数据 NATE 词汇级 | 获取数据 NATE 词汇级 | 无 |
| GetNOCN() | ulong 成功 / 失败 数据集连接节点数 /0 | 获取数据集连接节点数 | 无 |
| GetNOCR() | ulong 成功 / 失败 数据制图记录数 /0 | 获取数据制图记录数 | 无 |
| GetNOED() | ulong 成功 / 失败 数据集边数 /0 | 获取数据集边数 | 无 |
| GetNOFA() | ulong 成功 / 失败 数据集面数 /0 | 获取数据集面数 | 无 |
| GetNOGR() | ulong 成功 / 失败 数据制图记录数 /0 | 获取数据地理记录数 | 无 |
| GetNOIN() | ulong 成功 / 失败 数据集孤立节点数 /0 | 获取数据集孤立节点数 | 无 |
| GetNOLR() | ulong 成功 / 失败 数据集合记录数 /0 | 获取数据集合记录数 | 无 |
| GetNOMR() | ulong 成功 / 失败 数据元记录数 /0 | 获取数据元记录数 | 无 |
| GetPRED() | string 成功 / 失败 产品规范版次 /"" | 获取数据产品规范版次 | 无 |
| GetPROF() | int 成功 / 失败 应用简单标识 /0 | 获取数据应用简单标识 | 无 |
| GetPRSP() | int 成功 / 失败 产品规范 /0 | 获取数据产品规范 | 无 |
| GetPSDN() | string 成功 / 失败 产品规范说明 /"" | 获取数据产品规范说明 | 无 |
| GetPUNI() | int 成功 / 失败 数据坐标测量单位 /0 | 获取数据坐标测量单位 | 无 |
| GetRange() | Rect 成功 / 失败 数据范围 /null | 获取数据范围 | 无 |
| GetSDAT() | int 成功 / 失败 数据深度基准面 /0 | 获取数据深度基准面 | 无 |
| GetSOMF() | ulong 成功 / 失败 数据 3-D( 水深 ) 化乘数因子 /0 | 获取数据 3-D( 水深 ) 化乘数因子 | 无 |
| GetSRS() | SRefData 成功 / 失败 投影参考系对象 /null | 获取数据投影 | 无 |
| GetSTED() | string 成功 / 失败 S-57 版次 /"" | 获取数据 S-57 版次 | 无 |
| GetUADT() | string 成功 / 失败 修订应用日期 /"" | 获取数据修订应用日期 | 无 |
| GetUPDN() | string 成功 / 失败 修订次数 /"" | 获取数据修订次数 | 无 |
| GetVDAT() | int 成功 / 失败 数据垂直基准面 /0 | 获取数据垂直基准面 | 无 |
| SetAALL( ChartVocabularyLevelType lexicalType ) | bool 成功 / 失败 true/false | 设置数据 ATTF 词汇级 | lexicalType: 数据 ATTF 词汇级 |
| SetAGEN(int lAgen) | bool 成功 / 失败 true/false | 设置数据生产责任机构 | lAgen: 生产责任机构 |
| SetCOMF(ulong llComf) | bool 成功 / 失败 true/false | 设置数据坐标乘数因子 | llComf: 数据坐标乘数因子 |
| SetCOUN(int lCoun) | bool 成功 / 失败 true/false | 设置数据坐标单位 | lCoun: 数据坐标单位 |
| SetCSCL(ulong llCscl) | bool 成功 / 失败 true/false | 设置数据编辑比例尺 | llCscl: 数据编辑比例尺 |
| SetDescription( string szDescribtion ) | bool 成功 / 失败 true/false | 设置数据描述 | szDescribtion |
| SetDSIDCOMT(string szComt) | bool 成功 / 失败 true/false | 设置数据 DSID 注释 | szComt: DSID 注释 |
| SetDSNM(string szDsnm) | bool 成功 / 失败 true/false | 设置数据集名称 | szDsnm: 数据集名称 |
| SetDSPMCOMT( string szComt ) | bool 成功 / 失败 true/false | 设置数据 DSPM 注释 | szComt: 数据 DSPM 注释 |
| SetDSTR(int lDstr) | bool 成功 / 失败 true/false | 设置数据结构 | lDstr: 数据结构 |
| SetDUNI(int lDuni) | bool 成功 / 失败 true/false | 设置数据深度测量单位 | lDuni: 数据深度测量单位 |
| SetEDTN(string szEdtn) | bool 成功 / 失败 true/false | 设置数据版次 | szEdtn: 版次信息 |
| SetEXPP(int lExpp) | bool 成功 / 失败 true/false | 设置数据交换目的 | lExpp: 交换目的类型 |
| SetHDAT(int lHdat) | bool 成功 / 失败 true/false | 设置数据水平基准面 | lHdat: 数据水平基准面 |
| SetHUNI(int lHuni) | bool 成功 / 失败 true/false | 设置数据高度测量单位 | lHuni ：数据高度测量单位 |
| SetINTU( ChartUsageType usageType ) | bool 成功 / 失败 true/false | 设置数据预期用途 | usageType: 预期类型 |
| SetISDT(string szIsdt) | bool 成功 / 失败 true/false | 设置数据发表日期 | szIsdt: 发表日期 |
| SetNALL( ChartVocabularyLevelType lexicalType ) | bool 成功 / 失败 true/false | 设置数据 NATE 词汇级 | lexicalType: 数据 NATE 词汇级 |
| SetNOCN(ulong llNocn) | bool 成功 / 失败 true/false | 设置数据集连接节点数 | llNocn: 数据集连接节点数 |
| SetNOCR(ulong llNocr) | bool 成功 / 失败 true/false | 设置数据制图记录数 | llNocr: 制图记录数 |
| SetNOED(ulong llNoed) | bool 成功 / 失败 true/false | 设置数据集边数 | llNoed: 数据集边数 |
| SetNOFA(ulong llNofa) | bool 成功 / 失败 true/false | 设置数据集面数 | llNofa: 数据集面数 |
| SetNOGR(ulong llNogr) | bool 成功 / 失败 true/false | 设置数据地理记录数 | llNogr: 地理记录数 |
| SetNOIN(ulong llNoin) | bool 成功 / 失败 true/false | 设置数据集孤立节点数 | llNoin: 数据集孤立节点数 |
| SetNOLR(ulong llNolr) | bool 成功 / 失败 true/false | 设置数据集合记录数 | llNolr: 集合记录数 |
| SetNOMR(ulong llNomr) | bool 成功 / 失败 true/false | 设置数据元记录数 | llNomr: 数据元记录数 |
| SetPRED(string szPred) | bool 成功 / 失败 true/false | 设置数据产品规范版次 | szPred: 产品规范版次 |
| SetPROF(int lProf) | bool 成功 / 失败 true/false | 设置数据应用简单标识 | lProf: 应用简单标识 |
| SetPRSP(int lPrsp) | bool 成功 / 失败 true/false | 设置数据产品规范 | lPrsp: 产品规范 |
| SetPSDN(string szPsdn) | bool 成功 / 失败 true/false | 设置数据产品规范说明 | szPsdn: 产品规范说明 |
| SetPUNI(int lPuni) | bool 成功 / 失败 true/false | 设置数据坐标测量单位 | lPuni: 数据坐标测量单位 |
| SetRange( Rect range) | bool 成功 / 失败 true/false | 设置数据范围 | range: 范围 |
| SetSDAT(int lSdat) | bool 成功 / 失败 true/false | 设置数据深度基准面 | lSdat: 数据深度基准面 |
| SetSOMF(ulong llSomf) | bool 成功 / 失败 true/false | 设置数据 3-D( 水深 ) 化乘数因子 | llSomf: 数据 3-D( 水深 ) 化乘数因子 |
| SetSRS( SRefData srs) | bool 成功 / 失败 true/false | 设置数据投影 | srs: 投影参考系对象 |
| SetSTED(string szSted) | bool 成功 / 失败 true/false | 设置数据 S-57 版次 | szSted: S-57 版次 |
| SetUADT(string szUadt) | bool 成功 / 失败 true/false | 设置数据修订应用日期 | szUadt: 数据修订应用日期 |
| SetUPDN(string szUpdn) | bool 成功 / 失败 true/false | 设置数据修订次数 | szUpdn: 修订次数 |
| SetVDAT(int lVdat) | bool 成功 / 失败 true/false | 设置数据垂直基准面 | lVdat: 数据垂直基准面 |
| ToXML() | string 成功 / 失败 XML 字符串 /"" | 序列化为 XML 字符串 | 无 |

## S57ModelItemInfo类

- Kind: `class`
- API name: `S57ModelItemInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-S57ModelItemInfo%E7%B1%BB.htm
- Content checksum: `492fe51a18ebcd65a6bcbad4fd42e9f2ed8e5bb81840a7f6136e3b2be776d888`

## S57ModelItemInfo 类

S57 元数据管理模型信息

构造函数： public S57ModelItemInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Acronym | string | 可读写，物标名简称 |
| Code | uint | 可读写，物标代码 |
| DataType | S57DatasetType | 可读写，物标要素数据集类型 |
| Description | string | 可读写，描述信息 |
| FclsName | string | 可读写，简单要素类 / 对象类名 |
| ObjGeomType | S57ObjectGeomType | 可读写，物标要素数据集几何类型 |
| XclsID | uint | 可读写，简单要素类 / 对象类 ID |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## S57RelateSeq类

- Kind: `class`
- API name: `S57RelateSeq`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-S57RelateSeq%E7%B1%BB.htm
- Content checksum: `3e59d29ed16f388958c43571f8ddd5fed932968712f9fc582714b990fd1450d8`

## S57RelateSeq 类

海图数据关联的序列信息

构造函数： public S57RelateSeq();

### 字段

| 字段 | 类型 | 描述 |
| --- | --- | --- |
| FIDNSeqName | string | 序列名 |
| FIDS | int | 物标记录唯一标识区分码 |

## S57SequenceItem类

- Kind: `class`
- API name: `S57SequenceItem`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-S57SequenceItem%E7%B1%BB.htm
- Content checksum: `76224ab25cb18399e532c4f10753b4bb51c6941961e3f0d1c0b1928910f97454`

## S57SequenceItem 类

S-57 序列 ID 获取器

构造函数： public S57SequenceItem();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetFreeSeqID( int num, out ulong[] SeqIds ) | int | 取下一个可用的序列 ID | num ：数目 SeqIds ：【输出】可用的序列 ID |
| GetFreeSeqID( ref ulong SeqId ) | int | 取下一个可用的序列 ID | SeqId ：【输出】可用的序列 ID |

## S57Sequences类

- Kind: `class`
- API name: `S57Sequences`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-S57Sequences%E7%B1%BB.htm
- Content checksum: `122d48e939f95a965e44b3aa9e6543f51fab401be1e9430b1c484b81c4115a86`

## S57Sequences 类

S-57 序列管理器

构造函数： public S57Sequences();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddS57Seq( S57Seq Seq) | int 成功 / 失败 1/0 | 添加 ( 新建 ) 一个序列 ( 物理上 ) | Seq: 序列信息 |
| CreateSequenceItem( string SeqName ) | S57SequenceItem 成功 / 失败 序列 ID 获取器对象 /null | 创建一个序列 ID 获取器对象 | SeqName: 序列名 |
| DelS57Seq(string SeqName) | int 成功 / 失败 1/0 | 删除一个序列 ( 物理上 ) | SeqName: 序列名称 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetS57Seq( string SeqName, ref S57Seq Seq ) | int 成功 / 失败 1/0 | 获取一个序列信息 | SeqName: 序列名称 Seq: 返回的序列信息 |
| GetS57Seqs( out S57Seq [] SeqArray ) | int 成功 / 失败 1/0 | 重载，获取所有已创建的序列信息 | SeqArray: 序列信息列表 |
| GetS57Seqs( S57SeqType SeqType, out S57Seq [] SeqArray ) | int 成功 / 失败 1/0 | 重载，获取指定类型的所有已创建的序列信息 | SeqType: 序列类型 SeqArray: 序列信息列表 |
| Init( DataBase db) | int 成功 / 失败 1/0 | 初始化使用环境 ( 只有初始化成功后续才能调用成功 ) | db: 传入 GDB 对象 |

## S57Seq类

- Kind: `class`
- API name: `S57Seq`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-S57Seq%E7%B1%BB.htm
- Content checksum: `a376aba47ab56230e4ccda4a73fc303b02c9803cb04c894b393b83d33d47ab48`

## S57Seq 类

海图数据关联的序列信息

构造函数： public S57Seq();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Ext | string | 可读写，扩展信息 |
| Increment | uint | 可读写，序列递增值 |
| MaxValue | ulong | 可读写，序列终止值 |
| MinValue | ulong | 可读写，序列起始值 |
| SeqName | string | 可读写，序列名 ( 唯一 ) |
| SeqType | S57SeqType | 可读写，序列类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SecurityMng类

- Kind: `class`
- API name: `SecurityMng`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-SecurityMng%E7%B1%BB.htm
- Content checksum: `9aad2b6165c67c9ebdede34e0f6a32e4b9a8ab9cf4e9b66a1232f116f9d57ebe`

## SecurityMng 类

安全管理对象

构造函数： public SecurityMng(DataBase gdb);

| 参数 | 描述 |
| --- | --- |
| gdb | 地理数据库对象 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AllRole | List<int> | 只读，全部角色 ID 列表 |
| AllUser | List<int> | 只读，全部用户 ID 列表 |
| RoleNum | int | 只读，角色个数 |
| UserNum | int | 只读，用户个数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AlterRoleDes ( int roleID, string description ) | bool 成功 / 失败 true/false | 更改角色描述 | roleID ：角色 ID description ：描述 |
| AlterUserCanChPwdFlag ( int userID, bool flag ) | bool 成功 / 失败 true/false | 更改用户密码可设标志 | userID ：用户 ID flag ：标志： true- 可设置； false-- 不可设置 |
| AlterUserDes ( int userID, string userDes ) | bool 成功 / 失败 true/false | 更改用户描述 | userID ：用户 ID userDes ：用户描述 |
| AlterUserForbidFlag( int userID, bool flag ) | bool 成功 / 失败 true/false | 更改禁止标志 | userID ：用户 ID flag ：标志： true- 禁止； false-- 不禁止 |
| AlterUserName( int userID, string userName ) | bool 成功 / 失败 true/false | 更改用户名 | userID ：用户 ID userName ：用户名 |
| AlterUserPswd( int userID, string pswd ) | bool 成功 / 失败 true/false | 更改用户密码 | userID ：用户 ID pswd ：用户密码 |
| CreateRole ( string roleName, string description ) | int 成功返回创建的角色 ID ，失败返回小于等于 0 | 创建角色 | roleName ：角色名称 description ：描述 |
| CreateUser ( string name, string password, string userDes, bool isForbidden, bool canChangePswd ) | int 成功返回用户 ID , 失败返回小于等于 0 | 创建用户 | name ：用户名 password ：密码 userDes ：描述 isForbidden ：是否被禁止 canChangePswd ：是否可以修改密码 |
| DenyRolePriv ( int roleID, uint priv, int objID, bool setOrClean ) | bool 成功 / 失败 true/false | 拒绝角色权限 | roleID ：角色 ID priv ：权限 objID ：对象 ID setOrClean ：设置是否清除 |
| DenyUserPriv( int userID, uint priv, int objID, bool setOrClean ) | bool 成功 / 失败 true/false | 拒绝用户权限 | userID ：用户 ID priv ：权限 objID ：对象 ID setOrClean ：设置是否清除 |
| DropRole( int roleID ) | bool 成功 / 失败 true/false | 根据角色 ID 删除角色 | roleID ：角色 ID |
| DropRole( string roleName ) | bool 成功 / 失败 true/false | 通过角色名称删除角色 | roleName ：用户名称 |
| DropUser( int userID ) | bool 成功 / 失败 true/false | 通过用户 ID 删除用户 | userID ：用户 ID |
| DropUser( string userName ) | bool 成功 / 失败 true/false | 通过用户名称删除用户 | userName ：用户名 |
| GetObjIDsofRole( int roleID ) | List<int> 成功返回角色所作用的对象列表 | 获取角色所作用的对象列表 | roleID ：角色 ID 示例参见此类的 GetRoleInfo 方法。 |
| GetObjIDsofUser( int userID ) | List<int> 成功返回用户有操作权限的对象列表 | 获取用户有操作权限的对象列表 | userID ：用户 ID 示例参见此类的 GetRoleInfo 方法。 |
| GetRoleActRoles( int roleID ) | List<int> 成功返回用户所扮演的角色列表 | 获取用户所扮演的角色 | roleID ：角色 ID 示例参见此类的 GetRoleInfo 方法。 |
| GetRoleDes( int roleID ) | String 成功返回角色描述信息 | 获取角色描述信息 | roleID ：角色 ID 示例参见此类的 GetRoleInfo 方法。 |
| GetRoleID( string roleName ) | int 成功返回角色 ID | 根据角色名称获取角色 ID | roleName ：角色名 示例参见此类的 GetRoleInfo 方法。 |
| GetRoleInfo ( int roleID, out RoleInfo roleInfo ) | bool 成功 / 失败 true/false | 获取角色信息 | roleID ：角色 ID roleInfo ：角色信息 |
| GetRoleName( int roleID ) | String 成功返回角色名称 | 根据角色 ID 获取角色名称 | roleID ：角色 ID |
| GetRolePrivs ( int roleID, int objID, out uint givPrivs, out uint denyPriv ) | bool 成功 / 失败 true/false | 获取角色在某一对象上的所有的权限 | roleID ：角色 ID objID ：对象 ID givPrivs ：被赋予的权限 denyPriv ：被签出的权限 |
| GetUserActRoles( int userID ) | List<int> 成功返回用户所扮演的角色列表 | 获取用户所扮演的角色 | userID ：用户 ID 示例参见此类的 GetUserInfo 方法。 |
| GetUserCanChPwdFlag( int userID ) | bool 可更改 / 不能更改 true/false | 获取密码可更改标志 | userID ：用户 ID |
| GetUserDes( int userID ) | String 成功返回用户描述 | 获取用户描述 | userID ：用户 ID 示例参见此类的 GetUserInfo 方法。 |
| GetUserForbidFlag( int userID ) | bool 禁止 / 不禁止 true/false | 获得用户禁止标志 | userID ：用户 ID |
| GetUserID( string userName ) | int 成功返回用户 ID ，失败返回小于等于 0 | 获取用户 ID | userName ：用户名 示例参见此类的 GetUserInfo 方法。 |
| GetUserInfo ( int userID, out UserInfo userInfo ) | bool 成功 true/ 失败 false | 通过用户 ID 获取用户信息 | userID ：用户 ID userInfo ：【 out 】用户信息 |
| GetUsername( int userID ) | String 成功返回用户名称 | 获取用户名称 | userID ：用户 ID |
| GetUserPrivs( int userID, int objID, out uint givPrivs, out uint denyPriv ) | bool 成功 / 失败 true/false | 获取用户在某一对象上的所有权限 | userID ：用户 ID objID ：对象 ID givPrivs ：被赋予的权限 denyPriv ：被签出的权限 示例参见此类的 GetUserInfo 方法。 |
| GrantPrivToRole ( int roleID, uint priv, int objID ) | bool 成功 / 失败 true/false | 授予角色权限 | roleID ：角色 ID priv ：权限 objID ：对象 ID |
| GrantPrivToUser( int userID, uint priv, int objID ) | bool 成功 / 失败 true/false | 授予用户权限 | userID ：用户 ID priv ：权限 objID ：对象 ID 步骤： 1 、获取用户 ID 、作用对象 ID ，通过方法 GetUserID 、 GetObjIDSofUser 获取； 2 、设置 priv 权限，调用该方法设置。使用方法类似于 GrantPrivToRole 。 |
| GrantRoleToRole( int userID, int roleID ) | bool 成功 / 失败 true/false | 授予角色角色 | userID ：用户 ID roleID ：角色 ID |
| GrantRoleToUser( int userID, int roleID ) | bool 成功 / 失败 true/false | 授予用户角色 | userID ：用户 ID roleID ：角色 ID 示例参见此类的 CreateUser 方法。 |
| RevokePrivFromRole( int roleID, uint priv, int objID ) | bool 成功 / 失败 true/false | 撤消角色权限 | roleID ：角色 ID priv ：权限 objID ：对象 ID 步骤： 1 、获取角色 ID 、作用对象 ID ，通过方法 GetRoleID 、 GetObjIDSofRole ； 2 、设置 priv 权限，调用该方法撤销权限。使用方法类似于 GrantRoleToUser 。 |
| RevokePrivFromUser( int userID, uint priv, int objID ) | bool 成功 / 失败 true/false | 撤消用户权限 | userID ：用户 ID priv ：权限 objID ：对象 ID 步骤： 1 、获取用户 ID 、作用对象 ID ，通过方法 GetUserID 、 GetObjIDSofUser ； 2 、设置 priv 权限，调用该方法撤销权限，使用方法类似于 GrantPrivToRole 示例。 |
| RevokeRoleFromRole( int userID, int roleID ) | bool 成功 / 失败 true/false | 撤销角色 | userID ：用户 ID roleID ：角色 ID 步骤： 1 、获取用户 ID 、角色 ID ，通过方法 GetUserID 、 GetRoleID ； 2 、调用该方法撤销用户权限，使用方法类似于 GrantRoleToUser 。 |
| RevokeRoleFromUser( int userID, int roleID ) | bool 成功 / 失败 true/false | 撤销用户角色 | userID ：用户 ID roleID ：角色 ID 步骤： 1 、获取用户 ID 、角色 ID ，通过方法 GetUserID 、 GetRoleID 获取； 2 、调用该方法撤销用户权限，使用方法类似于 GrantRoleToUser 。 |

### 示例

#### AlterRoleDes 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MySQL" , "MPDBMAST" , "sa" ); DataBase gdb = srv.OpenGDB( "mpdbmast" ); // 获取安全管理对象 SecurityMng target = gdb.SecurityMng; // 更新角色描述信息 int roleID = 2; string des = " 修改后的描述信息 " ; bool actual = target.AlterRoleDes(roleID, des); // 关闭数据库 gdb.Close(); srv.DisConnect(); |

#### AlterUserCanChPwdFlag 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MapGISLocal" , "" , "" ); DataBase gdb = srv.OpenGDB( " 示例数据 " ); // 获取安全管理对象 SecurityMng target = gdb.SecurityMng; // 设置标志 int userID = 1; bool flag = true ; bool actual = target.AlterUserCanChPwdFlag(userID, flag); // 关闭数据库 gdb.Close(); srv.DisConnect(); |

#### AlterUserDes 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MapGISLocal" , "" , "" ); DataBase gdb = srv.OpenGDB( " 示例数据 " ); // 获取安全管理对象 SecurityMng target = gdb.SecurityMng; // 设置信息 int userID = 0; // 用户 ID string userDes = " 自定义用户描述信息 " ; // 用户描述信息 bool actual = target.AlterUserDes(userID, userDes); // 关闭数据库 gdb.Close(); srv.DisConnect(); |

#### CreateRole 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 Server Svr = null ; DataBase gdb = null ; SecurityMng _SecurityMng = null ; // 变量初始化 Svr = new Server(); // 连接数据源 Svr.Connect( "MapGISLocal" , "" , "" ); // 打开数据库 gdb = Svr.OpenGDB( " 示例数据 " ); // 获取 gdb 数据库中的安全管理信息 _SecurityMng = new SecurityMng(gdb); // 创建一个新的角色 int rtn = _SecurityMng.CreateRole( " 管理员 " , " 测试角色 " ); if (rtn > 0) { MessageBox.Show( " 角色创建成功 " ); } else { MessageBox.Show( " 角色创建失败 " ); } gdb.Close(); Svr.DisConnect(); |

#### CreateUser 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 Server Svr = null ; DataBase gdb = null ; SecurityMng _SecurityMng = null ; RoleInfo _RoleInfo = null ; // 变量初始化 Svr = new Server(); _RoleInfo = new RoleInfo(); // 连接数据源 Svr.Connect( "MapGISLocal" , "" , "" ); // 打开数据库 gdb = Svr.OpenGDB( " 示例数据 " ); // 获取 gdb 数据库中的安全管理信息 _SecurityMng = new SecurityMng(gdb); // 通过角色名称获取 ID int UserID = _SecurityMng.CreateUser( "admin" , "123" , " 拥有全部权限 " , false , true ); if (UserID > 0) { // 获取角色名为 “ 管理员的 ” 的 ID int roleID=_SecurityMng.GetRoleID( " 管理员 " ); // 将角色赋给用户 “admin” bool rtn=_SecurityMng.GrantRoleToUser(UserID,roleID); MessageBox.Show( " 用户创建成功 ,ID 为 " +UserID); } else { MessageBox.Show( " 用户创建失败 " ); } gdb.Close(); Svr.DisConnect(); |

#### DenyRolePriv 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 连接数据源 , 打开数据库 Server srv = new Server(); bool flag = srv.Connect( "MySQL" , "MPDBMAST" , "sa" ); DataBase gdb = srv.OpenGDB( "mpdbmast" ); // 获取 GDB 中的安全管理对象 SecurityMng target = gdb.SecurityMng; // 设置信息 int roleID = 1; uint priv = 0; int objID = 1; bool setOrClean = false ; bool actual = target.DenyRolePriv(roleID, priv, objID, setOrClean); // 关闭数据库 gdb.Close(); srv.DisConnect(); |

#### GetRoleInfo 方法示例

获取角色信息，通过 RoleInfo 类获取角色信息，具体属性说明参见 RoleInfo 类

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 Server Svr = null ; DataBase gdb = null ; SecurityMng _SecurityMng = null ; RoleInfo _RoleInfo = null ; // 变量初始化 Svr = new Server(); _RoleInfo = new RoleInfo(); // 连接数据源 Svr.Connect( "MapGISLocal" , "" , "" ); // 打开数据库 gdb = Svr.OpenGDB( " 示例数据 " ); // 获取 gdb 数据库中的安全管理信息 _SecurityMng = new SecurityMng(gdb); // 通过角色名称获取 ID int roleID = _SecurityMng.GetRoleID( " 管理员 " ); // 根据 ID 进行其他操作 bool rtn = _SecurityMng.GetRoleInfo(roleID, out _RoleInfo); // 通过角色 ID 获取角色的相关信息，描述信息 string des=_SecurityMng.GetRoleDes(roleID); // 获取扮演的角色列表 List< int > ActroleIDs = _SecurityMng.GetRoleActRoles(roleID); // 获取管理的对象列表 List< int > ObjIDs = _SecurityMng.GetObjIDsofRole(roleID); //…… if (rtn) { MessageBox.Show( " 描述信息 " + des); } else { MessageBox.Show( " 获取失败 " ); } gdb.Close(); Svr.DisConnect(); |

#### GetRolePrivs 方法示例

获取相关信息步骤：

1 、通过 GetRoleID 方法获取角色 ID ；

2 、通过方法 GetObjIDsofRole 作用的对象 ID 列表；

3 、根据角色 ID 和对象 ID 得到相关信息。

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 Server Svr = null ; DataBase gdb = null ; SecurityMng _SecurityMng = null ; uint givPriv,denyPriv; // 变量初始化 Svr = new Server(); // 连接数据源 Svr.Connect( "MapGISLocal" , "" , "" ); // 打开数据库 gdb = Svr.OpenGDB( " 示例数据 " ); // 获取 gdb 数据库中的安全管理信息 _SecurityMng = new SecurityMng(gdb); // 通过角色名称获取 ID int RoleID = _SecurityMng.GetRoleID( " 管理员 " ); // 取角色作用的对象列表 List< int > ObjIDs = _SecurityMng.GetObjIDsofRole(RoleID); // 根据 ID 进行其他操作 bool rtn= false ; if (ObjIDs.Count > 0) { rtn= _SecurityMng.GetRolePrivs(RoleID, ObjIDs[0], out givPriv, out denyPriv); } if (rtn) { MessageBox.Show( " 获取了所有权限 " ); } else { MessageBox.Show( " 获取失败 " ); } gdb.Close(); Svr.DisConnect(); |

#### GetUserInfo 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 Server Svr = null ; DataBase gdb = null ; SecurityMng _SecurityMng = null ; UserInfo _UserInfo = null ; uint givPriv,denyPriv; // 变量初始化 Svr = new Server(); _UserInfo = new UserInfo(); // 连接数据源 Svr.Connect( "MapGISLocal" , "" , "" ); // 打开数据库 gdb = Svr.OpenGDB( " 示例数据 " ); // 获取 gdb 数据库中的安全管理信息 _SecurityMng = new SecurityMng(gdb); // 通过用户名称获取 ID int UserID = _SecurityMng.GetUserID( "admin" ); // 根据 ID 进行其他操作 bool rtn = _SecurityMng.GetUserInfo(UserID, out _UserInfo); // 通过角色 ID 获取角色的相关信息，描述信息 string des = _SecurityMng.GetUserDes(UserID); // 获取扮演的角色列表 List< int > ActroleIDs = _SecurityMng.GetUserActRoles(UserID); // 获取管理的对象列表 List< int > ObjIDs = _SecurityMng.GetObjIDsofUser(UserID); // 通过用户 ID 和对象 ID 获取权限 if (ObjIDs.Count > 0) { rtn = _SecurityMng.GetUserPrivs(UserID, ObjIDs[0], out givPriv, out denyPriv); } gdb.Close(); Svr.DisConnect(); |

#### GrantPrivToRole 方法示例

步骤：

1 、获取角色 ID 、作用对象 ID ，通过方法 GetRoleID 、 GetObjIDSofRole 获取；

2 、设置 priv 权限，调用该方法设置。

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 Server Svr = null ; DataBase gdb = null ; SecurityMng _SecurityMng = null ; // 变量初始化 Svr = new Server(); // 连接数据源 Svr.Connect( "MapGISLocal" , "" , "" ); // 打开数据库 gdb = Svr.OpenGDB( "world" ); // 获取 gdb 数据库中的安全管理信息 _SecurityMng = new SecurityMng(gdb); // 通过角色名称获取 ID int RoleID = _SecurityMng.GetRoleID( " 管理员 " ); // 取角色作用的对象列表 List< int > ObjIDs = _SecurityMng.GetObjIDsofRole(RoleID); // 根据 ID 进行其他操作 bool rtn = false ; if (ObjIDs.Count > 0) { // 授予对象角色权限 uint givPriv = 1; rtn = _SecurityMng.GrantPrivToRole(RoleID, givPriv, ObjIDs[0]); } if (rtn) { MessageBox.Show( " 授予成功 " ); } else { MessageBox.Show( " 授予失败 " ); } gdb.Close(); Svr.DisConnect(); |

## SelectToClsOption类

- Kind: `class`
- API name: `SelectToClsOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-SelectToClsOption%E7%B1%BB.htm
- Content checksum: `6623beeaf37ec9f23d2229fb9d07034ea479fa39d8d5ed0813046d785001a06e`

## SelectToClsOption 类

查询选项类

构造函数： public SelectToClsOption();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | void | 销毁对象 | 无 |
| GetOption( out int[] selvalarr ) | SelToClsType [] 成功返回的各个类型对应的值 | 获取查询选项 | selvalarr ：查询值 |
| SetOption( SelToClsType seltype, int selval ) | int 设置成功返回大于 0 ，失败返回小于等于 0 | 设置查询选项 | seltype ：查询类型 selval ：查询值 |

## Server类

- Kind: `class`
- API name: `Server`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-Server%E7%B1%BB.htm
- Content checksum: `c90bcb19622b02fe08c485054995d3e675247d501e43d5ab53cbebd7a53606ff`

## Server 类

地理数据源

构造函数： public Server();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CanAttachTableSpaces | List<string> | 只读，可附加的地理数据库名称集合，和 DBNames 的区别是此函数返回的都是有 MapGIS 数据字典表的表空间。 |
| ConnectType | ConnectType | 只读，获取数据源连接类型 |
| Count | int | 只读，返回当前数据源包含数据库的个数 |
| DBNames | List<string> | 只读，返回当前数据源还未安装地理数据库的数据库名称列表 |
| DefaultDataPath | List<string> | 只读，数据库文件存放的默认路径 |
| GDBIDs | List<int> | 只读，返回当前数据源包含数据库的 ID 列表 // 定义数据源 Server svr = null; svr = new Server(); // 连接数据源 svr.Connect("MapGISLocal", "", ""); // 定义数据库列表 List<int> dbIDs = new List<int>(); // 获取数据库列表 dbIDs = svr.GDBIDs; for (int i = 0; i < dbIDs.Count; i++) { int id = dbIDs[i]; // 根据 ID 取数据库名 string name = svr.GetDBName(id); MessageBox.Show(" 数据库 ID 是： " + id.ToString() + "\t" + " 数据库的名字是： " + name); } // 断开连接 svr.DisConnect(); |
| HasConnect | bool | 只读，数据源是否已连接 |
| LogIn | string[] | 只读，获取登录用户名和密码 , 返回一个长度为 2 的数组 // 获取登录信息的第二种方式 Server svr = null; // 地理数据库服务器 svr = new Server(); bool rtn = svr.Connect("Mapgislocal", "", ""); if (rtn) { string[] info = svr.LogIn; MessageBox.Show(" 用户名： " + info[0] + "\r\n 密码： " + info[1]); } |
| SvrName | string | 只读，获取数据源名称 |
| URL | string | 只读，返回数据源 URL |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AppendLogInfo ( string svc, string user, string pswd ) | bool 成功 / 失败 true/false | 添加服务器登录信息 | svc ：数据源服务名称 user ：用户名 pswd ：密码 |
| AttachGDB ( string name, string datafile, string logfile ) | int 成功返回大于等于 1 ，失败返回小于等于 0 | 附加地理数据库 | name ：数据库名 datafile ：数据文件存放路径 logfile ：日志文件存放路径 |
| AttachGDB( string name, string datafile, string logfile, string key ) | Int32 成功 / 失败 1/ 小于等于 0 （错误码） | 附加地理数据库 | name: 数据库名 datafile: 数据文件存放路径 logfile: 日志文件存放路径 key: 数据库秘钥。不为空则意味着该数据库是加密数据库，且秘钥为 key 。 |
| AttachGDB( string name, string datafile, string logfile, bool flag ) | int 成功返回大于等于 1 ，失败返回小于等于 0 | 附加地理数据库 | name ：数据库名 datafile ：数据文件存放路径 logfile ：日志文件存放路径 flag ：是否需要强制数据 HDF 文件的 GUID |
| CheckKey( string name, string key ) | bool 正确 / 不正确 true/false | 检查数据库秘钥是否正确 | name: 数据库名 key: 数据库秘钥 |
| Connect ( string svc, string user, string pswd ) | bool 成功 / 失败 true/false | 登录数据源服务方式之一：连接数据源 | svc ：数据源名 user ：用户名 pswd ：密码 |
| CreateGDB ( GDBCreateParam param, LogEventReceiver logEvtRcvr ) | int 成功返回大于等于 1 ，失败返回小于等于 0 | 创建地理数据库 | param ：地理数据库创建信息 logEvtRcvr ：日志触发事件 |
| Decrypt( string name, string key ) | Int32 成功 / 失败 1/ 小于等于 0 （错误码） | 解密加密数据库 | name: 数据库名 key: 数据库秘钥 |
| DeleteGDB( string name, LogEventReceiver logEvtRcvr ) | bool 成功 / 失败 true/false | 删除地理数据库，并将存放在硬盘中的地理数据库文件一并删除。 | name ：数据库名 logEvtRcvr ：日志事件处理器 |
| DeleteGDB( int dbID, LogEventReceiver logEvtRcvr ) | bool 成功 / 失败 true/false | 删除地理数据库 | dbID ：地理数据库 ID logEvtRcvr ：日志事件处理器 |
| DeleteGDB ( string name ) | bool 成功 / 失败 true/false | 根据地理数据库名称，删除地理数据库 | name ：数据库名 |
| DeleteGDB ( int dbID ) | bool 成功 / 失败 true/false | 根据数据库 ID 号，删除地理数据库 | dbID ：地理数据库 ID |
| DeleteLogInfo( string svc, string user ) | bool 成功 / 失败 true/false | 删除服务器登录信息 | svc ：服务名 user ：用户名 |
| DetachGDB ( string name ) | bool 成功 / 失败 true/false | 根据数据库名称，注销数据库。但不会删除在存放路径下的数据库文件。 | name ：数据库名 |
| DetachGDB( int dbid ) | bool 成功 / 失败 true/false | 根据数据库 ID ，注销数据库。但不会删除在存放路径下的数据库文件。 | dbid ：地理数据库 ID |
| DisConnect () | bool 成功 / 失败 true/false | 断开数据源连接 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Encrypt( string name, string key ) | Int32 成功 / 失败 1/ 小于等于 0 （错误码） | 加密非加密数据库 | name: 数据库名 key: 数据库秘钥 |
| GetDataFiles( string dbName ) | List<String> 成功返回数据库名称列表，失败返回空 | 获取数据库对应的数据文件列表 | dbName ：数据库名称 |
| GetDBGuid ( int dbid ) | Guid 成功返回地理数据库 GUID | 根据数据库 ID 获取数据库 GUID | dbid ：数据库 ID |
| GetDBID ( string name ) | int 成功返回地理数据库 ID | 根据数据库名取数据库 ID | name ：数据库名 |
| GetDBName ( Guid guid ) | string 成功返回地理数据库名 | 根据数据库 GUID 取数据库名 | guid ：数据库 GUID |
| GetDBName ( int dbid ) | string 成功返回地理数据库名 | 根据数据库 ID 取数据库名 | dbid ：数据库 ID |
| GetGDBSysInfo( string dbName ) | GDBSysInfo 成功返回存储地理数据库详细信息 | 获取地理数据库的详细信息 | dbName ：地理数据库的名称 |
| GetGDBSysInfo( int dbID ) | GDBSysInfo 成功返回存储地理数据库详细信息 | 获取地理数据库的详细信息 | dbID ：地理数据库的 ID 号 |
| GetInvalidChars( InvalidCharType chkType ) | char[] 非法字符集合或者空 | 获取该数据源下的非法字符集合 说明 1. 目前只支持本地数据源， Oracle 数据源， SQL Server 数据源和达梦数据源 在其它数据源情况下，按照本地数据源处理 2.DataBaseName 表示在数据库名称或者数据库用户名称情况下，获取到不支持的字符集 DataBasePassword 表示在数据库密码情况下，获取到不支持的字符集 XClsName 表示在类名称或者数据集名称情况下，获取到不支持的字符集 | chkType ：非法字符集合类型 |
| GetLimit( MPGDBLimit eLimit ) | long 成功 / 失败 数据源限制长度 /0 | 获取数据源限制长度 | eLimit |
| GetLogInfo ( string svc, out string user, out string pswd ) | bool 成功 / 失败 true/false | 根据数据源名称获取登陆信息 | svc ：数据源服务名称 user ：【 out 】用户名 pswd ：【 out 】密码 |
| HasCapability( MPGDBCapability eCap ) | bool 成功 / 失败 true/false | 检测数据源是否有某些能力 | eCap: 数据源支持的功能 |
| HasEncrypted( string name ) | bool 加密 / 非加密 true/false | 数据库是否已经加密 | name: 数据库名 |
| OpenGDB ( int dbid ) | DataBase 成功返回地理数据库对象 | 重载 根据地理数据 ID ，打开地理数据库 | dbid ：数据库 ID |
| OpenGDB ( string name ) | DataBase 成功返回地理数据库对象 | 重载 打开地理数据库 | name ：数据库名 |
| ReEncrypt( string name, string oldKey, string newKey ) | Int32 成功 / 失败 1/ 小于等于 0 （错误码） | 修改加密数据库的秘钥 | name: 数据库名 oldKey: 数据库原始秘钥 newKey: 数据库新秘钥 |

### 示例

#### AppendLogInfo 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 地理数据库服务器 Server svr = new Server(); bool rtn=Server.AppendLogInfo( "MapGisLocal" , "" , "" ); if (rtn) { MessageBox.Show( " 添加登陆信息成功！ " ); } else { MessageBox.Show( " 添加登陆信息不成功！ " ); } svr.DisConnect(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

3. 说明：该方式对于本地的数据源没有多大意义，主要设计是为了屏蔽网络数据源的弹框

#### AttachGDB 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 地理数据库服务器 Server svr = new Server(); bool rtn = svr.Connect( "MapGisLocal" , "" , "" ); if (rtn) { // 附加数据库名称，地理数据库存放的路径，日志文件存放的路径（可为空） int temp = svr.AttachGDB( " 测试数据库 " , @"D:\MapGIS 10\Sample\ 测试数据库 .HDF" , "" ); if (temp > 0) { MessageBox.Show( " 附加地理数据库成功 !" ); } else { MessageBox.Show( " 附加地理数据库失败 !" ); } } svr.DisConnect(); |

#### Connect 方法示例

数据库服务器登陆方式 1 ：通过连接的方式连接数据源，以连接本地数据源（ MapGISLocal ）为例。

| C# |
| --- |
| using MapGIS.GeoDataBase; Server svr = null ; // 地理数据库服务器 svr = new Server(); // 设置数据源名称，用户名、密码 bool rtn=svr.Connect( "Mapgislocal" , "" , "" ); if (rtn) { MessageBox.Show( " 连接数据源成功！ " ); } else { MessageBox.Show( " 连接数据源不成功！ " ); } |

#### CreateGDB 方法示例

创建地理数据库，存放到本地数据源中。

| C# |
| --- |
| using MapGIS.GeoDataBase; Server svr = null ; // 地理数据库服务器 svr = new Server(); bool rtn = svr.Connect( "Mapgislocal" , "" , "" ); if (rtn) { // 日志事件触发器 LogEventReceiver LogER = new LogEventReceiver(); // 地理数据库创建信息对象 GDBCreateParam createParam = new GDBCreateParam(); // 数据库文件信息对象 DBFileInfo fileInfo = new DBFileInfo(); // 数据库文件信息列表对象 List<DBFileInfo> ListDB = new List<DBFileInfo>(); // 数据库文件扩展信息对象 FileExtendInfo extendInfo = new FileExtendInfo(); // 设置数据库文件扩展信息 *** 这个一定要设置 extendInfo.ExtendMode = FileExtendMode.Size; // 数据增长类型 extendInfo.ExtendSize = 1; // 数据文件增长大小 extendInfo.ExtendUnit = FileExtendUnit.Mbyte; // 文件增长单位 extendInfo.IsExtendable = true ; // 是否实现自增长 extendInfo.MaxFileSize = 0; // 数据库最大容量 // 设置数据库文件信息 fileInfo.ExtendInfo = extendInfo; // 数据库文件扩展信息 fileInfo.FilePath = @"C:\MapGIS 10\Sample\WG.HDF" ; // 数据库路径 fileInfo.InitSize = 20; // 数据库初始大小 // 数据库文件信息列表 ListDB.Add(fileInfo); createParam.GDBName = "WG" ; // 地理数据库的名称 createParam.GDBOwner = "" ; // 用户名称 createParam.OwnerPsw = "" ; // 用户密码 createParam.DataFileInfos = ListDB; // 数据库文件信息列表 createParam.IndexFileInfo = fileInfo; // 数据库文件信息 // 创建数据库 int i = Svr.CreateGDB(createParam, LogER); if (i > 0) { MessageBox.Show( " 创建成功 " ); } else MessageBox.Show( " 创建失败 " ); Svr.DisConnect(); } |

备注

1. 数据库文件扩展信息对象（ FileExtendInfo 类 ）必须设置；

2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### DeleteGDB(String) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 地理数据库服务器 Server svr = new Server(); bool rtn = svr.Connect( "Mapgislocal" , "" , "" ); if (rtn) { // 根据数据库名称，删除地理数据库。 bool isSuccess = svr.DeleteGDB( " 测试数据库 " ); if (isSuccess) { MessageBox.Show( " 删除地理数据库成功 !" ); } else { MessageBox.Show( " 删除地理数据库失败 !" ); } svr.DisConnect (); } |

#### DeleteGDB(Int32) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 地理数据库服务器 Server svr = new Server(); bool rtn = svr.Connect( "Mapgislocal" , "" , "" ); int id= svr.GetDBID( " 测试数据库 " ); if (rtn) { // 根据数据库名称，删除地理数据库。 bool isSuccess = svr.DeleteGDB(id); if (isSuccess) { MessageBox.Show( " 删除地理数据库成功 !" ); } else { MessageBox.Show( " 删除地理数据库失败 !" ); } } |

#### DetachGDB(String) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; Server svr = null ; // 地理数据库服务器 svr = new Server(); bool rtn = svr.Connect( "Mapgislocal" , "" , "" ); if (rtn) { // 根据数据库名称注销数据库 bool isSuccess=svr.DetachGDB( " 测试数据库 " ); if (isSuccess) { MessageBox.Show( " 注销地理数据库成功 !" ); } else { MessageBox.Show( " 注销地理数据库失败 !" ); } } |

#### DisConnect 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 地理数据库服务器 Server svr = new Server(); // 设置数据源名称，用户名、密码（先连接数据源，再断开连接） //svr.Connect("MapGISlocal", "", ""); bool rtn = svr.DisConnect(); { if (rtn) { MessageBox.Show( " 断开数据源成功！ " ); } else { MessageBox.Show( " 断开连接数据源不成功！ " ); } } |

#### GetDBGuid 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 地理数据库服务器 Server svr = new Server(); bool rtn = svr.Connect( "Mapgislocal" , "" , "" ); if (rtn) { int dbID=svr.GetDBID( " 示例数据 " ); Guid guid = svr.GetDBGuid(dbID); } |

#### GetDBID 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 地理数据库服务器 Server svr = new Server(); bool rtn = svr.Connect( "Mapgislocal" , "" , "" ); if (rtn) { int dbID=svr.GetDBID( " 示例数据 " ); string dbName = svr.GetDBName(dbID); MessageBox.Show( " 数据库名： " + dbName + "\r\n 数据库 ID ： " + dbID); } |

#### GetDBName(Guid) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; Server svr = new Server(); bool r = svr.Connect( "MapGISLocal" , "" , "" ); // 数据库 GUID 通过数据库 ID 号可获取 Guid guid = new Guid( "{b4f5ea4c-a424-406f-85b4-19769efc1be1}" ); string gdbName = svr.GetDBName(guid); |

#### GetDBName(Int32) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 地理数据库服务器 Server svr = new Server(); bool rtn = svr.Connect( "Mapgislocal" , "" , "" ); if (rtn) { int dbID=svr.GetDBID( "world" ); string dbName = svr.GetDBName(dbID); MessageBox.Show( " 数据库名： " + dbName + "\r\n 数据库 ID ： " + dbID); } |

#### GetLogInfo 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 地理数据库服务器 Server svr = new Server(); bool rtn = svr.Connect( "Mapgislocal" , "" , "" ); if (rtn) { string svrName=svr.SvrName; string userName= null ; string userPsw= null ; bool isSuccess=Server.GetLogInfo(svrName, out userName, out userPsw); if (isSuccess) { MessageBox.Show( " 获取登陆信息成功 " ); } else { MessageBox.Show( " 获取登陆信息不成功 " ); } } |

#### OpenGDB(Int32) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 地理数据库服务器 Server svr = null ; svr = new Server(); bool rtn = svr.Connect( "Mapgislocal" , "" , "" ); if (rtn) { // 根据数据库 ID 号打开数据库，数据库 ID 号可通过数据服务获取 DataBase gdb = svr.OpenGDB(1); if (gdb != null ) { MessageBox.Show( " 打开地理数据库成功 !" ); } else { MessageBox.Show( " 打开地理数据库失败 !" ); } } |

#### OpenGDB(String) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 地理数据库服务器 Server svr = new Server(); bool rtn = svr.Connect( "Mapgislocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( " 测试数据库 " ); if (gdb != null ) { MessageBox.Show( " 打开地理数据库成功 !" ); } else { MessageBox.Show( " 打开地理数据库失败 !" ); } } |

## SFClsInfo类

- Kind: `class`
- API name: `SFClsInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-SFClsInfo%E7%B1%BB.htm
- Content checksum: `820f2f6c02267a7729c5fef0e11019b287b54227f6f521969d042d6379ab5f9d`

## SFClsInfo 类

简单要素类信息类

| 父类 | 描述 |
| --- | --- |
| IXClsInfo | 地理类信息基类接口 |

构造函数： public SFClsInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AliasName | string | 可读写，别名 |
| CreateTime | DateTime | 可读写，创建时间 |
| DsID | int | 可读写，所属要素数据集 ID |
| FType | GeomType | 可读写，要素几何约束类型 |
| GNetID | int | 可读写，参与的几何网络 ID |
| Guid | ValueType | 只读，模式名 |
| ID | int | 只读，简单要素类 ID |
| ModelName | string | 可读写，模式名 |
| ModifyTime | DateTime | 可读写，最后修改时间 |
| Name | string | 可读写，简单要素类名称 |
| Owner | string | 可读写，所有者 |
| SrID | int | 可读写，空间参考系 ID |
| SubTypeField | string | 可读写，子类型字段名 |
| Type | XClsType | 只读，类类型 |
| XScale | double | 可读写， X 方向显示比 |
| YScale | double | 可读写， Y 方向显示比 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功 / 失败 true/false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| Save() | byte[] 成功 / 失败 二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |

## SFeatureCls类

- Kind: `class`
- API name: `SFeatureCls`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-SFeatureCls%E7%B1%BB.htm
- Content checksum: `1900f54793660605222c696c63af82227a33a4c31af761285dd7b86d87dc8cd4`

## SFeatureCls 类

简单要素类对象

| 接口 | 描述 |
| --- | --- |
| IBasCls | 地理类对象基类接口 |
| IVectorCls | 矢量类对象基类接口 |

构造函数： public SFeatureCls();

构造函数： public SFeatureCls(DataBase gdb);

| 参数 | 描述 |
| --- | --- |
| gdb | 地理数据库对象 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AliasName | string | 可读写，别名 |
| AttIndexList | List< AttIndexInfo > | 只读，属性索引列表 |
| ClsID | int | 只读，获取类 ID |
| ClsInfo | IXClsInfo | 只读，类信息 |
| ClsName | string | 可读写，类名 |
| ClsType | XClsType | 只读，类类型 |
| Count | int | 只读，包含数据记录数 |
| DefaultSubTypeCode | int | 可读写，子类型缺省的编码值 |
| DsID | int | 可读写，所属要素数据集 ID |
| Fields | Fields | 可读写，获取简单要素类的属性结构 Server svr = null; IVectorCls VectorCls = null; Fields _Fields = null; // 变量初始化 svr = new Server(); // 连接数据源，打开数据库 bool rtn = svr.Connect("MapGISLocal", "", ""); if (rtn) { DataBase gdb = svr.OpenGDB("world"); // 打开简单要素类 VectorCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; VectorCls.Open(" 水系 .WP", 0); // 获取打开的简单要素类的属性结构，可以查看属性字段等信息 _Fields = VectorCls.Fields; int num = _Fields.Count; // 关闭类、数据库、断开数据源 VectorCls.Close(); gdb.Close(); svr.DisConnect(); } |
| GDataBase | DataBase | 只读，获取类所在的地理数据库 |
| GeomType | GeomType | 只读，获取类的几何约束类型 |
| GNetID | int | 可读写，获取类所属的几何网络类 ID |
| HasSubType | bool | 只读，是否有子类型 |
| ModelName | string | 可读写，模式名 |
| Range | Rect | 只读，类矩形范围 |
| Relations | List<int> | 只读，参与的关系列表 |
| ScaleX | double | 可读写， X 方向符号比 |
| ScaleY | double | 可读写， Y 方向符号比 |
| SrID | int | 可读写，空间参开系 ID |
| SubTypeFieldIndex | int | 只读，子类型字段索引号 |
| SubTypeFieldName | string | 可读写，子类型字段名称 |
| SubTypes | SubTypes | 只读，子类型 |
| URL | string | 只读，获取类 URL URL(Uniform Resource Locator) 统一资源定位描述资源的真实物理位置，该地址由一系列的段组成。例如： GDBP://MapGisLocal/Sample/sfcls/Ku6_1s.wl 。 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddSet ( RecordSet xset ) | bool 成功 / 失败 true/false | 追加集 | xset ：结果集对象 |
| AnchorDotToField( int xFldIndex, double xOffset, int yFldIndex, double yOffset, string strWhere, out int count, LogEventReceiver logEvtRcvr ) | int 成功大于 0; 失败小于等于 0 | 将点坐标计算偏移后保存到相应字段 | xFldIndex ： X 坐标字段序号 xOffset ： X 坐标偏移 yFldIndex ： Y 坐标字段序号 yOffset ： Y 坐标偏移 strWhere ：条件表达式 count ：返回处理要素个数 logEvtRcvr ：回调机制 ( 可以传 null) |
| Append ( SFeatureCls sfcls ) | bool 成功 / 失败 true/false | 重载 添加简单要素类 | sfcls ：简单要素类 |
| Append( SFeatureCls sfcls, int batNum ) | bool 成功 / 失败 true/false | 重载 添加简单要素类 | sfcls: 简单要素类 batNum: 匹数 |
| Append ( IGeometry geom, Record rcd, GeomInfo info ) | long 成功返回新添加的对象 OID | 重载 添加对象 ( 支持批量添加 ) 说明： 1 - 在调用 BeginBatch() 成功后 , 并且批量操作类型是 Append ， 该函数内部会执行批量添加操作；否则会执行普通添加操作 2 - 只有在调用 EndBatch() 成功后，才会保证要更新的所有数据才会添加完毕。 3 - 在批量添加数据时，不会在支持其它批量操作。 | geom ：几何信息 rcd ：属性信息 info ：图形信息 |
| AppendSubType( SubType item ) | bool 成功 / 失败 true/false | 添加子类型 | item ：子类型信息 |
| static Archive ( DataBase gdb, string name ) | bool 成功 / 失败 true/false | 根据类名归档 | gdb ：地理数据库对象 name ：类名 |
| static Archive ( DataBase gdb, int id ) | bool 成功 / 失败 true/false | 根据类 ID 归档 | gdb ：地理数据库对象 id ：类 ID |
| AreaToField ( bool realArea, int fldIndex ) | bool 成功 / 失败 true/false | 重载 计算图面面积或椭球实地面积并保存到字段 | realArea ： true: 椭球实地面积 false: 图面面积 fldIndex ：字段序号 |
| AreaToField ( bool realArea, int fldIndex, out int count, LogEventReceiver logEvtRcvr ) | int 成功大于 0; 失败小于等于 0 | 重载 计算图面面积或椭球实地面积并保存到字段 | realArea ： true: 椭球实地面积 false: 图面面积 fldIndex ：字段序号 count ：返回处理要素的个数 logEvtRcvr ：回调机制 ( 可以传 null) |
| BatUpdateAtt( short[] fldinds ) | UpdateBuffer | 构造用于批量更新部分属性字段的 UpdateBuffer 类，仅适用于简单要素类、注记类、对象类 | fldinds ：待更新字段的序号数组 |
| BeginBatch( BatchType type ) | bool 成功 / 失败 true/false | 开启批量操作标志，目前仅支持 Append 和 UpdateAtt 的批量进行。 说明： 1 - type 为 UpdateAtt 表示批量修改属性； Append 表示批量添加要素。 2 - 一次批量操作，只能针对批量修改或 Append 的一种进行操作，不能两者同时进行。 3 - 在批量操作完成后需调用 EndBatch() 函数。 4 - 在 BeginBatch() 调用成功后，在调用 UpdateAtt 函数或者 Append 函数时，它们内部会进行 批量操作；如果未调用 BeginBatch() 或者调用失败，在调用 UpdateAtt 函数或者 Append 函数时， 它们内部会进行普通的操作（非批量）。 5 - 一次批量操作以 BeginBatch 表示开始， EndBatch 表示结束，中间只能针对一种批量操作函数。 | type ：批量操作类型 |
| BoxSelect( Rect3D box, OutFlg3D outFlg ) | RecordSet 成功 / 失败，返回查询到的要素集合 / 返回空 | 三维矩形查询（适用于三维面模型和体模型） | box ：包围盒对象 outFlg ：查询参数 |
| CalcGeomFeature ( long oID ) | int 成功返回大于 0 ，失败返回小于等于 0 | 重算图形要素 | oID ：要素 ID |
| CalRange () | bool 成功 / 失败 true/false | 重算范围 | 无 |
| CalTotalArea ( bool realArea ) | double 成功返回计算面积 | 计算总的图面面积或椭球实地面积 | realArea ： true: 椭球实地面积 false: 图面面积 |
| CalTotalArea ( bool realLength, string strWhere, out int count, LogEventReceiver logEvtRcvr ) | double 成功返回计算面积 | 计算总的图面面积或椭球实地面积 | realArea ： true: 椭球实地面积 false: 图面面积 strWhere ：条件表达式 count ：返回处理要素的个数 logEvtRcvr ：回调机制 ( 可以传 null) |
| CalTotalLength ( bool realLength ) | double 成功返回总计算长度 | 重载 计算总的图面长度或椭球实地长度 | realLength ： true: 椭球实地长度 false: 图面长度 |
| CalTotalLength ( bool realLength, string strWhere, out int count, LogEventReceiver logEvtRcvr ) | double 成功返回总计算长度 | 重载 计算总的图面长度或椭球实地长度 | realLength ： true: 椭球实地长度 false: 图面长度 strWhere ：条件表达式 count ：返回处理要素的个数 logEvtRcvr ：回调机制 ( 可以传 null) |
| Clear () | bool 成功 / 失败 true/false | 清空简单要素类 | 无 |
| Close () | bool 成功 / 失败 true/false | 关闭类 | 无 |
| CopySet ( RecordSet xset ) | bool 成功 / 失败 true/false | 复制集 | xset ：结果集对象 |
| Create ( string url, GeomType type ) | int 成功返回类 ID | 根据类 URL 创建类 | url ：类 URL type ：创建的简单要素类的几何类型（二维：点、线、区，三维：面，体） |
| Create ( string name, GeomType type, int dsID, int srID, Fields flds, string aliasName, string modelName, string subTypeField, int netClsID, int scale, Precision precision ) | int 成功返回类 ID | 创建类 | name ：类名 type ：几何约束类型 dsID ：所属的要素数据集 ID srID ：引用的空间参考系 ID flds ：属性结构，可以为空。 aliasName ：类的别名，可以为空。 modelName ：模式名称，可以为空 subTypeField ：子类型字段名称，可以为空 netClsID ：网络类 ID ，可以为空。 scale ：符号比率，一般传 1 。 precision ：坐标的精度，如果为空则不指定精度。 注意该参数中的 精度值必须为要存储的实际精度的倒数据。如精度为 0.01 时传入的参数值为 1/0.01 = 100 。 |
| Create ( string name, GeomType type, int dsID, int srID, Fields flds ) | int 成功返回类 ID | 根据类名创建类 | name ：类名 type ：几何约束类型 dsID ：所属的要素数据集 ID srID ：引用的空间参考系 ID flds ：属性结构（可设为 null ） |
| CreateAttIndex( string indexName, List<string> indexFieldList, AttIndexType indexType, bool isClustered, bool isPad, int fillFactor, out string error ) | bool 成功 / 失败， true/false | 创建属性索引 | indexName ：索引名称 indexFieldList ：索引字段列表 indexType ：属性索引类型 isClustered ：是否聚合 isPad ：是否填充 fillFactor ：填充系数 error ：错误信息 |
| CreateAttIndex( List<string> fldNames, bool isUnique, bool isClustered ) | bool 成功 / 失败， true/false | 创建属性索引 | fldNames ：索引名称列表 isUnique ：是否唯一 isClustered ：是否聚合 |
| CreateSIndex( ISIndex indexInfo ) | bool 成功 / 失败， true/false | 创建索引类型 | indexInfo ：空间索引信息 |
| Delete ( List<long> OIDs ) | bool 成功 / 失败， true/false | 批量删除对象 | ptOIDs: 对象 OID 列表 |
| Delete( long oid ) | bool 成功 / 失败， true/false | 删除对象 | oid ：对象 OID |
| DelSubType ( int code ) | bool 成功 / 失败， true/false | 删除子类型 | code ：子类型编码值 |
| Dispose () | 无 | 销毁对象 | 无 |
| DropAttIndex( string indexName, out string error ) | bool 成功 / 失败， true/false | 删除属性索引 | indexName ：要删除的索引的名称 error ：错误信息 |
| DropSIndex( SIndexType type ) | bool 成功 / 失败， true/false | 移除空间索引 | type ：索引类型 |
| EndBatch() | bool 成功 / 失败， true/false | 批量操作标志关闭 说明： 1 - 只有在调用 BeginBatch() 成功后，该函数才有效。 2 - 在批量操作完成后需调用 EndBatch() 函数。 3 - 一次批量操作以 BeginBatch 表示开始， EndBatch 表示结束，中间只能针对一种批量操作函数。 | 无 |
| EntitySelect( IGeometry3D entity, OutFlg3D oper ) | RecordSet 成功，返回查询的结果集；失败，返回空 | 三维体查询 | entity ：要查询的三维体对象 oper ：查询参数对象 |
| Get ( long oid, out IGeometry geom, out Record rcd, out GeomInfo info ) | bool 成功 / 失败， true/false | 获取对象信息 | oid ：对象 OID geom ：几何信息【 out 】 rcd ：属性信息【 out 】 info ：图形信息【 out 】 |
| GetAtt ( long oid ) | Record 成功返回对象属性信息 | 获取对象属性信息 | oid ：对象 OID |
| GetDefValBySubType ( int code, string fldName ) | object 成功返回缺省值 | 获得子类型对应的非子类型字段的缺省值 | code ：子类型编码值 fldName ：属性字段名称 |
| GetDmnBySubType( int code, string fldName ) | int 成功返回域 ID | 获得子类型对应的非子类型字段的域 ID | code ：子类型编码值 fldName ：属性字段名称 |
| GetGeometry ( long oid ) | IGeometry 成功返回对象几何信息 | 获取对象几何信息 | oid ：对象 OID |
| GetGeometryType ( long oid ) | GeometryType 成功返回对象几何类型 | 获取对象几何类型 | oid ：对象 OID |
| GetInfo ( long oid ) | GeomInfo 成功返回对象图形信息 | 获取对象图形信息 | oid ：对象 OID |
| GetMetadata ( bool isSync ) | GeoMetadata 成功返回元数据类句柄，失败返回空指针 | 获取元数据 | isSync ：是否先同步再获取元数据 |
| GetRange3D() | Rect3D 成功 / 失败 图形范围 / 空 | 获取图形范围 | 无 |
| GetRect ( long oid ) | Rect 成功返回对象外包矩形 | 获取对象的矩形范围 | oid ：对象 OID |
| GetRect3D ( long id ) | Rect3D 成功 / 失败 三维体的范围 / 空 | 获取三维体的范围 | id ：三维对象 ID |
| GetSIndexType () | SIndexType 成功返回当前索引类型 | 获取当前空间索引类型 | 无 |
| GetSubTypeName ( int code ) | sring 成功返回子类型名称 | 通过子类型编码获得子类型名称 | code ：子类型编码值 |
| HasCompress() | bool 压缩 / 未压缩 true/false | 类是否已压缩 | 无 |
| HasOpen () | bool 打开 / 未打开 true/false | 类是否已打开 | 无 |
| HasSIndex ( SIndexType type ) | bool 成功 / 失败 true/false | 是否建立了某种空间索引 | type ：索引类型 |
| LengthToField ( bool realLength, int fldIndex ) | bool 成功 / 失败 true/false | 重载 计算图面长度或椭球实地长度并保存到字段 | realLength ： true: 椭球实地长度 false: 图面长度 fldIndex ：字段序号 |
| LengthToField ( bool realLength, int fldIndex, out int count, LogEventReceiver logEvtRcvr ) | int 成功大于 0; 失败小于等于 0 | 重载 计算图面长度或椭球实地长度并保存到字段 | realLength ： true: 椭球实地长度 false: 图面长度 fldIndex ：字段序号 count ：返回处理要素个数 logEvtRcvr ：回调机制 ( 可以传 null) |
| Near3D ( Dot3D dot, double Radius ) | RecordSet 成功 / 失败 查询到的要素集合 / 空 | 三维临近点查询 | dot ：三维坐标点作为查询中点 Radius ：查询半径 |
| Open ( string url ) | bool 成功 / 失败 true/false | 通过 URL 打开简单要素类 | url ：类 URL |
| Open ( string name, int verID ) | bool 成功 / 失败 true/false | 通过类名打开简单要素类 | name ：类名 verID ：版本编号 ( 该参数用于离线编辑，要打开类的版本，同一个类可以有不同的版本以支持 版本编辑，原始版本为 1) |
| Open ( int id, int verID ) | bool 成功 / 失败 true/false | 使用类 ID 打开简单要素类 | id ：类 ID verID ：版本编号 ( 该参数用于离线编辑，要打开类的版本，同一个类可以有不同的版本以支持 版本编辑，原始版本为 1) |
| Proj6xFile( string srcName, string desName, SRefData srcSref, SRefData desSref, ElpTransParam param ) | bool 成功 / 失败 true/false | 投影 6x 数据 | srcName: 源数据名称（全路径） desName: 源数据名称（全路径） srcSref: 源参照系 desSref: 目的参照系 param: 椭球变换参数 |
| ProjTrans ( SRefData sref ) | bool 成功 / 失败 true/false | 投影变换 | sref ：目的空间参考系 |
| ProjTrans ( SRefData srcSref, SRefData desSref ) | bool 成功 / 失败 true/false | 投影变换 | srcSref ：源空间参考系 desSref ：目的空间参考系 |
| ProjTrans ( SRefData sref, ElpTransParam param ) | bool 成功 / 失败 true/false | 投影变换 | sref ：源参考系 param ：椭球转换参数对象 |
| ProjTrans ( SRefData srcSref, SRefData desSref, ElpTransParam param ) | bool 成功 / 失败 true/false | 投影变换 | srcSref ：源空间参考系 desSref ：目的空间参考系 param ：坐标系转换参数对象 |
| ProjTrans ( SRefData sref, SFeatureCls sfcls, ElpTransParam param ) | bool 成功 / 失败 true/false | 投影变换 | sref ：源参考系 sfcls ：简单要素类 param ：椭球转换参数对象 |
| ProjTrans ( SRefData srcSref, SRefData desSref, SFeatureCls sfcls, ElpTransParam param ) | bool 成功 / 失败 true/false | 投影变换 | srcSref ：源空间参考系 desSref ：目的空间参考系 sfcls ：目标简单要素类 param ：坐标系转换参数对象 |
| ProjTransEx( SRefData sref, bool isRotateSymbol ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | sref: 目的空间参考系 isRotateSymbol: 是否对于投影后的角度进行偏转 |
| ProjTransEx( SRefData srcSref, SRefData desSref, bool isRotateSymbol ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | srcSref: 源空间参考系 desSref: 目的空间参考系 isRotateSymbol: 是否对于投影后的角度进行偏转 |
| ProjTransEx( SRefData sref, ElpTransParam param, bool isRotateSymbol ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | sref: 目的空间参考系 param: 坐标系转换参数对象 isRotateSymbol: 是否对于投影后的角度进行偏转 |
| ProjTransEx( SRefData srcSref, SRefData desSref, ElpTransParam param, bool isRotateSymbol ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | srcSref: 源空间参考系 desSref: 目的空间参考系 param: 坐标系转换参数对象 isRotateSymbol: 是否对于投影后的角度进行偏转 |
| ProjTransEx( SRefData sref, SFeatureCls sfcls, ElpTransParam param, bool isRotateSymbol ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | sref: 目的空间参考系 sfcls: 目标简单要素类 param: 坐标系转换参数对象 isRotateSymbol: 是否对于投影后的角度进行偏转 |
| ProjTransEx( SRefData srcSref, SRefData desSref, SFeatureCls sfcls, ElpTransParam param, bool isRotateSymbol ) | bool 成功 / 失败； true/false | 重载 . 投影变换 | srcSref: 源空间参考系 desSref: 目的空间参考系 sfcls: 目标简单要素类 param: 坐标系转换参数对象 isRotateSymbol: 是否对于投影后的角度进行偏转 |
| RadialSelect( Dot3D dot, Dot3D direct, short onlyFirst ) | RecordSet 成功 / 失败，查询到的要素集合 / 空 | 射线查询（适用于三维面模型和体模型） | dot ：三维坐标点作为查询起点 direct ：射线方向 onlyFirst ：是否是返回第一个 |
| Remove( DataBase gdb, string name ) | bool 成功 / 失败 true/false | 根据类名删除简单要素类 | gdb ：地理数据库对象 name ：类名 |
| Remove( DataBase gdb, int id ) | bool 成功 / 失败 true/false | 根据类 ID 删除简单要素类 | gdb ：地理数据库对象 id ：类 ID |
| Select ( QueryDef def ) | RecordSet 成功返回查询结果集 | 查询 | def ：查询条件对象 |
| SelectAllFeature () | RecordSet 成功 / 失败 查询到的要素集合 / 空 | 获取当前要素类所有要素集合 | 无 |
| SelectToCls ( QueryDef def, IVectorCls destCls, SelectToClsOption seloption ) | bool 成功 / 失败 true/false | 提取对象 | def ：提取条件 destCls ：目的类 , 可为简单要素类或对象类 seloption ：设置查询类型 |
| SetDefValBySubType ( int code, string fldName, object obj ) | bool 成功 / 失败 true/false | 设置子类型对应的非子类型字段的缺省值 | code ：子类型编码值 fldName ：属性字段名称 obj ：缺省值 |
| SetDmnBySubType( int code, string fldName, int dmnID ) | bool 成功 / 失败 true/false | 设置子类型对应的非子类型字段的域 ID | code ：子类型编码值 fldName ：属性字段名称 dmnID ：域 ID |
| SetMetadata ( GeoMetadata metadata ) | bool 成功 / 失败 true/false | 设置元数据 | metadata ：元数据类句柄 |
| SetMinMax3D( Rect3D rc ) | int 成功返回大于 0 ，失败返回小于等于 0 | 调整图形范围 | rc ：用于调整的图形范围 |
| SetRange3D( Rect3D rc ) | int 成功返回大于 0 ，失败返回小于等于 0 | 设置图形范围 | rc ：图形范围 |
| StatisticalField ( string fldName, StatisticalType valType, string strWhere, out double dVal ) | int 成功返回大于 0 ，失败返回小于等于 0 | 获取某个字段的统计信息（包括最大、最小、求和、平均、最大 OID 等） | fldName ：字段名称 其中当 StatisticalType 为 FUNCTION_MAX_OID 或者 FUNCTION_COUNT 时，该参数无效，可以传 null valType ： StatisticalType 枚举，计算方法种类 strWhere ：条件表达式 dVal ：获取计算值 |
| SubSet ( RecordSet xset ) | bool 成功 / 失败 true/false | 减去集 | xset ：结果集对象 |
| SyncMetadata () | bool 成功 / 失败 true/false | 同步元数据 | 无 |
| Transfrom ( TransParams params, Dot oriDot, bool chgParam ) | bool 成功 / 失败 true/false | 图形变换 | params ：图形变换参数对象 oriDot ：原始坐标点 chgParam ：是否改变 |
| Update ( long oid, IGeometry geom, Record rcd, GeomInfo info ) | bool 成功 / 失败 true/false | 更新对象 | oid ：对象 OID geom ：需要进行更新的对象的新几何信息 rcd ：需要进行更新的对象的新属信息 info ：需要进行更新的对象的新符号信息 |
| UpdateAtt ( long oid, Record rcd ) | bool 成功 / 失败 true/false | 更新对象属性信息 ( 支持批量更新 ) 说明： 1 - 在调用 BeginBatch() 成功后 , 并且批量操作类型是 UpdateAtt ， 该函数内部会执行批量更新操作；否则会执行普通更新操作 2 - 只有在调用 EndBatch() 成功后，才会保证要更新的所有数据才会更新完毕。 3 - 在批量更新属性时，不会在支持其它批量操作。 4 - 在批量更新时，不支持对二进制数据的更新 | oid ：对象 OID rcd ：属性信息 |
| UpdateFields ( Fields newVal ) | int >0: 属性结构设置成功 0: 属性结构设置失败 -14501 : 该类被打开多次，为保证数据安全，不允许执行该操作 -1506: 字段必须支持 NULL ，原记录集中该字段存在 NULL 值 -1505: 不能更新字段类型，因为该字段下设置了域值 -1504: 不能更新字段名，因为该字段下设置了域值 -1501: 字段不能被删除，因为该字段存在子类型 | 设置属性结构 | newVal ：新字段 |
| UpdateInfo ( long oid, GeomInfo inf ) | bool 成功 / 失败 true/false | 更新对象图形信息 根据对象在要素类里面的 id 更新对象的符号信息 | oid ：对象 OID 对象在要素类里面的 id inf ：图形信息需要更新的新符号信息 |
| UpdateInfo ( GeomInfo inf, IGeomInfoFlag infFlg, GeomInfo oldinf, IGeomInfoFlag oldinfCondition, QueryDef filter ) | bool 成功 / 失败 true/false | 根据查询条件和图形信息修改条件，批量更新满足条件的对象图形信息。 说明： 1.filter 表示的是数据属性查询条件 , 暂时不支持空间查询 2.oldinf 和 oldinfCondition 两者表示的是满足 oldinfCondition 条件为真的属性 且值为 oldinf 的值进行修改，例如：如果 oldinfCondition.fillclr = 1 和 oldinf = 3, 表示满足 fillclr = 3 的记录做更新 3. 在本地如果查询条件使得查询量很大时，会比数据库慢 5 万的数据速度大概在 20 秒左右。 4. 查询条件可以为空，但 oldinf 和 oldinfCondition 也可以为空，三者都为空表示全部更新 5. 本地不支持图形信息与属性信息同时查询，二者都存在时，取图形信息查询 | inf ：要更改成的图形参数信息 不能为空 infFlg ：要更改的图形参数指示器 内部成员和 inf 中的一一对应，用来指示哪些参数要更新， infFlg 可以为空，为空表示 inf 中的所有参数都更新 oldinf ：图形参数过滤器参数信息 和 oldinfCondition 配合起来从原有数据中过滤记录 ,oldinf 与 oldinfCondition 只要有一个为空，那么另一个也没 有意义，相当于 oldinf 与 oldinfCondition 都为空 . oldinfCondition ：图形参数过滤器参数指示器 filter ：查询过滤条件 目前只支持属性字段过滤 |
| UpdateSIndex() | bool 成功 / 失败 true/false | 更新空间索引 | 无 |
| ViewSelect( Dot3D dot, Dot3D viewCenter, double width, double height ) | RecordSet 成功 / 失败 查询到的要素集合 / 空 | 视锥查询（适用于三维面模型和体模型） | dot ：三维坐标点作为查询起点 viewCenter ：视锥中心点 width ：视锥的宽度 height ：视锥的高度 |

### 示例

#### AddSet 方法示例

添加结果集 , 要求结果集和类的属性结构相同。

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 定义变量 QueryDef queryDef = new QueryDef(); RecordSet record = null ; Fields fields = null ; DataBase gdb = null ; SFeatureCls sfCls = null ; SFeatureCls sfCls1 = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; if (sfCls.Open( " 省会城市 " , 0)) { sfCls1 = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; // 注意：这里 VecCls 与 VecCls1 属性结构相同 fields = sfCls.Fields; int sfCint = sfCls1.Create( "AddSet_T1" , MapGIS.GeoObjects.GeomType.Pnt, 0, 0, fields); if (sfCint > 0) { // 设置属性查询条件 queryDef.Filter = "id>1" ; // 获取需要添加的结果集 record = sfCls.Select(queryDef); bool rtn = sfCls1.AddSet(record); if (rtn) { MessageBox.Show( " 添加集成功 " ); } else { MessageBox.Show( " 添加集失败 " ); } // 关闭类 sfCls1.Close(); } else { MessageBox.Show( " 创造简单要素类失败，请确认数据库中是否有同名的简单要素类了！ " ); } // 关闭类 sfCls.Close(); } else { MessageBox.Show( " 打开简单要素类失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### Append(SFeatureCls) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; // 定义变量 DataBase gdb = null ; SFeatureCls sfCls = null ; SFeatureCls sfCls1 = null ; bool objID; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; // 创建点类型的简单要素类 if (sfCls.Create( "pointAdd" , MapGIS.GeoObjects.GeomType.Pnt, 0, 0, null ) > 0) { // 打开简单要素类 sfCls1 = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; if (sfCls1.Open( " 省会城市 " , 0)) { // 添加要素类 objID = sfCls.Append(sfCls1); if (objID) { MessageBox.Show( " 添加点简单要素成功 " ); } else { MessageBox.Show( " 添加点简单要素失败 " ); } // 关闭类 sfCls1.Close(); } else { MessageBox.Show( " 打开简单要素类失败！ " ); } // 关闭类 sfCls.Close(); } else { MessageBox.Show( " 创造简单要素类失败，请确认数据库中是否有同名的简单要素类！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### Append(IGeometry,Record,GeomInfo) 方法示例

添加点、线、面简单要素

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects; using MapGIS.GeoObjects.Geometry; //1 、添加点要素 Server svr = null ; SFeatureCls SFCls = null ; GeoPoints _GeoPoints = null ; Dot3D dot = null ; PntInfo _PntInfo = null ; int ObjID; // 变量初始化 svr = new Server(); _PntInfo = new PntInfo(); _GeoPoints = new GeoPoints(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); // 打开简单要素类 SFCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; // 创建点类型的简单要素类 SFCls.Create( "Pnt" , GeomType.Pnt, 0, 0, null ); // 构造点 dot = new Dot3D(114.6, 30.6, 0); // 设置点的图形信息 int [] outcl= new int [3]; outcl[0] = 6; float [] outpen = new float [3]; outpen[0] = 5; _PntInfo.SymID = 34; // 符号编号 ,34 代表一个圆点符号（参考平台符号库） _PntInfo.OutClr = outcl; // 可变颜色 1,6: 红色（参考平台颜色库） _PntInfo.Width = 5; // 宽度 _PntInfo.Height = 8; // 高度 _PntInfo.OutPenW = outpen; // 外部笔宽 1 // 添加点，返出成功添加的点的 ID _GeoPoints.Append(dot); ObjID = SFCls.Append(_GeoPoints, null , _PntInfo); if (ObjID>0) { MessageBox.Show( " 添加点简单要素成功 " ); } else { MessageBox.Show( " 添加点简单要素失败 " ); } // 关闭类、数据库、断开数据源 SFCls.Close(); gdb.Close(); svr.DisConnect(); } //2 、添加线要素 Server svr = null ; SFeatureCls SFCls = null ; GeoVarLine _GeoVarLine = null ; // 折线对象 LinInfo _LinInfo = null ; // 线的图形信息 Dot Dot1 = null ; Dot Dot2 = null ; int ObjID; // 变量初始化 svr = new Server(); _LinInfo = new LinInfo(); _GeoVarLine = new GeoVarLine(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); // 打开简单要素类 SFCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; // 创建点类型的简单要素类 SFCls.Create( "Line" , GeomType.Lin, 0, 0, null ); // 构造点 Dot1 = new Dot(114.6, 30.6); _GeoVarLine.Append(Dot1); Dot2 = new Dot(114.2, 30.3); _GeoVarLine.Append(Dot2); // 设置线的图形信息 int [] outcl = new int [3]; outcl[0] = 7; float [] outpen = new float [3]; outpen[0] = 8; _LinInfo.OutClr = outcl; _LinInfo.OutPenW = outpen; // 添加点，返出成功添加的点的 ID ObjID = SFCls.Append(_GeoVarLine, null , _LinInfo); if (ObjID > 0) { MessageBox.Show( " 添加线简单要素成功 " ); } else { MessageBox.Show( " 添加线简单要素失败 " ); } // 关闭类、数据库、断开数据源 SFCls.Close(); gdb.Close(); svr.DisConnect(); } //3 、添加区要素 Server svr = null ; SFeatureCls SFCls = null ; GeoPolygon _GeoPolygon = null ; // 折线对象 RegInfo _RegInfo = null ; // 线的图形信息 Dot3D Dot1 = null ; Dot3D Dot2 = null ; Dot3D Dot3 = null ; int ObjID; // 变量初始化 svr = new Server(); _RegInfo = new RegInfo(); _GeoPolygon = new GeoPolygon(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); // 打开简单要素类 SFCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; // 创建点类型的简单要素类 SFCls.Create( "Reg" , GeomType.Reg, 0, 0, null ); // 构造面 Dots3D[] d1 = new Dots3D[1]; // 构造三点 , 将三点用线组成一个封闭的三角形 Dots3D dots = new Dots3D(); Dot1 = new Dot3D(114.6, 30.6,0); dots.Append(Dot1); Dot2 = new Dot3D(114.2, 30.3,0); dots.Append(Dot2); Dot3 = new Dot3D(114.4, 30.1,0); dots.Append(Dot3); d1[0] = dots; _GeoPolygon.Dots = d1; // 设置面的图形信息 _RegInfo.FillClr = 6; // 添加面，返出成功添加的面的 ID ObjID = SFCls.Append(_GeoPolygon, null , _RegInfo); if (ObjID > 0) { MessageBox.Show( " 添加面简单要素成功 " ); } else { MessageBox.Show( " 添加面简单要素失败 " ); } // 关闭类、数据库、断开数据源 SFCls.Close(); gdb.Close(); svr.DisConnect(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Archive(DataBase,String) 方法 示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; bool objID; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { objID = SFeatureCls.Archive(gdb, " 主要公路 " ); if (objID) { MessageBox.Show( " 归档成功 " ); } else { MessageBox.Show( " 归档失败 " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### Archive(DataBase,Int32) 方法 示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; bool objID; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { objID = SFeatureCls.Archive(gdb, 11); if (objID) { MessageBox.Show( " 归档成功 " ); } else { MessageBox.Show( " 归档失败 " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### AreaToField(Boolean,Int32,Int32,LogEventReceiver) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; SFeatureCls sfCls = null ; int count; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; bool rtn = sfCls.Open( "RegAdd" , 0); if (rtn) { // 计算面积添加到属性字段 if (sfCls.AreaToField( true , 0, out count, null ) > 0) { MessageBox.Show( " 成功 " ); } else { MessageBox.Show( " 失败 " ); } // 关闭类 sfCls.Close(); } else { MessageBox.Show( " 打开简单要素类失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### AreaToField(Boolean, Int32 ) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; SFeatureCls sfCls = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; bool rtn = sfCls.Open( "RegAdd" , 0); if (rtn) { // 计算面积添加到属性字段 rtn = sfCls.AreaToField( true , 0); if (rtn) { MessageBox.Show( " 成功 " ); } else { MessageBox.Show( " 失败 " ); } // 关闭类 sfCls.Close(); } else { MessageBox.Show( " 打开简单要素类失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### CalcGeomFeature 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; SFeatureCls sfCls = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; // 计算面积添加到属性字段 if (sfCls.CalcGeomFeature(7) > 0) { MessageBox.Show( " 成功 " ); } else { MessageBox.Show( " 失败 " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### CalRange 方法 示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 变量定义 Server svr = null ; QueryDef QueryDef = null ; SFeatureCls SFCls = null ; // 变量初始化 svr = new Server(); QueryDef = new MapGIS.GeoDataBase.QueryDef(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( " 示例数据 " ); // 打开简单要素类 SFCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; rtn = SFCls.Open( " 省级行政区 " , 0); // 重算范围 rtn = SFCls.CalRange(); if (rtn) { MessageBox.Show( " 成功 " ); } else { MessageBox.Show( " 失败 " ); } SFCls.Close(); gdb.Close(); svr.DisConnect(); } |

#### CalTotalArea( Boolean ) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; SFeatureCls sfCls = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; bool rtn = sfCls.Open( " 省级行政区 " , 0); if (rtn) { // 重算范围 double totalArea = sfCls.CalTotalArea( true ); if (totalArea > 0) { MessageBox.Show( " 成功。 " + " 实地面积是： " + totalArea); } else { MessageBox.Show( " 失败 " ); } // 关闭类 sfCls.Close(); } else { MessageBox.Show( " 打开简单要素类失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### CalTotalArea( Boolean ,String,Int32,LogEventReceiver) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; SFeatureCls sfCls = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; bool rtn = sfCls.Open( " 省级行政区 " , 0); if (rtn) { int count; // 重算范围 double totalArea = sfCls.CalTotalArea( true , null , out count, null ); if (totalArea > 0) { MessageBox.Show( " 成功，共有 " + count + " 条被计算； " + " 实地面积是： " + totalArea); } else { MessageBox.Show( " 失败 " ); } // 关闭类 sfCls.Close(); } else { MessageBox.Show( " 打开简单要素类失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### CalTotalLength(Boolean) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; SFeatureCls sfCls = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; bool rtn = sfCls.Open( " 省级行政区 " , 0); if (rtn) { // 重算范围 double totalLength = sfCls.CalTotalArea( true ); if (totalLength > 0) { MessageBox.Show( " 成功。 " + " 实地长度是： " + totalLength); } else { MessageBox.Show( " 失败 " ); } // 关闭类 sfCls.Close(); } else { MessageBox.Show( " 打开简单要素类失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### CalTotalLength(Boolean, String ,Int32,LogEventReceiver) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; SFeatureCls sfCls = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; bool rtn = sfCls.Open( " 省级行政区 " , 0); if (rtn) { int count; // 重算范围 double totalLength = sfCls.CalTotalLength( true , null , out count, null ); if (totalLength > 0) { MessageBox.Show( " 成功，共有 " + count + " 条被计算。 " + " 实地长度是： " + totalLength); } else { MessageBox.Show( " 失败 " ); } // 关闭类 sfCls.Close(); } else { MessageBox.Show( " 打开简单要素类失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### Clear 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; SFeatureCls sfCls = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; bool rtn = sfCls.Open( " 省级行政区 " , 0); if (rtn) { rtn = sfCls.Clear(); if (rtn) { MessageBox.Show( " 清空简单要素类成功！ " ); } // 关闭类 sfCls.Close(); } else { MessageBox.Show( " 打开简单要素类失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### Close 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; SFeatureCls sfCls = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; bool rtn = sfCls.Open( " 省级行政区 " , 0); if (rtn) { MessageBox.Show( " 打开简单要素类成功！ " ); // 关闭类 sfCls.Close(); } else { MessageBox.Show( " 打开简单要素类失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### CopySet 方法示例

通过本方法，可以将查询结果集中的内容复制到同类型的类中。

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 定义变量 DataBase gdb = null ; QueryDef queryDef = new QueryDef(); RecordSet record = null ; SFeatureCls sfCls = null ; SFeatureCls sfCls1 = null ; Fields fields = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; bool rtn = sfCls.Open( " 省级行政区 " , 0); if (rtn) { sfCls1 = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; // 注意：这里 VecCls 与 VecCls1 属性结构相同 fields = sfCls.Fields; if (sfCls1.Create( "Test_AddSet2" , MapGIS.GeoObjects.GeomType.Reg, 0, 0, fields) > 0) { // 设置属性查询条件 queryDef.Filter = "' 人口数 '>10000" ; // 获取需要添加的结果集 record = sfCls.Select(queryDef); rtn = sfCls1.CopySet(record); if (rtn) { MessageBox.Show( " 复制集成功 " ); } else { MessageBox.Show( " 复制集失败 " ); } // 关闭类 sfCls1.Close(); } else { MessageBox.Show( " 创建简单要素类失败！ " ); } // 关闭类 sfCls.Close(); } else { MessageBox.Show( " 打开简单要素类失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

备注

1. 通过本方法，可以将查询结果集中的内容复制到同类型的类中；

2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Create(String,GeomType) 方法 示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 创建数据库中的要素类 SFeatureCls sfcls = new SFeatureCls(); Random aa = new Random(); int lran = aa.Next(1000); string LayerName = "lne" + lran; // 创建点类型的简单要素类 int id = sfcls.Create( "gdbp://MapGISLocal/world/sfcls/" + LayerName, MapGIS.GeoObjects.GeomType.Lin); if (id > 0) { MessageBox.Show( " 创建图层成功 " ); // 关闭类 sfcls.Close(); } else { MessageBox.Show( " 创建图层失败 " ); } |

#### Create(String,GeomType, Int32 ,Int32,Fields,String,String,String,Int32,Int32,Precision) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; // 定义变量 DataBase gdb = null ; SFeatureCls sfcls = null ; Random aa = new Random(); // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { int lran = aa.Next(1000); string LayerName = "Reg" + lran; // 打开简单要素类 sfcls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; // 创建点类型的简单要素类 int id = sfcls.Create(LayerName, MapGIS.GeoObjects.GeomType.Reg, 0, 0, null , null , null , null , 0, 1, null ); if (id > 0) { MessageBox.Show( " 创建图层成功 " ); } else { MessageBox.Show( " 创建图层失败 " ); } // 关闭类 sfcls.Close(); // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### Create(String, GeomType ,Int32,Int32,Fields) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; SFeatureCls sfcls = null ; Random aa = new Random(); // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { int lran = aa.Next(1000); string LayerName = "Reg" + lran; // 打开简单要素类 sfcls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; // 创建点类型的简单要素类 int id = sfcls.Create(LayerName, MapGIS.GeoObjects.GeomType.Reg, 0, 0, null ); if (id > 0) { MessageBox.Show( " 创建图层成功 " ); } else { MessageBox.Show( " 创建图层失败 " ); } // 关闭类 sfcls.Close(); // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### Delete 方法示例

查询到要素集，删除结果集中第一个要素。

| C# |
| --- |
| using MapGIS.GeoObjects.Att; using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; QueryDef queryDef = new QueryDef(); RecordSet record = null ; SFeatureCls sfCls = null ; Fields f = new Fields(); // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; if (sfCls.Open( " 省会城市 " , 0)) { queryDef.Filter = "id>1" ; // 获取需要添加的结果集 record = sfCls.Select(queryDef); // 移到查询结果集第一个要素 record.MoveFirst(); // 获取要素 ID 号 long id = record.CurrentID; // 删除该要素 bool rtn = sfCls.Delete(id); if (rtn) { MessageBox.Show( " 删除要素成功 " ); } else { MessageBox.Show( " 删除要素失败 " ); } // 关闭类 sfCls.Close(); // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开简单要素类失败！ " ); } } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### DelSubType 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); SFeatureCls sfCls = new SFeatureCls(gdb); if (gdb != null ) { // 删除要素 bool rtn = sfCls.DelSubType(65); if (rtn) { MessageBox.Show( " 删除要素成功 " ); } else { MessageBox.Show( " 删除要素失败 " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### Dispose() 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; SFeatureCls sfCls = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; bool rtn = sfCls.Open( " 省级行政区 " , 0); if (rtn) { MessageBox.Show( " 打开简单要素类成功！ " ); // 关闭类 sfCls.Close(); // 摧毁对象 sfCls.Dispose(); } else { MessageBox.Show( " 打开简单要素类失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### Get 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Att; using MapGIS.GeoObjects.Info; // 定义变量 DataBase gdb = null ; SFeatureCls sfCls = null ; // 对象空间信息 IGeometry geometry = null ; // 对象属性信息 Record record = null ; // 对象图形信息 GeomInfo geomInfo = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; bool rtn = sfCls.Open( " 省级行政区 " , 0); if (rtn) { // 获取对象 ID 为 2 的对象的所有信息 rtn = sfCls.Get(2, out geometry, out record, out geomInfo); if (rtn) { MessageBox.Show( " 获取成功 " ); } else { MessageBox.Show( " 获取失败 " ); } } else { MessageBox.Show( " 打开简单要素类失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

备注

1. 在一个简单要素类中可能有很多对象，此方法实现根据简单要素类中对象的 ID 来获取对象的信息，包括简单要素的几何信息，属性记录信息以及图形信息。

2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetAtt 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 DataBase gdb = null ; SFeatureCls sfCls = null ; Record record = null ; Fields fields = new Fields(); Field field = new Field(); // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; bool rtn = sfCls.Open( " 省级行政区 " , 0); if (rtn) { // 获取 ID=2 的对象属性信息 record = sfCls.GetAtt(2); // 取得属性结构对象中的字段数目 fields = record.Fields; int num = fields.Count; // 获取属性信息 for ( int i = 0; i < num; i++) { field = fields.GetItem(i); string name = field.FieldName; FieldType type = field.FieldType; switch (type) { case FieldType.FldBinary: break ; case FieldType.FldBlob: break ; case FieldType.FldByte: break ; case FieldType.FldString: { object val = null ; // 根据字段名获取值 val = record.get_FldVal(name); break ; } case FieldType.FldMap: object val1 = null ; val1 = record.get_FldVal(name); break ; } } } else { MessageBox.Show( " 打开简单要素类失败！ " ); } // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetDefValBySubType 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 定义变量 DataBase gdb = null ; object val = null ; // 打开数据库 gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); SFeatureCls sfCls = new SFeatureCls(gdb); if (gdb != null ) { // 打开简单要素类 sfCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; bool rtn = sfCls.Open( " 省级行政区 " , 0); val = sfCls.GetDefValBySubType(0, null ); if (val != null ) { MessageBox.Show( " 子类型对应的非子类型字段的缺省值为： " + val); } else { MessageBox.Show( " 获取失败。请确认该子类型有对应的非子类型字段。 " ); } // 关闭类 sfCls.Close(); // 关闭数据库，释放 gdb.Close(); gdb.Dispose(); } else { MessageBox.Show( " 打开地理数据库失败！ " ); } |

#### GetGeometry 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Att; Server svr = null ; IVectorCls VectorCls = null ; IGeometry _Geometry= null ; GeoPoints _GeoPoints = null ; GeoVarLine _GeoVarLine = null ; GeoLines _GeoLines = null ; ArcAnno _ArcAnno = null ; CircleAnno _CircleAnno = null ; ImageAnno _ImageAnno = null ; GeoPolygons _GeoPolygons = null ; GeoPolygon _GeoPolygon= null ; Dots dots2 = null ; Dot dot = null ; Dot3D _dot3D= null ; IGeoLine _GeoLine = null ; TextAnno _TextAnno = null ; // 变量初始化 svr = new Server(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); // 打开简单要素类 VectorCls = gdb.GetXClass(XClsType.SFCls) as IVectorCls; VectorCls.Open( " 中心线 " , 0); // 获取 ID=2 的对象空间信息 _Geometry = VectorCls.GetGeometry(2); GeometryType type = _Geometry.Type; if (_Geometry != null ) { MessageBox.Show( " 获取空间信息成功 " ); } else { MessageBox.Show( " 获取空间信息失败 " ); return ; } switch (type) { case GeometryType.Point: break ; case GeometryType.Points: { _GeoPoints = _Geometry as GeoPoints; int num = _GeoPoints.Count; for ( int i = 0; i < num; i++) { _dot3D = _GeoPoints.GetItem(i); double x = _dot3D.X; double y = _dot3D.Y; double z = _dot3D.Z; } break ; } case GeometryType.VarLine: { _GeoVarLine = _Geometry as GeoVarLine; dots2 = _GeoVarLine.Get2Dots(); int count = dots2.Count; for ( int a = 0; a < count; a++) { dot = dots2.GetItem(a); double x = dot.X; double y = dot.Y; } break ; } case GeometryType.Lines: { _GeoLines = _Geometry as GeoLines; int num1 = _GeoLines.Count; for ( int i = 0; i < num1; i++) { _GeoLine = _GeoLines.get_Item(i); dots2 = _GeoLine.Get2Dots(); int num2 = dots2.Count; for ( int j = 0; j < num2; j++) { dot = dots2.GetItem(j); double x = dot.X; double y = dot.Y; } } break ; } case GeometryType.Polygons: { _GeoPolygons = _Geometry as GeoPolygons; int num3 = _GeoPolygons.Count; for ( int k = 0; k < num3; k++) { _GeoPolygon = _GeoPolygons[k]; int CirNnm = _GeoPolygon.CircleNum; for ( int m = 0; m < CirNnm; m++) { _GeoLines = _GeoPolygon.Get(m); int LinNum = _GeoLines.Count; for ( int n = 0; n < LinNum; n++) { _GeoLine = _GeoLines.get_Item(n); dots2 = _GeoLine.Get2Dots(); // 取出各点的方法与上面类似 //.............. //.............. } } } break ; } case GeometryType.Polygon: break ; case GeometryType.Cir: break ; case GeometryType.Cir3: break ; case GeometryType.Ellipse: break ; // 解析线还包括：贝塞尔曲线 ...... case GeometryType.Arc: break ; case GeometryType.Arc3: break ; case GeometryType.Rect: break ; case GeometryType.Rect1: break ; case GeometryType.Spline: break ; case GeometryType.Bezier: break ; case GeometryType.Geometrys: break ; case GeometryType.Anno: { _TextAnno = _Geometry as TextAnno; _ArcAnno = _Geometry as ArcAnno; _CircleAnno = _Geometry as CircleAnno; _ImageAnno = _Geometry as ImageAnno; if (_TextAnno != null ) { // 获取注记对象的定位点 dot = _TextAnno.AnchorDot; double x = dot.X; double y = dot.Y; // 获取注记类型，具体有哪些类型详见枚举 meAnnType AnnType _AnnTye = _TextAnno.AnnType; // 获取文本内容 string Text = _TextAnno.Text; } // 其它几种注记类型，获取其相关信息与上面类似 //................ break ; } case GeometryType.Unknown: break ; } // 关闭类、数据库、断开数据源 VectorCls.Close(); gdb.Close(); svr.DisConnect(); } |

备注

1. 根据简单要素类中对象对应的 ID 取对应简单要素的几何信息；

2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetGeometryType 方法示例

| C# |
| --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoDataBase; Server svr = null ; SFeatureCls Sfcls = null ; GeometryType type; // 变量初始化 svr = new Server(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { SFeatureCls f = new SFeatureCls(); DataBase gdb = svr.OpenGDB( "world" ); // 打开简单要素类 Sfcls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; Sfcls.Open( " 水系 .WP" , 0); // 获取 ID=2 的对象的几何类型 type = Sfcls.GetGeometryType(2); if (type != GeometryType.Unknown) { MessageBox.Show( " 几何类型 " +type.ToString()); } else { MessageBox.Show( " 获取类型失败 " ); } // 关闭类、数据库、断开数据源 Sfcls.Close(); gdb.Close(); svr.DisConnect(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetInfo 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Info; Server svr = null ; IVectorCls VectorCls = null ; GeomInfo _geomInfo = null ; // 变量初始化 svr = new Server(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); // 打开简单要素类 VectorCls = gdb.GetXClass(XClsType.SFCls) as IVectorCls; VectorCls.Open( " 水系 .WP" , 0); // 获取 ID=2 的对象图形信息 _geomInfo = VectorCls.GetInfo(2); if (_geomInfo != null ) { MessageBox.Show( " 图形的库 ID ： " +_geomInfo.LibID); } else { MessageBox.Show( " 获取图形信息失败 " ); } // 关闭类、数据库、断开数据源 VectorCls.Close(); gdb.Close(); svr.DisConnect(); } |

备注

1. 根据简单要素类中对象对应的 ID 取对应简单要素的图形信息。

2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetMetadata 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Metadata; // 打开简单要素类 SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( @"gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /sfcls/ 省级行政区 " )) { GeoMetadata metaData = sfcls.GetMetadata( true ); if (metaData != null ) MessageBox.Show( " 成功获取元数据！ " ); else MessageBox.Show( " 获取失败！ " ); sfcls.Close(); } |

#### GetRect 方法示例

| C# |
| --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoDataBase; Server svr = null ; IVectorCls VectorCls = null ; Rect _Rect = null ; // 变量初始化 svr = new Server(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); // 打开简单要素类 VectorCls = gdb.GetXClass(XClsType.SFCls) as IVectorCls; VectorCls.Open( " 水系 .WP" , 0); // 获取 ID=2 的对象的矩形范围 _Rect = VectorCls.GetRect(2); if (_Rect != null ) { MessageBox.Show( " 获取范围： " +_Rect.XMin+ "," +_Rect.YMin+ " 至 " +_Rect.XMax+ "," +_Rect.YMax); } else { MessageBox.Show( " 获取范围失败 " ); } // 关闭类、数据库、断开数据源 VectorCls.Close(); gdb.Close(); svr.DisConnect(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetRect3D 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry3D; // 本方法适用于三维简单要素类数据 SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( @"gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 建筑模型 " )) { Rect3D rect3D = sfcls.GetRect3D(1); if (rect3D != null ) MessageBox.Show( " 成功获取到图形范围！ " ); else MessageBox.Show( " 获取失败！ " ); sfcls.Close(); } |

#### GetSIndexType 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开简单要素类 SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( @"gdbp://MapGisLocal/ 测试数据库 /sfcls/ 线图层 " )) { // 获取空间索引类型 SIndexType indexType= sfcls.GetSIndexType(); sfcls.Close(); } |

#### GetSubTypeName 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开简单要素类 SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( @"gdbp://MapGisLocal/ 测试数据库 /sfcls/ 线图层 " )) { // 获取子类型名称（需先设置子类型） string name = sfcls.GetSubTypeName(2); sfcls.Close(); } |

#### HasOpen 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( @"gdbp://MapGisLocal/ 测试数据库 /sfcls/ 线图层 " )) { // 判断该类是否打开 if (sfcls.HasOpen()) { MessageBox.Show( " 该类已打开！ " ); } else { MessageBox.Show( " 该类未打开！ " ); } sfcls.Close(); } |

#### HasSIndex 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( @"gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /sfcls/ 省级行政区 " )) { // 判断该类是否建立某种索引 if (sfcls.HasSIndex(SIndexType.RTree)) { MessageBox.Show( " 该类已建立 RTree 索引 " ); } else { MessageBox.Show( " 该类未建立 RTree 索引！ " ); } sfcls.Close(); } |

#### LengthToField(Boolean,Int32,Int32,LogEventReceiver) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( @"gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /sfcls/ 主要公路 " )) { int count=0; // 计算平面 ( 实地 ) 长度并保存到字段 （字段索引从 0 开始） int i = sfcls.LengthToField( true , 1, out count, null ); if (i>0) { MessageBox.Show( " 成功！ " ); } else { MessageBox.Show( " 失败！ " ); } sfcls.Close(); } |

#### LengthToField(Boolean,Int32) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( @"gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /sfcls/ 主要公路 " )) { // 计算平面 ( 实地 ) 长度并保存到字段 （字段索引从 0 开始） if (sfcls.LengthToField( true , 2)) { MessageBox.Show( " 成功！ " ); } else { MessageBox.Show( " 失败！ " ); } sfcls.Close(); } |

#### Near3D 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( @"gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 建筑模型 " )) { RecordSet rcdset = sfcls.Near3D( new Dot3D(62.62, 53.36, 8.28),10); if (rcdset == null || rcdset.Count == 0) { MessageBox.Show( " 未查询到结果！ " ); return ; } if (sfcls.LengthToField( true , 2)) { MessageBox.Show( " 成功！ " ); } else { MessageBox.Show( " 失败！ " ); } sfcls.Close(); } |

#### Open(String) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 方法一：通过 URL 打开简单要素类 IVectorCls VectorCls = null ; // 打开简单要素类 VectorCls = new SFeatureCls(); bool rtn = VectorCls.Open( "gdbp://MapGISLocal/changsha/sfcls/test" ); // 关闭数据 if (rtn) { MessageBox.Show( " 打开成功 " ); } else { MessageBox.Show( " 打开失败 " ); } VectorCls.Close(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

3. 可通过该方法，打开本地 6X 数据，在路径前加上 " file:/// " 即可。

#### Open(String,Int32) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 方式二：使用类名打开数据 Server svr = null ; IVectorCls VectorCls = null ; // 变量初始化 svr = new Server(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); VectorCls = new SFeatureCls(gdb); rtn= VectorCls.Open( " 中心线 " , 0); if (rtn) { MessageBox.Show( " 打开成功 " ); } else { MessageBox.Show( " 打开失败 " ); } VectorCls.Close(); gdb.Close(); svr.DisConnect(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Open(Int32,Int32) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 方式三：使用类 ID 打开数据 Server svr = null ; IVectorCls VectorCls = null ; // 变量初始化 svr = new Server(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); VectorCls = new SFeatureCls(gdb); // 打开 world 数据库中的水系 .WP 图层， id 为 52 rtn = VectorCls.Open(52, 0); if (rtn) { MessageBox.Show( " 打开成功 " ); } else { MessageBox.Show( " 打开失败 " ); } VectorCls.Close(); gdb.Close(); svr.DisConnect(); } |

#### ProjTrans(SRefData,SRefData,SFeatureCls,ElpTransParam) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.SpatialRef; // 待投影转换简单要素类 SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /sfcls/ 中国湖泊 " )) { // 获取源空间参考系 ID int SrID= sfcls.SrID; // 打开数据库，获取源空间参考对象 DataBase gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb == null ) return ; SRefData sreData = gdb.SpatialRefMng.Get(SrID); // 空间参考简单要素类 SFeatureCls SfclsSr = new SFeatureCls(); if (SfclsSr.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 世界地图 /sfcls/ 湖泊 " )) { // 目的参考系 ID int desSrId = SfclsSr.SrID; // 目的参考系 SRefData desSreData = gdb.SpatialRefMng.Get(desSrId); SFeatureCls dessfcls = new SFeatureCls(); // 创建投影转换结果简单要素类 if (dessfcls.Create( "gdbp://MapGisLocal/ 测试数据库 /sfcls/ 中国湖泊经纬度 " , sfcls.GeomType)<=0) return ; // 执行投影转换 if (sfcls.ProjTrans(sreData, desSreData, dessfcls, null )) { MessageBox.Show( " 转换成功！ " ); } SfclsSr.Close(); } sfcls.Close(); } |

备注

注意：免费云开发授权不支持投影转换功能

#### ProjTrans(SRefData,SFeatureCls,ElpTransParam) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 待投影转换简单要素类 SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /sfcls/ 中国湖泊 " )) { // 获取源空间参考系 ID int SrID = sfcls.SrID; // 打开数据库，获取源空间参考对象 DataBase gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 示例数据 " ); if (gdb == null ) return ; SRefData sreData = gdb.SpatialRefMng.Get(SrID); // 空间参考简单要素类 SFeatureCls SfclsSr = new SFeatureCls(); if (SfclsSr.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 世界地图 /sfcls/ 湖泊 " )) { // 目的参考系 ID int desSrId = SfclsSr.SrID; // 目的参考系 SRefData desSreData = gdb.SpatialRefMng.Get(desSrId); SFeatureCls dessfcls = new SFeatureCls(); // 创建投影转换结果简单要素类 if (dessfcls.Create( "gdbp://MapGisLocal/ 测试数据库 /sfcls/ 中国湖泊投影转换结果 " , sfcls.GeomType) <= 0) return ; // 执行投影转换 目的参考系、目的简单要素类、坐标系转换参数对象 if (sfcls.ProjTrans(desSreData, dessfcls, null )) { MessageBox.Show( " 转换成功！ " ); } SfclsSr.Close(); } sfcls.Close(); } |

#### ProjTrans(SRefData,SRefData,ElpTransParam) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.SpatialRef; // 待投影转换简单要素类 SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( "gdbp://MapGisLocal/ 测试数据库 /sfcls/ 中国湖泊 " )) { // 获取源空间参考系 ID int SrID = sfcls.SrID; // 打开数据库，获取源空间参考对象 DataBase gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 测试数据库 " ); if (gdb == null ) return ; SRefData sreData = gdb.SpatialRefMng.Get(SrID); // 空间参考简单要素类 SFeatureCls SfclsSr = new SFeatureCls(); if (SfclsSr.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 世界地图 /sfcls/ 湖泊 " )) { // 目的参考系 ID int desSrId = SfclsSr.SrID; // 目的参考系 SRefData desSreData = gdb.SpatialRefMng.Get(desSrId); SFeatureCls dessfcls = new SFeatureCls(); // 执行投影转换 源空间参考系、目的空间参考系、坐标系转换参数对象 if (sfcls.ProjTrans(sreData ,desSreData , null )) { MessageBox.Show( " 转换成功！ " ); } SfclsSr.Close(); } sfcls.Close(); } |

#### ProjTrans(SRefData,ElpTransParam) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.SpatialRef; // 待投影转换简单要素类 SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( "gdbp://MapGisLocal/ 测试数据库 /sfcls/ 主要河流 " )) { // 获取源空间参考系 ID int SrID = sfcls.SrID; // 打开数据库，获取源空间参考对象 DataBase gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 测试数据库 " ); if (gdb == null ) return ; SRefData sreData = gdb.SpatialRefMng.Get(SrID); // 空间参考简单要素类 SFeatureCls SfclsSr = new SFeatureCls(); if (SfclsSr.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 世界地图 /sfcls/ 湖泊 " )) { // 目的参考系 ID int desSrId = SfclsSr.SrID; // 目的参考系 SRefData desSreData = gdb.SpatialRefMng.Get(desSrId); SFeatureCls dessfcls = new SFeatureCls(); ElpTransParam para = new ElpTransParam(); // 执行投影转换 目的空间参考系、椭球体参数 if (sfcls.ProjTrans(desSreData, para)) { MessageBox.Show( " 转换成功！ " ); } SfclsSr.Close(); } sfcls.Close(); } |

#### ProjTrans(SRefData,SRefData) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.SpatialRef; // 待投影转换简单要素类 SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( "gdbp://MapGisLocal/ 测试数据库 /sfcls/ 主要河流 " )) { // 获取源空间参考系 ID int SrID = sfcls.SrID; // 打开数据库，获取源空间参考对象 DataBase gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 测试数据库 " ); if (gdb == null ) return ; SRefData sreData = gdb.SpatialRefMng.Get(SrID); // 空间参考简单要素类 SFeatureCls SfclsSr = new SFeatureCls(); if (SfclsSr.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 世界地图 /sfcls/ 湖泊 " )) { // 目的参考系 ID int desSrId = SfclsSr.SrID; // 目的参考系 SRefData desSreData = gdb.SpatialRefMng.Get(desSrId); SFeatureCls dessfcls = new SFeatureCls(); ElpTransParam para = new ElpTransParam(); // 执行投影转换 源空间参考系、目的空间参考系 if (sfcls.ProjTrans(sreData ,desSreData)) { MessageBox.Show( " 转换成功！ " ); } SfclsSr.Close(); } sfcls.Close(); } |

#### ProjTrans(SRefData) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.SpatialRef; // 待投影转换简单要素类 SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( "gdbp://MapGisLocal/ 测试数据库 /sfcls/ 主要河流 " )) { // 获取源空间参考系 ID int SrID = sfcls.SrID; // 打开数据库，获取源空间参考对象 DataBase gdb = DataBase.OpenByURL( "gdbp://MapGisLocal/ 测试数据库 " ); if (gdb == null ) return ; SRefData sreData = gdb.SpatialRefMng.Get(SrID); // 空间参考简单要素类 SFeatureCls SfclsSr = new SFeatureCls(); if (SfclsSr.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 世界地图 /sfcls/ 湖泊 " )) { // 目的参考系 ID int desSrId = SfclsSr.SrID; // 目的参考系 SRefData desSreData = gdb.SpatialRefMng.Get(desSrId); SFeatureCls dessfcls = new SFeatureCls(); ElpTransParam para = new ElpTransParam(); // 执行投影转换 目的空间参考系 if (sfcls.ProjTrans(desSreData )) { MessageBox.Show( " 转换成功！ " ); } SfclsSr.Close(); } sfcls.Close(); } |

#### Remove(DataBase,String) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 方式一：使用类名删除 Server svr = null ; // 变量初始化 svr = new Server(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); rtn=SFeatureCls.Remove(gdb, "Reg425" ); if (rtn) { MessageBox.Show( " 删除成功 " ); } else { MessageBox.Show( " 删除失败 " ); } gdb.Close(); } |

#### Remove(DataBase,Int32) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 方式二：使用类 ID 删除 Server svr = null ; // 变量初始化 svr = new Server(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); rtn = SFeatureCls.Remove(gdb, 64); if (rtn) { MessageBox.Show( " 删除成功 " ); } else { MessageBox.Show( " 删除失败 " ); } gdb.Close(); } |

#### Select 方法示例

1 、属性查询，对属性数据的查询。通过查询接口 QueryDef 下的属性 Filter 来实现。

2 、图形信息查询，对图形信息的查询。通过查询接口 QueryDef 下的属性 InfoFilter 来实现。

3 、空间查询：对于空间查询，最常用的是下面几种查询：

点查询：返回相关范围内最近的实体。通过查询接口 QueryDef 下的方法 SetNear 来实现。

矩形查询：查询符合给定矩形范围的简单要素集。通过查询接口 QueryDef 下的方法 SetRect 来实现。

多边形查询：查询符合给定多边形范围的简单要素集。通过查询接口 QueryDef 下的方法 SetSpatial 来实现 。

图形距离查询：查询图形距离范围内的简单要素。通过查询接口 QueryDef 下的方法 SetDistance 来实现。

4 、属性空间联合查询

属性空间联合查询：对图形信息的查询。通过查询接口 QueryDef 下的属性 Filter 和空间查询类型对应的方法来实现。

1 ：属性查询 , 对属性数据的查询。通过查询接口 QueryDef 下的属性 Filter 来实现。

| C# |
| --- |
| using MapGIS.GeoDataBase; // 定义变量 Server svr = null ; IVectorCls VectorCls = null ; RecordSet _RecordSet= null ; QueryDef _QueryDef = null ; // 变量初始化 svr = new Server(); _QueryDef = new QueryDef(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); VectorCls = new SFeatureCls(gdb); // 打开简单要素类 rtn = VectorCls.Open( " 行政区 .WP" , 0); // 设置属性查询条件 _QueryDef.Filter = "ID>2" ; // 查询要素 _RecordSet = VectorCls.Select(_QueryDef); if (_RecordSet != null ) { int num = _RecordSet.Count; MessageBox.Show( " 查询结果为 " + num); } else { MessageBox.Show( " 查询结果为空 " ); } // 关闭类、数据库、断开数据源 VectorCls.Close(); gdb.Close(); svr.DisConnect(); } |

2 、图形信息查询：对图形信息的查询。通过查询接口 QueryDef 下的属性 InfoFilter 来实现。

| C# |
| --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoDataBase; // 定义变量 Server svr = null ; IVectorCls VectorCls = null ; RecordSet _RecordSet = null ; QueryDef _QueryDef = null ; // 变量初始化 svr = new Server(); _QueryDef = new QueryDef(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); VectorCls = new SFeatureCls(gdb); // 打开简单要素类 rtn = VectorCls.Open( " 行政区 .WP" , 0); // 设置图形信息查询条件 : 填充颜色 _QueryDef.InfoFilter = "FillClr!=7" ; // 查询要素 _RecordSet = VectorCls.Select(_QueryDef); // 关闭类、数据库、断开数据源 if (_RecordSet != null ) { int num = _RecordSet.Count; MessageBox.Show( " 查询结果为 " + num); } else { MessageBox.Show( " 没查询 " ); } VectorCls.Close(); gdb.Close(); svr.DisConnect(); } |

3 、空间查询：方式一点查询

| C# |
| --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoDataBase; // 定义变量 Server svr = null ; IVectorCls VectorCls = null ; RecordSet _RecordSet = null ; Dot dot = null ; QueryDef _QueryDef = null ; // 变量初始化 svr = new Server(); _QueryDef = new QueryDef(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); VectorCls = new SFeatureCls(gdb); // 打开简单要素类 rtn = VectorCls.Open( " 行政区 .WP" , 0); // 设置点查询位置 dot = new Dot(114.5, 30.6); _QueryDef.SetNear(dot, 0.2, 0.4); // 查询要素 _RecordSet = VectorCls.Select(_QueryDef); if (_RecordSet != null ) { int num = _RecordSet.Count; MessageBox.Show( " 查询结果为 " + num); } else { MessageBox.Show( " 没查询 " ); } // 关闭类、数据库、断开数据源 VectorCls.Close(); gdb.Close(); svr.DisConnect(); } |

方式二：矩形查询

| C# |
| --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoDataBase; // 定义变量 Server svr = null ; IVectorCls VectorCls = null ; RecordSet _RecordSet = null ; Rect re= null ; QueryDef _QueryDef = null ; // 变量初始化 svr = new Server(); _QueryDef = new QueryDef(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); VectorCls = new SFeatureCls(gdb); // 打开简单要素类 rtn = VectorCls.Open( " 行政区 .WP" , 0); // 设置矩形查询条件 re= new Rect(114.4,30.4,114.5,30.6); // 空间查询模式。主要有四种 ：相交、外包矩形相交、相等、相离 _QueryDef.SetRect(re, SpaQueryMode.Intersect); // 查询要素 _RecordSet = VectorCls.Select(_QueryDef); if (_RecordSet != null ) { int num = _RecordSet.Count; MessageBox.Show( " 查询结果为 " + num); } else { MessageBox.Show( " 没查询 " ); } // 关闭类、数据库、断开数据源 VectorCls.Close(); gdb.Close(); svr.DisConnect(); } |

方式三：多边形查询

| C# |
| --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoDataBase; // 定义变量 Server svr = null ; IVectorCls VectorCls = null ; RecordSet _RecordSet = null ; QueryDef _QueryDef = null ; GeoPolygon _geom= null ; Dot3D dot1 = null ; // 变量初始化 svr = new Server(); _QueryDef = new QueryDef(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); VectorCls = new SFeatureCls(gdb); // 打开简单要素类 rtn = VectorCls.Open( " 行政区 .WP" , 0); // 设置多边形查询条件 _geom= new GeoPolygon(); // 构造多边形 Dots3D[] d1 = new Dots3D[1]; // 构造三点 Dots3D dots = new Dots3D(); dot1 = new Dot3D(114.6, 30.6, 0); dots.Append(dot1); dot1 = new Dot3D(114.2, 30.3, 0); dots.Append(dot1); dot1 = new Dot3D(114.4, 30.1, 0); dots.Append(dot1); d1[0]=dots; _geom.Dots=d1; // 空间查询模式。主要有四种 ：相交、外包矩形相交、相等、相离 _QueryDef.SetSpatial(_geom, SpaQueryMode.Contain); // 查询要素 _RecordSet = VectorCls.Select(_QueryDef); if (_RecordSet != null ) { int num = _RecordSet.Count; MessageBox.Show( " 查询结果为 " + num); } else { MessageBox.Show( " 没查询 " ); } // 关闭类、数据库、断开数据源 VectorCls.Close(); gdb.Close(); svr.DisConnect(); } |

方式四：图形距离查询

| C# |
| --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoDataBase; // 定义变量 Server svr = null ; IVectorCls VectorCls = null ; RecordSet _RecordSet = null ; GeoVarLine _line = null ; QueryDef _QueryDef = null ; // 变量初始化 svr = new Server(); _line = new GeoVarLine(); _QueryDef = new QueryDef(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); VectorCls = new SFeatureCls(gdb); // 打开简单要素类 rtn = VectorCls.Open( " 行政区 .WP" , 0); // 设置线图形查询条件 _line.Append( new Dot(114.3,30.6)); _line.Append( new Dot(114.5,30.2)); // 空间查询模式。主要有四种 ：相交、外包矩形相交、相等、相离 _QueryDef.SetDistance(_line,0.06); // 查询要素 _RecordSet = VectorCls.Select(_QueryDef); if (_RecordSet != null ) { int num = _RecordSet.Count; MessageBox.Show( " 查询结果为 " + num); } else { MessageBox.Show( " 没查询 " ); } // 关闭类、数据库、断开数据源 VectorCls.Close(); gdb.Close(); svr.DisConnect(); } |

4 、属性空间联合查询：属性 + 多边形

| C# |
| --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoDataBase; // 定义变量 Server svr = null ; IVectorCls VectorCls = null ; RecordSet _RecordSet = null ; QueryDef _QueryDef = null ; GeoPolygon _geom = null ; Dot3D dot1 = null ; // 变量初始化 svr = new Server(); _QueryDef = new QueryDef(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); VectorCls = new SFeatureCls(gdb); // 打开简单要素类 rtn = VectorCls.Open( " 行政区 .WP" , 0); // 设置属性 + 多边形查询条件 _geom = new GeoPolygon(); // 构造多边形 Dots3D[] d1 = new Dots3D[1]; // 构造三点 Dots3D dots = new Dots3D(); dot1 = new Dot3D(114.6, 30.6, 0); dots.Append(dot1); dot1 = new Dot3D(114.2, 30.3, 0); dots.Append(dot1); dot1 = new Dot3D(114.4, 30.1, 0); dots.Append(dot1); d1[0] = dots; _geom.Dots = d1; // 设置查询条件 // 空间查询模式。主要有四种 ：相交、外包矩形相交、相等、相离 _QueryDef.SetSpatial(_geom, SpaQueryMode.Contain); _QueryDef.Filter = "ID>=5 and ID<=10" ; // 查询要素 _RecordSet = VectorCls.Select(_QueryDef); if (_RecordSet != null ) { int num = _RecordSet.Count; MessageBox.Show( " 查询结果为 " + num); } else { MessageBox.Show( " 没查询 " ); } // 关闭类、数据库、断开数据源 VectorCls.Close(); gdb.Close(); svr.DisConnect(); } |

备注

1. 简单要素类支持空间查询、属性查询、空间与属性联合查询；

2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### SelectAllFeature 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开三维简单要素类 SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 建筑模型 " )) { // 当前要素类所有要素集合（仅支持面、体简单要素类） RecordSet rcdset = sfcls.SelectAllFeature(); if (rcdset == null || rcdset.Count == 0) { MessageBox.Show( " 未查询到结果 " ); } sfcls.Close(); } |

#### SelectToCls 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; SFeatureCls sfcls= new SFeatureCls (); if (sfcls.Open( "gdbp://MapGisLocal/ 测试数据库 /sfcls/ 世界河流 " )) { // 设置查询条件 QueryDef def = new QueryDef(); def.Filter = "CName=' 黄河 '" ; // 创建结果简单要素类 SFeatureCls desSfcls = new SFeatureCls(); if (desSfcls.Create( "gdbp://MapGisLocal/ 测试数据库 /sfcls/ 世界河流提取结果 " ,sfcls.GeomType)<=0) { MessageBox.Show( " 结果简单要素类创建失败，请检查是否同名！ " ); return ; } // 设置查询类型 SelectToClsOption selectToClsOption = new SelectToClsOption(); selectToClsOption.SetOption(SelToClsType.HasInfo, 1); // 提取对象 bool rtn = sfcls.SelectToCls(def, desSfcls, selectToClsOption); if (rtn) { MessageBox.Show( " 对象提取成功 " ); } else { MessageBox.Show( " 对象提取失败 " ); } // 关闭类 sfcls.Close(); desSfcls.Close(); } |

#### SetDefValBySubType 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; SFeatureCls sfcls= new SFeatureCls (); if (sfcls.Open( "gdbp://MapGisLocal/ 测试数据库 /sfcls/ 世界河流 " )) { // 设置子类型对应的非子类型字段的缺省值 if (sfcls.SetDefValBySubType(0, "FID1" , " 第一级 " )) { MessageBox.Show( " 成功！ " ); } else { MessageBox.Show( " 失败！ " ); } sfcls.Close(); } |

#### SetMetadata 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( "gdbp://MapGisLocal/ 测试数据库 /sfcls/ 世界河流 " )) { // 获取元数据 GeoMetadata matadata = sfcls.GetMetadata( false ); // 设置元数据 if (sfcls.SetMetadata(matadata)) { MessageBox.Show( " 成功！ " ); } else { MessageBox.Show( " 失败！ " ); } sfcls.Close(); } |

#### StatisticalField 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( "gdbp://MapGisLocal/ 测试数据库 /sfcls/ 世界河流 " )) { double vaule=0; // 获取某个字段的统计信息 if (sfcls.StatisticalField( " 长度 " , StatisticalType.FUNCTION_MAX, "" , out vaule) >= 0) { MessageBox.Show( " 世界河流中河流最长的长度为 " + vaule.ToString()); } else { MessageBox.Show( " 统计失败！ " ); } sfcls.Close(); } |

#### SubSet 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 定义变量 Server svr = null ; QueryDef QueryDef = null ; RecordSet Record = null ; SFeatureCls SFCls = null ; Fields Fields = null ; // 变量初始化 svr = new Server(); QueryDef = new MapGIS.GeoDataBase.QueryDef(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); // 打开简单要素类 SFCls = gdb.GetXClass(XClsType.SFCls) as SFeatureCls; SFCls.Open( " 水系 .WP" , 0); // 注意：这里 VecCls 与 VecCls1 属性结构相同 Fields = SFCls.Fields; // 设置属性查询条件 QueryDef.Filter = "id>250" ; // 获取需要添加的结果集 Record = SFCls.Select(QueryDef); rtn = SFCls.SubSet(Record); if (rtn) { MessageBox.Show( " 移除集成功 " ); } else { MessageBox.Show( " 移除集失败 " ); } // 关闭类、数据库、断开数据源 SFCls.Close(); gdb.Close(); svr.DisConnect(); } |

备注

1. 通过本方法，可以将查询记录集中包含的对象在类中移除； 2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ； 3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### SyncMetadata 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开简单要素类 SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( "gdbp://MapGisLocal/ 测试数据库 /sfcls/ 世界河流 " )) { // 同步元数据 sfcls.SyncMetadata(); sfcls.Close(); } |

#### Transfrom 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; // 定义变量 Server svr = null ; SFeatureCls VectorCls = null ; SRefData refdata = null ; SpatialRefMng srefMng = null ; TransParams transParams = null ; // 变量初始化 svr = new Server(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "worldSample" ); VectorCls = new SFeatureCls(gdb); // 打开简单要素类 rtn = VectorCls.Open( " 中心线 " , 0); transParams = new TransParams(); transParams.Angle = 5; // 设置原坐标点 Dot dot= new Dot(114.5,30.5); // 图形变换 rtn = VectorCls.Transfrom(transParams,dot, true ); if (rtn) { MessageBox.Show( " 图形变换成功 " ); } else { MessageBox.Show( " 图形变换失败 " ); } // 关闭类、数据库、断开数据源 VectorCls.Close(); gdb.Close(); svr.DisConnect(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Update 方法示例

| C# |
| --- |
| using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; Server svr = null ; IVectorCls VectorCls = null ; Record _Record = null ; GeoVarLine _GeoVarLine = null ; Dot Center = null ; LinInfo _LinInfo = null ; // 变量初始化 svr = new Server(); Center = new Dot(); _LinInfo = new LinInfo(); _Record = new Record(); _GeoVarLine = new GeoVarLine(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); VectorCls = new SFeatureCls(gdb); rtn = VectorCls.Open( " 中心线 " , 0); if (rtn) { // 给 ID 为 2 的对象更新信息 long Int = 2; // 更新对象属性记录 _Record= VectorCls.GetAtt(Int); _Record.set_FldVal( " 长度 " , 50); // 构建一个几何线 _GeoVarLine.Append( new Dot(114.9,30.2)); _GeoVarLine.Append( new Dot(114.3,30.6)); double step = 0.3; // 步长 // 根据步长 , 离散化解析线为折线点 _GeoVarLine.DisperseToDots(step); // 图形信息设置 int [] clr = new int [3]; clr[0] = 6; _LinInfo.OutClr = clr; // 将 ID 为 2 的线简单要素更新为一段红色的几何弧段，并把它属性记录中字段名为 “ID” 下对应的字段值改为 100 rtn=VectorCls.Update( Int , _GeoVarLine, _Record, _LinInfo); if (rtn) { MessageBox.Show( " 更新信息成功 " ); } else { MessageBox.Show( " 更新信息失败 " ); } // 关闭类、数据库、断开数据源 VectorCls.Close(); gdb.Close(); svr.DisConnect(); } } |

备注

1. 更新对象，包括更新对象的几何形态、属性记录值以及图形参数； 2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ； 3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### UpdateAtt 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; Server svr = null ; IVectorCls VectorCls = null ; Record _Record = null ; // 变量初始化 svr = new Server(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); VectorCls = new SFeatureCls(gdb); rtn = VectorCls.Open( " 中心线 " , 0); if (rtn) { // 给 ID 为 2 的对象更新信息 long Int = 2; // 更新对象属性记录 _Record = VectorCls.GetAtt(Int); _Record.set_FldVal( " 长度 " , 50); // 将 ID 为 2 的线，把它属性记录中字段名为 “ 长度 ” 下对应的字段值改为 50 rtn = VectorCls.UpdateAtt(Int, _Record); if (rtn) { MessageBox.Show( " 更新信息成功 " ); } else { MessageBox.Show( " 更新信息失败 " ); } // 关闭类、数据库、断开数据源 VectorCls.Close(); gdb.Close(); svr.DisConnect(); } } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### UpdateFields 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 打开简单要素类 SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( "gdbp://MapGisLocal/ 测试数据库 /sfcls/ 省会城市 .txt" )) { // 获取简单要素类属性结构 Fields fields = sfcls.Fields; Field fld = new Field(); fld.FieldName = " 新增字段 " ; fld.FieldLength = 255; fld.MskLength = 15; fld.FieldType = FieldType.FldString; // 添加字段 fields.AppendField(fld); // 更新属性结构 if (sfcls.UpdateFields(fields) > 0) { MessageBox.Show( " 更新成功！ " ); } else { MessageBox.Show( " 更新失败！ " ); } sfcls.Close(); } |

#### UpdateInfo(Int64,GeomInfo) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Info; Server svr = null ; IVectorCls VectorCls = null ; LinInfo _LinInfo = null ; // 变量初始化 svr = new Server(); _LinInfo = new LinInfo(); // 连接数据源，打开数据库 bool rtn = svr.Connect( "MapGISLocal" , "" , "" ); if (rtn) { DataBase gdb = svr.OpenGDB( "world" ); VectorCls = new SFeatureCls(gdb); rtn = VectorCls.Open( " 中心线 " , 0); if (rtn) { // 给 ID 为 2 的对象更新信息 long Int = 2; // 图形信息设置 int [] clr = new int [3]; clr[0] = 7; _LinInfo.OutClr = clr; // 补充：如果第三步打开的简单要素类为点类型， UpdateInfo 第二个参数传入的类型应为 PntInfo ；如果第三步打开的简单要素类为区类型， //UpdateInfo 第二个参数传入的类型应为 RegInfo rtn = VectorCls.UpdateInfo(Int, _LinInfo); if (rtn) { MessageBox.Show( " 更新信息成功 " ); } else { MessageBox.Show( " 更新信息失败 " ); } // 关闭类、数据库、断开数据源 VectorCls.Close(); gdb.Close(); svr.DisConnect(); } } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### UpdateInfo(GeomInfo,IGeomInfoFlag,GeomInfo,IGeomInfoFlag,QueryDef) 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Info; // 打开简单要素类 SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open("gdbp://MapGisLocal/ 测试数据库 /sfcls/ 世界河流 ")) { // 获取图形信息 LinInfo info = sfcls.GetInfo(1) as LinInfo; int[] color = new int[] { 6, 6, 6 }; // 设置更新颜色 info.OutClr = color; LinInfoFlag flag = new LinInfoFlag(); flag.OutPenColor1 = true; // 设置属性过滤条件 QueryDef def = new QueryDef(); def.Filter = "CName=' 黄河 '"; // 更新要素图形信息 if (sfcls.UpdateInfo(info, flag, null, null, def)) { MessageBox.Show(" 更新成功 !"); } else { MessageBox.Show(" 更新失败！ "); } sfcls.Close(); } |

## SpaRule类

- Kind: `class`
- API name: `SpaRule`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-SpaRule%E7%B1%BB.htm
- Content checksum: `80427a848c4f944a477fc768df8d5256ea5e147f368e84eff3d51d2ae0df7163`

## SpaRule 类

空间规则对象

| 父类 | 描述 |
| --- | --- |
| IRule | 规则基类接口 |

构造函数： public SpaRule();

构造函数： public SpaRule(SpaRule rule);

| 参数 | 描述 |
| --- | --- |
| rule | 空间规则对象 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Category | object | 可读写，保留字段 |
| Distance | double | 可读写，距离 |
| HelpString | string | 可读写，规则描述 |
| RefClsID | int | 可读写，类 ID |
| RefSubType | int | 可读写，子类型 |
| SpaRel | int | 可读写，空间参考系 ID |
| SubType | int | 可读写，子类型 |
| Type | RuleType | 只读，返回规则类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SpatialRefMng类

- Kind: `class`
- API name: `SpatialRefMng`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-SpatialRefMng%E7%B1%BB.htm
- Content checksum: `f4f06f14dea1cadb86bb58e5c417d3790700f0b280b2bf9e595143100596af1a`

## SpatialRefMng 类

空间参考系管理对象

构造函数： public SpatialRefMng(DataBase gdb);

| 参数 | 描述 |
| --- | --- |
| gdb | 地理数据库对象 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append ( SRefData info ) | int 成功返回空间参考系的 ID ，失败返回小于等于 0 | 新建空间参考系 | info ：参考系参数信息 |
| AppendEx( SRefData info ) | int 成功返回参考系 ID | 新建空间参考系 ( 如果已存在 , 则返回已存在的参照系 ID) | info ：参考系参数信息 |
| Delete ( int oid ) | bool 成功 / 失败 true/false | 删除空间参考系 | oid ：空间参考系 ID |
| Get ( int oid ) | SRefData 成功返回参考系参数信息 | 获取空间参考系 | oid ：空间参考系 ID |
| GetCount( SRefType refType ) | int 成功返回个数 | 返回数据库中指定分类空间参考系个数 | refType ：空间参考系类型 |
| GetID( string name ) | int 成功返回空间参考系 ID | 获取空间参考系 ID | name ：空间参考系名称 |
| GetSRefIDs ( SRefType refType ) | List<int> 成功返回 ID 列表 | 获取指定类型参考系 ID 列表 | refType ：空间参考系类型 |
| Update( int oid, SRefData info ) | bool 成功 / 失败 true/false | 更新空间参考系信息 | oid ：空间参考系 ID info ：空间参考系参数信息 |

### 示例

#### Append 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 变量定义 Server GDBSvr = null ; DataBase GDB = null ; SRefData SRefData = null ; SpatialRefMng srefMng = null ; // 变量初始化 GDBSvr = new Server(); SRefData = new SRefData(); // 连接数据源，打开数据库 GDBSvr.Connect( "MapGislocal" , "" , "" ); GDB = GDBSvr.OpenGDB( "DevelopDB" ); // 根据数据库接口查询空间参考集接口 srefMng = GDB.SpatialRefMng; // 设置要添加的参考系的信息 SRefData.SRSName = " 我的坐标系 " ; // 参考系名称 SRefData.Type = SRefType.PRJ; // 空间参照系类型， 3 ：投影平面直角 SRefData.Spheroid = SRefEPType.Beijing54; // 椭球体索引 SRefData.ProjType = SRefPrjType.Lambert_CC; // 空间数据投影类型索引 SRefData.ProjName = " 兰伯特等角圆锥 " ; SRefData.Lon = 1110000; // 中央经线 SRefData.Rate = 1; // 空间数据水平比例尺倒数 SRefData.Unit = SRefLenUnit.Meter; // 米（长度单位） // 向数据库中添加自己定义的参考系 int SrcID =srefMng.Append(SRefData); if (SrcID > 0) { MessageBox.Show( " 参照系创建成功 " ); } else { MessageBox.Show( " 参照系创建成功 " ); } // 关闭数据库、断开数据源连接 GDB.Close(); GDBSvr.DisConnect(); |

备注

1. 向数据库中添加新的空间参考系，在设置空间参考系信息的时候，对 SRefData 里有很多属性需要设置，它们的含义以及具体使用请详见 SRefData 。 2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Delete 方法示例

这里空间参考系的 ID ，可以通过如下方法得到：

1 ：当只知道数据库，要删除数据库中某个空间参考系的时候可以用方法 GetID 获取；

2 ：当知道类，要删除这个类对应的空间参考系的时候可以用属性 SrID 获取；

| C# |
| --- |
| using MapGIS.GeoDataBase; // 变量定义 Server GDBSvr = null ; DataBase GDB = null ; SpatialRefMng srefMng = null ; // 变量初始化 GDBSvr = new Server(); // 连接数据源，打开数据库 bool rtn = GDBSvr.Connect( "MapGislocal" , "" , "" ); if (!rtn) { MessageBox.Show( " 连接数据源失败 " ); return ; } GDB = GDBSvr.OpenGDB( "DevelopDB" ); // 根据数据库接口查询空间参考集接口 srefMng = GDB.SpatialRefMng; // 删除参考系 Id=2 的空间参照系 rtn=srefMng.Delete(2); if (rtn) { MessageBox.Show( " 参照系删除成功 " ); } else { MessageBox.Show( " 参照系删除成功 " ); } // 关闭数据库、断开数据源连接 GDB.Close(); GDBSvr.DisConnect(); |

#### Get 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 变量定义 Server GDBSvr = null ; DataBase GDB = null ; SRefData SRefData = null ; SpatialRefMng srefMng = null ; IVectorCls SfCls = null ; // 变量初始化 GDBSvr = new Server(); SRefData = new SRefData(); // 连接数据源，打开数据库 GDBSvr.Connect( "MapGislocal" , "" , "" ); GDB = GDBSvr.OpenGDB( "world" ); // 打开简单要素类 SfCls = new SFeatureCls(GDB); SfCls.Open( " 行政区 .WP" , 0); // 根据数据库接口查询空间参考集接口 srefMng = GDB.SpatialRefMng; // 获取打开的类的参考系 ID int SrcID = SfCls.SrID; if (SrcID > 0) { SRefData = srefMng.Get(SrcID); MessageBox.Show( " 投影类型名称是 " + SRefData.ProjName); } else { MessageBox.Show( " 参照系获取失败 " ); } // 关闭数据库、断开数据源连接 GDB.Close(); GDBSvr.DisConnect(); |

#### GetSRefIDs 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; // 变量定义 Server GDBSvr = null ; DataBase GDB = null ; SpatialRefMng srefMng = null ; SRefData SRefData = null ; // 变量初始化 GDBSvr = new Server(); SRefData = new SRefData(); // 连接数据源，打开数据库 bool rtn = GDBSvr.Connect( "MapGISlocal" , "" , "" ); if (!rtn) { MessageBox.Show( " 连接数据源失败 " ); return ; } // 打开数据库 GDB = GDBSvr.OpenGDB( "sample" ); srefMng = GDB.SpatialRefMng; // 获取地理坐标系的 ID 列表 List< int > refIDs = null ; refIDs = srefMng.GetSRefIDs(SRefType.JWD); if (refIDs != null ) { int cou = refIDs.Count; // 获取用户自定义坐标系的坐标信息 for ( int i = 0; i < cou; i++) { SRefData = srefMng.Get(refIDs[i]); string srsName = SRefData.SRSName; int id = SRefData.SRSID; MessageBox.Show( " 参照系的 ID ： " + id.ToString() + "\t" + " 参照系名称： " + srsName); } } // 关闭数据库、断开数据源连接 GDB.Close(); GDBSvr.DisConnect(); |

## STOID类

- Kind: `class`
- API name: `STOID`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-STOID%E7%B1%BB.htm
- Content checksum: `ec1b0e59ce4dc39b5442275732d788b02d5e50b689abef64bbb36c3350b13245`

## STOID 类

构造函数： public STOID();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| IsSure | bool | 是否确定 |
| OID | long | OID |
| RowID | int | 行 ID |
| StateID | int | 状态 ID |

## SvcInfo类

- Kind: `class`
- API name: `SvcInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-SvcInfo%E7%B1%BB.htm
- Content checksum: `5ea8cfe146144ea26ed89966e41277fac1cac1bde8bdeada6bda858f5928646e`

## SvcInfo 类

数据源信息对象

构造函数： public SvcInfo();

构造函数： public SvcInfo(SvcInfo dsInfo);

| 参数 | 描述 |
| --- | --- |
| dsInfo | 数据源信息对象 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DNSName | string | 可读写，数据源对应的服务名称 |
| IpAdd | string | 可读写，数据源服务器 IP 地址 |
| Name | string | 可读写，数据源名称 |
| Port | int | 可读写，端口号 |
| PtcType | int | 可读写，协议类型 |
| Type | ConnectType | 可读写，数据源类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | SvcInfo 数据源信息对象 | 复制 | 无 |
| Dispose() | void | 销毁对象 | 无 |

## TileHeadInfo类

- Kind: `class`
- API name: `TileHeadInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-TileHeadInfo%E7%B1%BB.htm
- Content checksum: `8133575853553a75f8edcdf536e002d40bb201b4ee5babfa3f1f9fcb8a7503a6`

## TileHeadInfo 类

瓦片头信息对象

构造函数： public TileHeadInfo();

### 字段

| 字段 | 类型 | 描述 |
| --- | --- | --- |
| bkClr | int | 背景色 |
| chgPal | bool | 是否使用调色板 |
| dOriginX | double | 左上角 x 坐标 |
| dOriginY | double | 左上角 y 坐标 |
| gifTransparentFlag | int | 透明标记 |
| groupSize | int | 大图裁剪时的大小（ 1024/2048/3096 ） |
| imgQuality | int | 瓦片质量 |
| jpgCompactRate | int | jpg 紧凑率 |
| lBeginLevel | int | 开始级数 |
| lEndLevel | int | 终止级数 |
| Levels | TileLevelInfo [] | 定义总级数为 20 级，超过此级数则无效 |
| lTileHeight | int | 瓦片高 ( 像素 ) |
| lTileType | int | 瓦片文件类型 1: GIF_IMAGE 2:PNG_IMAGE 3 JPG_IMAGE 在 OutDeviceBasedefine.h 中定义 |
| lTileWidth | int | 瓦片宽 ( 像素 ) |
| qualityMode | int | 图片生成质量 |
| sAuthor | string | 作者 |
| sRemark | string | 备注 |
| sTitle | string | 标题 |
| xMax | double | x 坐标最大值 |
| xMin | double | x 坐标最小值 |
| yMax | double | y 坐标最大值 |
| yMin | double | y 坐标最小值 |

## TileLevelInfo类

- Kind: `class`
- API name: `TileLevelInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-TileLevelInfo%E7%B1%BB.htm
- Content checksum: `1dbbfd8e3dd5c4c367ba75b3bab1993cdfc29faec1377e23509bd946a167224b`

## TileLevelInfo 类

瓦片分级信息

构造函数： public TileLevelInfo();

### 字段

| 字段 | 类型 | 描述 |
| --- | --- | --- |
| dScale | double | 当前级数的比例尺分母 |
| dxTileLogic | double | 当前网格每格逻辑大小 |
| dyTileLogic | double | 当前网格每格逻辑大小 |
| lBeginRow | int | 当前级要裁剪的开始行 ( 从 1 行开始，包含该行 ) |
| lEndRow | int | 当前级要裁剪的终止行 ( 包含该行 ) |
| tileLogicRect | Rect | 瓦片对应的逻辑范围 |

## TopoRule类

- Kind: `class`
- API name: `TopoRule`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-TopoRule%E7%B1%BB.htm
- Content checksum: `77bab2f2ed1ed331ede8bb94529b205370f539caae4c11680d4fd6408175806e`

## TopoRule 类

拓扑规则对象

| 父类 | 描述 |
| --- | --- |
| IRule | 规则基类接口 |

构造函数： public TopoRule();

构造函数： public TopoRule(TopoRule rule);

| 参数 | 描述 |
| --- | --- |
| rule | 拓扑规则对象 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Category | object | 可读写，保留字段 |
| DestClsID | int | 可读写，目的类 ID |
| DestSubType | int | 可读写，目的类子类型 |
| Guid | ValueType | 可读写，唯一标志码 |
| HelpString | string | 可读写，可读写，规则描述 |
| Name | string | 可读写，拓扑规则的名字 |
| OrigClsID | int | 可读写，原始类 ID |
| OrigSubType | int | 可读写，原始类子类型 |
| TopoType | TopoRuleType | 可读写，拓扑规则的类型 |
| Type | RuleType | 只读，返回规则类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## UpdateBuffer类

- Kind: `class`
- API name: `UpdateBuffer`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-UpdateBuffer%E7%B1%BB.htm
- Content checksum: `8db4f31881823af770b7e5f4ba7c983ee22b5c1ded99e53a43d12190cc84a7ff`

## UpdateBuffer 类

用于批量更新部分属性字段

构造函数： public UpdateBuffer(IVectorCls cls, short[] flds2Update);

| 参数 | 描述 |
| --- | --- |
| cls | 矢量类（简单要素类、注记类、对象类） |
| flds2Update | 更新的属性字段 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddRow( long OID, object[] flds2Update ) | bool | 添加行 | OID ：要素 OID flds2Update ：更新的属性字段 |
| Dispose() | void | 销毁对象 | 无 |
| FlushBuff() | bool | 批量更新 | 无 |

## UpdateBuff类

- Kind: `class`
- API name: `UpdateBuff`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/1-UpdateBuff%E7%B1%BB.htm
- Content checksum: `bdd355a7057acef58cb8b39de17e300b30707eeb19d8c7c988a088c2caf83e73`

## UpdateBuff 类

批量更新属性缓存对象

构造函数： public UpdateBuff();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，项数 |
| Fields | Fields | 只读，属性结构 |
| FldCount | int | 只读，字段数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddRow( STOID soid ) | int 成功返回序号，失败返回小于 0 | 添加 | soid ：项信息 |
| Close() | bool 成功 / 失败 true/false | 关闭 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetFldIdx( int index ) | short 成功返回字段序号，失败返回小于 0 | 获取字段序号 | index ：字段数组中元素下标 |
| GetFldVal( int index, short fldIdx ) | object 返回字段值 | 获取字段值 | index ：序号 fldIdx ：字段序号 |
| GetOID( int index ) | STOID 返回项信息对象 | 获取项信息 | index ：序号 |
| GetValBuf() | string 返回值 | 获取值 | 无 |
| Open( Fields flds, short[] fldinds ) | bool 成功 / 失败 true/false | 打开 | flds ：属性结构 fldinds ：字段 ID 列表 |
| Reset() | bool 成功 / 失败 true/false | 重置 | 无 |
| SetField( int fldIdx, string val ) | bool 成功 / 失败 true/false | 设置字段信息 | fldIdx ：字段序号 val ：字段值 |

## IBasCls接口

- Kind: `interface`
- API name: `IBasCls`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/2-IBasCls%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `c57a3f74e8c010fb0ce0cec52aeaf3992338b90115a95062368c5e313daa7c5f`

## IBasCls 接口

地理类对象基类接口

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ClsID | int | 只读，获取类 ID |
| ClsInfo | IXClsInfo | 只读，类信息 |
| ClsName | string | 可读写，类名 |
| ClsType | XClsType | 只读，获取类类型 |
| GDataBase | DataBase | 只读，获取地理数据库 |
| URL | string | 只读，获取类 URL |

## ISIndex接口

- Kind: `interface`
- API name: `ISIndex`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/2-ISIndex%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `58cc6836af158d80e93e6be4beb9758df189fdc6c7364e5143c1157c175972a3`

## ISIndex 接口

索引接口

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Type | SIndexType | 空间索引类型 |

## IVectorCls接口

- Kind: `interface`
- API name: `IVectorCls`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/2-IVectorCls%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `2ea1e0cfa07784dbe80ad30efd2e148c544b9572bf07f6dc2997da77a89dcd01`

## IVectorCls 接口

矢量类对象基类接口

| 接口 | 描述 |
| --- | --- |
| IBasCls | 地理类对象基类接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AliasName | string | 可读写，别名 |
| AttIndexList | List< AttIndexInfo > | 只读，属性索引列表 |
| Count | int | 只读，包含数据记录数 |
| DefaultSubTypeCode | int | 可读写，缺省子类型编码 |
| DsID | int | 只读，所属要素数据集 ID |
| Fields | Fields | 可读写，属性结构 |
| HasSubType | bool | 只读，是否有子类型 |
| ModelName | string | 可读写，模式名 |
| Range | Rect | 只读，数据范围 |
| Relations | List<int> | 只读，取参与的关系类 ID 列表 |
| ScaleX | double | 可读写， X 方向符号比 |
| ScaleY | double | 可读写， Y 方向符号比 |
| SrID | int | 可读写，引用空间参考系 ID |
| SubTypeFieldIndex | int | 只读，子类型字段索引 |
| SubTypeFieldName | string | 可读写，子类型字段名称 |
| SubTypes | SubTypes | 只读，子类型集 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddSet( RecordSet xset ) | bool 成功 / 失败 true/false | 追加集 | xset ：结果集对象 |
| Append( IGeometry geom, Record rcd, GeomInfo info ) | long 成功返回新添加的对象 OID ，失败返回小于等于 0 | 添加对象 | geom ：几何信息 rcd ：属性信息 info ：图形信息 |
| AppendSubType( SubType item ) | bool 成功 / 失败 true/false | 添加子类型 | item ：子类型对象 |
| BatUpdateAtt( short[] fldinds ) | UpdateBuffer | 构造用于批量更新部分属性字段的 UpdateBuffer 类，仅适用于简单要素类、注记类、对象类 | fldinds ：待更新字段的序号数组 |
| BeginBatch( BatchType type ) | bool 成功 / 失败 true/false | 开始批量操作标志 说明： 1 - type 为 UpdateAtt 表示批量修改属性； Append 表示批量添加要素。 2 - 一次批量操作，只能针对批量修改与 Append 的一种进行操作，不能两者同时进行。 3 - 在批量操作完成后需调用 EndBatch() 函数。 4 - 在 BeginBatch() 调用成功后，在调用 UpdateAtt 函数或者 Append 函数时，它们内部会进行 批量操作；如果未调用 BeginBatch() 或者调用失败，在调用 UpdateAtt 函数或者 Append 函数时， 它们内部会进行普通的操作（非批量）。 5 - 一次批量操作以 BeginBatch 表示开始， EndBatch 表示结束，中间只能针对一种批量操作函数。 | type ：批量操作类型 |
| CalRange() | bool 成功 / 失败 true/false | 重算范围 | 无 |
| Clear() | bool 成功 / 失败 true/false | 清空数据 | 无 |
| Close() | bool 成功 / 失败 true/false | 关闭类 | 无 |
| CopySet( RecordSet xset ) | bool 成功 / 失败 true/false | 复制集 | xset ：结果集对象 |
| CreateAttIndex( List<string> fldNames, bool isUnique, bool isClustered ) | bool 成功 / 失败 true/false | 重载 . 创建属性索引 | fldNames ：索引名称列表 isUnique ：是否唯一 isClustered ：是否聚合 |
| CreateAttIndex( string indexName, List<string> indexFieldList, AttIndexType indexType, bool isClustered, bool isPad, int fillFactor, out string error ) | bool 成功 / 失败 true/false | 重载 . 创建属性索引 | indexName ：索引名称 indexFieldList ：索引字段列表 indexType ：属性索引类型 isClustered ：是否聚合 isPad ：是否填充 fillFactor ：填充系数 error ：错误信息 |
| Delete( long oid ) | bool 成功 / 失败 true/false | 删除对象 | oid ：对象 OID |
| DelSubType( int code ) | bool 成功 / 失败 true/false | 删除子类型 | code ：子类型编码值 |
| DropAttIndex( string indexName, out string error ) | bool 成功 / 失败 true/false | 删除属性索引 | indexName ：要删除的索引的名称 error ：错误信息 |
| EndBatch() | bool 成功 / 失败 true/false | 批量操作标志关闭 说明： 1 - 只有在调用 BeginBatch() 成功后，该函数才有效。 2 - 在批量操作完成后需调用 EndBatch() 函数。 3 - 一次批量操作以 BeginBatch 表示开始， EndBatch 表示结束，中间只能针对一种批量操作函数。 | 无 |
| Get( long oid, out IGeometry geom, out Record rcd, out GeomInfo info ) | bool 成功 / 失败 true/false | 获取对象信息 | oid ：对象 OID geom ：几何信息【 out 】 rcd ：属性信息【 out 】 info ：图形信息【 out 】 |
| GetAtt( long oid ) | Record 成功返回对象属性信息 | 获取对象属性信息 | oid ：对象 OID |
| GetDefValBySubType( int code, string fldName ) | object 返回缺省值 | 获得子类型对应的非子类型字段的缺省值 | code ：子类型编码值 fldName ：属性字段名称 |
| GetDmnBySubType( int code, string fldName ) | int 成功返回域 ID ，失败返回小于 0 | 获得子类型对应的非子类型字段的域 ID | code ：子类型编码值 fldName ：属性字段名称 |
| GetGeometry( long oid ) | IGeometry 成功返回对象几何信息 | 获取对象几何信息 | oid ：对象 OID |
| GetInfo( long oid ) | GeomInfo 成功返回对象图形信息 | 获取对象图形参数信息 | oid ：对象 OID |
| GetRect( long oid ) | Rect 成功返回对象外包矩形 | 获取对象外包矩形 | oid ：对象 OID |
| GetSubTypeName( int code ) | String 子类型名称 | 通过子类型编码获得子类型名称 | code ：子类型编码值 |
| HasOpen() | bool 打开 / 未打开 true/false | 类是否已打开 | 无 |
| Open( string url ) | bool 成功 / 失败 true/false | 重载 . 打开类 | url ：类 URL |
| Open( string name, int verID ) | bool 成功 / 失败 true/false | 重载 . 打开类 | name ：类名 verID ：版本编号 ( 该参数用于离线编辑，要打开类的版本，同一个类可以有不同的版本以支持 版本编辑，原始版本为 1) |
| Open( int id, int verID ) | bool 成功 / 失败 true/false | 重载 . 打开类 | id ：类 ID verID ：版本编号 ( 该参数用于离线编辑，要打开类的版本，同一个类可以有不同的版本以支持 版本编辑，原始版本为 1) |
| Select( QueryDef def ) | RecordSet 成功返回查询结果集 | 查询 | def ：查询条件对象 |
| SetDefValBySubType( int code, string fldName, object obj ) | bool 成功 / 失败 true/false | 设置子类型对应的非子类型字段的缺省值 | code ：子类型编码值 fldName ：属性字段名称 obj ：缺省值 |
| SetDmnBySubType( int code, string fldName, int dmnID ) | bool 成功 / 失败 true/false | 设置子类型对应的非子类型字段的域 ID | code ：子类型编码值 fldName ：属性字段名称 dmnID ：域集 ID |
| SubSet( RecordSet xset ) | bool 成功 / 失败 true/false | 减去集 | xset ：结果集对象 |
| Update( long oid, IGeometry geom, Record rcd, GeomInfo info ) | bool 成功 / 失败 true/false | 更新对象 | oid ：对象 OID geom ：几何信息 rcd ：属性信息 info ：图形信息 |
| UpdateAtt( long oid, Record rcd ) | bool 成功 / 失败 true/false | 更新对象属性信息 | oid ：对象 OID rcd ：属性信息 |
| UpdateFields( Fields newVal ) | int >0: 属性结构设置成功 0: 属性结构设置失败 -14501 : 该类被打开多次，为保证数据安全，不允许执行该操作 -1506: 字段必须支持 NULL ，原记录集中该字段存在 NULL 值 -1505: 不能更新字段类型，因为该字段下设置了域值 -1504: 不能更新字段名，因为该字段下设置了域值 -1501: 字段不能被删除，因为该字段存在子类型 | 更新属性结构，建议用这个函数而不属性 | newVal ：新字段 |
| UpdateInfo( long oid, GeomInfo inf ) | bool 成功 / 失败 true/false | 更新对象图形信息 | oid ：对象 OID inf ：图形信息 |
| ValidateRule( int ruleID ) | List< RuleError > 返回错误列表，存放不符合规则的要素 | 验证该类是否符合指定规则 | ruleID ：规则 ID |

## IXClsInfo接口

- Kind: `interface`
- API name: `IXClsInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/2-IXClsInfo%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `52171825b85ef727f8aa0b0b2a6fb8be87494b1a574375155b2fd4bd4f849e36`

## IXClsInfo 接口

地理类信息基类接口

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DsID | int | 可读写，所属要素数据集 ID |
| ID | int | 只读，类 ID |
| Name | string | 可读写，类名称 |
| Owner | string | 只读，所有者 |
| Type | XClsType | 只读，类类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Load( byte[] b ) | bool 成功 / 失败 true/false | 用二进制字节流初始化 | b ：二进制字节流数组 |
| Save() | Byte[] 成功 / 失败 二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |

## AttIndexType枚举

- Kind: `enum`
- API name: `AttIndexType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-AttIndexType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `78d7d1204064a1182736ed9df0c1b19d2ce7f8cfe8660c273f498ffff5c24536`

## AttIndexType 枚举

属性索引类型

### 成员

| 成员 | 说明 |
| --- | --- |
| BitMap | 位图索引（ Oracle 有， SQL Server 无） |
| Normal | 常规索引（默认索引类型） |
| Unique | 唯一索引 |

## BatchType枚举

- Kind: `enum`
- API name: `BatchType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-BatchType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `2d13849b2c054065e3bdfb21566bfcb5efa5445ff8c92b74654fbe5cb2a2f10c`

## BatchType 枚举

批量操作类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Append | 添加操作 |
| None | 空操作 |
| UpdateAtt | 修改操作 |
| UpdateInfo | 修改 Info |

## ConnectType枚举

- Kind: `enum`
- API name: `ConnectType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-ConnectType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `fba22cc5015996b055e35db31d725a0df490b8384c49f7e26980247bbeeac709`

## ConnectType 枚举

数据源连接类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Custom | 用户自定义连接 |
| DBBeyon | BEYON 数据库型连接 |
| DBDB2 | IBM DB2 数据库型连接 |
| DBDm | 达梦数据库型连接 |
| DBGBase | GBASE 数据库型连接 |
| DBInf | INFORMIX 数据库型连接 |
| DBKbx | 金仓数据库型连接 |
| DBMySQL | MYSQL 数据库型连接 |
| DBOracle | ORACLE 数据库型连接 |
| DBPG | PG 数据库型连接 |
| DBSQL | SQL SERVER 数据库型连接 |
| DBSybase | SYBASE 数据库型连接 |
| Local | 本地文件库型连接 |
| Service | 服务型连接 |
| WebService | WebService |

## DBSFileIDType枚举

- Kind: `enum`
- API name: `DBSFileIDType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-DBSFileIDType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `2dbef9ec63d878c3179aced5c4b8693bdc93980d2a5b7ed8f3bf1980f0e09235`

## DBSFileIDType 枚举

IDF 标识类型

### 成员

| 成员 | 说明 |
| --- | --- |
| LogDat | 存放 " 数据集和要素类目录 ” 的 IDF 的标识 ,3 个 IDF 标识 |
| Sec | 存放 " 安全管理内容 ( 用户 / 角色信息表、用户 / 界色权限表 )" 的 IDF 的标识 ,2 个标识 |
| XClsDir | 存放 " 数据集和要素类目录 " 和索引的 IDF 的标识 ,2 个标识 |

## FileExtendMode枚举

- Kind: `enum`
- API name: `FileExtendMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-FileExtendMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `e6ac83503402fa97489cf5d49826bcc1f1ecff033cdc01065a8fae5cbe03467a`

## FileExtendMode 枚举

数据文件的增长类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Percentage | 按（百分比）增长 |
| Size | 按（大小）增长 |

## FileExtendUnit枚举

- Kind: `enum`
- API name: `FileExtendUnit`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-FileExtendUnit%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `156a6b58836c4b401ec801066fe8204ebf45262451e326273481e4c165fc9c80`

## FileExtendUnit 枚举

数据文件的增长单位

### 成员

| 成员 | 说明 |
| --- | --- |
| Gbyte | 按 GB 增长 |
| Mbyte | 按 MB 增长 |

## HDFType枚举

- Kind: `enum`
- API name: `HDFType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-HDFType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `db0615d69f19b3ab0510220c21eb7566825332d96b5cb03f0d6b8849ef0aeaf1`

## HDFType 枚举

HDF 文件类型

### 成员

| 成员 | 说明 |
| --- | --- |
| HDF_Data | HDF 数据文件 |
| HDF_Log | HDF 日志文件 |

## InvalidCharType枚举

- Kind: `enum`
- API name: `InvalidCharType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-InvalidCharType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `9fa02fefebcb74443aca8b467e714b5732abbcd0bb3d227866110d8b2a551ba4`

## InvalidCharType 枚举

非法字符类型

### 成员

| 成员 | 说明 |
| --- | --- |
| DataBaseName | 数据库名称 |
| DataBasePassword | 数据库密码 |
| XClsName | 类名称 |

## LogType枚举

- Kind: `enum`
- API name: `LogType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-LogType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `656fa425675aa2498eca2eb0da6aa402f0a9885c4df99089faeaf73f5da53b23`

## LogType 枚举

日志类型

### 成员

| 成员 | 说明 |
| --- | --- |
| LogOn | 登录日志 |
| LogSys | 系统日志 |
| LogUser | 用户日志 |

## MPGDBCapability枚举

- Kind: `enum`
- API name: `MPGDBCapability`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-MPGDBCapability%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `4fab5ce1545efaa72f021220e82029c7628f9d6c3bda67e7921654b11c610b32`

## MPGDBCapability 枚举

数据源支持的功能

### 成员

| 成员 | 说明 |
| --- | --- |
| compressCoor | 精简坐标 |
| createEncryptGDB | 创建加密数据库 |
| createGDB | 创建数据库 |
| different3DStorage | 不同的三维存储 |
| spatializeGDB | 空间数据库 |
| transactionalEdit | 事务编辑 |

## ProgressStatus枚举

- Kind: `enum`
- API name: `ProgressStatus`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-ProgressStatus%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `dbf41eaf1c47a9e3243530eeb2931ce4b5368a674b4784486b98fae07ef1ec8a`

## ProgressStatus 枚举

子步骤开始事件结果

### 成员

| 成员 | 说明 |
| --- | --- |
| Failed | 失败 |
| Succeeded | 成功 |

## RelCardType枚举

- Kind: `enum`
- API name: `RelCardType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-RelCardType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `4d7e8737a9a4405db3b35209dca4e982797f752952cce3d5a6875f047f82ad19`

## RelCardType 枚举

关系映射类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Card1_1 | 1 对 1 映射 |
| Card1_N | 1 对多映射 |
| CardN_N | 多对多映射 |

## RelNotifyType枚举

- Kind: `enum`
- API name: `RelNotifyType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-RelNotifyType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `c28cd972fa0481e9a6dbda6fbc1b12eaba0a2260cd86978b27d53ea640853f8e`

## RelNotifyType 枚举

关系通知类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Notify_Backward | 向后通知 |
| Notify_Both | 前后通知 |
| Notify_Forward | 向前通知 |
| Notify_None | 不通知 |

## RelType枚举

- Kind: `enum`
- API name: `RelType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-RelType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `b687bb26dfcedd40bf41235b8638992104c9a1edd8ee741626550e95bf9cd702`

## RelType 枚举

关系类型常量

### 成员

| 成员 | 说明 |
| --- | --- |
| Associate | 关联关系 |
| Composite | 组合关系 |
| Dependence | 依赖关系 / 引用关系 |
| Inherited | 继承关系 |
| Meta | 元关系 |

## RuleType枚举

- Kind: `enum`
- API name: `RuleType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-RuleType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `822ea4fe5fc1d63ae8258ae7ba34c884c7c9e95930c8041a507abf0742f14045`

## RuleType 枚举

规则类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Att | 属性规则 |
| E2E | 边 - 边连接规则 |
| E2N | 结点 - 边连接规则 |
| Rel | 关系规则 |
| Spa | 空间规则 |
| Topo | 拓扑规则 |
| Valid | 所有可用的规则 |

## S57ChartAttributeGroupType枚举

- Kind: `enum`
- API name: `S57ChartAttributeGroupType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-S57ChartAttributeGroupType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `3be519a96a51a8bb0a775a52f030960ead13f23bbaabb09bf2625b719da3e28f`

## S57ChartAttributeGroupType 枚举

S-57 物标属性分组

### 成员

| 成员 | 说明 |
| --- | --- |
| AttributeGroup_A | A 组 |
| AttributeGroup_B | B 组 |
| AttributeGroup_C | C 组 |

## S57ChartAttributeType枚举

- Kind: `enum`
- API name: `S57ChartAttributeType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-S57ChartAttributeType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `0b9e11c54cefc750068ab35d8d92efec8c7828abb4f4a038dcac391cdcafe2f9`

## S57ChartAttributeType 枚举

S-57 属性值类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Attribute_CodeString | 字符串型 ("A") |
| Attribute_Enum | 枚举类型 ("E") |
| Attribute_Float | 浮点型 ("F") |
| Attribute_FreeText | 任意字符串 ("S") |
| Attribute_Interger | 整数型 ("I") |
| Attribute_List | 列表型 ("L") |
| Attribute_None | 未定义 |

## S57ChartFeatureType枚举

- Kind: `enum`
- API name: `S57ChartFeatureType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-S57ChartFeatureType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `2b7a614bed64c41075e06f64b151a5ffd0ad4ccaf5b9787f4fac980a31327fc1`

## S57ChartFeatureType 枚举

S-57 物标分类

### 成员

| 成员 | 说明 |
| --- | --- |
| Feature_Cartographic | 制图物标 ("$") |
| Feature_Collection | 集合物标 ("C") |
| Feature_Geo | 地理物标 ("G") |
| Feature_Meta | 元物标 ("M") |
| Feature_None | 未定义 |

## S57DatasetType枚举

- Kind: `enum`
- API name: `S57DatasetType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-S57DatasetType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `d08634741671228a3f12ceec93806d4e1fd31855acb6ba78a722a79692e2caaa`

## S57DatasetType 枚举

S-57 海图物标要素数据集类型

### 成员

| 成员 | 说明 |
| --- | --- |
| S57Data_ATT | 属性数据集 |
| S57Data_Feature | 特征物标数据集 |
| S57Data_RS | 关联关系表数据集 |
| S57Data_UnKnown | 未知 |
| S57Data_VC | 链接节点数据集 |
| S57Data_VE | 矢量边数据集 |
| S57Data_VI | 孤立节点数据集 |
| S57Data_VTFE |  |
| S57Data_VTP | 孤立节点拓扑数据集 |

## S57ENCDataState枚举

- Kind: `enum`
- API name: `S57ENCDataState`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-S57ENCDataState%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `d2a9471cc1401c8c2e83d17600f0a664e915bfdbbeb6326affc36d54a1ebcf39`

## S57ENCDataState 枚举

ENC 数据状态

### 成员

| 成员 | 说明 |
| --- | --- |
| S57ENCDataState_Modified | 电子海图数据已更改 |
| S57ENCDataState_None | 电子海图数据未更改 |

## S57ENCDataTopoState枚举

- Kind: `enum`
- API name: `S57ENCDataTopoState`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-S57ENCDataTopoState%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `bbec64aaecc0036b1c1d64475568e56cf4d84eb084f620ddf2567fdc3805228e`

## S57ENCDataTopoState 枚举

ENC 数据拓扑状态

### 成员

| 成员 | 说明 |
| --- | --- |
| S57ENCDataTopo_Outofdate | 电子海图数据拓扑信息已过时 |
| S57ENCDataTopo_Uptodate | 电子海图数据拓扑信息已更新 |

## S57ObjectGeomType枚举

- Kind: `enum`
- API name: `S57ObjectGeomType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-S57ObjectGeomType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `85288be1ce485a1db8a2686a35efc42e81e3178576d6ad263611f847aad15a03`

## S57ObjectGeomType 枚举

S-57 物标对象几何类型

### 成员

| 成员 | 说明 |
| --- | --- |
| ObjectGeometryType_A | 几何面类型 |
| ObjectGeometryType_L | 几何线类型 |
| ObjectGeometryType_N | 纯属性表类型 |
| ObjectGeometryType_None | 未定义 |
| ObjectGeometryType_P | 几何点类型 |

## S57SeqType枚举

- Kind: `enum`
- API name: `S57SeqType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-S57SeqType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `a185201cc73a3e8c6e7a073c7c9d1e08220a8a2fdafd225974f1399de1e85e9d`

## S57SeqType 枚举

海图序列类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Seq_Default | 未指定 |
| Seq_FIDN | 物标标识序列 |

## SelToClsType枚举

- Kind: `enum`
- API name: `SelToClsType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-SelToClsType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `050b85c498912defa897479fffe9beca334ffa5146dd305e5b966e6b40df2f30`

## SelToClsType 枚举

查询要素类选项类型

### 成员

| 成员 | 说明 |
| --- | --- |
| CopyMode | 设置拷贝模式或者追加模式。 1 为使用拷贝模式提取，先清空原类中的所有记录，再提取， 0 为使用追加模式提取，提取出来的实体追加到目的类中 |
| CursorType | 设置集合游标 |
| HasContract | 设置是否产生实体对照字段存储原实体 ID 。 1 为产生， 0 为不产生 |
| HasInfo | 设置是否提取图形参数。 1 为提取图形参数， 0 为提取图形参数， 提取出来的实体使用缺省的图形参数，颜色是黑的 |
| NoAtt | 设置是否提取要素属性。 1 为不提取， 0 为提取 |
| UnKnown | 未知 |
| UseCluster | 设置数据提取方式。 1 为使用聚集数据提取，提出的数据是一圈一圈的， 0 为使用真实的数据提取，提出的数据保持原来的引用关系 |
| UseOrigObjID | 设置是否使用原实体 ID 提取。 1 为使用原实体 ID 提取，提取出的实体号和原类中的实体号保持一致，适用于离线编辑， 0 为重新给提取出的实体编号，提取出的实体号和原类中的实体号可能不同 |

## SetCursorType枚举

- Kind: `enum`
- API name: `SetCursorType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-SetCursorType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `d4be3c74f7fb826c5ba9bd8828be122ff4443fde5387e377ca4e91eb085e820f`

## SetCursorType 枚举

记录集游标类型。主要分为向前向后游标和只向前游标，只有向前游标才能缓存数据。

### 成员

| 成员 | 说明 |
| --- | --- |
| ForwardBackward | 向前向后游标。该游标不缓存任何数据，遍历速度最慢。查询时不指定游标时默认为此游标。 |
| ForwardCacheAll | 向前游标 , 缓存所有数据。目前效果和 ForwardCacheSpaAtt 一样。 |
| ForwardCacheAtt | 向前游标 , 只缓存属性数据。如果只获取属性数据，则选择该 种游标效率较高。 |
| ForwardCacheOIDOnly | 向前游标 , 只缓存要素 OID 。 |
| ForwardCacheSpa | 向前游标 , 只缓存空间数据。目前该游标和 ForwardOnly 游标效果一致。 |
| ForwardCacheSpaAll | 向前游标 , 缓存所有空间数据。 |
| ForwardCacheSpaAtt | 向前游标 , 同时缓存空间数据和属性数据。如果要同时获取空间和属性数据，则该 选择该种游标效率较高。 |
| ForwardOnly | 向前游标。记录集上的游标只能向前移动，即只能 MoveNext() 不能 MovePre() 。该游标会缓存空 空间信息，在遍历空间信息时一般使用该游标。 |

## SIndexType枚举

- Kind: `enum`
- API name: `SIndexType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-SIndexType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `82ec05a819ca9b8db4971c7707c38c591ac5761448cd15909b43378233d8f144`

## SIndexType 枚举

空间索引类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Aggregation | 聚集索引 |
| Cache | 缓存索引 |
| FrameNo | 图幅索引 |
| PGGIST |  |
| RTree | R 数索引 |
| UnionRect | DBMS 索引 (xmin,ymin,xmax,ymax 字段建联合索引 ) |
| UnionRectExt | 要素外包索引 |
| Unknown | 未知类型 |

## SpaQueryMode枚举

- Kind: `enum`
- API name: `SpaQueryMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-SpaQueryMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `a95c630d08d8cace3114e8473b3d317b3890b30a6255d91878791260bcaa61e7`

## SpaQueryMode 枚举

空间查询模式

### 成员

| 成员 | 说明 |
| --- | --- |
| Contain | 所查询的要素实体（点、线、区）完全在查询条件（区、多边形）中 |
| DisJoint | 所查询的要素实体（点、线、区）完全在查询条件（区、多边形）外 |
| Intersect | 所查询的要素实体（点、线、区）与查询条件（区、多边形）相交或在查询条件中 |
| MBRIntersect | 所查询的要素实体（点、线、区）的最小外包矩形与查询条件（区、多边形）相交或在查询条件中 |

## SRefClass枚举

- Kind: `enum`
- API name: `SRefClass`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-SRefClass%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `c24078e06a37b76819033f2129c2c2fb5557bb45ac79d0110df4455063fdc6bf`

## SRefClass 枚举

空间参照系类别

### 成员

| 成员 | 说明 |
| --- | --- |
| All | 所有 |
| BeiJing54_100W | 1:100 万 _ 北京 54 |
| BeiJing54_10W | 1:10 万 _ 北京 54 |
| BeiJing54_1W | 1:1 万 _ 北京 54 |
| BeiJing54_20W | 1:20 万 _ 北京 54 |
| BeiJing54_25W | 1:25 万 _ 北京 54 |
| BeiJing54_2P5W | 1:2.5 万 _ 北京 54 |
| BeiJing54_50W | 1:50 万 _ 北京 54 |
| BeiJing54_5K | 1:5000_ 北京 54 |
| BeiJing54_5W | 1:5 万 _ 北京 54 |
| BeiJing54_Gauss_3 | 高斯大地坐标系 _ 北京 54,3 度带 |
| BeiJing54_Gauss_6 | 高斯大地坐标系 _ 北京 54,6 度带 |
| BeiJing54_LonLat | 地理坐标系 ( 北京 ) |
| China | 中国地图 |
| Default | 缺省参照系 |
| Province | 分省地图 |
| XiAn_100W | 1:100 万 _ 西安 |
| XiAn_10W | 1:10 万 _ 西安 |
| XiAn_1W | 1:1 万 _ 西安 |
| XiAn_20W | 1:20 万 _ 西安 |
| XiAn_25W | 1:25 万 _ 西安 |
| XiAn_2P5W | 1:2.5 万 _ 西安 |
| XiAn_50W | 1:50 万 _ 西安 |
| XiAn_5K | 1:5000_ 西安 |
| XiAn_5W | 1:5 万 _ 西安 |
| XiAn_Gauss_3 | 高斯大地坐标系 _ 西安 80,3 度带 |
| XiAn_Gauss_6 | 高斯大地坐标系 _ 西安 80,6 度带 |
| XiAn_LonLat | 地理坐标系 ( 西安 ) |

## StatisticalType枚举

- Kind: `enum`
- API name: `StatisticalType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-StatisticalType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `bd457a1433c5e72f8de05ef518620215f38c03d2ccfa07d1206040e043a71050`

## StatisticalType 枚举

StatisticalField 函数使用：获取某个字段的统计信息方法枚举

### 成员

| 成员 | 说明 |
| --- | --- |
| FUNCTION_AVG | 求平均 |
| FUNCTION_COUNT | 求个数 |
| FUNCTION_MAX | 最大值 |
| FUNCTION_MAX_OID | 最大 OID |
| FUNCTION_MIN | 最小值 |
| FUNCTION_SUM | 求和 |

## TopoRuleType枚举

- Kind: `enum`
- API name: `TopoRuleType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-TopoRuleType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `7a3c1c03dd85d4dc0878e959ba9ecabe66901f53c3c521b1751f59030b7e118e`

## TopoRuleType 枚举

拓扑规则类型

### 成员

| 成员 | 说明 |
| --- | --- |
| AreaBoundaryCoveredByAreaBoundary | 区边线必须被另一个类的区边线覆盖 |
| AreaBoundaryCoveredByLine | 区边线必须被另一个类的线覆盖 |
| AreaContainPoint | 区内部必须包含另一个类的点 |
| AreaCoveredByArea | 区必须被另一个类的区覆盖 |
| AreaCoveredByAreaClass | 区必须被另一个类的单一的区覆盖 |
| AreaCoveredByEachOther | 区必须被另一个类的区相互覆盖 |
| AreaNoGaps | 区和区之间不能有缝隙 |
| AreaNoOverlap | 区和区之间不能重叠 |
| AreaNoOverlapArea | 区不能被另一个类的区重叠 |
| LineCoveredByAreaBoundary | 线必须被另一个类的区边线覆盖 |
| LineCoveredByLineClass | 线必须被另一个类的线覆盖 |
| LineEndPointCoveredByPoint | 线端点必须被另一个类的点覆盖 |
| LineNoDangles | 线没有悬点 |
| LineNoIntersection | 线和线之间不能相交 |
| LineNoIntersectOrInteriOrTouch | 线不能自相交或者接触 |
| LineNoMultiPart | 线只能是单线 |
| LineNoOverlap | 线和线之间不能重叠 |
| LineNoOverlapLine | 线不能和另一个类的线重叠 |
| LineNoPseudos | 线没有假点 |
| LineNoSelfIntersect | 线不能自相交 |
| LineNoSelfOverlap | 线不能自重叠 |
| PointCoveredByAreaBoundary | 点必须在另一个类的区边线上 |
| PointCoveredByLine | 点必须在另一个类的线上 |
| PointCoveredByLineEndPoint | 点必须在另一个类的线端点上 |
| PointProperlyInsideArea | 点必须在另一个类的区内部 |
| TopoRuleAny | 任意类型 |

## VerAccessType枚举

- Kind: `enum`
- API name: `VerAccessType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-VerAccessType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `eab456c8edfd46259e5281b360f985f935f50e0e86dd121d82d9907a7382b129`

## VerAccessType 枚举

版本访问级别类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Private | 私有 |
| Protected | 受保护 |
| Public | 公有 |

## XClsEnumType枚举

- Kind: `enum`
- API name: `XClsEnumType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-XClsEnumType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `1552fe94177f5f33c7f60db38e662840d4282f08dbe148beff0a70a90190abeb`

## XClsEnumType 枚举

类枚举类型

### 成员

| 成员 | 说明 |
| --- | --- |
| All | 枚举所有 |
| Archived | 枚举归档对象 |
| Versioned | 枚举版本化对象 |

## XClsType枚举

- Kind: `enum`
- API name: `XClsType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase/4-XClsType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `6585a9d60641f81fc54781e235c09fadd6895415db50ca87626fbc3fb36110c8`

## XClsType 枚举

地理数据类类型

### 成员

| 成员 | 说明 |
| --- | --- |
| ACls | 注记类 |
| AddrBase | 地名库 |
| AddrCode | 地址编码 |
| CADCls | CAD 类 |
| FCls3D | 三维要素类 |
| Fds | 要素数据集 |
| Fds3D | 三维数据集 |
| GNet | 几何网络 |
| Loc | 定位数据集 |
| MapSet | 地图集 |
| MosaicDS | 镶嵌数据集 |
| MTCAT | 元数据库 |
| MTDS | 元数据集 |
| OCls | 对象类 |
| PointCloud | 点云数据 |
| Rcat | 栅格目录 |
| RCls | 关系类 |
| Rds | 栅格数据集 |
| SFCls | 简单要素类 |
| SFCls3D | 三维简单要素类 |
| TIN | TIN 数据集 |
| Unknown | 未知 |
