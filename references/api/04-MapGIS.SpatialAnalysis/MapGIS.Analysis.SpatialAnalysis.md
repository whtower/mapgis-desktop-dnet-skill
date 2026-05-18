# MapGIS.Analysis.SpatialAnalysis

- Assembly: `04-MapGIS.SpatialAnalysis`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.Analysis.SpatialAnalysis命名空间

- Kind: `namespace`
- API name: `MapGIS.Analysis.SpatialAnalysis`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/0-MapGIS.Analysis.SpatialAnalysis%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `f80743e557335c34c3684a35b311978baa95fea71afe72d6626b00da400e2756`

# MapGIS.Analysis.SpatialAnalysis 命名空间

空间分析组件，主要用于进行空间运算和 buffer 分析以及拓扑查错等空间分析。

| 类 | 说明 |
| --- | --- |
| BufferOption | 空间 Buffer 分析参数类 |
| GSQLBlock | GSQL 模块 |
| OverlayOption | 空间叠加 / 裁剪的参数 |
| RegTopoCheckOption | 区拓扑错误检查开关 |
| RegTopoErrorInfo | 区拓扑错误信息 |
| SpatialAnalysis | 空间分析类 |
| SpatialAnalysisEx | 空间分析扩展 |
| SPBufferOption | 空间缓冲参数设置 |
| SPClipLineOption | 剪断线参数设置 |
| SPDeleteIdenticalOption | 删除重复线参数设置 |
| SPDissolveOption | 空间分析融合区参数 |
| SPEliminateRegOption | 消除区参数设置 |
| SPJoinEdgeOption | 接边参数设置 |
| SPLayerOIdPair | 区信息 ( 用于融合图元参数和剪除图元参数 ) |
| SPLinkLineOption | 连接线参数设置 |
| SPMuringBufferOption | 多环缓冲区参数 |
| SPOverlayOption | 空间叠加 / 裁剪的参数 |
| SPOverlayWhereClause | 叠加分析过滤条件 |
| SPRebuildOption | 区拓扑参数设置 |
| SPTopologyChecker | 空间分析拓扑检查类 |
| SPTopologyCheckParameter | 空间分析拓扑处理参数类 |
| SPTopologyEditor | 拓扑编辑类 |
| SPTopologyErrorFix | 空间分析拓扑错误管理修复类 |
| SPTopologyErrorFixParameter | 空间分析拓扑错误修复参数类 |
| SPTopologyErrorInfo | 空间分析拓扑错误信息类 |
| SPTopologyErrorManager | 空间分析拓扑错误管理类 |
| SPTopologyRuleTranslator | 空间分析拓扑规则翻译类 |
| TopoChecker | 拓扑检查类 |
| TopoCheckOption | 拓扑错误检查开关 |
| TopoErrorInfo | 拓扑错误信息 |
| TopoOperation | 拓扑操作类 |
| TopoOptionItem | 拓扑操作项 |
| TopoSFCls | 简单要素类的拓扑构建类 |

| 委托 | 说明 |
| --- | --- |
| CallBackHandle | 空间分析回调事件委托 |

| 枚举 | 说明 |
| --- | --- |
| BufferLineSideType | 缓冲区线段类型 |
| BufJointType | Buffer 拐角类型 |
| ClipLineMode | 剪断线模式 |
| ClipRefMode | 剪断线引用方式 |
| EliminateMode | 消除模式 ( 后期扩展 ) |
| GSQLOperType | 空间分析查询 / 判别方法 |
| LinkLinesunionflag | 按属性自动连接线时连接线的类型 |
| OverlayAttOptType | 空间叠加 / 裁剪属性操作类型 |
| OverlayInfoOptType | 空间叠加 / 裁剪图形操作类型 |
| OverlayType | 空间叠加 / 裁剪操作类型 |
| RegTopErrType | 区拓扑错误类型 |
| SPClipLineMode | 剪断线模式 ( 应用于全图自动剪断线新算法 SP_ClipLine 的参数中 ) |
| SPTopologyErrorFixType | 拓扑错误修复类型 |
| SPTopologyRuleType | 空间分析拓扑规则类型 |
| TopErrType | 拓扑错误类型 |

## BufferOption类

- Kind: `class`
- API name: `BufferOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-BufferOption%E7%B1%BB.htm
- Content checksum: `6afb5987d027892107c7928510ae96e8048e2b217401da07fb11ae478d8e37e1`

## BufferOption 类

空间 Buffer 分析参数类

构造函数： public BufferOption();

构造函数： public BufferOption(

double leftRad,

double rightRad,

bool isByAtt,

string fldName,

BufJointType angleType,

bool isDynPrj,

double dynPrjRad,

bool isDissolve,

bool showProgress

);

| 参数 | 描述 |
| --- | --- |
| leftRad | 左侧半径 |
| rightRad | 右侧半径 |
| isByAtt | 是否根据属性缓冲 |
| fldName | 可变半径字段 |
| angleType | 拐角类型 |
| isDynPrj | 是否动态投影 |
| dynPrjRad | 动态投影时的半径 |
| isDissolve | 缓冲区是否合并 |
| showProgress | 是否显示进度条 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AngleType | BufJointType | 可读写，拐角类型 |
| DynPrjRad | double | 可读写，采用动态投影时的半径 , 当 IsDynPrj 为 true 时有效 |
| FldName | string | 可读写，可变半径字段 |
| IsByAtt | bool | 可读写，根据属性字段设置缓冲区半径 , 当为 true 时 ,LeftRad 以及 RightRad 无效 |
| IsDissolve | bool | 可读写，缓冲区是否合并 |
| IsDynPrj | bool | 可读写，是否动态投影 |
| IsShowProgress | bool | 可读写，是否显示进度条 |
| LeftRad | double | 可读写，左侧半径 |
| RightRad | double | 可读写，右侧半径 |

## GSQLBlock类

- Kind: `class`
- API name: `GSQLBlock`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-GSQLBlock%E7%B1%BB.htm
- Content checksum: `07c402a31bde6c0cbbcd68f20ecde62ef6cdec1f8465be0039ea30e26bdd611a`

## GSQLBlock 类

GSQL 模块

构造函数： public GSQLBlock();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| BindParameter( int paramInd, Type type, object val ) | bool 成功返回 true ，失败返回 false | 绑定参数 | paramInd ：参数设置 type ：类型 val ：值 |
| BindSet( RecordSet xset ) | int 成功返回大于 0 ，失败返回小于等于 0 | 绑定结果集 | xset ：结果集对象 |
| CreatEnv( DataBase gdb, DataBase tmpgdb ) | int 成功返回大于 0 ，失败返回小于等于 0 | 分配 GSQL 环境 | gdb ：地理数据库对象 tmpgdb ：需要分配的地理数据库对象 |
| Dispose() | 无 | 销毁对象 | 无 |
| Error() | int 成功返回大于 0 ，失败返回小于等于 0 | 取错误码 | 无 |
| Execute( int index ) | int 成功返回大于 0 ，失败返回小于等于 0 | 执行 GSQL 语句 | 无 |
| ExecuteDirect( string sqlClause ) | int 成功返回大于 0 ，失败返回小于等于 0 | 直接执行 GSQL 语句 | sqlClause ： GSQL 语句 |
| GetErrStr( out string errStr ) | int 成功返回大于 0 ，失败返回小于等于 0 | 取错误信息 | errStr ：【输出】错误信息 |
| GetVal( out double Val ) | int 成功返回大于 0 ，失败返回小于等于 0 | 取值 | Val ：【输出】 double 值 |
| Prepare( string sqlClause ) | int 成功返回大于 0 ，失败返回小于等于 0 | 准备执行 GSQL 语句 | sqlClause ： GSQL 语句 |
| ReleaseEnv() | 无 | 释放 GSQL 环境 | 无 |

## OverlayOption类

- Kind: `class`
- API name: `OverlayOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-OverlayOption%E7%B1%BB.htm
- Content checksum: `fad3e39d1522c4c542110de9b9d48f6b954d0dc4758590aaa0afe63eb242e265`

## OverlayOption 类

空间叠加 / 裁剪的参数

构造函数： public OverlayOption();

构造函数： public OverlayOption(

OverlayType oType,

bool cleanNode,

bool validReg,

bool labelPnt,

OverlayAttOptType attOpr,

OverlayInfoOptType grhOpr);

| 参数 | 描述 |
| --- | --- |
| oType | 叠加类型 |
| cleanNode | 是否进行节点平差 |
| validReg | 是否检查区的合法性 |
| labelPnt | 是否采用 label 点 |
| attOpr | 属性操作 |
| grhOpr | 公有部分图形参数操作 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AttOptType | OverlayAttOptType | 可读写，属性操作类型 （即裁剪后的结果简单要素类是否继承原类的属性） |
| CleanNode | bool | 可读写，是否节点平差 |
| InfoOptType | OverlayInfoOptType | 可读写，结果类的图形参数信息来源方式 |
| LabelPnt | bool | 可读写，是否采用 label 点 |
| OverlayType | OverlayType | 可读写，操作类型 |
| ValidReg | bool | 可读写，合法性检查 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## RegTopoCheckOption类

- Kind: `class`
- API name: `RegTopoCheckOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-RegTopoCheckOption%E7%B1%BB.htm
- Content checksum: `1ae8bd7ab70601ebb21da4cb1657b6f6cf406aee20698eb101d6e46540f6b286`

## RegTopoCheckOption 类

区拓扑错误检查开关

构造函数： public RegTopoCheckOption();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Overlap | bool | 相叠 |
| SingleReg | bool | 是否检查单个区错误 |
| SmallReg | bool | 是否检查小碎区 |

## RegTopoErrorInfo类

- Kind: `class`
- API name: `RegTopoErrorInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-RegTopoErrorInfo%E7%B1%BB.htm
- Content checksum: `ebb2f652e45f3d681150f92a0e5ff6060113c8257d1d02ab8f5b7fa9f4259644`

## RegTopoErrorInfo 类

区拓扑错误信息

构造函数： public RegTopoErrorInfo();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| ErrPos | Dot | 错误位置 |
| ErrType | RegTopErrType | 错误类型 |
| RegId1 | long | 出错的区 1 |
| RegId2 | long | 出错的区 2 |
| RingA | int | 出错的圈号（ ' 外 ' 圈） |
| RingB | int | 出错的圈号（ ' 内 ' 圈） |

## SpatialAnalysisEx类

- Kind: `class`
- API name: `SpatialAnalysisEx`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SpatialAnalysisEx%E7%B1%BB.htm
- Content checksum: `235db6d3e05fdc2f51b8e3252551300df7448a0bda4b23884d7c1523deb70b0c`

## SpatialAnalysisEx 类

空间分析扩展

构造函数： public SpatialAnalysisEx();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static LinkGroupLine( SFeatureCls sfSrc, ObjectIDs LinkLineIDs, SFeatureCls sfNew, double radiu, double unionflag ) | int 执行成功返回大于 0 ，失败返回小于等于 0 | 自动连接线 说明请参考 TopoOperation.LinkLines 注释 | sfSrc ：取线的简单要素类 LinkLineIDs ：将要进行连接线的线 OID ，不支持为 null sfNew ：链接线后的新要素类，其中只有按 LinkLineIDs 取到的线 ; 为 NULL 时，直接更新原要素类，不为 NULL 时将链接结果放在 psfNew 中 radiu ：平差容差值，建议设置为 0.0001 unionflag ：是否要联合标志： 0/1/2 （不联合 / 联合为 multiline/ 联合为 anyline ） |
| static MergeRegion( SFeatureCls sFCls, ObjectIDs unionRegIDs, SFeatureCls sFClsDes, string fieldName, sbyte flag, double dolerance ) | short 执行成功返回大于 0 ，失败返回小于等于 0 | 全图自动合并区（可按属性合并） 说明： 【图形参数】 合并结果区图形参数与它的某个合并源区相同（合并源区：合并成该区的源区）。 【属性规则】 1. 合并结果区的默认属性值自动更新； 2. 第 1 条中情况（ flag 为 0 且 sFClsDes 不 null ）以外的场景下，合并结果区的非默认属性值（若有）与它的某个合并源区相同且图形参数也与这个源区相同。 【详细说明】 1. 默认容差值为 0.0001 ； 2. 用户需保证存在重叠区时传入正确的参数，否则可能会导致错误：① 如存在重叠区却将 flag 设为 1 则会得到合并结果错误：重叠区不仅不合并还会丢失重叠部分； 3. 多区中若只有某单区可与其他区合并，则只有该单区参与与其他区的合并，剩余的单区继续以多区的形式存在；如有三个区：多区 A ，多区 B ，单区 C ，其中 A 由不重叠的单区 A1 ， A2 ， A3 组成， B 由不重叠的单区 B1 ， B2 组成，其中 A1 和 B1 可以合并， B2 和 C 可以可并，则合并结果为单区 D （ A1 和 B1 组成）， E （ B2 和 C 组成），多区 A’ （ A2 和 A3 组成）； 4. 根据属性合并时，要求属性值不为 NULL 且值相等。 | sFCls ：源区简单要素类，支持多区 unionRegIDs ：待合并区的 OID 列表（为 null 则默认全部选择） sFClsDes ：结果简单要素类，设 null 则在源上做。不为 null 且局部做只留局部，为 null 且局部做时非局部数据会保留 fieldName ：根据属性合并的属性字段名称，为空则不按属性合并 flag ： 0/1— 存在非法数据 ( 存在多边形重叠 )/ 完全合法数据（用户需保证传入正确的参数，否则会导致错误） dolerance ：容差值 |
| static OverlapCheck( SFeatureCls sFCls, ObjectIDs tresList, double tol, bool isShow ) | int 执行成功返回大于 0 ，失败返回小于等于 0 | 简单要素类重叠线检查 说明： 【图形参数】图形参数不变 【属性规则】属性不变 【详细说明】 1. 重叠线指的是完全重叠的线（两对首尾点必须重合，同时线的轨迹也必须重合），不包括部分重合的线。 2. 举例说明：线简单要素类 ptsFcls 中有 1,2,3,4,5 号线，其中 1 号和 2 号线重叠， 3 号 4 号 5 号线重叠。那么结果 ptresList 中存的是 1,2 ， -1,3,4,5 ， -1 。其中 -1 用来分割两堆重叠线。（注：在 ptresList 中不会存储逗号，也不存储空格） 3. 不支持多线，如果传入多线，那么对该多线不做重叠线的检查，且返回 1 。（注：函数中会对线的类型进行判断，如果是多线，不做处理。只对类型为 Line_Type 和 AnyLine_Type 的线进行检查。） | sFCls ：简单要素线图层，待进行线拓扑检查 tresList ：重叠线的 ID 序列 tol ：容差值。传入值必须大于 0 。默认 EPS = 0.0000001 isShow ：是否显示进度对话框 |
| static PolygonAllDeal( GeoPolygon polygon, RegTopoErrorInfo errInfo, out GeoPolygons polygons ) | int 执行成功返回大于 0 ，失败返回小于等于 0 | 多边形所有错误情况处理 | polygon ：待进行处理的区对象几何实体 errInfo ：区拓扑错误信息对象 polygons ：处理后的结果几何实体 |
| static QuickLinkLinesByAtt( SFeatureCls sfSrc, string fldName, ObjectIDs LineIDs, SFeatureCls sfNew, double radiu, int ad0flag, int unionflag ) | int 执行成功返回大于 0 ，失败返回小于等于 0 | 按属性快速连接线 说明请参考 TopoOperation.QuickLinkLines 注释 | sfSrc ：待处理线简单要素类，支持多线 fldName ：属性字段，此属性字段值相同的线分别进行链接，不允许为 null LineIDs ：将要链接的线 ID 序号，为 null 对整个简单要素类的线进行链接操作 sfNew ：对要操作的线连接后新的要素类， null 则在源图进行连线 radiu ：容差值，建议设置为 0.0001 ad0flag ：如果有空的属性值，是否要把此要素添加到新的简单要素类的标志： 0/1( 否 / 是 ) unionflag ：是否要联合标志： 0/1/2 （不联合 / 联合为 multiline/ 联合为 anyline ） |

## SpatialAnalysis类

- Kind: `class`
- API name: `SpatialAnalysis`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SpatialAnalysis%E7%B1%BB.htm
- Content checksum: `15d8230b5b63af6ebc842eccdc2a4f7787c351fbb90cf00f151e5698bffd52ba`

## SpatialAnalysis 类

空间分析类

构造函数： public SpatialAnalysis();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| MinLength | double | 可读写，最小弧段长度 ( 检查微短弧段 ) |
| ShowBar | bool | 可读写，是否创建显示界面进度条对话框 |
| Tolerance | double | 可读写，平差半径 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Buffer ( SFeatureCls sfcls, SFeatureCls dsfcls, ObjectIDs oids, BufferOption option ) | bool 执行成功返回 true ，失败返回 false | 缓冲区分析。本地数据建议采用此方法最佳，即地理要素类所在的地理数据库是以 HDF 格式文件存储在本地磁盘中，采用此种方法最佳。若待分析的地理要素类所在的地理数据库是以商业数据库（ SQL Server 或 Oracle 等）形式存储，采用 BufferEx 方法最佳。 | sfcls ：待进行缓冲区分析的简单要素类。 dsfcls ：结果简单要素类，一般是区类型的简单要素类，该结果简单要素类需创建或指定。 oids ：对简单要素类进行局部缓冲区分析的要素 ID 序列，给定 NULL 值代表整个执行缓冲区分析。 option ：缓冲区分析参数，例如对线简单要素类分析，可以指定线的左右缓冲半径。 |
| BufferEx( SFeatureCls sfcls, SFeatureCls dsfcls, ObjectIDs oids, BufferOption option ) | bool 执行成功返回 true ，失败返回 false | 缓冲区分析，若待分析的地理要素类所在的地理数据库是以商业数据库（ SQL Server 或 Oracle 等）形式存储，建议采用此种方式最佳。同时，该方法支持本地数据。 示例：请参考 Buffer 方法示例 | sfcls ：待进行缓冲区分析的简单要素类 dsfcls ：结果简单要素类，一般是区类型的简单要素类，该结果简单要素类需创建或指定。 oids ：对简单要素类进行局部缓冲区分析的要素 ID 序列，给定 NULL 值代表整个执行缓冲区分析。 option ：缓冲区分析参数，例如对线简单要素类分析，可以指定线的左右缓冲半径。 |
| Clip ( AnnotationCls acls, SFeatureCls sfcls, AnnotationCls dacls, OverlayOption option ) | bool 执行成功返回 true ，失败返回 false | 重载 . 裁剪分析，注记类裁剪 | acls ：被裁剪注记类 sfcls ：裁剪框简单要素类 dacls ：裁剪分析结果注记类 option ：裁剪分析参数，设置 null 取默认。需实例化 OverlayOption 类型对象，再给该对象相关属性赋值以设置裁剪分析参数，具体参考本方法示例。 |
| Clip ( SFeatureCls sfcls, GeoPolygons polygons, SFeatureCls dsfcls, OverlayOption option ) | bool 执行成功返回 true ，失败返回 false | 重载 . 裁剪分析，指定多边形裁剪 | sfcls ：被裁剪简单要素类 polygons ：裁剪框多边形 dsfcls ：结果简单要素类，与被裁剪简单要素类一致 option ：裁剪分析参数，设置 null 取默认。需实例化 OverlayOption 类型对象，再给该对象相关属性赋值以设置裁剪分析参数，具体参考本方法示例。 |
| Clip( SFeatureCls sfcls0, SFeatureCls sfcls1, SFeatureCls dsfcls, OverlayOption option ) | bool 执行成功返回 true ，失败返回 false | 重载 . 裁剪分析，指定简单要素类裁剪 示例：请参考本类注记类裁剪示例。 说明： 【图形参数】 根据传入的参数 OverlayOption.InfoOptType 进行设置。缺省时使用 sfcls0 的图形参数去设置 dsfcls 的图形参数。 【属性规则】 dsfcls 默认保留被裁的属性字段，不会新增任何属性字段。 【详细说明】 （ 1 ）函数支持被裁元素为多点、多线、多区的裁剪； （ 2 ）当 OverlayOption 中的 AttOptType 选项值为 MultiFeature 时，裁剪结果保持复合要素； （ 3 ）当 OverlayOption 中的 AttOptType 选项值不为 MultiFeature 时，裁剪结果不保持复合要素，全部打散成一个个单区； （ 4 ）容差由 Tolerance 指定，默认值为 0.0001 ； （ 5 ）支持裁剪框 sfcls1 中有多区的存在。 | sfcls0 ：被裁剪简单要素类 sfcls1 ：裁剪框简单要素类 dsfcls ：结果简单要素类，与被裁剪简单要素类（ sfcls0 ）类型一致 option ：裁剪分析参数，设置 null 取默认。需实例化 OverlayOption 类型对象，再给该对象相关属性赋值以设置裁剪分析参数，具体参考本方法示例。 |
| Clip0( SFeatureCls sfcls0, SFeatureCls sfcls1, SFeatureCls dsfcls, OverlayOption option ) | bool 执行成功返回 true ，失败返回 false | 简单要素类裁剪 , 裁剪 [ 要素类之间的裁剪 ] | sfcls0: 被裁简单要素类 sfcls1: 裁剪框简单要素类 dsfcls: 结果简单要素类 , 与被裁简单要素类一致 option: 设置 null[ 默认情况 ]; |
| ClipArc ( SFeatureCls sfcls, ObjectIDs searchIDs, out ObjectIDs resultIDs, out ObjectIDs shareIDs ) | bool 执行成功返回 true ，失败返回 false | 自动剪断弧段 | sfcls ：待剪断的简单要素类，必须存在几何线 searchIDs ：部分剪断时的弧段序列，可指定弧段 MapGIS.GeoObjects.Geometry.ObjectIDs 对部分弧段剪断，设置 null 为全局剪断。 resultIDs ：剪断后的弧段序列（除去共享部分） shareIDs ：剪断后的共享弧段序列 |
| ClipArcEx( SFeatureCls sfcls, ObjectIDs searchIDs, out ObjectIDs resultIDs, out ObjectIDs shareIDs ) | bool 执行成功返回 true ，失败返回 false | 对数据库（如 SQL Server 、 Oracle 等）类型数据的自动剪断弧段（兼容本地数据 ) 示例：请参考 ClipArc 方法示例 | sfcls ：待剪断的简单要素类 searchIDs ：部分剪断时的弧段序列，可指定弧段 MapGIS.GeoObjects.Geometry.ObjectIDs 对部分弧段剪断，设置 null 为全局剪断。 resultIDs ：剪断后的弧段序列 ( 除去共享部分 ) shareIDs ：剪断后的共享弧段序列 |
| ClipEx( SFeatureCls sfcls, GeoPolygons polygons, SFeatureCls dsfcls, OverlayOption option ) | bool 执行成功返回 true ，失败返回 false | 重载 . 对数据库（如 SQL Server 、 Oracle 等）类型数据的自动剪断弧段（兼容本地数据 ) 示例：请参考 Clip 方法示例 | sfcls ：被裁简单要素类 polygons ：裁剪框多边形 dsfcls ：结果简单要素类，与被裁剪简单要素类一致 option ：裁剪分析参数，设置 null 取默认。需实例化 MapGIS.Analysis.SpatialAnalysis.OverlayOption 类型对象，再给该对象相关属性赋值以设置裁剪分析参数。 |
| ClipEx ( SFeatureCls sfcls0, SFeatureCls sfcls1, SFeatureCls dsfcls, OverlayOption option ) | bool 执行成功返回 true ，失败返回 false | 重载 . 对数据库类型（ SQL Server 、 Oracle 等）数据的简单要素类裁剪（兼容本地数据） , 裁剪（要素类之间的裁剪） | sfcls0 ：被裁剪简单要素类 sfcls1 ：裁剪框简单要素类 dsfcls ：结果简单要素类，与被裁剪简单要素类（ sfcls0 ）类型一致 option ：裁剪分析参数，设置 null 取默认。需实例化 MapGIS.Analysis.SpatialAnalysis.OverlayOption 类型对象，再给该对象相关属性赋值以设置裁剪分析参数。 |
| CreateProgressBar( string title ) | bool 执行成功返回 true ，失败返回 false | 创建进度条 | title: 标题 |
| DestroyProgressBar() | 无 | 销毁进度条 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| MultiBuffer( SFeatureCls sfcls, SFeatureCls dsfcls, List<double> radlst, ObjectIDs oids, BufJointType type, bool isDissolve, bool isDynPrj ) | bool 执行成功返回 true ，失败返回 false | 多重缓冲分析 说明： 【图形参数】 缓冲区分析结果中图形参数随机。 【属性规则】 只有默认属性字段（指 MapGIS 中区的默认属性字段），并自动更新。 【详细说明】 1.6x 和 7x 处理方法相同； 2. 无需设置容差（默认容差值未知）； 3. 对于多级缓冲区分析，合并缓冲是将缓冲结果中同级缓冲结果区中相交的区合并为一个区； 4. 对于源中的复合要素，不论 isDissolve 为 true 或 false ，复合元素内各个元素的属于同一级的缓冲结果若有重叠则会合并成一个区，没有重叠则不合并，各自成单区； 5. 多级缓冲区分析中的投影半径用 radlst 记录， radlst 中的每个值指代各级缓冲半径，及各级缓冲中到源实体的距离，非两级缓冲之间的距离差； 6. 线的多级缓冲只能进行恒定半径的双边等半径缓冲。 | sfcls ：待进行缓冲区分析的简单要素类 dsfcls ：结果简单要素类，一般是区类型的简单要素类，该结果简单要素类需创建或指定 radlst ：多重缓冲的缓冲半径列表 oids ：对简单要素类进行局部缓冲区分析的要素 ID 序列，给定 NULL 值代表整个执行缓冲区分析 type ： Buffer 拐角类型 , 可设置圆头和平头两种类型 isDissolve ：是否缓冲区合并 isDynPrj ：是否为动态投影 |
| MultiBufferEx( SFeatureCls sfcls, SFeatureCls dsfcls, List<double> radlst, ObjectIDs oids, BufJointType type, bool isDissolve, bool isDynPrj ) | bool 执行成功返回 true ，失败返回 false | 多重缓冲分析，若待分析的地理要素类所在的地理数据库是以商业数据库（ SQL Server 或 Oracle 等）形式存储，建议采用此种方式最佳。同时，该方法支持本地数据。 | sfcls ：待进行缓冲区分析的简单要素类 dsfcls ：结果简单要素类，一般是区类型的简单要素类，该结果简单要素类需创建或指定 radlst ：多重缓冲的缓冲半径列表 oids ：对简单要素类进行局部缓冲区分析的要素 ID 序列，给定 NULL 值代表整个执行缓冲区分析。 type ： Buffer 拐角类型 , 可设置圆头和平头两种类型 isDissolve ：是否缓冲区合并 isDynPrj ：是否为动态投影 |
| OverLay ( SFeatureCls sfcls0, SFeatureCls sfcls1, SFeatureCls dsfcls, OverlayOption option ) | bool 执行成功返回 true ，失败返回 false | 简单要素类叠加分析 | sfcls0 ：待进行叠加的简单要素类 , 主动简单要素类 . sfcls1 ：待进行叠加的简单要素类 , 被动简单要素类 . dsfcls ：结果简单要素类 , 与主动简单要素类的类型一致 . option ：叠加分析参数 , 设置 null 按照默认情况执行 , 具体设置请参考本方法示例代码部分 |
| OverLayEx( SFeatureCls sfcls0, SFeatureCls sfcls1, SFeatureCls dsfcls, OverlayOption option ) | bool 执行成功返回 true ，失败返回 false | 对数据库类型 (SQL Server 、 Oracle 等 ) 数据的简单要素类叠加 ( 兼容本地数据 ) 示例：请参考 OverLay 方法示例 | sfcls0 ：待进行叠加的简单要素类 , 主动简单要素类 . sfcls1 ：待进行叠加的简单要素类 , 被动简单要素类 . dsfcls ：结果简单要素类 , 与主动简单要素类的类型一致 . option ：叠加分析参数 , 设置 null 按照默认情况执行 , 具体设置请参考 OverLay 方法示例代码部分。 |
| SetClipArcMode( ClipLineMode mode ) | bool 执行成功返回 true ，失败返回 false | 设置剪断线模式 | mode ：剪断线模式 |
| SetClipType( ClipRefMode mode ) | bool 执行成功返回 true ，失败返回 false | 设置剪断线类型 剪断线引用方式说明： 1 、 NEW_FEATURE ，即生成新的独立要素，例如某个线类型的简单要素类中，剪断操作之前有五个独立线对象（或称线要素），假设这五个线对线均被剪断且仅剪断一次，由于采用 NEW_FEATURE 引用方式，该简单要素类中将多出五个独立线对象，多出的五个线对象继承了原所在线对象的属性信息，共计十个独立线对象（浏览该简单要素类属性列表，即可发现有十条记录）。 2 、 UPDATE_FEATURE ，即更新原有要素引用信息，用户在未设置情况下，系统默认采用此种方式，不会改变原有线对象数目。 | mode ：剪断线类型（或称剪断线引用方式），其值是枚举类型 ClipRefMode （ NEW_FEATURE- 生成新的独立要素、 UPDATE_FEATURE- 更新原有要素引用信息 [ 默认情况 ] ） |
| SP_Atom_Buffer( IGeometry srcGeom, double width, out IGeometry desGeomRt, BufJointType endCapStyle, BufferLineSideType lineSide ) | bool 执行成功返回 true ，失败返回 false | 缓冲区 说明： 1.width:对于区支持负半径缓冲，半径输入负值即可。 2.lineSide：对于线支持单边缓冲，需要指定哪一侧。如：lineSide = 1表示沿线的方向的左侧生成单边缓冲区 | srcGeom: 输入几何 width: 缓冲半径 desGeomRt: 输出几何 endCapStyle: 线末端类型 > lineSide: 线侧 > |
| SP_Atom_Dissolve( IGeometry [] srcPolyArray, out IGeometry [] polygonArray ) | bool 执行成功返回 true ，失败返回 false | 融合区 | rcPolyArray: 输入几何数组 polygonArray: 输出几何数组 |
| SP_Buffer( SFeatureCls srcSfcls, SFeatureCls desSfcls, SPBufferOption option, ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 缓冲区分析 说明： 【属性】 1.不合并的缓冲："系统默认字段" + "用户字段" 2.合并的缓冲："系统默认字段" 【图形参数】 1.由SP_BUFFER_PARAM参数中的nClr决定； 【详细说明】 1.融合：若IsDissolve为True，则将缓冲结果中相交的区融合为一个区(只控制几何对象之间是否进行融合)。 2.复合要素： 1)对于源中的复合要素，复合元素内各个元素的缓冲结果若有重叠则融合为一个区，没有重叠则不融合，各自成单区。与IsDissolve无关。 2)当处理为复合要素，即MultiFeatureOpr=1时（只在IsDissolve=True的前提下有作用）,则将缓冲得到的结进行部融合，并将融合的结果组合为一个复合要素输出。 3.动态投影： 1)使用场景：对经纬度坐标下的数据，按线性单位（米）进行缓冲区分析。 2)参数控制：当IsDynPrj=true且DynPrjDis缓冲距离值有效时，则采用动态投影的方式进行缓冲分析。 3)误差说明：对于小范围数据（3度带内），结果误差较小。对于跨带数据，结果误差较大。 4)一点建议：对于大范围的跨带经纬度数据，建议用户根据具体业务选择合适的投影先对数据进行投影变换，再进行缓冲。 | srcSfcls: 源简单要素类 desSfcls: 目的简单要素类 option: 缓冲参数 oids: OID 列表（不为空则只对该 OID 列表图元进行缓冲 |
| SP_Clip( AnnotationCls acls, SFeatureCls sfcls, AnnotationCls dacls, SPOverlayOption option ) | bool 执行成功返回 true ，失败返回 false | 重载 . 简单要素类裁剪 | acls ： 被裁剪注记类 sfcls ：裁剪框简单要素类 dacls ：结果简单要素类 option ：裁剪参数 |
| SP_Clip( SFeatureCls sfcls0, SFeatureCls sfcls1, SFeatureCls dsfcls, SPOverlayOption option ) | bool 执行成功返回 true ，失败返回 false | 重载 . 简单要素类裁剪 | sfcls0 ：被裁简单要素类 ( 支持点 , 线 , 区 ) sfcls1 ：裁剪框简单要素类（只能为区） dsfcls ：结果简单要素类 option ：裁剪参数 |
| SP_ClipLine( SFeatureCls srcSfcls, SFeatureCls desSfcls, SPClipLineOption option, ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 剪断线 说明： 【属性规则】 1.属性结构： 1)输出到目的图层：目的图层的属性结构：系统默认字段 + 用户字段 2)输出到 源图层：源图层的属性结构不变 2.属性记录：结果图元的属性记录来自对应的原始线图层的对应线的属性。 【图形参数】 1.应用场景： 根据"局部剪断/全局剪断"和"输出到源图层/输出到目的图层",可组合产生4种使用场景：1)局部剪断，输出到源图层；2)局部剪断，输出到目的图层；3)全局剪断，输出到源图层；4)全局剪断，输出到目的图层。 | srcSfcls: 源简单要素类 desSfcls: 目的简单要素类 option: 剪断线参数 oids: OID 列表（不为空则只对该 OID 列表图元进行缓冲） |
| SP_DeleteIdentical( SFeatureCls srcSfcls, SFeatureCls desSfcls, SPDeleteIdenticalOption option, ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 删除重复线 说明： 【属性规则】 【图形参数】 1.对应源区的图形参数； 【详细说明】 1.算法作用：检查出在空间上完全相同的重复线，再按用户指定的字段值保留一条重复线。 2.支持三种保留方式： 1）"保留指定值"：属性字段值传用户指定的值; 2）"保留最大值"：属性字段值传"save_max"; 仅支持数值型的字段，将一组重复线中的该字段值最大的保留，其他的删除。 3）"保留最小值"：属性字段值传"save_min"; 仅支持数值型的字段，将一组重复线中的该字段值最小的保留，其他的删除。 | srcSfcls: 源简单要素类 desSfcls: 目的简单要素类 option: 删除重复线参数 oids: OID 列表（非 NULL ：局部消除 / NULL: 全局消除） |
| SP_Dissolve( SFeatureCls srcSfcls, SFeatureCls desSfcls, SPDissolveOption option, ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 融合区（合并区） 说明： 【属性规则】 1.属性结构：系统默认字段 + 用户字段 2.属性记录：结果图元的属性记录来自对应的原始融合图元集合中的第一个图元的属性。 【图形参数】 1.由SP_DISSOLVE_PARAM参数中的nClr决定； 【详细说明】 1.接口命名：根据算法输出效果，同时参考ArcGIS和SuperMap对应的功能命名，最终决定新算法命名为Dissolve（融合区）更合理。老算法命名为Merge(合并区)。 2.融合后的几何形态： 1)相离几何：结果几何形态保持不变。 2)相邻几何：结果几何融合为一个图元。 3)重叠几何：结果几何融合为一个图元。 3.应用场景： 根据"局部融合/全局融合"和"按属性融合/不按属性融合",可组合产生4种使用场景： 1)局部按属性融合：将OID列表指定的图元按属性字段值，划分为几个"融合图元集合"（一堆图元），然后对这几个集合分别进行融合。 2)局部不按属性融合：将OID列表指定的图元作为一个"融合图元集合"，对其进行融合。 3)全局按属性融合：将输入简单要素类的所有图元按属性字段值，划分为几个"融合图元集合"（一堆图元），然后对这几个集合分别进行融合。 4)全局不按属性融合：将输入简单要素类的所有图元作为一个"融合图元集合"，对其进行融合。 | srcSfcls: 源简单要素类 desSfcls: 目的简单要素类 option: 融合参数 oids: OID 列表（非 NULL ：局部融合 / NULL: 全局融合） |
| SP_Eliminate( SFeatureCls srcSfcls, SFeatureCls desSfcls, SPEliminateRegOption option, ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 消除区（消除碎小区、狭长区） 说明： 【属性规则】 1.属性结构：系统默认字段 + 用户字段 【图形参数】 1.碎区融合到大区，大区的图形参数不变，碎区被删除 【详细说明】 1.该功能将碎小区和狭长区融合到相邻[且属性相同]的面积最大的图斑，从而实现消除碎区的目的。 2.支持对OID列表进行局部消除。 | srcSfcls: 源简单要素类 desSfcls: 目的简单要素类 option: 消除区参数 oids: OID 列表（非 NULL ：局部消除 / NULL: 全局消除） |
| SP_JoinEdge( SFeatureCls srcSfcls0, ObjectIDs srcOid0, SFeatureCls srcSfcls1, ObjectIDs srcOid1, GeoVarLine joinLine, SFeatureCls destSfcls0, SFeatureCls destSfcls1, out ObjectIDs outOid0, out ObjectIDs outOid1, SPJoinEdgeOption option ) | bool 执行成功返回 true ，失败返回 false | 两个线简单的要素类（区简单要素类）接边 说明： 1.如果目的简单要素类为空，则结果会直接更新源简单要素类（源和目的不能传入同一简单要素类） 2.如果想把结果写入同一个简单要素类，可以destSfcls0和destSfcls0传入相同简单要素类， 3.如果按OID接边，参数中WhereClause1和WhereClause2不起作用，WhereClause1和WhereClause2只在全局下起作用 4.不支持接边条joinLine为首尾封闭的环（如果为环，可以将接边条分为两段，分两次接边） | srcSfcls0: 源简单要素类 1 srcOid0: OID 列表 1(NULL ：全局 非 NULL ：按 OID) srcSfcls1: 源简单要素类 2 srcOid1: OID 列表 2(NULL ：全局 非 NULL ：按 OID) joinLine: 接边条 destSfcls0: 目的简单要素类 1 （ NULL ：直接更新源简单要素类 非 NULL ：写到目的简单要素类） destSfcls1: 目的简单要素类 2 （ NULL ：直接更新源简单要素类 非 NULL ：写到目的简单要素类） outOid0: 接边 OID1 （ NULL ：不返回 非 NULL ：如果 destSfcls0 不为 NULL 返回 destSfcls0 中的 OID ，如果 destSfcls0 为 NULL 返回 destSfcls0 中的 OID ） outOid1: 接边 OID2 （ NULL ：不返回 非 NULL ：如果 destSfcls1 不为 NULL 返回 destSfcls1 中的 OID ，如果 destSfcls1 为 NULL 返回 destSfcls1 中的 OID ） option: 接边参数 |
| SP_LinkLine( SFeatureCls srcSfcls, SFeatureCls desSfcls, SPLinkLineOption option, ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 连接线（别名：融合线、合并线） 说明： 【属性规则】 【图形参数】 【详细说明】 1.应用场景： 根据"局部重建/全局重建"和"输出到源图层/输出到目的图层",可组合产生4种使用场景： 1)局部按属性连接： 将OID列表指定的图元按属性字段值，划分为几个"连接图元集合"（一堆图元），然后对这几个集合分别进行连接。 2)局部不按属性连接：将OID列表指定的图元作为一个"连接图元集合"，对其进行连接。 3)全局按属性连接： 将输入简单要素类的所有图元按属性字段值，划分为几个"连接图元集合"（一堆图元），然后对这几个集合分别进行里连接。 4)全局不按属性连接：将输入简单要素类的所有图元作为一个"连接图元集合"，对其进行连接。 | srcSfcls: 源简单要素类 desSfcls: 目的简单要素类 option: 连接线参数 oids: OID 列表（非 NULL ：局部连接 / NULL: 全局连接） |
| SP_MaritimeMultiTopo( SFeatureCls [] srcSfClsArr, SFeatureCls pINodeSfCls, SFeatureCls pCNodeSfCls, SFeatureCls pArcSfCls, ObjectCls pPntTopoObjCls, ObjectCls pArcTopoObjCls, LogEventReceiver pProc ) | bool 执行成功返回 true ，失败返回 false | 多层拓扑（海图） | srcSfClsArr: 输入简单要素类数组 pINodeSfCls: 输出孤立节点的简单要素类 pCNodeSfCls: 输出连接节点的简单要素类 pArcSfCls: 输出点数据与节点的拓扑关系的对象类 pPntTopoObjCls: 输出点数据与节点的拓扑关系的对象类 pArcTopoObjCls: 输出区、线数据与弧段的拓扑关系的对象类 pProc: 过程回调，返出进度信息 |
| SP_MultipleRingBuffer( SFeatureCls srcSfcls, SFeatureCls desSfcls, SPMuringBufferOption option, ObjectIDs oids ) |  | 多环缓冲区（多级缓冲区） 说明： 【属性】 1.不合并的缓冲："系统默认字段" + "用户字段" 2. 合并的缓冲："系统默认字段" 【图形参数】 1.由SP_MURING_BUFFER_PARAM参数中的nClr决定； 【详细说明】 1.融合： 1.1)若IsDissolve为True，则将同一级的缓冲结果中相交的区融合为一个区(只控制几何对象之间是否进行融合)。 1.2)若IsDissolve为False，对图元逐一按缓冲半径由小到大进行缓冲，第一级生成最小缓冲区，后续缓冲区将是围绕最小缓冲区的环形。（不对重叠图元进行合并） 2.复合要素： 2.1)对于源中的复合要素，复合元素内各个元素的缓冲结果若有重叠则融合为一个区，没有重叠则不融合，各自成单区。与IsDissolve无关。 2.2)当处理为复合要素，即MultiFeatureOpr=1时（只在IsDissolve=True的前提下有作用）,则将同一级缓冲得到的结进行融合，并将融合的结果组合为一个复合要素输出。 3.缓冲半径列表： 3.1)含义：缓冲半径用distances记录，distances中的每个值代表各级的缓冲半径。 3.2)注意：distances的值并非两级缓冲之间的距离差！！！ | srcSfcls: 源简单要素类 desSfcls: 目的简单要素类 option: 缓冲参数 oids: OID 列表（不为空则只对该 OID 列表图元进行缓冲） |
| SP_OverLay( SFeatureCls sfcls0, SFeatureCls sfcls1, SFeatureCls dsfcls, SPOverlayOption option ) | bool 执行成功返回 true ，失败返回 false | 简单要素类叠加（即类 sfcls0 根据 option 选项叠加运算类 sfcls1 将结果保存在类 dsfcls 中） | sfcls0 ：待叠加的简单要素类 , 主动简单要素类，支持多点、多线、多区 sfcls1 ：待被叠加的简单要素类 , 被动简单要素类，支持多点、多线、多区 dsfcls ：结果要素类 , 与主动要素类一致 option ：叠加参数 |
| SP_ReBuild( SFeatureCls srcSfcls, SFeatureCls desSfcls, SPRebuildOption option, ObjectIDs oids ) |  | 拓扑重建 说明： 【属性规则】 1.属性结构： 1)输出到目的图层：目的图层的属性结构：系统默认字段 + 用户字段 2)输出到 源图层：源图层的属性结构不变 2.属性记录：结果图元的属性记录来自对应的原始线图层的对应区的属性 【图形参数】 1.应用场景： 根据"局部重建/全局重建"和"输出到源图层/输出到目的图层",可组合产生4种使用场景：1)局部重建，输出到源图层；2)局部重建，输出到目的图层；3)全局重建，输出到源图层；4)全局重建，输出到目的图层。 | srcSfcls: 源简单要素类 desSfcls: 目的简单要素类 option: 区拓扑重建参数 oids: OID 列表（不为空则只对该 OID 列表图元进行缓冲） |
| SpaGeoSql ( SFeatureCls sfcls0, SFeatureCls sfcls1, SFeatureCls dsfcls, GSQLOperType opType, bool flag ) | bool 执行成功返回 true ，失败返回 false | 判别空间位置 , 空间查询 / 判别函数 | sfcls0 ：待查询的源简单要素类 0 sfcls1 ：待查询的源简单要素类 1 dsfcls ：结果简单要素类，与简单要素类 0 的类型一致 opType ：查询 / 判别类型，例如包含、包含于、相穿、相离、相等、相交、相叠、相邻等。 flag ：是否进行属性合并 |
| SpaGeoSqlEx( SFeatureCls sfcls0, SFeatureCls sfcls1, SFeatureCls dsfcls, GSQLOperType opType, bool flag ) | bool 执行成功返回 true ，失败返回 false | 判别空间位置 , 空间查询 / 判别函数 , 对数据库类型（ SQL Server 、 Oracle 等）数据的判别空间位置 ( 兼容本地数据 ) 示例：请参考 SpaGeoSql 方法示例 | sfcls0 ：待查询的源简单要素类 0 sfcls1 ：待查询的源简单要素类 1 dsfcls ：结果简单要素类 , 与简单要素类 0 一致 opType ：查询 / 判别类型，例如包含、包含于、相穿、相离、相等、相交、相叠、相邻等。 Flag ：是否进行属性合并 |

### 示例

#### Buffer 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects; using MapGIS.Analysis.SpatialAnalysis; using MapGIS.GeoObjects.Geometry; // 地理数据库服务器对象 Server srv = null ; // 地理数据库对象 DataBase db = null ; srv = new Server(); // 连接数据源 srv.Connect( "mapgislocal" , "" , "" ); // 打开数据库 db = srv.OpenGDB( " 示例数据 " ); // 待缓冲区分析简单要素类 SFeatureCls sfcls = null ; // 结果简单要素类 SFeatureCls destSfcls = null ; // 打开分析对象 sfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls.Open( " 省会城市 " , 1); // 创建结果要素类 destSfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; destSfcls.Create( "buffer" , GeomType.Reg, 0, 0, null ); // 创建缓冲区分析分析对象 SpatialAnalysis sa = new SpatialAnalysis(); // 设置容差 sa.Tolerance = 0.0001; // 设置缓冲区分析分析参数 BufferOption option = new BufferOption(); // 设置左右半径 option.LeftRad = 10; option.RightRad = 10; option.AngleType = BufJointType.Circle_Angle; option.IsDissolve = false ; // 设置待缓冲区分析对象 ObjectID objId = new ObjectID(); objId.Int64Val = 12; ObjectIDs objIds = new ObjectIDs(); objIds.Append(objId); // 执行分析 sa.Buffer(sfcls, destSfcls, objIds, option); // 关闭地理要素及数据库，断开服务连接 sfcls.Close(); destSfcls.Close(); db.Close(); srv.DisConnect(); |  |

备注

（ 1 ）缓冲区分析不成功，常见原因即结果简单要素类的类型不对，这里应是区类型的简单要素类， MapGIS.GeoObjects.GeomType 枚举值为 Reg ；

（ 2 ）容差半径需要在空间分析中的 Tolerance 属性字段中设置。

#### Clip(AnnotationCls,SFeatureCls,AnnotationCls,OverlayOption) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Analysis.SpatialAnalysis; using MapGIS.GeoObjects; // 定义变量 Server srv = null ; DataBase db = null ; AnnotationCls acls = null ; AnnotationCls destAcls = null ; SFeatureCls sfcls = null ; SpatialAnalysis spa; OverlayOption option; // 变量初始化 srv = new MapGIS.GeoDataBase.Server(); // 连接数据源 srv.Connect( "mapgislocal" , "" , "" ); // 打开数据库 db = srv.OpenGDB( " 示例数据 " ); // 打开被裁注记类 acls = db.GetXClass(XClsType.ACls) as AnnotationCls; acls.Open( " 省名注记 " , 1); // 打开裁剪框简单要素类 sfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls.Open( " 省级行政区 " , 1); // 创建结果注记类 destAcls = db.GetXClass(XClsType.ACls) as AnnotationCls; destAcls.Create( "clipRest" , AnnType.Text, 0, 0, null ); // 裁剪分析 spa = new SpatialAnalysis(); // 设置裁剪分析参数 option = new OverlayOption(); // 内裁 option.OverlayType = OverlayType.Ovly_InClip; // 执行裁剪分析 bool rtn = spa.Clip(acls, sfcls, destAcls, option); // 关闭地理要素及数据库，断开服务连接 acls.Close(); destAcls.Close(); sfcls.Close(); db.Close(); srv.DisConnect(); |  |

备注

（ 1 ）裁剪框简单要素类要求为区类型。

（ 2 ）示例代码 int crtLbl = destAcls.Create("clipRest",MapGIS.GeoObjects.AnnType.Text, 0, 0, null); 对创建的注记类型要求指定，此处为文本类（ Text ）注记。

（ 3 ）容差半径需要在空间分析中的 Tolerance 属性字段中设置。

#### Clip(SFeatureCls,GeoPolygons,SFeatureCls,OverlayOption) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; using MapGIS.Analysis.SpatialAnalysis; // 定义变量 Server srv = null ; DataBase db = null ; SFeatureCls sfcls = null ; // 被裁剪简单要素类 SFeatureCls destSfcls = null ; // 结果简单要素类 GeoPolygons GeoPolygons; GeoPolygon GeoPolygon; GeoLines GeoLines; GeoVarLine GeoVarLine; Dot Dot1; Dot Dot2; Dot Dot3; SpatialAnalysis spa; OverlayOption option; // 变量初始化 srv = new MapGIS.GeoDataBase.Server(); // 连接数据源 srv.Connect( "mapgislocal" , "" , "" ); // 打开数据库 db = srv.OpenGDB( " 示例数据 " ); // 打开被裁剪简单要素类 sfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; bool opnAclsLbl = sfcls.Open( " 省级行政区 " , 1); // 多多边形对象 GeoPolygons = new GeoPolygons(); // 多边形对象 GeoPolygon = new GeoPolygon(); // 多线对象 GeoLines = new GeoLines(); // 折线对象 GeoVarLine = new GeoVarLine(); // 设置坐标点 Dot1 = new Dot(); Dot1.X = 0; Dot1.Y = 700; Dot2 = new Dot(); Dot2.X = 100; Dot2.Y = 850; Dot3 = new Dot(); Dot3.X = 300; Dot3.Y = 1000; // 构造多边形 GeoVarLine.Append(Dot1); GeoVarLine.Append(Dot2); GeoVarLine.Append(Dot3); GeoVarLine.Append(Dot1); GeoLines.Append(GeoVarLine); GeoPolygon.Append(GeoLines); GeoPolygons.Append(GeoPolygon); // 创建结果简单要素类 destSfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; int crtLbl = destSfcls.Create( "clipPoly" , sfcls.GeomType, 0, 0, null ); // 裁剪分析 spa = new SpatialAnalysis(); // 设置裁剪分析参数 option = new OverlayOption(); option.OverlayType = OverlayType.Ovly_InClip; // 执行裁剪分析 bool clpLbl = spa.Clip(sfcls, GeoPolygons, destSfcls, option); // 关闭地理要素及数据库，断开服务连接 sfcls.Close(); destSfcls.Close(); sfcls.Close(); db.Close(); srv.DisConnect(); |  |

备注： 容差半径需要在空间分析中的 Tolerance 属性字段中设置。

#### ClipArc 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Analysis.SpatialAnalysis; using MapGIS.GeoObjects.Geometry; // 变量初始化 Server srv; DataBase db; SFeatureCls sfcls = null ; SpatialAnalysis spa; ObjectIDs destObjIds = null ; ObjectIDs shareObjIds = null ; // 变量初始化 srv = new Server(); // 连接数据源 srv.Connect( "mapgislocal" , "" , "" ); // 打开数据库 db = srv.OpenGDB( " 示例数据 " ); // 打开被裁简单要素类 sfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; bool opnAclsLbl = sfcls.Open( " 经纬线 " , 1); // 设置剪断参数 spa = new SpatialAnalysis(); bool refModeLbl = spa.SetClipType(ClipRefMode.Update_Feature); // 执行自动剪断 bool clpLbl = spa.ClipArc(sfcls, null , out destObjIds, out shareObjIds); // 关闭地理要素及数据库，断开服务连接 sfcls.Close(); db.Close(); srv.DisConnect(); |  |

备注： 容差半径需要在空间分析中的 Tolerance 属性字段中设置。

#### ClipEx(SFeatureCls,SFeatureCls,SFeatureCls,OverlayOption) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Analysis.SpatialAnalysis; using MapGIS.GeoObjects.Geometry; // 打开网络数据库中的被裁剪简单要素类 ( 打开网络数据源，数据的 URL 路径中需设置连接数据的用户名和密码，此处为 sa:sa) SFeatureCls sfclsLine = new SFeatureCls(); if (!sfclsLine.Open( @"gdbp://sa:sa@WUJIABEI-PC/TEST/sfcls/ 世界河流 " )) return ; // 打开网络数据库中的裁剪框简单要素类 ( 打开网络数据源，数据的 URL 路径中需设置连接数据的用户名和密码，此处为 sa:sa) SFeatureCls sfclsReg = new SFeatureCls(); if (!sfclsReg.Open( @"gdbp://sa:sa@WUJIABEI-PC/TEST/sfcls/ 世界政区 " )) return ; Random ran = new Random(); int num = ran.Next(5000); // 创建裁剪结果 SFeatureCls desSfcls = new SFeatureCls(); if (desSfcls.Create( @"gdbp://sa:sa@WUJIABEI-PC/TEST/sfcls/ 世界河流 " + num.ToString(), sfclsLine.GeomType) <= 0) return ; // 设置裁剪参数信息 SpatialAnalysis Spa = new SpatialAnalysis(); OverlayOption option = new OverlayOption(); // 被裁剪对象的图形参数 option.InfoOptType = OverlayInfoOptType.UsesAInfo; // 保持源图层的属性 option.AttOptType = OverlayAttOptType.KeepAtt; // 内裁 option.OverlayType = OverlayType.Ovly_InClip; option.CleanNode = true ; option.LabelPnt = true ; option.ValidReg = true ; Spa.Tolerance = 0.0001; // 执行裁剪 if (Spa.ClipEx(sfclsLine, sfclsReg, desSfcls, option)) { MessageBox.Show( " 裁剪成功！ " ); } else { MessageBox.Show( " 裁剪失败！ " ); } sfclsLine.Close(); sfclsReg.Close(); desSfcls.Close(); |  |

备注： 详细注释请参考 bool Clip(SFeatureCls^ sfcls0, SFeatureCls^ sfcls1, SFeatureCls^ dsfcls, OverlayOption^ option); 注释

#### OverLay 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Analysis.SpatialAnalysis; // 定义变量 Server srv; DataBase db; SFeatureCls sfcls0 = null ; SFeatureCls sfcls1 = null ; SFeatureCls destSfcls = null ; SpatialAnalysis spa; OverlayOption option; // 变量初始化 srv = new Server(); // 连接数据源 srv.Connect( "mapgislocal" , "" , "" ); // 打开数据库 db = srv.OpenGDB( " 中国地图 " ); // 打开主动简单要素类 sfcls0 = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls0.Open( "sfcls" , 0); // 打开被动简单要素类 sfcls1 = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls1.Open( "sfclsReg" , 1); // 创建结果简单要素类 destSfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; destSfcls.Create( "overLay2" , sfcls0.GeomType, 0, 0, null ); // 叠加分析 spa = new SpatialAnalysis(); option = new OverlayOption(); option.OverlayType = MapGIS.Analysis.SpatialAnalysis.OverlayType.Ovly_Sub; // 执行叠加分析 spa.OverLay(sfcls0, sfcls1, destSfcls, option); // 关闭地理要素及数据库，断开服务连接 sfcls1.Close(); destSfcls.Close(); db.Close(); srv.DisConnect(); |  |

备注

关于叠加分析参数 option 注意： （ 1 ）须对此参数设置叠加分析类型属性，如 “option.OverlayType = MapGIS.Analysis.SpatialAnalysis.OverlayType.Ovly_Inter;” 即是相交分析； MapGIS.Analysis.SpatialAnalysis.OverlayType 枚举了叠加操作的各种类型，如 Ovly_Union( 求并 ) ， Ovly_Inter( 相交 ) ， Ovly_Sub( 相减 ) ， Ovly_SymDiff( 对称差 ) ， Ovly_Ident( 判别 ) ；而不同类型的简单要素类进行叠加可以进行的叠加操作有所不同，如下表所示：

| 分析类型 | 逻辑运算 |
| --- | --- |
| 点对区 | 相交、相减 |
| 线对区 | 相交、相减、求并、判别 |
| 区对区 | 相交、相减、求并、判别、对称差 |
| 点对线 | 相交 |
| 区对点 | 相交、相减 |

（ 2 ）当简单要素类 sfcls0,sfcls1 具有严格正确的拓扑信息时 , 设置 option=null[ 默认情况 ] ；当简单要素类 sfcls0,sfcls1 的拓扑信息不完整时，设置 MapGIS.Analysis.SpatialAnalysis.OverlayOption.LabelPnt=1[ 采用 label 点方法 ] 。

（ 3 ）容差半径需要在空间分析中的 Tolerance 属性字段中设置；

#### SpaGeoSql 方法示例

此示例用区类型简单要素类（ regSfcls0 ）去查点类型简单要素（ pntSfcls1 ），查询出包含在区要素中的点要素并生成新的点类型的简单要素类。

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.Analysis.SpatialAnalysis; // 定义变量 Server srv; DataBase db; SFeatureCls sfcls0 = null ; SFeatureCls sfcls1 = null ; SFeatureCls destSfcls = null ; SpatialAnalysis spa; // 变量初始化 srv = new Server(); // 连接数据源 srv.Connect( "mapgislocal" , "" , "" ); // 打开数据库 db = srv.OpenGDB( " 中国地图 " ); // 打开待查询的源简单要素类 0 sfcls0 = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls0.Open( "regSfcls0" , 1); // 打开待查询的源简单要素类 1 sfcls1 = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls1.Open( "pntSfcls1" , 1); // 创建结果简单要素类 destSfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; destSfcls.Create( "SpaGeosql4" , sfcls1.GeomType, 0, 0, null ); // 初始化空间查询对象 spa = new SpatialAnalysis(); // 包含关系 spa.SpaGeoSql(sfcls0, sfcls1, destSfcls, GSQLOperType.Within, false ); // 关闭地理要素及数据库，断开服务连接 sfcls0.Close(); sfcls1.Close(); destSfcls.Close(); db.Close(); srv.DisConnect(); |

备注

（ 1 ）空间几何查询，其中查询 / 判别类型分为： EQUAL- 相等： DISJOINT- 相离； INTERSECT- 相交； TOUCH- 相邻； CROSS- 相穿： WITHIN- 包含于； CONTAIN- 包含； OVERLAY- 相叠。 （ 2 ）裁剪框简单要素类要求为区类型。 （ 3 ）容差半径需要在空间分析中的 Tolerance 属性中设置。

## SPBufferOption类

- Kind: `class`
- API name: `SPBufferOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPBufferOption%E7%B1%BB.htm
- Content checksum: `2a1495582adccbfd151d455af401c18e5d6a1536e50bc5fca9abf27a62e9dcc1`

## SPBufferOption 类

空间缓冲参数设置

构造函数： public SPBufferOption();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Clr | int | 可读写，颜色值 |
| DynPrjRad | double | 可读写，采用动态投影时的缓冲半径 |
| FldName | string | 可读写，按属性缓冲时指定的属性字段 |
| IsAtt | bool | 可读写，是否按属性字段的值进行缓冲 |
| IsDissolve | bool | 可读写，是否合并 |
| IsDynPrj | bool | 可读写，是否采用动态投影 ( 对于经纬度数据请使用动态投影 ) |
| LeftRad | double | 可读写，左半径 |
| LineEndType | BufJointType | 可读写，边界类型 |
| MultiFeatureOpr | bool | 可读写，复合要素操作 |
| ProcessCallback | LogEventReceiver | 可读写，过程回调 |
| RightRad | double | 可读写，右半径 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SPClipLineOption类

- Kind: `class`
- API name: `SPClipLineOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPClipLineOption%E7%B1%BB.htm
- Content checksum: `c9c31a155316442494e8b6db30040aa866485485f4253211c9a31c89f4441199`

## SPClipLineOption 类

剪断线参数设置

构造函数： public SPClipLineOption();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ClipLineMode | SPClipLineMode | 可读写，剪断线模式 |
| ProcessCallback | LogEventReceiver | 可读写，过程回调 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SPDeleteIdenticalOption类

- Kind: `class`
- API name: `SPDeleteIdenticalOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPDeleteIdenticalOption%E7%B1%BB.htm
- Content checksum: `41fba1c969ff639f4c4ca67aebdf7a44d8545b2aa924d34153ff4e8deb8ed91d`

## SPDeleteIdenticalOption 类

删除重复线参数设置

构造函数： public SPDeleteIdenticalOption();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| FldNames | string[] | 可读写，属性字段名列表 |
| FldValues | string[] | 可读写，属性字段值列表 |
| ProcessCallback | LogEventReceiver | 可读写，过程回调 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SPDissolveOption类

- Kind: `class`
- API name: `SPDissolveOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPDissolveOption%E7%B1%BB.htm
- Content checksum: `5a653bf4c80d3f9715541dbcf04a73c272590bdf9782dfc88d1e7a9bba08b283`

## SPDissolveOption 类

空间分析融合区参数

构造函数： public SPDissolveOption();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Clr | int | 可读写，颜色值 |
| FldNames | string[] | 可读写，属性字段列表 |
| MultiFeatureOpr | bool | 可读写，复合要素操作 |
| ProcessCallback | LogEventReceiver | 可读写，过程回调 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SPEliminateRegOption类

- Kind: `class`
- API name: `SPEliminateRegOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPEliminateRegOption%E7%B1%BB.htm
- Content checksum: `d211cfc80e555e440d0f34496305762b4bc38c1f4dd5aa916d003a9a5e206ffc`

## SPEliminateRegOption 类

消除区参数设置

构造函数： public SPEliminateRegOption();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| EliminateRegMode | EliminateMode | 可读写，消除区模式 |
| FldNames | string[] | 可读写，属性字段列表 |
| MinRegArea | double | 可读写，最小区面积 |
| ProcessCallback | LogEventReceiver | 可读写，过程回调 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SPJoinEdgeOption类

- Kind: `class`
- API name: `SPJoinEdgeOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPJoinEdgeOption%E7%B1%BB.htm
- Content checksum: `10323d16d6c9b4f32555356a755ae3088076b45ab4dcdf2bf50e2f8bf2e0424e`

## SPJoinEdgeOption 类

接边参数设置

构造函数： public SPJoinEdgeOption();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| FldNames | string[] | 可读写，属性字段列表 |
| ProcessCallback | LogEventReceiver | 可读写，过程回调 |
| WhereClause1 | string | 可读写，简单要素类 1 的接边条件 |
| WhereClause2 | string | 可读写，简单要素类 2 的接边条件 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SPLayerOIdPair类

- Kind: `class`
- API name: `SPLayerOIdPair`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPLayerOIdPair%E7%B1%BB.htm
- Content checksum: `1350b568a46b78a7a4ad411bf88c7fb7ecb4407651f88f347570a7455b1ee8e5`

## SPLayerOIdPair 类

区信息 ( 用于融合图元参数和剪除图元参数 )

构造函数： public SPLayerOIdPair();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| GeomID | long | 可读写，图元索引编号 |
| LayerID | int | 可读写，图层编号 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SPLinkLineOption类

- Kind: `class`
- API name: `SPLinkLineOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPLinkLineOption%E7%B1%BB.htm
- Content checksum: `a8e8803925d80c1940b22b3483020f4ef9851e182bd9d89552363a1a43ab1d27`

## SPLinkLineOption 类

连接线参数设置

构造函数： public SPLinkLineOption();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| FldNames | string[] | 可读写，属性字段列表 |
| MultiFeatureOpr | bool | 可读写，复合要素操作 |
| ProcessCallback | LogEventReceiver | 可读写，过程回调 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SPMuringBufferOption类

- Kind: `class`
- API name: `SPMuringBufferOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPMuringBufferOption%E7%B1%BB.htm
- Content checksum: `ede2999b2cca523014971a7ad12eecd0838c8a5439bbc7f40ed76f22669598fd`

## SPMuringBufferOption 类

多环缓冲区参数

构造函数： public SPMuringBufferOption();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Clr | int | 可读写，颜色值 |
| Distances | double[] | 可读写，缓冲距离列表 |
| IsDissolve | bool | 可读写，是否合并 |
| IsDynPrj | bool | 可读写，是否采用动态投影 ( 对于经纬度数据请使用动态投影 ) |
| LineEndType | BufJointType | 可读写，边界类型 |
| MultiFeatureOpr | bool | 可读写，复合要素操作 |
| ProcessCallback | LogEventReceiver | 可读写，过程回调 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SPOverlayOption类

- Kind: `class`
- API name: `SPOverlayOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPOverlayOption%E7%B1%BB.htm
- Content checksum: `94c127111db840cd573b804a63ddc252c3752dc30c09e53f773a4f758554f2ba`

## SPOverlayOption 类

空间叠加 / 裁剪的参数

构造函数： public SPOverlayOption();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AttOptType | OverlayAttOptType | 可读写，属性操作类型 |
| InfoOptType | OverlayInfoOptType | 可读写，公有部分图形参数操作类型 |
| MultiFeatureOpr | bool | 可读写，处理复合要素 |
| OverlayType | OverlayType | 可读写，操作类型 |
| ProcessCallback | LogEventReceiver | 可读写，过程回调 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetExtendOption( out byte extendOpr, out IntPtr pExtendOpr ) | 无 | 获取扩展操作 | extendOpr ： pExtendOpr ： |
| SetExtendOption( char extendOpr, string strExtendOpr ) | 无 | 重载 设置扩展操作 | extendOpr ： pExtendOpr ： |
| SetExtendOption( byte extendOpr, IntPtr pExtendOpr ) | 无 | 重载 设置扩展操作 | extendOpr: 范围 [1,19] 。 1 到 9 用于单独使用，此时 pExpandOpr 传入 IntPtr.Zero ； 11 到 19 用于配合参数 pExpandOpr 共同使用。 pExtendOpr: 当 extendOpr 为 12 时，此参数可传入 SPOverlayWhereClause 对象的 Handle 。 |

## SPOverlayWhereClause类

- Kind: `class`
- API name: `SPOverlayWhereClause`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPOverlayWhereClause%E7%B1%BB.htm
- Content checksum: `059b0901ad913d58818a9556176778a38f58908401e3bef860facba0f3e76721`

## SPOverlayWhereClause 类

叠加分析过滤条件

备注：该对象用于 SPOverlayOption 的方法 SetExtendOption(Byte extendOpr, IntPtr pExtendOpr) ，即 extendOpr 传入 12 ， pExtendOpr 传入此类的 Handle 属性。

构造函数： public SPOverlayWhereClause();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Src0WhereClause | string | 可读写，被裁图层的属性过滤条件 |
| Src1WhereClause | string | 可读写，裁剪框图层的属性过滤条件 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SPRebuildOption类

- Kind: `class`
- API name: `SPRebuildOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPRebuildOption%E7%B1%BB.htm
- Content checksum: `e3bd2f4b1e91eba441306c19c1c692ed607dc0688f4a7854d88ac59912480e0e`

## SPRebuildOption 类

区拓扑参数设置

构造函数： public SPRebuildOption();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ProcessCallback | LogEventReceiver | 可读写，过程回调 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetExtendOption( out byte extendOpr, out IntPtr pExtendOpr ) | 无 | 获取扩展操作 | extendOpr ： pExtendOpr ： |
| SetExtendOption( byte extendOpr, IntPtr pExtendOpr ) | 无 | 扩展操作，预留的参数 建议：1到9用于单独使用。 11 到 19 用于配合 pExtendOpr 共同使用。目前extendOpr只支持传1，pExtendOpr传空，表示保留空洞。 | extendOpr ： pExtendOpr ： |

## SPTopologyChecker类

- Kind: `class`
- API name: `SPTopologyChecker`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPTopologyChecker%E7%B1%BB.htm
- Content checksum: `3f7bf0005e907badea9425e5521972f1d086bfb67944c4b9847ce719852d362e`

## SPTopologyChecker 类

空间分析拓扑检查类

构造函数： public SPTopologyChecker();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddTopologyRule( SPTopologyRuleType ruleType ) | bool 执行成功返回 true ，失败返回 false | 添加拓扑规则 | ruleType: 拓扑规则 |
| CheckTopology( SPTopologyCheckParameter spTopologyCheckParameter, SPTopologyErrorManager spTopologyErrorManager ) | bool 执行成功返回 true ，失败返回 false | 拓扑检查 说明： 指定范围为NULL则全局检查，不为NULL按指定位置进行检查 | spTopologyCheckParameter ：拓扑检查参数类 spTopologyErrorManager ：拓扑检查错误管理类 |
| ClearTopologyRule() | bool 执行成功返回 true ，失败返回 false | 清空拓扑规则 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| RemoveTopologyRule( int index ) | bool 执行成功返回 true ，失败返回 false | 移除一条拓扑规则 | index: 规则索引号 |
| SetCheckSfcls( SFeatureCls sfcls0, SFeatureCls sfcls1 ) | 无 | 设置检查对象 | sfcls0: 目标对象 sfcls1: 参考对象，参考对象可以为空 |

## SPTopologyCheckParameter类

- Kind: `class`
- API name: `SPTopologyCheckParameter`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPTopologyCheckParameter%E7%B1%BB.htm
- Content checksum: `1376e20cd68d0264bdedc0ccccceda3c4275abe0533c1536a12be862c08f0385`

## SPTopologyCheckParameter 类

空间分析拓扑处理参数类

构造函数： public SPTopologyCheckParameter();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| IsOutputErrorFeature | bool | 可读写，是否输出拓扑错误要素 |
| MaxErrorCount | int | 可读写，最大输出拓扑错误个数 |
| MinArcLength | double | 可读写，最小弧段长度（用于检查微短线，小于该值，则判断为微短线） |
| MinRegArea | double | 可读写，最小区的面积（用于检查碎小区，小于该值，则判断为碎小区） |
| ProcessCallback | LogEventReceiver | 可读写，过程回调 |
| Range | Rect | 可读写，拓扑检查范围（不为空，则按指定的范围检查） |
| Tolerance | double | 可读写，拓扑容差 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SPTopologyEditor类

- Kind: `class`
- API name: `SPTopologyEditor`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPTopologyEditor%E7%B1%BB.htm
- Content checksum: `81cdcecb519c0b4977e15354e817698e11bcbcc6d97847afc2464479b9be0175`

## SPTopologyEditor 类

拓扑编辑类

构造函数： public SPTopologyEditor(SFeatureCls regSfcls);

处理对象为区，对要素类中所有元素进行处理

| 参数 | 描述 |
| --- | --- |
| regSfcls | 区简单要素类 |

构造函数： public SPTopologyEditor(SFeatureCls regSfcls, SFeatureCls lineSfcls);

处理对象为区、线，对要素类中所有元素进行处理

| 参数 | 描述 |
| --- | --- |
| regSfcls | 区简单要素类 |
| lineSfcls | 线简单要素类 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Tolerance | double | 可读写，设置容差，如果不调用此接口，容差默认值为 0.0001 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Close() | 无 | 关闭拓扑编辑类 | 无 |
| ConstructTopo( long regOid ) | Int32 成功 / 失败 大于 0/0 | 通过传入参数区 OID 来拓扑构建 说明：由区简单要素类得到弧段简单要素类 | regOid: 区 OID |
| ConstructTopo( Rect rect ) | Int32 成功 / 失败 大于 0/0 | 通过传入参数矩形范围对区拓扑构建 说明：由区简单要素类得到弧段简单要素类 | rect: 矩形 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetIDsFromReg( long plyID, out ObjectIDs ids ) | Int32 成功 / 失败 大于 0/0 | 根据传入的区 ID 号，查找与该区相关的弧段 ID 列表 | plyID: 区 ID 号 ids ：【输出】弧段 ID 列表 |
| GetLinPos( ObjectID arcID, out IGeometry arc ) | Int32 成功 / 失败 大于 0/0 | 通过弧段 ID 号，获得弧段 | arcID: 弧段 ID 号 arc ：【输出】对应弧段 |
| GetRegIDs( long plyID, out ObjectIDs ids ) | Int32 成功 / 失败 大于 0/0 | 根据区的 ID ，获取更新该区时涉及的周围区的 ID 列表 说明：获得的 ID 列表中包含原区，即包含 plyID | plyID: 输入区 ID ids ：【输出】周围区的 ID 列表 |
| Merge( ObjectIDs srcIDs, out ObjectIDs desIDs ) | Int32 成功 / 失败 大于 0/0 | 融合区 说明：传入区的 id 列表 pBufIDs_Src ，融合该列表内的区 , 如果为空则融合全局的区，得到融合后的列表 pBufIDs_Des 注：可以通过设置属性参数 ppFldName 来融合区。 | srcIDs: 原区 ID 列表 desIDs: 【输出】结果区 ID 列表 |
| QueryArc( Rect rect, out ObjectIDs arcIDs ) | Int32 成功 / 失败 大于 0/0 | 根据矩形范围查询弧段 , 返出弧段 ID 列表 | rect ：矩形范围 arcIDs ：【输出】弧段 ID 列表 |
| UpdateRegByLin( ObjectID arcID, IGeoLine line ) | Int32 成功 / 失败 大于 0/0 | 更新区 | arcID: 弧段 ID 号 line: 线 |

## SPTopologyErrorFixParameter类

- Kind: `class`
- API name: `SPTopologyErrorFixParameter`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPTopologyErrorFixParameter%E7%B1%BB.htm
- Content checksum: `0f910e23b258901ad951c418022c305ad8fe9ead002972e5b410246fc2b06441`

## SPTopologyErrorFixParameter 类

空间分析拓扑错误修复参数类

构造函数： public SPTopologyErrorFixParameter();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ClipParam | SPLayerOIdPair | 可读写，剪除图元参数（用户通过设置参数来确定剪除哪一个图元上的重叠部分， layer==0 表示目标图层， layer==1 表示参考图层） |
| MergeParam | SPLayerOIdPair | 可读写，融合图元参数 ( 用户通过设置参数来确定将重叠部分融合到哪一个图元， layer==0 表示目标图层， layer==1 表示参考图层 ) |
| ProcessCallback | LogEventReceiver | 可读写，过程回调 |
| RuleType | SPTopologyErrorFixType | 可读写，拓扑错误修复类型 |
| Tolerance | double | 可读写，拓扑容差 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SPTopologyErrorFix类

- Kind: `class`
- API name: `SPTopologyErrorFix`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPTopologyErrorFix%E7%B1%BB.htm
- Content checksum: `4cf616b30f5345205aa5f0fd2ecc653ab90b76e4c53b5f48bb5744f0d49dd803`

## SPTopologyErrorFix 类

空间分析拓扑错误管理修复类

构造函数： public SPTopologyErrorFix();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| TopologyErrorFix( SPTopologyErrorInfo spTopologyErrorInfo, SPTopologyErrorFixParameter spTopologyErrorFixParameter ) | bool 执行成功返回 true ，失败返回 false | 拓扑错误修复 | spTopologyErrorInfo: 一条错误记录 spTopologyErrorFixParameter: 拓扑错误修复参数 |

## SPTopologyErrorInfo类

- Kind: `class`
- API name: `SPTopologyErrorInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPTopologyErrorInfo%E7%B1%BB.htm
- Content checksum: `4f98f14376b0259957da1f699fe80fc44cf0d41eddb1e6f0ebe0a4845aa3d541`

## SPTopologyErrorInfo 类

空间分析拓扑错误信息类

构造函数： public SPTopologyErrorInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ErrorDestFeature | IGeometry | 可读写，错误结果要素 |
| ReferSfcls | SFeatureCls | 可读写，参考简单要素类 |
| ReferSfclsOid | long | 可读写，参考简单要素类中图元的 OID |
| RuleType | SPTopologyRuleType | 可读写，拓扑规则 |
| SrcSfcls | SFeatureCls | 可读写，目标简单要素类 |
| SrcSfclsOid | long | 可读写，目标简单要素类中图元的 OID |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SPTopologyErrorManager类

- Kind: `class`
- API name: `SPTopologyErrorManager`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPTopologyErrorManager%E7%B1%BB.htm
- Content checksum: `5c00728d1523d03b84150e0e1c2c78ffad914ed96594690bcc85ef086368c1d5`

## SPTopologyErrorManager 类

空间分析拓扑错误管理类

构造函数： public SPTopologyErrorManager();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddTopologyError( SPTopologyErrorInfo errorRcd ) | bool 执行成功返回 true ，失败返回 false | 添加一条拓扑错误记录 | errorRcd: 错误记录 |
| ClearTopologyError() | bool 执行成功返回 true ，失败返回 false | 清空所有拓扑错误记录 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| ExportTopologyErrors( string filePath ) | int 成功返回大于 0 ，失败返回小于等于 0 | 导出拓扑错误（ .db 数据库文件保存到本地） | filePath ：本地保存路径 |
| GetCurrentErrorNum() | int 成功返回当前错误个数 | 获取当前错误个数 | 无 |
| GetTopoError( int index ) | SPTopologyErrorInfo 成功返回错误记录 | 获取第 index 条错误记录， index 从 0 开始 | index: 错误记录索引 |
| ImportToplogyErrors( string filePath ) | int 成功返回大于 0 ，失败返回小于等于 0 | 从本地加载拓扑错误 | filePath ：拓扑错误文件路径 |
| RemoveTopologyError( int index ) | bool 执行成功返回 true ，失败返回 false | 移除一条拓扑错误记录 | index: 错误记录索引 |

## SPTopologyRuleTranslator类

- Kind: `class`
- API name: `SPTopologyRuleTranslator`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-SPTopologyRuleTranslator%E7%B1%BB.htm
- Content checksum: `70d7b1a9d6ce7f71985f28a8eeee59827d160fe5109cba06a71dd93d6c14ef5f`

## SPTopologyRuleTranslator 类

空间分析拓扑规则翻译类

构造函数： public SPTopologyRuleTranslator();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| ConvertTopologyRule( SPTopologyRuleType ruleType, out string sRuleType ) | bool 执行成功返回 true ，失败返回 false | 转换拓扑规则（英文 --> 中文） | ruleType: 拓扑规则 sRuleType: 【输出】拓扑规则中文 |
| DescribeTopologyRule( SPTopologyRuleType ruleType, out string description ) | bool 执行成功返回 true ，失败返回 false | 描述拓扑规则 | ruleType: 拓扑规则 description: 【输出】拓扑规则描述 |
| Dispose() | 无 | 销毁对象 | 无 |

## TopoChecker类

- Kind: `class`
- API name: `TopoChecker`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-TopoChecker%E7%B1%BB.htm
- Content checksum: `154f3e5214b4a2c3bd91271592b63a164c80c1d561e9b1d0c95127e70fe7bed5`

## TopoChecker 类

拓扑检查类

构造函数： public TopoChecker();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CreateProgressBar( string title ) | bool 执行成功返回 true ，失败返回 false | 添加进度条 | title ：标题 |
| CrossCheck( SFeatureCls sfcls, out ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 重载 . 相交线检查 | sfcls ：待检查的简单要素类 oids ：【输出】拓扑查错（相交线检查）之后的结果 ID 序列。 |
| CrossCheck( SFeatureCls sfcls, SFeatureCls dsfcls ) | bool 执行成功返回 true ，失败返回 false | 重载 . 相交线检查 ，相交线检查线类型简单要素类（ sfcls ）的拓扑错误，生成拓扑查错后的线类型的简单要素类 | sfcls ：待检查的简单要素类 dsfcls ：结果简单要素类 |
| DangleLineCheck( SFeatureCls sfcls, out ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 重载 . 悬挂线检查 | sfcls ：待检查简单要素类 oids ：【输出】拓扑查错（悬挂线查错）之后的结果 ID 序列 |
| DangleLineCheck( SFeatureCls sfcls, SFeatureCls dsfcls ) | bool 执行成功返回 true ，失败返回 false | 重载 . 悬挂线检查 | sfcls ：待检查简单要素类 dsfcls ：结果简单要素类 |
| DestroyProgressBar() | 无 | 删除进度条 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| LinOverRegCheck( SFeatureCls lsfcls, SFeatureCls rsfcls, out ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 重载 . 线跨越区检查 | lsfcls ：待处理线简单要素类 rsfcls ：待处理区简单要素类 oids ：【输出】结果 ID 序列 |
| LinOverRegCheck( SFeatureCls lsfcls, SFeatureCls rsfcls, SFeatureCls dsfcls ) | bool 执行成功返回 true ，失败返回 false | 重载 . 线跨越区检查 | lsfcls ：待处理线简单要素类 rsfcls ：待处理区简单要素类 dsfcls ：结果简单要素类 |
| OverlapCheck( SFeatureCls sfcls, out ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 重载 . 重叠线检查 | sfcls ：待检查简单要素类 oids ：【输出】结果 ID 序列 |
| OverlapCheck( SFeatureCls sfcls, SFeatureCls dsfcls ) | bool 执行成功返回 true ，失败返回 false | 重载 . 重叠线检查 | sfcls ：待检查简单要素类 dsfcls ：结果简单要素类 |
| PntOverlapCheck( SFeatureCls sfcls, out ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 重载 . 重叠点检查 | sfcls ：待检查简单要素类 oids ：【输出】结果 ID 序列 |
| PntOverlapCheck( SFeatureCls sfcls, SFeatureCls dsfcls ) | bool 执行成功返回 true ，失败返回 false | 重载 . 重叠点检查 | sfcls ：待检查简单要素类 dsfcls ：结果简单要素类 |
| RegOverlapRegCheck( SFeatureCls sfcls0, SFeatureCls sfcls1, out ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 重载 . 重叠区检查 | sfcls0 ：待检查区简单要素类 1 sfcls1 ：待检查区简单要素类 2 oids ：【输出】结果 ID 序列 |
| RegOverlapRegCheck( SFeatureCls sfcls0, SFeatureCls sfcls1, SFeatureCls dsfcls ) | bool 执行成功返回 true ，失败返回 false | 重载 . 重叠区检查 | sfcls0 ：待检查区简单要素类 1 sfcls1 ：待检查区简单要素类 2 dsfcls ：结果简单要素类 |
| RegOverlapRegCheck( SFeatureCls sfcls, out ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 重载 . 重叠区检查 | sfcls ：待检查简单要素类 oids ：【输出】结果 ID 序列 |
| RegOverlapRegCheck( SFeatureCls sfcls, SFeatureCls dsfcls ) | bool 执行成功返回 true ，失败返回 false | 重载 . 重叠区检查 | sfcls ：待检查简单要素类 dsfcls ：结果简单要素类 |
| SelfCloseCheck( SFeatureCls sfcls, out ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 重载 . 线封闭检查 | sfcls ：待检查简单要素类 oids ：【输出】结果 ID 序列 |
| SelfCloseCheck( SFeatureCls sfcls, SFeatureCls dsfcls ) | bool 执行成功返回 true ，失败返回 false | 重载 . 线封闭检查 | sfcls ：待检查简单要素类 dsfcls ：结果简单要素类 |
| SelfCrossCheck ( SFeatureCls sfcls, out ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 重载 . 自相交检查 | sfcls ：待检查简单要素类 oids ：【输出】结果 ID 序列 |
| SelfCrossCheck( SFeatureCls sfcls, SFeatureCls dsfcls ) | bool 执行成功返回 true ，失败返回 false | 重载 . 自相交检查 | sfcls ：待检查简单要素类 dsfcls ：结果简单要素类 |

### 示例

#### SelfCrossCheck(SFeatureCls,ObjectIDs) 示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Analysis.SpatialAnalysis; // 定义变量 Server srv; DataBase db; SFeatureCls sfcls0 = null ; SFeatureCls destSfcls = null ; TopoChecker topoChecker; // 变量初始化 srv = new Server(); // 连接数据源 srv.Connect( "mapgislocal" , "" , "" ); // 打开数据库 db = srv.OpenGDB( " 示例数据 " ); // 打开待查询的源简单要素类 sfcls0 = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls0.Open( " 经纬线 " , 1); // 创建结果简单要素类 destSfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; destSfcls.Create( "CrossCheck" , sfcls0.GeomType, 0, 0, null ); // 线相交检查 topoChecker = new TopoChecker(); topoChecker.SelfCrossCheck(sfcls0, destSfcls); // 关闭地理要素及数据库，断开服务连接 sfcls0.Close(); destSfcls.Close(); db.Close(); srv.DisConnect(); |  |

## TopoCheckOption类

- Kind: `class`
- API name: `TopoCheckOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-TopoCheckOption%E7%B1%BB.htm
- Content checksum: `e52d8666d10759c22b9eeb4d94943b55fbbc7c69bfe850cb217d1195b60da895`

## TopoCheckOption 类

拓扑错误检查开关

构造函数： public TopoCheckOption();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| AcrossArc | bool | 是否检查弧段相交 |
| DangleArc | bool | 是否检查悬挂弧段 |
| DelShortArc | bool | 是否删除微短弧段 |
| RepeatArc | bool | 是否检查重复弧段 |
| RepeatDot | bool | 是否检查坐标点重复 |
| SelfCross | bool | 是否检查弧段自相交 |
| ShortArc | bool | 是否检查微短弧段 |
| SingleDot | bool | 是否检查孤立节点 |

## TopoErrorInfo类

- Kind: `class`
- API name: `TopoErrorInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-TopoErrorInfo%E7%B1%BB.htm
- Content checksum: `71c7079bdc41889941315320270ab352c3dd0d5e33443641c105c9a7fcd50cdc`

## TopoErrorInfo 类

拓扑错误信息

示例：请参考 TopoOperation 类的 TopoCheck 方法示例

构造函数： public TopoErrorInfo();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Arc1 | long | 出错的弧段 1 |
| Arc2 | long | 出错的弧段 2 |
| ErrPos | Dot | 出错的位置 |
| ErrType | TopErrType | 错误类型 |
| Node | long | 出错的节点 |

## TopoOperation类

- Kind: `class`
- API name: `TopoOperation`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-TopoOperation%E7%B1%BB.htm
- Content checksum: `41b1eda172082c1bb4d7b2f9e387bcb4658d11cdb037fd2f26da018f0b673c21`

## TopoOperation 类

拓扑操作类

构造函数： public TopoOperation();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| MinLength | double | 可读写，最小弧段长度 ( 检查微短弧段 ) |
| ShowBar | bool | 可读写，是否创建显示界面进度条对话框 |
| Tolerance | double | 可读写，平差半径 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CombineLabelCls ( SFeatureCls sfcls, SFeatureCls dsfcls, bool delNoLabelReg, ObjectIDs partRegIDs ) | bool 执行成功返回 true ，失败返回 false | 将 Label 点简单要素类对象合并到多边形简单要素类 | sfcls ：待合并 Label 点简单要素类，该简单要素类为点类型。 dsfcls ：合并到的区简单要素类，该简单要素类是区类型。 delNoLabelReg ：是否删除没有 Label 点的无效区（ true/false ）。 partRegIDs ：待处理的多边形的 ID 序列，设置 NULL 进行整类处理。 |
| Coordinate( SFeatureCls sfcls, SFeatureCls dsfcls, double radiu ) | bool 执行成功返回 true ，失败返回 false | 归整区或线要素类的边线 | sfcls ：待处理简单要素类 dsfcls ：结果简单要素类 radiu ：容差半径 |
| CreateLabelCls ( SFeatureCls sfcls, ObjectIDs oids, SFeatureCls dsfcls ) | bool 执行成功返回 true ，失败返回 false | 创建 Label 点简单要素类 | sfcls ：待处理区简单要素类 oids ：待处理的区简单要素的 ID 列表 . 设置 NULL 为所有区简单要素生成 label 点 . dsfcls ：结果点简单要素类 , 必须是点类型 . |
| Dispose() | 无 | 销毁对象 | 无 |
| GetNode( SFeatureCls rsfcls, SFeatureCls psfcls ) | bool 执行成功返回 true ，失败返回 false | 获取多边形节点 | rsfcls ：待处理区简单要素类 psfcls ：结果点简单要素类 |
| GetOutLines( SFeatureCls rsfcls, SFeatureCls lsfcls ) | bool 执行成功返回 true ，失败返回 false | 生成简单要素类多边形外轮廓多边形 | rsfcls ：待处理区简单要素类 lsfcls ：结果区简单要素类 |
| GetOvlyLins( SFeatureCls rsfcls, SFeatureCls lsfcls ) | bool 执行成功返回 true ，失败返回 false | 提取简单要素类重复弧段 | rsfcls ：待处理区简单要素类 lsfcls ：结果线简单要素类 |
| JointLinByEdge( SFeatureCls sfcls, SFeatureCls edgesfcls, string fldName, double radiu ) | bool 执行成功返回 true ，失败返回 false | 对等高线通过接边条进行接边 说明： 【图形参数】 合并结果线图形参数与它的某个合并源线相同（合并源线：合并成该线的源线）。 【属性规则】 1. 合并结果线的默认属性（指 MAPGIS 中线的默认属性值）值自动更新； 2. 合并结果线的非默认属性值（若有）与它的某个合并源线相同且图形参数也与此源线相同。 【详细说明】 1.6x 数据有特殊处理； 2. 容差通过 eps 设置。 | sfcls ：待处理线简单要素类 edgesfcls ：接边条简单要素类 fldName ：属性字段 ( 当其为 NULL 时 , 不考虑按属性值接边 , 只依据点与点间的距离值接边 ; 当不为 NULL 时 , 即按属性值接边 ) radiu ：距离参数 , 距接边条此距离值范围的需接边 |
| LineBreakLine( SFeatureCls beBreakLine, SFeatureCls breakLine ) | bool 执行成功返回 true ，失败返回 false | 使用线简单要素类 breakLine 打断线简单要素类 beBreakLine | beBreakLine ：被打断的线简单要素类 breakLine ：用于打断线的简单要素类 |
| LinkLines ( SFeatureCls sfcls, string fldName, ObjectIDs linkLineIDs, SFeatureCls dsfcls, double radiu, bool bAddToCls, LinkLinesunionflag bUnion ) | bool 执行成功返回 true ，失败返回 false | 重载 . 按属性自动连接线 | sfcls ：待处理的线简单要素类 fldName ：根据该属性字段进行连接 linkLineIDs ：待处理线 ID 列表，设置 NULL 表示该线简单要素类中的所有线要素参与处理。 dsfcls ：结果线简单要素类 radiu ：平差容差值 bAddToCls ：如果有空属性值 , 是否要把此要素添加到结果简单要素类 bUnion ：设置联合方式 |
| LinkLines( SFeatureCls sfcls, ObjectIDs linkLineIDs, SFeatureCls dsfcls, double radiu, LinkLinesunionflag bUnion ) | bool 执行成功返回 true ，失败返回 false | 重载 . 自动连接线 示例：请参考 LinkLines( SFeatureCls, String, ObjectIDs, SFeatureCls, Double, Boolean, LinkLinesunionflag) 方法示例 说明：当前方法相对于 LinkLines( SFeatureCls, String, ObjectIDs, SFeatureCls, Double, Boolean, LinkLinesunionflag) 方法，不用指定属性字段，即只要在容差范围的两条线要素之间即可进行连接 | sfcls ：待处理线简单要素类 linkLineIDs ：待处理线 ID 列表 dsfcls ：结果线简单要素类 radiu ：平差容差值 bUnion ：设置联合方式 |
| QuickLinkLines( SFeatureCls sfcls, string fldName, ObjectIDs linkLineIDs, SFeatureCls dsfcls, double radiu, bool bAddToCls, LinkLinesunionflag bUnion ) | bool 执行成功返回 true ，失败返回 false | 按属性快速自动连接线 示例：请参考 LinkLines( SFeatureCls, String, ObjectIDs, SFeatureCls, Double, Boolean, LinkLinesunionflag) 方法示例 说明： 【图形参数】 合并结果线图形参数与它的某个合并源线相同（合并源线：合并成该线的源线）。 【属性规则】 1. 不按属性合并，且 dsfcls 不为 null 时，合并结果只保留默认属性（不论有没有线进行了合并），其他情况下均会保留非默认属性； 2. 合并结果线的默认属性（指 MAPGIS 中线的默认属性值）值自动更新； 3. 合并结果线的非默认属性值（若有）与它的某个合并源线相同且图形参数也与此源线相同。 【详细说明】 1.6x 和 7x 处理方法相同； 2. 根据属性合并值，合并的对象是属性值相等且相接的线，此处的属性值相等指的是属性值不为 NULL 且值相等，包括属性值等于空字符串，但串的长度相等的情况； 3. 对 7x 数据， LinkLinesunionflag 为 MultiLine 时要合并的线只是组合成多线， LinkLinesunionflag 为 notUnion 时要合并的线会连接成一条单线；对 6x 数据。 LinkLinesunionflag 为 MultiLine 或 anyLine 都会连接成一条单线； 4. 合并结果中源多线会被打散为单线（不论 LinkLinesunionflag 的值是多少）；对于多线自身，若其中的两单线相接，则一定会合并，合并结果是单线还是多线依旧上面 anyLine 条判断； 5. 合并的最基本要求是两线邻接，若有三条线或跟多线共邻接于一个点，则这几条线都不会合并。 | sfcls ：待处理线简单要素类 fldName ：根据该属性字段进行连接 linkLineIDs ：待处理线 ID 列表 dsfcls ：结果线简单要素类 radiu ：平差容差值 bAddToCls ：如果有空属性值 , 是否要把此要素添加到结果简单要素类 bUnion ：设置联合方式 |
| RebuildReg ( SFeatureCls sflcs, SFeatureCls dsfcls, bool bCreateLabelDot, bool bUnitReg, bool bUnitByAtt, string fldName, bool bUnitLabelDot, bool delNodLabelReg ) | bool 执行成功返回 true ，失败返回 false | 重新生成多边形要素 | sflcs ：待处理区简单要素类 dsfcls ：结果区简单要素类 bCreateLabelDot ：是否产生 label 点 bUnitReg ：是否合并区 bUnitByAtt ：是否根据属性进行合并 fldName ：根据属性合并时采用的属性字段，为 true 时有效 bUnitLabelDot ：是否归并 label 点 delNodLabelReg ：是否删除无效 Label 区 |
| SearchSubReg( SFeatureCls sfcls, ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 简单要素类搜子区 说明： 【图形参数】不变，对于父区和子区都保持原来的图形参数。 【属性规则】会更新默认属性 ( 面积 / 长度 ) 。 【详细说明】 1. 由 Tolerance 设置容差，建议设置为 0.0001 2. 不支持多区 3. 当 oids 为 null 全局搜子区时，对所有区进行搜子区。若父区中有子区，子区中有孙区的情况，搜区结果就成了父区被子区挖掉变成带洞区，子区被孙区挖掉形变成带洞区，孙区不变； 4. 当 oids 不为 null 部分搜子区时，逐一将传入的区作为父区，去找该区的真正子区，找到后就用子区去挖父区，父区就变成带洞区。 5. 传入的区要保证没有拓扑错误，函数不做区拓扑错误检查，当有拓扑错误时，搜区结果不确定，可能不对。 | sfcls ：待处理区简单要素类 oids ：待搜子区的 ID 序列列表， null 表示全局搜子区 |
| SelfCrossClip( SFeatureCls sfcls, ObjectIDs oids ) | bool 执行成功返回 true ，失败返回 false | 自相交剪断 说明： 【图形参数】图形参数不变 【属性规则】 . 属性字段不会增加，剪断后会对新生成的线重新计算默认字段 mpLength 【详细说明】 1. 重叠坐标含义解释：这里的重叠坐标指的是一个线上的重叠坐标，而不是线和线之间的重叠坐标。 2. 不支持多线的自相交剪断。 | sfcls ：待处理的简单要素类 oids ：结果 ID 列表 |
| SetClipArcMode( ClipLineMode mode ) | bool 执行成功返回 true ，失败返回 false | 设置剪断线模式 | mode ：剪断线模式 |
| SetClipType( ClipRefMode mode ) | bool 执行成功返回 true ，失败返回 false | 设置剪断线类型 | mode ：剪断线引用方式 |
| SpliteRegion ( SFeatureCls sfcls, ObjectIDs unionRegIDs, IGeoLine spliteLin, out ObjectIDs resultRegIDs ) | bool 执行成功返回 true ，失败返回 false | 区简单要素类分割 | sfcls ：待处理区简单要素类 unionRegIDs ：待处理的 ID 列表，设置 NULL 处理全部。 spliteLin ：分割线 resultRegIDs ：结果 ID 列表 |
| SRegToSLin ( SFeatureCls rsfcls, SFeatureCls lsfcls ) | bool 执行成功返回 true ，失败返回 false | 区要素类边界转线要素类 | rsfcls ：区简单要素类 lsfcls ：结果线简单要素类 |
| TopoCheck( SFeatureCls sfcls, int maxErr, RegTopoCheckOption opt, out List< RegTopoErrorInfo > errInfo ) | bool 执行成功返回 true ，查询出拓扑错误信息，失败返回 false | 重载 . 拓扑查错 说明： 【图形参数】不涉及图形参数操作 【属性规则】不涉及属性操作 【详细说明】 1. 由 Tolerance 设置容差，建议设置为 0.0001 2. 多区的碎小区错误检查是对多区中每个单区的检查，若有一个单区为碎小区，则该多区由碎小区错误； 3. 区拓扑查错依次进行 3 个方面的拓扑查错：①单个区错误查询；②碎小区查询；③重叠区查询，拓扑查错的顺序遵循两个规则： ①一旦一个区在错误检查中被标记，则该区与其他区的错误不再被标记。如：区 A ， B ， C ，三者 id 由小到大， A 与 B 重叠， B 与 C 重叠；则对 A 检查时检查到 A 与 B 重叠， A 、 B 都被判定为错误区，不再算作拓扑查错的候选区， B ， C 间的重叠不会查到。 ②一个区只要发现有错误，就不再进行后面类型的错误检查，因此有多种或多个同类型错误的区只能检查出一个错误。如，区 A ， B 两者有重叠且 A 自相交，则对 A 的拓扑查错在检查到 A 的自相交错误后就将 A 判定为错误区，不再继续查错；又如 A 是一个多区，由 A1 ， A2 ， A3 三个部分组成，且 A1 ， A2 为碎小区， A3 另一个区 B 有重叠，对 A 的拓扑检查只会查到有一个碎小区错误。 4.K9 中单个区错误查询中的检查的顺序于与此不同，因此若一个区有多种类型的错误，在 K9 和 K10 中检查后显示的错误可能不同。 K9 的单个区错误查询中，狭窄区查错在自相交查错前， K10 中则是先进行自相交查错再进行狭窄区查错。 | sfcls ：需要拓扑查错的简单要素类对象 maxErr ：最多错误个数 opt ：拓扑错误类型 errInfo ：【输出】返回拓扑错误信息 |
| TopoCheck ( SFeatureCls sfcls, Rect rect, int maxErr, TopoCheckOption opt, out List< TopoErrorInfo > errInfo ) | bool 执行成功返回 true ，查询出拓扑错误信息，失败返回 false | 重载 . 拓扑查错 说明： 【图形参数】图形参数不变 【属性规则】属性不变 【详细说明】 1. 只支持线简单要素类检查。不支持其他类型。 2. 线简单要素类进行拓扑检查时会删除线上的重复点。 3. 类成员 MinLength 必须大于 0 。 4. 类成员 Tolerance 必须大于 0 。 5. 支持对多线的检查，并且把多线作为一个整体进行检查，不会把多线打散。错误 id 号使用该多线的 id 号。举例说明：现有一个 id 号为 10 的多线，该多线包含两个 CAnyLine 类型的线，其中一条线存在自相交，那么拓扑检查结果，错误弧段号为 10 ，错误类型为自相交。 6. 线拓扑错误优先级含义说明：线拓扑错误有优先级的区分，对于像弧段自相交、弧段相交的拓扑错误，改正后又可能引发新的错误，所以要优先处理。而像微短线、坐标点重复等情况，处理后不会引发别的错误，优先级较低。总体来说，优先级由高到低依次为：孤立节点、悬挂弧段、弧段自相交、弧段相交、坐标点重复、重复弧段、微短弧段。 7. 由于线拓扑错误有优先级的区分，当同时存在多种错误时，只显示优先级比较高的错误信息，所以无法一次全部查找完。同时当改了一个错误可能会引发另外一个错误。也会造成无法一次查找完的情况。 8. 进行线的拓扑检查是为了后面的成区做准备。 | sfcls ：需要拓扑查错的简单要素类对象 rect ：拓扑查错的逻辑范围 maxErr ：最多错误个数 opt ：拓扑错误类型 errInfo ：【输出】返回拓扑错误信息 |
| TopoRegion ( SFeatureCls sfcls, ObjectIDs unionRegIDs, SFeatureCls dsfcls, out ObjectIDs resultRegIDs ) | bool 执行成功返回 true ，失败返回 false | 拓扑成区 | sfcls ：待处理区简单要素类 unionRegIDs ：待处理的 ID 列表 dsfcls ：结果区简单要素类 resultRegIDs ：【输出】结果 ID 列表 |
| UnionRegion( SFeatureCls sfcls, ObjectIDs unionRegIDs, out ObjectIDs resultRegIDs ) | bool 执行成功返回 true ，失败返回 false | 合并区 | sfcls ：待处理区简单要素类 unionRegIDs ：待处理的 ID 列表 resultRegIDs ：【输出】结果 ID 列表 |

### 示例

#### CombineLabelCls 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Analysis.SpatialAnalysis; // 定义变量 Server srv; DataBase db; SFeatureCls sfcls0 = null ; SFeatureCls sfcls1 = null ; TopoOperation topoOper; // 变量初始化 srv = new Server(); // 连接数据源 srv.Connect( "mapgislocal" , "" , "" ); // 打开数据库 db = srv.OpenGDB( " 中国地图 " ); // 打开待合并 Label 点简单要素类 sfcls0 = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls0.Open( "lblPntSfcls" , 1); // 打开合并到的区简单要素类 sfcls1 = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls1.Open( "lblRegSfcls" , 1); // 将 Label 点简单要素类对象合并到多边形简单要素类 topoOper = new TopoOperation(); bool brtn = topoOper.CombineLabelCls(sfcls0, sfcls1, true , null ); // 关闭地理要素及数据库，断开服务连接 sfcls0.Close(); sfcls1.Close(); db.Close(); srv.DisConnect(); |  |

备注： 进行 Label 归并操作时，请确保参与此操作的简单要素类处于未使用状态（或关闭状态）。

#### CreateLabelCls 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Analysis.SpatialAnalysis; using MapGIS.GeoObjects.Geometry; // 定义变量 Server srv; DataBase db; SFeatureCls sfcls0 = null ; SFeatureCls dsfcls = null ; TopoOperation topoOper; // 变量初始化 srv = new Server(); // 连接数据源 srv.Connect( "mapgislocal" , "" , "" ); // 打开数据库 db = srv.OpenGDB( " 中国地图 " ); // 打开待处理的区简单要素类 sfcls0 = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls0.Open( "lblRegSfcls" , 1); // 创建结果点简单要素类 dsfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; dsfcls.Create( "dLblPntSfcls0" , GeomType.Pnt, 0, 0, null ); // 执行 topoOper = new TopoOperation(); bool rtn = topoOper.CreateLabelCls(sfcls0, null , dsfcls); // 关闭地理要素及数据库，断开服务连接 sfcls0.Close(); dsfcls.Close(); db.Close(); srv.DisConnect(); |  |

#### LinkLines(SFeatureCls,String,ObjectIDs, SFeatureCls ,Double,Boolean,LinkLinesunionflag) 方法示例

指定属性字段 ( 如 "ID"), 连接处的距离在给定容差半径范围之内 , 对 ID 属性值相等的两两线要素之间进行自动连接操作 .

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Analysis.SpatialAnalysis; // 定义变量 Server srv; DataBase db; SFeatureCls sfcls0 = null ; SFeatureCls dsfcls = null ; TopoOperation topoOper; // 变量初始化 srv = new Server(); // 连接数据源 srv.Connect( "mapgislocal" , "" , "" ); // 打开数据库 db = srv.OpenGDB( " 示例数据 " ); // 打开待处理线简单要素类 sfcls0 = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls0.Open( " 主要河流 " , 1); // 创建结果线简单要素类 dsfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; dsfcls.Create( "link" , sfcls0.GeomType, 0, 0, null ); // 根据属性自动连接线 topoOper = new TopoOperation(); topoOper.LinkLines(sfcls0, "ID" , null , dsfcls, 5, true , LinkLinesunionflag.anyLine); // 关闭地理要素及数据库，断开服务连接 sfcls0.Close(); dsfcls.Close(); db.Close(); srv.DisConnect(); |  |

备注：

（ 1 ）指定属性字段的值相等的两条线才能自动连接；

（ 2 ）两条线要素待连接处之间的距离必须在容差（ radiu ）范围之内才会自动连接。

#### RebuildReg 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Analysis.SpatialAnalysis; // 定义变量 Server srv; DataBase db; SFeatureCls sfcls0 = null ; SFeatureCls dsfcls = null ; TopoOperation topoOper; // 变量初始化 srv = new Server(); // 连接数据源 srv.Connect( "mapgislocal" , "" , "" ); // 打开数据库 db = srv.OpenGDB( " 中国地图 " ); // 打开待处理区简单要素类 sfcls0 = db.GetXClass(XClsType.SFCls) as SFeatureCls; bool opnRegLbl = sfcls0.Open( "reBuildReg" , 1); // 创建结果区简单要素类 dsfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; int crtLbl = dsfcls.Create( "reBuild0" , sfcls0.GeomType, 0, 0, null ); // 拓扑重建 topoOper = new TopoOperation(); bool topoLbl = topoOper.RebuildReg(sfcls0, dsfcls, true , false , false , "" , false , false ); // 关闭地理要素及数据库，断开服务连接 sfcls0.Close(); dsfcls.Close(); db.Close(); srv.DisConnect(); |  |

#### SpliteRegion 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Analysis.SpatialAnalysis; using MapGIS.GeoObjects.Geometry; // 定义变量 Server srv; DataBase db; SFeatureCls sfcls0 = null ; GeoVarLine spliteLin; Dot dot1; Dot dot2; ObjectIDs unionIds; ObjectID unionId; TopoOperation topoOper; // 变量初始化 srv = new Server(); // 连接数据源 srv.Connect( "mapgislocal" , "" , "" ); // 打开数据库 db = srv.OpenGDB( " 示例数据 " ); // 打开待处理区简单要素类 sfcls0 = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls0.Open( " 省级行政区 " , 1); // 初始化折线对象 spliteLin = new GeoVarLine(); // 构造折线对象 dot1 = new Dot(); dot2 = new Dot(); // 构造两点 dot1.X = 10; dot1.Y = 0; dot2.X = 10; dot2.Y = 15; // 将两点连成线 spliteLin.Append(dot1); spliteLin.Append(dot2); // 待处理的 ID 列表 unionIds = new ObjectIDs(); unionId = new ObjectID(); unionId.Int64Val = 2; unionIds.Append(unionId); // 执行区简单要素类分割 topoOper = new TopoOperation(); // 结果 ID 列表 ObjectIDs dIds = null ; topoOper.SpliteRegion(sfcls0, unionIds, spliteLin, out dIds); // 关闭地理要素及数据库，断开服务连接 sfcls0.Close(); db.Close(); srv.DisConnect(); |  |

备注： 指定待分割的 ID 列表不成功，指定就可以。

#### SRegToSLin 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects; using MapGIS.Analysis.SpatialAnalysis; using MapGIS.GeoObjects.Geometry; // 定义变量 Server srv; DataBase db; SFeatureCls sfcls0 = null ; SFeatureCls dsfcls = null ; TopoOperation topoOper; // 变量初始化 srv = new Server(); // 连接数据源 srv.Connect( "mapgislocal" , "" , "" ); // 打开数据库 db = srv.OpenGDB( " 中国地图 " ); // 打开待处理的区简单要素类 sfcls0 = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls0.Open( "reBuildReg" , 1); // 创建结果线简单要素类 dsfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; dsfcls.Create( "regToLine" ,GeomType.Lin, 0, 0, null ); // 区边界转线 topoOper = new TopoOperation(); topoOper.SRegToSLin(sfcls0, dsfcls); // 关闭地理要素及数据库，断开服务连接 sfcls0.Close(); dsfcls.Close(); db.Close(); srv.DisConnect(); |  |

#### TopoCheck(SFeatureCls,Rect,Int32,TopoCheckOption,List<TopoErrorInfo>) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Analysis.SpatialAnalysis; using MapGIS.GeoObjects.Geometry; // 定义数据源、数据库 Server srv = null ; DataBase db = null ; srv = new Server(); // 连接数据源 srv.Connect( "mapgislocal" , "" , "" ); // 打开数据库 db = srv.OpenGDB( " 示例数据 " ); SFeatureCls sfcls0 = null ; // 拓扑查错的逻辑范围 Rect rect = null ; // 拓扑错误类型 TopoCheckOption option = null ; // 拓扑操作 TopoOperation topo = null ; // 最多错误个数 int maxCnts = 5; // 拓扑错误信息 List<TopoErrorInfo> errors = null ; // 打开待剪断的简单要素类 sfcls0 = db.GetXClass(XClsType.SFCls) as SFeatureCls; bool opnAclsLbl = sfcls0.Open( " 经纬线 " , 1); rect = new Rect(-700, 1000, 50, 1800); option = new TopoCheckOption(); // 查弧段相交 option.AcrossArc = true ; // 查悬挂弧段 option.DangleArc = true ; // 删除微短弧段 option.DelShortArc = true ; // 检查重复弧段 option.RepeatArc = true ; // 检查自相交 option.SelfCross = true ; // 拓扑查错 topo = new TopoOperation(); topo.TopoCheck(sfcls0, rect, maxCnts, option, out errors); // 关闭地理要素及数据库，断开服务连接 sfcls0.Close(); db.Close(); srv.DisConnect(); |  |

#### TopoRegion 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Analysis.SpatialAnalysis; using MapGIS.GeoObjects.Geometry; // 定义变量 Server srv; DataBase db; SFeatureCls sfcls0 = null ; SFeatureCls dsfcls = null ; ObjectIDs unionRegIds; ObjectID unionRegId; ObjectIDs dRegIds = null ; // 变量初始化 srv = new Server(); // 连接数据源 srv.Connect( "mapgislocal" , "" , "" ); // 打开数据库 db = srv.OpenGDB( " 示例数据 " ); // 打开待处理的线简单要素类 sfcls0 = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls0.Open( " 经纬线 " , 0); // 创建结果区简单要素类 dsfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; dsfcls.Create( "topoReg" , GeomType.Reg, 0, 0, null ); // 待处理线要素 ID 列表 unionRegIds = new ObjectIDs(); unionRegId = new ObjectID(); unionRegId.Int64Val = 1; unionRegIds.Append(unionRegId); // 拓扑成区 TopoOperation topoOper = new TopoOperation(); topoOper.TopoRegion(sfcls0, unionRegIds, dsfcls, out dRegIds); // 关闭地理要素及数据库，断开服务连接 sfcls0.Close(); dsfcls.Close(); db.Close(); srv.DisConnect(); |  |

备注：

（ 1 ）拓扑成区操作，建议一般是对没有拓扑错误的线简单要素类进行此操作，构建成区简单要素类；

（ 2 ）拓扑成区操作，线简单要素类中待处理的要素需要是一个闭合的多边形才可以转换成功。

## TopoOptionItem类

- Kind: `class`
- API name: `TopoOptionItem`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-TopoOptionItem%E7%B1%BB.htm
- Content checksum: `abeca852262fcd553056f77b777ca32f4cb099b067fab92b14f5397e21c42bb6`

## TopoOptionItem 类

拓扑操作项

构造函数： public TopoOptionItem();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| EntiyType | short | 可读写，图元类型 |
| Oid | long | 可读写，图元 OID |
| OpTyp | short | 可读写，操作类型 |
| Sfcls | SFeatureCls | 可读写，数据 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | TopoOptionItem 成功返回 TopoOptionItem 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## TopoSFCls类

- Kind: `class`
- API name: `TopoSFCls`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/1-TopoSFCls%E7%B1%BB.htm
- Content checksum: `7b695aa1735a3f509f79b262311312058dcf04ed3d1228a51fd9255f21970000`

## TopoSFCls 类

简单要素类的拓扑构建类

构造函数： public TopoSFCls(SFeatureCls sfcls);

| 参数 | 描述 |
| --- | --- |
| sfcls | 简单要素类 |

构造函数： public TopoSFCls(SFeatureCls rsfcls,Rect rc);

| 参数 | 描述 |
| --- | --- |
| rsfcls | 简单要素类 |
| rc | 矩形范围 |

构造函数： public TopoSFCls(SFeatureCls rsfcls,SFeatureCls lsfcls);

| 参数 | 描述 |
| --- | --- |
| rsfcls | 简单要素类 0 |
| lsfcls | 简单要素类 1 |

备注

1. 区的临时拓扑相关操作，包括如下功能：

①区拓扑构建：拓扑构建 (ConstructTopo) 、拓扑重构 (ReSetConstructTopo) 、拓扑重建 (Rebuild) ；

②区边界操作：区边界加点、区边界删点、区边界移点、区边界抽稀；

③区合并与分割：合并区、分割区；

2. 应用场景：

①所有函数能维护区和线的拓扑关系；

② 6x 数据只需传区，不用传弧段，传了也无用；所有函数能正确处理 6x 区数据的弧段、节点的拓扑关系；

3. 不同的构造函数会影响通过拓扑构建或重构函数形成的拓扑类型（永久拓扑、临时拓扑，区别：前者的拓扑构建建立在本地库中，后者建立在临时库中）。

4. 成员函数

①仅与区简单要素类相关的函数： ConstructTopo 拓扑构建； ReSetConstructTopo 拓扑重构； Rebuild 拓扑重建

②与弧段简单要素类相关的函数： GetArcPos ； QueryArc ； UpdateArcPos ； GetArcSNode ； GetArcENode ； AutoMakeRegion ； GetArcSfcls ； LinArc2Reg ； LinInfAtt2Arc ； UpdateNodePos ； GetRegArcIDs ； SpliteRegion ； UnionRegion ；

③与节点简单要素类相关的函数： AutoMakeRegion ； GetArcSNode ； GetArcENode ； UpdateNodePos ； SpliteRegion ； UnionRegion （仅 7x 数据时才相关）；

④调用 SetTolerace 函数设置容差，其缺省值为 0.0001

5. 函数调用规则

①调用所有函数前应保证已通过构造函数传入了区简单要素类；

②调用与弧段、节点简单要素类相关的函数，先确保已调用过构建函数或重构函数。

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AppendArc( IGeoLine line, List<int> nods, Record rcd, LinInfo info ) | long 成功返回弧段 ID | 添加弧段 | line ：待添加的弧段 nods ：弧段节点列表 rcd ：弧段属性记录 info ：图形参数 |
| AutoMakeRegion( SFeatureCls lin, Dot dot, RegInfo defRinf ) | long 成功返回区 ID | 自动成区 说明： 【图形参数】 图形参数，根据传入的 defRinf 进行设置。 defRinf 为空，随机生成；不为空，按传入的 defRinf 结构生成 [ 详细参照结构定义 ] 。 【属性规则】 新生成的区图元会更新默认字段，如果原始区图层还有其他属性字段，那么新生成的区图元的这些其他属性字段会赋值 NULL 。 【详细说明】 1. 传入的点坐标 dot ：作用一：判断该点处是否有区图元存在。方法是对该点向外扩展一个 EPS （值为 0.0000001 ）形成矩形框，然后用该矩形选择判断该点处是否有区存在。作用二：用来选取线元，当点坐标 dot 位于线圈内该线就被选取了。特别说明：传入的线要没有拓扑错误（线与线之间不能有相交的情况 ), 函数内部不检查拓扑错误 ; 选中多个只做一个。 2. 该函数不需要传入容差值，函数中使用默认值 EPS = 0.0000001 。 3. 区的传入方式：通过类的构造函数 TopoSFCls 传入。 4. 不支持多线的手动拓扑造区。 5. 如果传入的是 6x 的区，则传入的线参数无效。 | lin ：线简单要素类 dot ：点对象 defRinf ：区几何信息对象 |
| Close() | 无 | 关闭拓扑类 | 无 |
| ConstructTopo() | bool 执行成功返回 true ，失败返回 false | 建立拓扑结构 , 生成弧段节点要素类和区 | 无 |
| DeleteArc( long arcid ) | bool 执行成功返回 true ，失败返回 false | 删除指定的弧段 | arcid ：弧段 ID |
| DeleteNode( long nodid ) | bool 执行成功返回 true ，失败返回 false | 删除指定的节点 | nodid ：节点 ID |
| Dispose() | 无 | 销毁对象 | 无 |
| GetArcAtt( long arcid ) | Record 成功返回弧段属性记录；失败返回空 | 获取指定弧段的属性记录 | arcid ：弧段 ID |
| GetArcENode( long arcid ) | int 成功返回节点 ID | 获取弧段的尾节点 id 说明： 【图形参数】不涉及图形参数操作； 【属性规则】不涉及属性操作； 【详细说明】 1.6x 和 7x 处理方法相同； 2. 无需设置容差； 3. 调用规则参见类的【函数调用规则】。 | arcid ：弧段 ID |
| GetArcFields() | Fields 成功返回属性结构 | 返回弧段类的属性结构 | 无 |
| GetArcPolygons( long arcid ) | long[] long[0] 为左区号 ID ， long[1] 为右区号 ID | 获取指定弧段的左右区号 | arcid ：弧段 ID |
| GetArcPos( long arcid ) | IGeoLine 成功返回几何线对象，失败返回空 | 获取指定弧段的几何线对象 说明： 【图形参数】不涉及图形参数操作； 【属性规则】不涉及属性操作； 【详细说明】 1.6x 和 7x 处理方法相同； 2. 无需设置容差； 3. 调用规则参见类的【函数调用规则】； 4. 弧段的 arcid 可以是由外部赋值的线简单要素类的 id 或是由区简单要素类生成的弧段简单要素类中线的 id 。 | arcid ：弧段 ID |
| GetArcSfcls() | SFeatureCls 成功返回简单要素类对象，失败返回空 | 获取弧段所在的简单要素类 | 无 |
| GetArcSNode( long arcid ) | int 成功返回节点 ID | 获取指定弧段的前节点 ID 说明： 【图形参数】不涉及图形参数操作； 【属性规则】不涉及属性操作； 【详细说明】 1.6x 和 7x 处理方法相同； 2. 无需设置容差； 3. 调用规则参见类的【函数调用规则】。 | arcid ：弧段 ID |
| GetLastTopoOp() | List< TopoOptionItem > 成功返回最后一次的操作项列表，失败返回 null | 获取最后一次的操作项 | 无 |
| GetNodeArcIDs( long nodid ) | List<long> 成功返回弧段 ID 列表 | 返回指定节点的弧段 ID 列表 | nodid ：节点 ID |
| GetNodeAtt( long nodid ) | Record 成功返回属性记录 | 返回指定节点的属性 | nodid ：节点 ID |
| GetNodeFields() | Fields 成功返回属性结构 | 返回节点类的属性结构 | 无 |
| GetNodePos( long nodid ) | Dot 成功返回节点的几何点坐标，失败返回空 | 获取节点位置 | nodid ：节点 ID |
| GetNodeSfcls() | SFeatureCls 成功返回简单要素类对象，失败返回空 | 获取节点所在的简单要素类 | 无 |
| GetRegArcIDs( long regid ) | ObjectIDs 成功返回弧段 ID 列表 | 返回指定多边形的弧段 ID 列表 说明： 【图形参数】不涉及图形参数操作； 【属性规则】不涉及属性操作； 【详细说明】 1.6x 数据不单独处理； 2. 无需设置容差； 3. 调用规则参见类的【函数调用规则】； 4. 如果多边形是多圈（包括带洞和多区的情况），每圈 IDs 间用 0 隔开，末尾不加 0 ；如：一个多区由两个单区 A,B 组成， A 又带有两个洞，假设 A 的外边界弧段 id 为 1 ，两个洞的弧段 id 为 2,3 ， B 的弧段 id 为 4 ，则取到的序列为 1 0 2 0 3 0 4 。 | regid ：多边形 ID |
| LinArc2Reg( SFeatureCls sfcls ) | bool 执行成功返回 true ，失败返回 false | 线转弧造区 说明： 【图形参数】结果区图形参数随机 【属性规则】 1. 默认属性字段的值自动更新； 2. 非默认字段的值赋为 NULL 。 【详细说明】 1. 容差由通过调用本类的 SetTolerace 函数设置，默认值为 0.0001 ； 2. 调用前应保证线无拓扑错误，该函数内部不对线做剪断处理而成区； 3. 调用规则参见类的【函数调用规则】； 4. 结果区添加到对象的区的简单要素类中，区简单要素类中原有的数据会先被清空； 5. 只有对在容差范围内首尾相连且闭合的线才能成区，生成的区只能为单区。 | sfcls ：需转成区的线简单要素类，可为单 / 多线 |
| LinInfAtt2Arc( SFeatureCls sfcls ) | bool 执行成功返回 true ，失败返回 false | 用线简单要素类更新对象的弧段简单要素类中相应的弧段的图形参数与属性信息 ( 建议不用 ) 说明： 【图形参数】 1. 在参数线简单要素类中线有对应线的弧段的图形参数更新为其对应线的图形参数； 2. 在参数线简单要素类中线无对应线的弧段，图形参数不变； 【属性规则】 1. 弧段简单要素类的属性字段将更新为线简单要素类的属性字段。 【详细说明】 1. 无需设置容差； 2. 调用规则参见类的【函数调用规则】。 | sfcls ：用来更新弧段简单要素类图属信息的线简单要素类，设 null 返回 false 。不可为多线，多线不予处理 |
| QueryArc( Rect rc ) | List<long> 成功返回矩形范围内弧段（该对象弧段简单要素类中的弧段） id 序列集 | 重载 . 查询弧段，矩形查询弧段 说明： 【图形参数】不涉及图形参数操作； 【属性规则】 . 不涉及属性操作； 【详细说明】 1.6x 和 7x 处理方法相同； 2. 无需设置容差； 3. 调用规则参见类的【函数调用规则】； 4. 结果中包括完全落在该范围弧段和与该矩形相交的弧段的 id 。 | rc ：矩形对象 |
| QueryArc( Dot dot ) | long 成功返回最近的弧段 ID | 重载 . 查询弧段，点查询弧段 说明： 【图形参数】不涉及图形参数操作； 【属性规则】不涉及属性操作； 【详细说明】 1.6x 和 7x 处理方法相同； 2. 无需设置容差，点选时扩成矩形选择时默认的半径为 0.0000001 ； 3. 调用规则参见类的【函数调用规则】； 4. 每次只会返回一个弧段的 id ，即一次只能选中一个。 | dot ：点对象 |
| QueryNode( Rect rc ) | List<long> 成功返回节点 ID 列表 | 重载 . 查询节点 ，矩形查询节点 | rc ：矩形对象 |
| QueryNode( Dot dot ) | long 成功返回最近的节点 ID | 重载 . 查询节点 ，点查询节点 | dot ：点对象 |
| Rebuild( ObjectIDs inRegIDs, out ObjectIDs outRegIDs ) | int 成功返回大于 0 ，失败返回小于等于 0 | 重建 说明： 【图形参数】 1. 相交部分的图形参数与它的某个相交源区相同（相交源区：相交结果为该相交部分的源区）； 2. 非相交部分的图形参数不变。 【属性规则】 1. 默认属性值自动更新； 2. 相交部分的非默认属性值与它的某个相交源区相同且图形参数也与这个源区相同； 3. 非相交部分的非默认属性值不变。 【详细说明】 1. 容差由通过调用本类的 SetTolerace 函数设置，默认值为 0.0001 ； 2. 调用规则参见类的【函数调用规则】； 3. 支持有拓扑错误的区。 | inRegIDs ：源区对象 ID 列表 outRegIDs ：返回目的区对象 ID 列表 |
| ReSetConstructTopo() | bool 成功返回 true ，得到组成当前对象的区简单要素类的弧段简单素类和节点简单要素类；失败返回 false | 对区的拓扑重构，将得到区的组成弧段和节点简单要素类 说明： 【图形参数】 1. 对于 7x 数据，若是外部传入的弧段则图形参数不变，否则通过拓扑构建或重构生成弧段简单要素类的图形参数随机，节点要素类只能通过拓扑构建或重构生成因而图形参数随机； 2. 对于 6x 数据，弧段和节点要素类图元与其传入时的相同。 【属性规则】 1. 对于 7x 数据，若是外部传入的弧段则属性不变，否则通过拓扑构建或重构生成弧段简单要素类只有默认参数，节点要素类只能通过拓扑构建或重构生成因而只有默认参数； 2. 对于 6x 数据，弧段和节点要素类属性与其传入时的相同。 【详细说明】 1. 无需设置容差； 2. 调用规则参见类的【函数调用规则】； 3. 重构的结果将得到弧段简单要素类和节点简单要素类。若是 6x 数据，则得到的弧段简单要素类和节点简单要素类就是 6x 数据中的线和点简单要素类，若是 7x 数据，则得到的弧段简单要素类和节点简单要素类是由区的拓扑构建生成； 4. 拓扑构建函数 ConstructTopo 只有初次调用时才会进行构建拓扑，反复调用只会打开第一次构建的拓扑结果。而拓扑重构函数 ReSetConstructTopo 不论第几次调用都会重新构建拓扑。建议尽量调用 ReSetConstructTopo 而非 ConstructTopo 。 | 无 |
| SetTolerace( double dol ) | 无 | 设置容差 | dol ：容差值 |
| SpliteRegion( ObjectIDs unionRegIDs, IGeoLine spliteLin, out ObjectIDs resultRegIDs ) | int 成功返回大于 0 ，失败返回小于等于 0 | 拆分区 说明： 【图形参数】不变 【属性规则】对分割后的区更新默认属性（面积 / 周长），对于其他非默认属性字段值不变 【详细说明】 1. 对于线与区不相交的情况，分割运算后的结果区与原始区相同，并返回 1 ； 2. 结果为单区； 3. 区的传入方式：通过类的构造函数 TopoSFCls 传入； 4. 函数不支持对有拓扑错误的区进行分割区操作； 5. 容差值通过类成员函数 SetTolerace 设置。 | unionRegIDs ：区对象 ID 列表 spliteLin ：几何线对象 resultRegIDs ：【输出】返回拆分后目的区对象的 ID 列表 |
| UnionRegion( ObjectIDs unionRegIDs, out ObjectIDs resultRegIDs ) | int 成功返回大于 0 ，失败返回小于等于 0 | 合并区 说明： 【图形参数】 1. 合并结果区图形参数与它的某个合并源区相同（合并源区：合并成该区的源区） 【属性规则】 1. 合并结果区的默认属性值（指 MAPGIS 中区的默认属性值）自动更新； 2. 合并结果区的非默认属性值与它的某个合并源区相同且图形参数也与这个源区相同。 【详细说明】 1.6x 数据调用 6x 相关函数处理； 2. 容差由通过调用本类的 SetTolerace 函数设置，默认值为 0.0001 ； 3. 调用规则参见类的【函数调用规则】； 4. 合并结果为单区。如， A,B 两个多区， A 由 A1 ， A2 ， A3 三个不相邻的单区， B 由 B1 ， B2 两个不相邻的单区组成，且 A1 与 B1 相邻，则合并结果由 4 个单区组成，包括 A1 和 B1 合并成的 C ， A2 ， A3 ， B2 。 | unionRegIDs ：源区对象 ID 列表 resultRegIDs ：【输出】返回目的区对象 ID 列表 |
| UpdateArcAtt( long arcid, Record rcd ) | bool 执行成功返回 true ，失败返回 false | 更新指定弧段的属性 | arcid ：弧段 ID rcd ：属性记录 |
| UpdateArcFields( Fields flds ) | bool 执行成功返回 true ，失败返回 false | 更新弧段类的属性结构 | flds ：属性结构 |
| UpdateArcPos( long arcid, IGeoLine line ) | bool 执行成功返回 true ，失败返回 false | 更新指定的弧段 说明： 【图形参数】不涉及图形参数操作； 【属性规则】不涉及属性操作； 【详细说明】 1.6x 和 7x 处理方法相同； 2. 无需设置容差； 3. 调用规则参见类的【函数调用规则】； 4.6x 数据和 7x 数据都会更新：①弧段简单要素类中相应的弧段； 7x 数据还需额外更新：①区简单要素类中与该弧段相关联的区边界； 5. 用户需自己保证更新的弧段不会造成更新后弧段简单要素类和区简单要素类的拓扑错误（如 造成自相交等），本函数不会进行拓扑检查。 | arcid ：弧段 ID line ：几何线对象 |
| UpdateNodeAtt( long nodid, Record rcd ) | bool 执行成功返回 true ，失败返回 false | 更新指定节点的属性 | nodid ：节点 ID rcd ：属性记录 |
| UpdateNodeFields( Fields flds ) | bool 执行成功返回 true ，失败返回 false | 更新节点类的属性结构 | flds ：属性结构 |
| UpdateNodePos( long nodid, Dot dot ) | bool 执行成功返回 true ，失败返回 false | 更新指定节点的位置 说明： 【图形参数】不涉及图形参数操作； 【属性规则】不涉及属性操作； 【详细说明】 1.6x 和 7x 处理方法相同； 2. 无需设置容差； 3. 调用规则参见类的【函数调用规则】； 4.6x 数据和 7x 数据都会更新：①节点简单要素类中相应的节点；②弧段简单要素类中与该点相关联的弧段的坐标点； 7x 数据还需额外更新：①区简单要素类中相关联的区边界的坐标； 5. 用户需自己保证更新的点不会造成更新后弧段简单要素类和区简单要素类的拓扑错误（如 造成自相交等），本函数不会进行拓扑检查。 | nodid ：节点 ID dot ：更新后的点坐标 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event CallBackHandle CallBackEvent | 回调函数事件 | 无 |

## CallBackHandle委托

- Kind: `delegate`
- API name: `CallBackHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/3-CallBackHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `93240a9627f1f0d53899f03f9f97a7bc6b29398541e2c88c03a9693face88c29`

## CallBackHandle 委托

空间分析回调事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate CallBackHandle( SFeatureCls sfcls, long oid, short nop ) | int | 空间分析回调事件委托 | sfcls ：简单要素类 oid ：要素 OID nop ： |

## BufferLineSideType枚举

- Kind: `enum`
- API name: `BufferLineSideType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/4-BufferLineSideType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `80398869a6d78ed5b27a349f01370260dcd33b4a7fc282ab413c43e18e8adb15`

## BufferLineSideType 枚举

缓冲区线段类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Full | 线双边缓存 |
| Left | 线左边缓存 |
| Right | 线右边缓存 |

## BufJointType枚举

- Kind: `enum`
- API name: `BufJointType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/4-BufJointType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `a9513c54987e0811dc7363d4752e86fcdab2feed9c9a40541acf61030b590854`

## BufJointType 枚举

Buffer 拐角类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Circle_Angle | 圆角 ( 圆头 ) |
| Sharp_Angle | 尖角 ( 平头 ) |

## ClipLineMode枚举

- Kind: `enum`
- API name: `ClipLineMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/4-ClipLineMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `8b4871ab90d8a2bd1267d87bd4d9db4f257841a0e6e6fb9e9245573f4163e568`

## ClipLineMode 枚举

剪断线模式

### 成员

| 成员 | 说明 |
| --- | --- |
| Com_Mode | 常规模式 |
| Ref_Mode | 引用模式 [ 用于大数据量 ] |

## ClipRefMode枚举

- Kind: `enum`
- API name: `ClipRefMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/4-ClipRefMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `d81a691cbd4bb7c199020649cda429115682498782a989e94c8c55878908bac7`

## ClipRefMode 枚举

剪断线引用方式

### 成员

| 成员 | 说明 |
| --- | --- |
| New_Feature | 生成新的独立要素 |
| Update_Feature | 更新原有要素引用信息 |

## EliminateMode枚举

- Kind: `enum`
- API name: `EliminateMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/4-EliminateMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `8db0e9e762c2a7f852124b2e8a48613250ffb36cbca509cf50de4b768613e8c0`

## EliminateMode 枚举

消除模式 ( 后期扩展 )

### 成员

| 成员 | 说明 |
| --- | --- |
| Merge_MaxArea | 消除到相邻面积最大几何 |

## GSQLOperType枚举

- Kind: `enum`
- API name: `GSQLOperType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/4-GSQLOperType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `d1269e55cccfaebde7b7596b010a27a640f1d608b18cc63a62c955d138e3b72c`

## GSQLOperType 枚举

空间分析查询 / 判别方法

### 成员

| 成员 | 说明 |
| --- | --- |
| Contain | 包含 |
| Cross | 相穿 |
| Disjoint | 相离 |
| Equal | 相等 |
| Intersect | 相交 |
| Overlay | 相叠 |
| Touch | 相邻 |
| Within | 包含于 |

## LinkLinesunionflag枚举

- Kind: `enum`
- API name: `LinkLinesunionflag`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/4-LinkLinesunionflag%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `64d4383d56f97f8cf3c7d1756e5bfa2c89d59bf1901e0d59ee8fcb9c93c6f276`

## LinkLinesunionflag 枚举

按属性自动连接线时连接线的类型

### 成员

| 成员 | 说明 |
| --- | --- |
| anyLine | 联合为 anyline |
| MultiLine | 联合为 multiline |
| notUnion | 不联合 |

## OverlayAttOptType枚举

- Kind: `enum`
- API name: `OverlayAttOptType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/4-OverlayAttOptType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `d7e433ed045a4adb6e490ddd73ecf94971041d52939be5410bfe2bed5b11b3fd`

## OverlayAttOptType 枚举

空间叠加 / 裁剪属性操作类型

### 成员

| 成员 | 说明 |
| --- | --- |
| IgnoreAtt | 不进行属性操作 |
| KeepAtt | 保留原图形的属性 |
| MultiFeature | 多线多区属性操作 |
| NotBinaryAtt | 处理非二进制字段的属性 ( 此属性用于 SP_OverLay 、 SP_Clip 方法的参数类 SPOverlayOption 中 ) |

## OverlayInfoOptType枚举

- Kind: `enum`
- API name: `OverlayInfoOptType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/4-OverlayInfoOptType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `9e01cb7e2a936246c3289886057a41e318ab54375526145f18b7fb962df11ea1`

## OverlayInfoOptType 枚举

空间叠加 / 裁剪图形操作类型

### 成员

| 成员 | 说明 |
| --- | --- |
| RandomInfo | 使用随机图形参数 |
| UserBInfo | 使用叠加对象 B( 叠加对象 ) 的图形参数 |
| UsesAInfo | 使用叠加对象 A( 被叠加对象 ) 的图形参数 |

## OverlayType枚举

- Kind: `enum`
- API name: `OverlayType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/4-OverlayType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `a54e0f25472fd16ea6747b057568a9b7fefd2f77725bd7e64527b09a62794776`

## OverlayType 枚举

空间叠加 / 裁剪操作类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Ovly_Ident | 判别 |
| Ovly_InClip | 内裁（交） |
| Ovly_Inter | 交 |
| Ovly_OutClip | 外裁（差） |
| Ovly_Overlay | 叠加 |
| Ovly_Sub | 差 |
| Ovly_SymDiff | 对称差 |
| Ovly_Union | 并 |
| Ovly_UpDate | 更新 |

## RegTopErrType枚举

- Kind: `enum`
- API name: `RegTopErrType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/4-RegTopErrType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `370901c078031e7c191508aa6fbd23e2ad7dfd1b419568f8ad9516d0c8224913`

## RegTopErrType 枚举

区拓扑错误类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Contain | 内圈包含外圈 |
| Cross | 单圈自相交 |
| CrossIn | 外圈内圈相交 |
| Inner | 内圈间错误 |
| LessFour | 单圈上点数小于四个 |
| NotCross | 区上有单圈不封闭 |
| OutDistance | 外圈与内圈分离 |
| OverLap | 区重叠 |
| Slit | 有单圈是狭窄多边形 |
| Small | 碎小区 |

## SPClipLineMode枚举

- Kind: `enum`
- API name: `SPClipLineMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/4-SPClipLineMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `5dd6d4c506d0b0906b5163ab40633c9d381338e63086e71ec5591ca9fb44a6fc`

## SPClipLineMode 枚举

剪断线模式 ( 应用于全图自动剪断线新算法 SP_ClipLine 的参数中 )

### 成员

| 成员 | 说明 |
| --- | --- |
| NOSAVE_REPEAT_ARC | 不保留重复的公共弧段 |
| SAVE_REPEAT_ARC | 保留重复的公共弧段 |

## SPTopologyErrorFixType枚举

- Kind: `enum`
- API name: `SPTopologyErrorFixType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/4-SPTopologyErrorFixType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `5cb75c2302e1ed1487d963747daeac7a2091536016ef420fe16f75cb3c311e47`

## SPTopologyErrorFixType 枚举

拓扑错误修复类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Error_Fix_Clip_Intersect_Line | 剪断相交线 |
| Error_Fix_Clip_Self_Intersect_Line | 剪断自相交线 |
| Error_Fix_Close_Ring | 封闭圈（对首尾点不封闭的区进行封闭） |
| Error_Fix_Create_Feature | 根据错误形状创建新要素 |
| Error_Fix_Delete | 删除图元 |
| Error_Fix_Dissolve_To_Near_MaxArea_Feature | 融合到相邻面积最大的几何 |
| Error_Fix_Dissolve_To_Near_MaxLength_Feature | 融合到相邻周长最大的几何 |
| Error_Fix_Explode_MultiPart_Feature | 打散多部件要素（复合要素） |
| Error_Fix_Merge | 将重叠合并到一个图元并将其从另一个图元中删除 |
| Error_Fix_Remove_SameDots | 去除重复点 |
| Error_Fix_Subtract | 剪除导致错误的要素部分 ( 区不能重叠 : 目标图元 - 参考图元（即减运算 A-B ） ) |
| Unknown | 未定义类型 |

## SPTopologyRuleType枚举

- Kind: `enum`
- API name: `SPTopologyRuleType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/4-SPTopologyRuleType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `75c6329372d2c9912d99dc73b3c90cb3f323d379a5e82ddc66d7ed4f212b0145`

## SPTopologyRuleType 枚举

空间分析拓扑规则类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Boundary_Must_Be_Covered_By__Reg_Lin | 边界必须被其他要素覆盖 |
| Boundary_Must_Be_Covered_By_Boundary_Of__Reg_Reg | 区边界必须被其他要素的边界覆盖 |
| Contains_One_Pnt__Reg_Pnt | 包含一个点 |
| Contains_Point__Reg_Pnt | 包含点 |
| Endpoint_Must_Be_Covered_By__Lin_Pnt | 端点必须被其他要素覆盖 |
| Hole_Must_Disjoint_Hole__Reg | 洞必须与洞分离（内圈必须与内圈分离） |
| Hole_Must_Inside_Shell__Reg | 洞必须在壳内（内圈必须在外圈内） |
| Must_Be_Covered_By__Pnt_Lin | 必须被线覆盖 |
| Must_Be_Covered_By__Reg_Reg | 必须被其他要素覆盖 |
| Must_Be_Covered_By_Boundary_Of__Lin_Reg | 必须被其他要素的边界覆盖 |
| Must_Be_Covered_By_Boundary_Of__Pnt_Reg | 必须被其他要素的边界覆盖 |
| Must_Be_Covered_By_Endpoint_Of__Pnt_Lin | 必须被其他要素的端点覆盖 |
| Must_Be_Covered_By_Feature_Class_Of__Lin_Lin | 必须被其他要素类的要素覆盖 |
| Must_Be_Covered_By_Feature_Class_Of__Reg_Reg | 必须被其他要素类的要素覆盖 |
| Must_Be_Disjoint__Pnt | 必须不相交 |
| Must_Be_Inside__Lin_Reg | 必须位于内部 |
| Must_Be_Properly_Inside__Pnt_Reg | 必须位于区内 |
| Must_Be_Properly_Inside_And_Reg_Contains_One_Pnt__Pnt_Reg | 点必须位于区内，且区只包含一个点 |
| Must_Be_Single_Part__Lin | 必须为单部分 |
| Must_Be_Single_Part__Pnt | 必须为单部分 |
| Must_Be_Single_Part__Reg | 必须为单部分 |
| Must_Coincide_With__Pnt_Pnt | 必须与其他要素类重合 |
| Must_Cover_Each_Other__Reg_Reg | 必须相互覆盖 |
| Must_Not_Have_Dangles__Lin | 不能有悬挂点 |
| Must_Not_Have_Gaps__Reg | 必须没有空隙 |
| Must_Not_Have_Pseudo_Nodes__Lin | 不能有伪节点 |
| Must_Not_Have_Same_Dot__Lin | 线不能有相同点 |
| Must_Not_Have_Same_Dot__Reg | 区上不能有重复点 |
| Must_Not_Intersect__Lin | 不能相交 |
| Must_Not_Intersect_With__Lin_Lin | 不能与其他要素相交 |
| Must_Not_Overlap__Lin | 不能重叠 |
| Must_Not_Overlap__Reg | 必须没有重叠 |
| Must_Not_Overlap_With__Lin_Lin | 不能与其他要素重叠 |
| Must_Not_Overlap_With__Reg_Reg | 不能与其他要素重叠 |
| Must_Not_Self_Intersect__Lin | 不能自相交 |
| Must_Not_Self_Intersect__Reg | 不能自相交 (8 字区 ) |
| Must_Not_Self_Overlap__Lin | 不能自重叠 |
| Must_Not_Short_Arc__Lin | 必须没有微短线 |
| Must_Not_Small_Reg__Reg | 必须没有碎小区 |
| Must_Not_Thin_Reg__Reg | 必须没有狭小区 |
| Ring_Must_Closed__Reg | 圈必须封闭（区的每一圈都必须首尾封闭） |
| Ring_Must_Have_Enough_Points__Reg | 圈必须有足够的坐标点（区的每一圈的点个数不能小于 4 ） |
| Unknown | 未定义类型 |

## TopErrType枚举

- Kind: `enum`
- API name: `TopErrType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.SpatialAnalysis/4-TopErrType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `9c9e6d41e7ba7ccf3c3ac1eff7e082717e4cd9372336dce5d86daa0ab96a0094`

## TopErrType 枚举

拓扑错误类型

### 成员

| 成员 | 说明 |
| --- | --- |
| AcrossArc | 相交弧段 |
| DangleArc | 悬挂弧段 |
| PolyInvalid | 多边形不合法 |
| RepeatArc | 重复弧段 |
| RepeatXYZ | 坐标点重叠 |
| SelfCrossArc | 自相交弧段 |
| ShortArc | 微短弧段 |
| SingleDot | 孤立节点 |
