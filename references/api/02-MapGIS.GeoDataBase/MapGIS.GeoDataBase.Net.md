# MapGIS.GeoDataBase.Net

- Assembly: `02-MapGIS.GeoDataBase`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoDataBase.Net命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoDataBase.Net`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/0-MapGIS.GeoDataBase.Net%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `53fdaa2d68e3789977f866525ac1d63a0678e1b26aedbb9233c749383e5ae52b`

# MapGIS.GeoDataBase.Net 命名空间

系统配置信息组件

| 类 | 说明 |
| --- | --- |
| AllocInfo | 中心服务区域信息 |
| ConnectPart | 连通分量 |
| LocateAnaInfo | 定位分配结果信息 |
| LocateAnaParam | 定位分配参数 |
| MDeliverPathInfo | 多车送货结果路径信息类 |
| NetAnalyse | 网络分析对象 |
| NetCls | 网络类对象 |
| NetEdgeInfo | 网络边信息 |
| NetElement | 网络元素 ( 网标 / 障碍 ) 对象 |
| NetElemGeom | 网络元素的几何信息 |
| NetFeature | 参与构建网络类的简单要素类信息 |
| NetFeatureExt | 参与构建网络类的简单要素类 |
| NetLayer | 网络类的层信息结构 |
| NetNodeInfo | 网络点信息 |
| NetWeight | 网络权值对象 |
| NetWeightFld | 网络权值字段对象 |
| PathInfo | 路径信息 |
| PathWgtParam | 网络分析扩展参数设置对象 |
| ResCenterInfo | 资源分配中心信息 |
| ResElemInfo | 资源分配信息 |
| RouteLocator | 路径定位器 |
| RouteMeasureLoc | 路径测量位置信息 |

| 枚举 | 说明 |
| --- | --- |
| ComplexTypeExt | 新的点捏合策略 |
| DirectType | 网络边方向类型 |
| ElemType | 网络元素类型 |
| FieldFunctionType | 网络字段特定类型 |
| FormType | 组合类型 |
| LenOrFldType | 量测值获得类型 |
| NetBuildMode | 建网模式 |
| NodEdgeState | 节点或边状态 |
| PathAnalyRtn | 路径分析返回码 |
| PathFlowType | 根据流向查找路径的方法 |
| PathMode | 路径分析模式 |
| ResAllocType | 资源分配类型 |
| ResElemType | 资源分配点类型 |
| ResultType | 结果类型 |
| RouteType | 测量路径类型 |
| TraceDir | 追踪方向 |
| TraceMethod | 追踪方法 |
| TraceType | 追踪类型 |
| WgtDataType | 网络权重数据类型 |
| WgtType | 网络权类型 |
| WgtUsedType | 网络权的使用类型 |

## AllocInfo类

- Kind: `class`
- API name: `AllocInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-AllocInfo%E7%B1%BB.htm
- Content checksum: `694ec304facd0de55fc1c7ffa3a81661ba42cd1c6b8ace2e6ce57d1b1fbc5570`

## AllocInfo 类

中心服务区域信息类（用于网络分析）

构造函数： public AllocInfo();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | AllocInfo 成功 / 失败 新的对象 / 空 | 克隆对象 | 无 |
| Dispose() | void | 销毁对象 | 无 |
| GetCenterInfo() | ResCenterInfo 返回中心点信息 | 获取中心点信息 | 无 |
| GetElemInfoList() | List< ResElemInfo > 返回资源分配元素信息 | 获取资源分配元素信息 | 无 |
| Load( byte[] b ) | bool 成功 / 失败 true/false | 用二进制字节流初始化 | b: 二进制流数组 |
| Save() | byte[] 成功 / 失败 二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |
| SetCenterInfo( ResCenterInfo newVal ) | void | 设置中心点信息 | newVal ：中心点信息 |
| SetElemInfoList( List< ResElemInfo > newVal ) | void | 设置资源分配元素信息 | newVal ：分配元素信息 |

## ConnectPart类

- Kind: `class`
- API name: `ConnectPart`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-ConnectPart%E7%B1%BB.htm
- Content checksum: `7f31b8a5ec75c0310b90082303c91eab52ca64e3fb7945b83d4365d1d102bfb4`

## ConnectPart 类

连通分量（用于网络分析）

构造函数： public ConnectPart();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Edges | List<int> | 可读写，网络边集合 |
| NetFlags | List<int> | 可读写，网标 ID 集合 |
| Nodes | List<int> | 可读写，网络点集合 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | ConnectPart 成功 / 失败 新的对象 / 空 | 复制 | 无 |
| Dispose() | void | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功 / 失败 true/false | 用二进制字节流初始化 | b: 二进制流数组 |
| Save() | byte[] 成功 / 失败 二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |

## LocateAnaInfo类

- Kind: `class`
- API name: `LocateAnaInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-LocateAnaInfo%E7%B1%BB.htm
- Content checksum: `8511fb2ea0c5b4d1763c878104b8ba9ba8d6d5ebd779a851288cd9dcfddc5d1c`

## LocateAnaInfo 类

定位分配结果信息类（用于网络分析中的定位分配）

构造函数： public LocateAnaInfo();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| CenterNode | int | 中心结点 |
| PathWgt | double | 路径权值 |
| StopNode | int | 覆盖结点 ID |

## LocateAnaParam类

- Kind: `class`
- API name: `LocateAnaParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-LocateAnaParam%E7%B1%BB.htm
- Content checksum: `3486eb88c97aae328d9b44fcb00f3b96aed50aeb7a437e4a5543c75b667815bc`

## LocateAnaParam 类

定位分配参数

构造函数： public LocateAnaParam();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| CandidateCenter | List<int> | 候选中心结点 ID 列表 |
| CandidateStop | List<int> | 候选覆盖结点 ID 列表 |
| LimitRange | double | 覆盖范围 |
| LocateCenterMinNum | bool | 是否限制最小中心点数 |
| LocateCenterNum | int | 最小中心点个数 |
| SelectedCenter | List<int> | 选中的中心结点 ID 列表 |

## MDeliverPathInfo类

- Kind: `class`
- API name: `MDeliverPathInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-MDeliverPathInfo%E7%B1%BB.htm
- Content checksum: `c7c0882770b5e561a25c707de2c5835eaa2a166a939411ad4baa77bdd4522798`

## MDeliverPathInfo 类

多车送货结果路径信息类

构造函数： public MDeliverPathInfo();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Path | List< PathInfo > | 路径集合 |
| PathWgtSum | double | 路径权值综合 |
| StartFlgIndex | int | 起始的网标索引 |
| TerminiFlgIndex | List<int> | 目的地网标索引集合 |

## NetAnalyse类

- Kind: `class`
- API name: `NetAnalyse`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-NetAnalyse%E7%B1%BB.htm
- Content checksum: `2a0d0047d4daaa91d82cf719b23c4100c5445945b35b044be5e95b9a1e0a5a7e`

## NetAnalyse 类

网络分析对象

构造函数： public NetAnalyse();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Cls | NetCls | 可读写，设置网络类 |
| Element | List< NetElement > | 可写，设置网标 / 障碍信息 |
| TWgtUsed | bool | 可读写，是否使用转角权值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| ClearElement(int type) | bool 成功 / 失败 true/false | 清除所有网标 / 障碍 | type ： -1, 清除所有； 0, 只清除网标； 1, 只清除障碍 |
| DeleliverAnalyse ( List< NetElement > sFlgList, List< NetElement > tFlgList, out List< MDeliverPathInfo > info ) | bool 成功 true ，失败 false | 多车配送分析 | sFlgList ：起始点网标列表 tFlgList ：目的地网标列表 info ：【 out 】多车配送分析返回信息 |
| Dispose() | 无 | 销毁对象 | 无 |
| FindCommonAncestors ( bool bPass, out double tolalwgt, out List<int> nodes, out List<int> edges ) | bool 成功 true ，失败 false | 查找共同上溯 | bPass ：允许通过不确定或未初始化流向设置为 true ，否则设为 false 。 tolalwgt ：【 out 】权重总和 nodes ：【 out 】结点 ID 列表 edges ：【 out 】网络边 ID 列表 |
| FindCommonCostate ( bool bPass, out double tolalwgt, out List<int> nodes, out List<int> edges ) | bool 成功 true ，失败 false | 查找共同下溯 | bPass ：允许通过不确定或未初始化流向设置为 true ，否则设为 false tolalwgt ：【 out 】权重总和 nodes ：【 out 】结点 ID 列表 edges ：【 out 】边 ID 列表 |
| FindConnectedElem ( bool bConn, out List< ConnectPart > info ) | bool 成功 true ，失败 false | 查找连通元素 / 非连通元素 | bConn ：查找连通元素 -true ；查找非连通 -false info ：【 out 】分析结果信息列表 |
| FlowAnalyse (bool bSave) | bool 成功 true ，失败 false | 流向分析 | bSave ：是否保存 |
| FlowPathAnalyse ( bool bPass, PathFlowType type, out List< PathInfo > path ) | bool 成功 true ，失败 false | 按流向的路径分析 | bPass ：允许通过不确定或未初始化流向设置为 true ，否则设为 false ； type ：分析方法 path ：【 out 】路径列表信息 |
| GetEdgeDirect( int edge, out DirectType directType ) | int 成功返回大于 0 ，否则返回小于或者等于 0 | 流向分析获取边方向 | edge ：网络边 ID directType ：【 out 】网络边方向对象 |
| GetElement( int id, bool isFlg ) | NetElement 成功返回网络元素对象 | 获取网标 / 障碍信息 | id ：网标 / 障碍序号 isFlg ：网标 -true ；障碍 -false |
| GetLoop( out List<List<List<int>>> loopResult ) | bool 成功 / 失败， true/false | 获取环路路径列表 | loopResult ：返回环路路径列表对象 |
| GetPathInfoDots( NetCls netCls, PathInfo pathInfo ) | Dots 返回坐标点集对象 | 获取路径的坐标点 | netCls ：网络类 pathInfo ：路径信息 |
| GetUseWeight( WgtUsedType type ) | String 成功返回权名称 | 获取当前使用的网络权 | type ：网络权类型 |
| LocatAnalyse ( LocateAnaParam param, out List< LocateAnaInfo > info ) | bool 成功 true ，失败 false | 定位分析 | param ：定位分析传入参数 info ：【 out 】目的地信息列表 |
| LoopAnalyse ( Rect rc, out List<int> info ) | bool 成功 true ，失败 false | 环路分析 | rc ：表示查找环路的范围，在分析之前初始化并设置该矩形的范围即可； info ：【 out 】环路列表 |
| PathAnalyse ( NetElement fromFlg, List< NetElement > toFlgs, bool bTour, bool bRound, out List< PathInfo > path ) | PathAnalyRtn 返回路径分析码枚举对象 | 重载 . 路径分析 | fromFlg ：起始网标点元素 toFlgs ：路径网标点元素 bTour ：是否游历 bRound ：是否迂回 path ：分析结果 |
| PathAnalyse ( bool bTour, bool bRound, out List< PathInfo > path ) | PathAnalyRtn 返回路径分析码枚举对象 | 重载 . 路径分析 | bTour ：是否游历 bRound ：是否迂回 path ：【 out 】分析结果列表 |
| ResAllocAnalyse ( ref AllocInfo info ) | bool 成功 true ，失败 false | 资源分配 | info ：中心服务区域信息 |
| SaveFlow() | bool 成功 true ，失败 false | 保存流向分析 | 无 |
| SetNetAnalyOption( PathWgtParam param ) | bool 成功 true ，失败 false | 设置网络分析选项 | param ：网络权参数 |
| SetUseWeight( WgtUsedType type, string name ) | bool 成功 true ，失败 false | 设置当前使用的网络权 | type ：网络权类型 name ：名称 |
| TraceAnalyse ( TraceMethod traceMethod, bool bPass, TraceType traceType, TraceDir traceDir, out double tolalwgt, out List<int> nodes, out List<int> edges ) | bool 成功 true ，失败 false | 追踪分析 | traceMethod ：追踪方法 bPass ：允许通过不确定或未初始化流向设置为 true ，否则设为 false traceType ：追踪类型 traceDir ：追踪方向 tolalwgt ：权重总和 nodes ：结点 ID 列表 edges ：边 ID 列表 |

### 示例

#### DeleliverAnalyse 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; NetAnalyse _NetAnalyse = null ; NetCls _NetCls = null ; // 出发地网标 NetElement StaritemElement= null ; List<NetElement> StartElements = null ; // 目的地网标 NetElement ToitemElement = null ; List<NetElement> ToElements = null ; List<MDeliverPathInfo> deliverInfos= null ; // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (rtn) { GDB = _GDBServer.OpenGDB( "DevelopDB" ); // 打开网络类 _NetCls = new NetCls(GDB); _NetCls.Open( "net" , 0); // 变量初始化 _NetAnalyse = new NetAnalyse(); StartElements = new List<NetElement>(); ToElements = new List<NetElement>(); deliverInfos= new List<MDeliverPathInfo>(); // 设置起点网标信息 StaritemElement = new NetElement(); StaritemElement.ElemID = 2795; StaritemElement.Type = ElemType.NodeElem; StartElements.Add(StaritemElement); // 设置目的地网标 ToitemElement = new NetElement(); ToitemElement.ElemID = 3418; ToitemElement.Type = ElemType.NodeElem; ToElements.Add(ToitemElement); // 设置网络类 _NetAnalyse.Cls = _NetCls; // 多车配送分析，设置起点、目的点信息，返回分析结果 rtn = _NetAnalyse.DeleliverAnalyse( StartElements,ToElements, out deliverInfos ); if (rtn) { MessageBox.Show( " 分析成功 " ); } else { MessageBox.Show( " 分析失败 " ); } // 关闭类，数据库，断开数据源连接 _NetCls.Close(); GDB.Close(); _GDBServer.DisConnect(); } |  |

#### FindCommonAncestors 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; NetAnalyse _NetAnalyse = null ; NetCls _NetCls = null ; NetElement itemElement1 = null ; NetElement itemElement2 = null ; List<NetElement> lstElement = null ; double AccWgtVal = 0; List< int > NodesInf = null ; List< int > EdgesInf = null ; // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (rtn) { GDB = _GDBServer.OpenGDB( "DevelopDB" ); // 打开网络类 _NetCls = new NetCls(GDB); _NetCls.Open( "net" , 0); // 变量初始化 _NetAnalyse = new NetAnalyse(); lstElement = new List<NetElement>(); NodesInf = new List< int >(); EdgesInf = new List< int >(); bool passFlag = true ; // 设置网标 itemElement1 = new NetElement(); itemElement1.ElemID = 2795; // 设置网标 ID, 可通过坐标获取网标 ID itemElement1.Type = ElemType.NodeElem; // 设置网标 itemElement2 = new NetElement(); itemElement2.ElemID = 3418; itemElement2.Type = ElemType.NodeElem; //// 将网标加入网标列表 lstElement.Add(itemElement1); lstElement.Add(itemElement2); // 设置网络类 _NetAnalyse.Cls = _NetCls; // 设置网标列表 _NetAnalyse.Element = lstElement; // 流向分析 rtn = _NetAnalyse.FindCommonAncestors(passFlag, out AccWgtVal, out NodesInf, out EdgesInf); if (rtn) { MessageBox.Show( " 分析成功 " ); } else { MessageBox.Show( " 分析失败 " ); } // 关闭类，数据库，断开数据源连接 _NetCls.Close(); GDB.Close(); _GDBServer.DisConnect(); } |  |

#### FindCommonCostate 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; NetAnalyse _NetAnalyse = null ; NetCls _NetCls = null ; NetElement itemElement1 = null ; NetElement itemElement2 = null ; List<NetElement> lstElement = null ; double AccWgtVal = 0; List< int > NodesInf = null ; List< int > EdgesInf = null ; // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (rtn) { GDB = _GDBServer.OpenGDB( "DevelopDB" ); // 打开网络类 _NetCls = new NetCls(GDB); _NetCls.Open( "net" , 0); // 变量初始化 _NetAnalyse = new NetAnalyse(); lstElement = new List<NetElement>(); NodesInf = new List< int >(); EdgesInf = new List< int >(); bool passFlag = true ; // 设置网标 itemElement1 = new NetElement(); itemElement1.ElemID = 2795; // 设置网标 ID, 可通过坐标获取网标 ID itemElement1.Type = ElemType.NodeElem; // 设置网标 itemElement2 = new NetElement(); itemElement2.ElemID = 3418; itemElement2.Type = ElemType.NodeElem; //// 将网标加入网标列表 lstElement.Add(itemElement1); lstElement.Add(itemElement2); // 设置网络类 _NetAnalyse.Cls = _NetCls; // 设置网标列表 _NetAnalyse.Element = lstElement; // 流向分析 rtn = _NetAnalyse.FindCommonCostate(passFlag, out AccWgtVal, out NodesInf, out EdgesInf); if (rtn) { MessageBox.Show( " 分析成功 " ); } else { MessageBox.Show( " 分析失败 " ); } // 关闭类，数据库，断开数据源连接 _NetCls.Close(); GDB.Close(); _GDBServer.DisConnect(); } |  |

#### FindConnectedElem 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; NetAnalyse _NetAnalyse = null ; NetCls _NetCls = null ; NetElement itemElement1 = null ; List<NetElement> lstElement = null ; List<ConnectPart> ConnectParts = null ; // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (rtn) { GDB = _GDBServer.OpenGDB( "DevelopDB" ); // 打开网络类 _NetCls = new NetCls(GDB); _NetCls.Open( "net" , 0); // 变量初始化 _NetAnalyse = new NetAnalyse(); lstElement = new List<NetElement>(); ConnectParts = new List<ConnectPart>(); // 设置网标 itemElement1 = new NetElement(); itemElement1.ElemID = 2795; // 设置网标 ID, 可通过坐标获取网标 ID itemElement1.Type = ElemType.NodeElem; //// 将网标加入网标列表 lstElement.Add(itemElement1); // 设置网络类 _NetAnalyse.Cls = _NetCls; // 设置网标列表 _NetAnalyse.Element = lstElement; // 流向分析 // 查找连通元素，第一个参数设为 true ； rtn = _NetAnalyse.FindConnectedElem( true , out ConnectParts); if (rtn) { MessageBox.Show( " 分析成功 " ); } else { MessageBox.Show( " 分析失败 " ); } // 关闭类，数据库，断开数据源连接 _NetCls.Close(); GDB.Close(); _GDBServer.DisConnect(); } |  |

#### FlowAnalyse 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; NetAnalyse _NetAnalyse = null ; NetCls _NetCls = null ; NetElement itemElement1 = null ; NetElement itemElement2 = null ; List<NetElement> lstElement = null ; List<PathInfo> lstPathInfo = null ; // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (rtn) { GDB = _GDBServer.OpenGDB( "DevelopDB" ); // 打开网络类 _NetCls = new NetCls(GDB); _NetCls.Open( "net" , 0); // 变量初始化 _NetAnalyse = new NetAnalyse(); lstElement = new List<NetElement>(); bool ifSaveDirect = true ; lstPathInfo = new List<PathInfo>(); // 设置网标 itemElement1 = new NetElement(); itemElement1.ElemID = 2842; // 设置网标 ID itemElement1.Type = ElemType.NodeElem; // 设置网标 itemElement2 = new NetElement(); itemElement2.ElemID = 2238; itemElement2.Type = ElemType.NodeElem; //// 将网标加入网标列表 lstElement.Add(itemElement1); lstElement.Add(itemElement2); // 设置网络类 _NetAnalyse.Cls = _NetCls; // 设置网标列表 _NetAnalyse.Element = lstElement; // 流向分析 rtn = _NetAnalyse.FlowAnalyse(ifSaveDirect); if (rtn) { MessageBox.Show( " 分析成功 " ); } else { MessageBox.Show( " 分析失败 " ); } // 关闭类，数据库，断开数据源连接 _NetCls.Close(); GDB.Close(); _GDBServer.DisConnect(); } |  |

#### FlowPathAnalyse 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; NetAnalyse _NetAnalyse = null ; NetCls _NetCls = null ; NetElement itemElement1 = null ; NetElement itemElement2 = null ; List<NetElement> lstElement = null ; List<PathInfo> lstPathInfo = null ; // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (rtn) { GDB = _GDBServer.OpenGDB( "DevelopDB" ); // 打开网络类 _NetCls = new NetCls(GDB); _NetCls.Open( "net" , 0); // 变量初始化 _NetAnalyse = new NetAnalyse(); lstElement = new List<NetElement>(); bool passFlag = true ; lstPathInfo = new List<PathInfo>(); // 设置网标 itemElement1 = new NetElement(); itemElement1.ElemID = 2795; // 设置网标 ID itemElement1.Type = ElemType.NodeElem; // 设置网标 itemElement2 = new NetElement(); itemElement2.ElemID = 3418; itemElement2.Type = ElemType.NodeElem; // 将网标加入网标列表 lstElement.Add(itemElement1); lstElement.Add(itemElement2); // 设置网络类 _NetAnalyse.Cls = _NetCls; // 设置网标列表 _NetAnalyse.Element = lstElement; // 按流向查找逆流路径 rtn = _NetAnalyse.FlowPathAnalyse(passFlag, PathFlowType.FlowDownPath, out lstPathInfo); if (rtn) { MessageBox.Show( " 分析成功 " ); } else { MessageBox.Show( " 分析失败 " ); } // 关闭类，数据库，断开数据源连接 _NetCls.Close(); GDB.Close(); _GDBServer.DisConnect(); } |  |

#### LocatAnalyse 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; NetAnalyse _NetAnalyse = null ; NetCls _NetCls = null ; List<LocateAnaInfo> _LocateAnaInfos = null ; // 定位分析结果对象 LocateAnaParam _LocateAnaParam = null ; // 定位分析参数设置对象 List< int > CenterIDs = null ; // 候选中心点 ID 列表 List< int > StopIDs = null ; // 候选目的点 ID 列表 // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (rtn) { GDB = _GDBServer.OpenGDB( "DevelopDB" ); // 打开网络类 _NetCls = new NetCls(GDB); _NetCls.Open( "net" , 0); // 变量初始化 _NetAnalyse = new NetAnalyse(); _LocateAnaParam = new LocateAnaParam(); CenterIDs = new List< int >(); StopIDs = new List< int >(); // 设置候选中心点 ID 列表 Dot pos = new Dot(114.4391, 38.0771); int ID = _NetCls.GetNearNode(pos, 0.003); CenterIDs.Add(ID); pos = new Dot(114.4347, 38.0703); ID = _NetCls.GetNearNode(pos, 0.003); CenterIDs.Add(ID); // 设置候选目的地 ID 列表 pos = new Dot(114.4369, 38.0481); // 获取点的 ID 号 ID = _NetCls.GetNearNode(pos, 0.003); StopIDs.Add(ID); // 获取点的 ID 号 pos = new Dot(114.4455, 38.0513); ID = _NetCls.GetNearNode(pos, 0.003); StopIDs.Add(ID); // 获取点的 ID 号 pos = new Dot(114.4421, 30.0237); ID = _NetCls.GetNearNode(pos, 0.003); StopIDs.Add(ID); // 设置分析参数对象 _LocateAnaParam.CandidateCenter = CenterIDs; // 设置中心候选点列表 _LocateAnaParam.LocateCenterNum = 1; // 中心点个数 _LocateAnaParam.LimitRange = 30; // 覆盖范围 _LocateAnaParam.CandidateStop = StopIDs; // 候选目的点列表 // 设置网络类 _NetAnalyse.Cls = _NetCls; // 定位分析 int itemp = _NetAnalyse.LocatAnalyse(_LocateAnaParam, out _LocateAnaInfos); if (itemp > 0) { MessageBox.Show( " 分析成功 " ); } else { MessageBox.Show( " 分析失败 " ); } // 关闭类，数据库，断开数据源连接 _NetCls.Close(); GDB.Close(); _GDBServer.DisConnect(); } |  |

#### LoopAnalyse 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; NetAnalyse _NetAnalyse = null ; NetCls _NetCls = null ; NetElement itemElement1 = null ; List<NetElement> lstElement = null ; List< int > _LoopSpaceIDs = null ; Rect rc = null ; // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (rtn) { GDB = _GDBServer.OpenGDB( "DevelopDB" ); // 打开网络类 _NetCls = new NetCls(GDB); _NetCls.Open( "net" , 0); // 变量初始化 _NetAnalyse = new NetAnalyse(); lstElement = new List<NetElement>(); // 设置网标 itemElement1 = new NetElement(); itemElement1.ElemID = 2267; // 设置网标 ID itemElement1.Type = ElemType.NodeElem; lstElement.Add(itemElement1); // 设置网络类 _NetAnalyse.Cls = _NetCls; // 设置网标列表 _NetAnalyse.Element = lstElement; // 设置范围 rc = new Rect(); rc.XMax = 144.6; rc.XMin = 144; rc.YMax = 38.8; rc.YMin = 38.1; bool rtn = _NetAnalyse.LoopAnalyse(rc, out _LoopSpaceIDs); if (rtn) { MessageBox.Show( " 分析成功 " ); } else { MessageBox.Show( " 分析失败 " ); } // 关闭类，数据库，断开数据源连接 _NetCls.Close(); GDB.Close(); _GDBServer.DisConnect(); } |  |

#### PathAnalyse 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; NetAnalyse _NetAnalyse = null ; NetCls _NetCls = null ; NetElement itemElement1 = null ; NetElement itemElement2 = null ; List<NetElement> lstElement = null ; List<PathInfo> lstPathInfo = null ; // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (rtn) { GDB = _GDBServer.OpenGDB( "DevelopDB" ); // 打开网络类 _NetCls = new NetCls(GDB); rtn= _NetCls.Open( "net" , 0); // 变量初始化 _NetAnalyse = new NetAnalyse(); lstElement = new List<NetElement>(); bool ifCantour = false ; bool ifCanRound = false ; lstPathInfo = new List<PathInfo>(); // 将网标加入网标列表 Dot Pos = new Dot(114.51, 38.03); NetElement itemElement = null ; int elementID = 0; // 根据坐标点获取网络结点 ID 号 elementID = _NetCls.GetNearNode(Pos, 0.003); itemElement = new NetElement(); itemElement.ElemID = elementID; itemElement.Type = ElemType.NodeElem; // 网标类型为点上网标 itemElement.IsFlag = true ; // 网标类型为路径点 lstElement.Add(itemElement); Pos = new Dot(114.53, 38.02); // 根据坐标点获取网络结点 ID 号 elementID = _NetCls.GetNearNode(Pos, 0.003); itemElement = new NetElement(); itemElement.ElemID = elementID; itemElement.Type = ElemType.NodeElem; itemElement.IsFlag = true ; // 网标类型为路径点 lstElement.Add(itemElement); // 设置网络类 _NetAnalyse.Cls = _NetCls; // 设置网标列表 _NetAnalyse.Element = lstElement; // 路径分析 PathAnalyRtn pathAnalyRtn = _NetAnalyse.PathAnalyse(ifCantour, ifCanRound, out lstPathInfo); // 关闭类，数据库，断开数据源连接 _NetCls.Close(); GDB.Close(); _GDBServer.DisConnect(); } |  |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### ResAllocAnalyse 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; NetAnalyse _NetAnalyse = null ; NetCls _NetCls = null ; // 资源分配参数 AllocInfo _AllocInfo = null ; // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (rtn) { GDB = _GDBServer.OpenGDB( "DevelopDB" ); // 打开网络类 _NetCls = new NetCls(GDB); _NetCls.Open( "net" , 0); // 变量初始化 _NetAnalyse = new NetAnalyse(); _AllocInfo = new AllocInfo(); // 设置资源分配中心点相关信息 // 通过坐标点获取网标 ID //Dot Pos = new Dot(114.4421, 38.0237); //ID = _NetCls.GetNearNode(pos, 0.003); ResCenterInfo _ResCenterInfo = new ResCenterInfo(); _ResCenterInfo.NodeID = 2267; // 中心点 ID _ResCenterInfo.Capacity = 300; // 容量 _ResCenterInfo.Limit = 300; // 限制 _ResCenterInfo.Delay = 300; // 延迟 _AllocInfo.SetCenterInfo(_ResCenterInfo); // 设置网络类 _NetAnalyse.Cls = _NetCls; // 设置网标列表 // 流向分析 // 查找非连通元素，第一个参数设为 false ； rtn = _NetAnalyse.ResAllocAnalyse( ref _AllocInfo); if (rtn) { MessageBox.Show( " 分析成功 " ); } else { MessageBox.Show( " 分析失败 " ); } // 关闭类，数据库，断开数据源连接 _NetCls.Close(); GDB.Close(); _GDBServer.DisConnect(); } |  |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### TraceAnalyse 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; NetAnalyse _NetAnalyse = null ; NetCls _NetCls = null ; NetElement itemElement1 = null ; NetElement itemElement2 = null ; List<NetElement> lstElement = null ; double AccWgtVal = 0; List< int > NodesInf = null ; List< int > EdgesInf = null ; // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (rtn) { GDB = _GDBServer.OpenGDB( "DevelopDB" ); // 打开网络类 _NetCls = new NetCls(GDB); _NetCls.Open( "net" , 0); // 变量初始化 _NetAnalyse = new NetAnalyse(); lstElement = new List<NetElement>(); NodesInf= new List< int >(); EdgesInf= new List< int >(); bool passFlag = true ; // 设置网标 itemElement1 = new NetElement(); itemElement1.ElemID = 2795; // 设置网标 ID, 可通过坐标获取网标 ID itemElement1.Type = ElemType.NodeElem; // 设置网标 itemElement2 = new NetElement(); itemElement2.ElemID = 3418; itemElement2.Type = ElemType.NodeElem; //// 将网标加入网标列表 lstElement.Add(itemElement1); lstElement.Add(itemElement2); // 设置网络类 _NetAnalyse.Cls = _NetCls; // 设置网标列表 _NetAnalyse.Element = lstElement; // 流向分析 rtn = _NetAnalyse.TraceAnalyse(TraceMethod.DEPTH, passFlag, TraceType.FLOW,TraceDir.UP, out AccWgtVal, out NodesInf, out EdgesInf); if (rtn) { MessageBox.Show( " 分析成功 " ); } else { MessageBox.Show( " 分析失败 " ); } // 关闭类，数据库，断开数据源连接 _NetCls.Close(); GDB.Close(); _GDBServer.DisConnect(); } |  |

## NetCls类

- Kind: `class`
- API name: `NetCls`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-NetCls%E7%B1%BB.htm
- Content checksum: `21afa42edd8ea6c571dad3a67ca29d3d0811495ca4f36487ff4cf54fb3f92bbb`

## NetCls 类

网络类对象

| 父类 | 描述 |
| --- | --- |
| IBasCls | 地理类对象基类接口 |

构造函数： public NetCls();

构造函数： public NetCls(DataBase gdb);

| 参数 | 描述 |
| --- | --- |
| gdb | 地理数据库对象 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ClsID | int | 只读，获取类 ID |
| ClsInfo | IXClsInfo | 只读，类信息 |
| ClsName | string | 可读写，类名 |
| ClsType | XClsType | 只读，获取类类型 |
| EdgeCount | int | 只读，网络边数 |
| GDataBase | DataBase | 只读，获取地理数据库 |
| NodCount | int | 只读，网络结点数 |
| SFClsIDList | List<int> | 只读，取所有构网简单要素类 ID 列表 |
| URL | string | 只读，获取类 URL |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AppendCEdgeFeature( int fClsID, long fID, out List<int> edgeS ) | int 成功返回大于 0 的值，失败返回小于或者等于 0 的值 | 添加复杂边要素 | fClsID ：简单要素类 ID fID ：要素 ID edgeS ：【 out 】边 ID 列表 |
| AppendEdgeSFeature( int fClsID, int fID, List<int> edgeElemIDs ) | int 成功返回大于 0 的值，失败返回小于或者等于 0 的值 | 添加边要素 | fClsID ：简单要素类 ID fID ：要素 ID edgeElemIDs ：边线元素 ID 列表 |
| AppendLayer( string layerName ) | int 成功返回大于 0 的值，失败返回小于或者等于 0 的值 | 添加层 | layerName ：图层名称 |
| AppendNodSFeature( int fClsID, int fID, int nodElemID ) | int 成功 返回 大于 0 的值 ， 失败返回小于或者等于 0 的值 | 添加结点要素 | fClsID ：简单要素类 ID fID ：要素 ID nodElemID ：结点元素 ID 号 |
| AppendRelation( ElemType elemType, int elemID, int parElemID ) | int 成功返回大于 0 的值，失败返回小于或者等于 0 的值 | 添加关联关系 | elemType ：元素类型 elemID ：元素 ID parElemID ：上级元素 ID 号 |
| AppendSEdgeFeature( int fClsID, long fID, out int ptEdge ) | int 成功返回大于 0 的值，失败返回小于或者等于 0 的值 | 添加简单边要素 | fClsID ：简单要素类 ID fID ：要素 ID ptEdge ：返回边 ID |
| AppendSFCls ( int clsid, bool asComplex ) | bool 成功 / 失败 true/false | 添加构网简单要素类 | clsid ：简单要素类 ID asComplex ：是否作为复杂边 |
| AppendSFClsExt( List< NetFeatureExt > nFClsArr, int num ) | int 成功返回大于 0 的值，失败返回小于或者等于 0 的值 | 批量添加简单要素类 | nFClsArr ：简单要素类列表 num ：个数 |
| AppendSNodFeature( int fClsID, long fID, out int ptNod ) | int 成功返回大于 0 的值，失败返回小于或者等于 0 的值 | 添加简单结点要素 | fClsID ：简单要素类 ID fID ：要素 ID ptNod ：返回节点 ID |
| AppendWeight ( string name, WgtType type, WgtDataType wtype, int size ) | int 成功返回网权 ID | 添加网络权 | name ：权值名称 type ：网络权类型 wtype ：网络权重数据类型 size ：数据位数 |
| AppendWeightFld( int wgtid, int fClsid, string fldname ) | int 成功返回网权字段 ID | 添加网络权绑定字段 | wgtid ：网权编号 fClsid ：参与建网的某个简单要素类 ID fldname ：网权绑定的属性字段名 |
| Close () | bool 成功 / 失败 true/false | 关闭类 | 无 |
| Create ( string name, double tolerance, bool bChangeGeom, int dsID, List< NetFeature > fclsArray, List< NetWeight > wgtArray, List< NetWeightFld > wgtFldArray ) | int 返回网络类 ID | 重载 . 创建网络类 | name ：新建几何网络名称 tolerance ：容差 bChangeGeom ：几何网络是否改变几何坐标 dsID ：所属要素数据集 ID fclsArray ：构成几何网络的简单要素类列表 wgtArray ：几何网络中权列表 wgtFldArray ：几何网络权绑定字段列表 |
| CreateNet( int dsID, string name, double tolerance, sbyte isChangeGeom, List< NetLayer > layerArr, List< NetFeatureExt > fclsArray, List< NetWeight > wgtArray, List< NetWeightFld > wgtFldArray ) | int 成功返回网络类 ID ，失败返回小于或者等于 0 的值 | 创建网络 | dsID ：所属要素数据集 name ：新建几何网络名称 tolerance ：容差 isChangeGeom ：几何网络是否改变几何坐标 layerArr ：网络图层列表 fclsArray ：构成几何网络的扩展简单要素类列表 wgtArray ：几何网络中权列表 wgtFldArray ：几何网络权绑定字段列表 |
| DeleteCEdgeFeature( int fClsID, long fID ) | int 成功返回大于 0 的值，失败返回小于或者等于 0 的值 | 删除复杂边要素 | fClsID ：简单要素类 ID fID ：要素 ID |
| DeleteEdgeSFeature( int fClsID, int fID ) | bool 成功返回 true ；失败返回 false | 删除边要素 | fClsID ：简单要素类 ID fID ：要素 ID |
| DeleteElement( int elemID, ElemType elemType ) | bool 成功返回 true ；失败返回 false | 删除网络元素 | elemID ：元素 ID elemType ：元素类型 |
| DeleteLayer( int layerID ) | int 成功返回大于 0 的值，失败返回小于或者等于 0 的值 | 删除网络图层 | layerID ：网络图层 ID |
| DeleteNodSFeature( int fClsID, int fID ) | bool 成功返回 true ；失败返回 false | 删除结点要素 | fClsID ：简单要素类 ID fID ：要素 ID |
| DeleteSEdgeFeature( int fClsID, long fID ) | int 成功返回大于 0 的值，失败返回小于或者等于 0 的值 | 删除简单边要素 | fClsID ：简单要素类 ID fID ：要素 ID |
| DeleteSFCls (int clsid) | bool 成功返回 true ；失败返回 false | 删除构网简单要素类 | clsid ：简单要素类 ID |
| DeleteWeight (string name) | bool 成功返回 true ；失败返回 false | 重载 . 删除网络权 | name ：网络权名称 |
| DeleteWeight (int id) | bool 成功返回 true ；失败返回 false | 重载 . 删除网络权 | id ：网络权 ID |
| DeleteWeightFld(string name) | bool 成功返回 true ；失败返回 false | 重载 . 删除网络权绑定字段 | name ：绑定字段名称 |
| DeleteWeightFld(int id) | bool 成功返回 true ；失败返回 false | 重载 . 删除网络权绑定字段 | id ：绑定字段 ID |
| DelRelation( ElemType elemType, int elemID, int parElemID ) | int 成功返回大于 0 的值，失败返回小于或者等于 0 的值 | 删除元素关联关系 | elemType ：元素类型 elemID ：元素 ID parElemID ：上级元素 ID |
| Dispose() | 无 | 销毁对象 | 无 |
| GetAllSFeatureCls ( out SFeatureCls [] sfclsArray ) | int 成功返回大于 0 的值，失败返回小于或者等于 0 的值 | 获取简单要素类的列表 | sfclsArray ：返回简单要素类列表 |
| GetDescendant( ElemType elemType, int elemID, out List<int> desElemIDs, bool isAncestor ) | int 成功返回大于 0 的值，失败返回小于或者等于 0 的值 | 获取网络类关联的元素 | elemType ：元素类型 elemID ：元素 ID desElemIDs ：输出，关联的元素 ID 列表 isAncestor ： bool 型 |
| GetEdge( int fclsID, int fID, int subID, ResultType resType ) | int 成功返回边 ID | 重载 . 获取边 ID 列表 | fclsID ：要素类 ID fID ：要素 ID subID ：子边 ID ，对复杂边元素有效 resType ：结果类型对象 |
| GetEdge( int fclsID, int fID, int subID, out List<int> edgeElemIDs ) | int 成功返回大于 0 的值，失败返回小于或者等于 0 的值 | 重载 . 获取边 ID 列表 | fclsID ：要素类 ID fID ：要素 ID subID ：子边 ID ，对复杂边元素有效 edgeElemIDs ：【 out 】边元素 ID 列表 |
| GetEdgeChain( ref int edge, out int chain ) | int 失败返回 0 ，边 ID 不合法 / 边所在的管线已被删除 ; 成功返回 1 | 获取边所在的管线 ID | edge: 元素 ID chain: 边所在的管线 ID |
| GetEdgeDefaultWgt( int edge, bool isathwart ) | double 成功返回权值 | 获取网络边的缺省权值 | edge ：网络边 ID isathwart ：是否为逆权 |
| GetEdgeElement( int elemID, out int fclsID, out long fID, out short subID, out int FVIdx, out int TVIdx ) | bool 成功返回 true ；失败返回 false | 获取网络边元素信息 | elemID ：元素 ID fclsID ：【 out 】简单要素类 ID fID ：【 out 】要素 ID subID ：【 out 】子边 ID （对复杂边有效） FVIdx ：【 out 】 TVIdx ：【 out 】 |
| GetEdgeFlowDirect(int edge) | DirectType 成功返回数字化方向 | 获取网络边的流向 | edge ：网络边 ID |
| GetEdgeFromToNod( int edge, out int from, out int to ) | bool 成功返回 true ；失败返回 false | 获取网络边起止结点号 | edge ：网络边 ID from ：【 out 】起始结点 ID to ：【 out 】结束结点 ID |
| GetEdgeIndicDirect(int edge) | DirectType 成功返回数字化方向 | 获取边的数字化方向 | edge ：网络边 ID |
| GetEdgeInfo(int edge) | NetEdgeInfo 成功返回网络边信息 | 获取网络边信息 | edge ：网络边 ID |
| GetEdgeLength(int edge) | Double 成功返回长度 | 获取网络边长度 | edge ：网络边 ID |
| GetEdgePos( int edge, double from, double to ) | Dots 成功返回点集对象 | 重载 . 获取网络边起始结点号 | edge ：网络边 ID from ：起始结点占网络边长百分比 to ：终点结点占网络边长百分比 |
| GetEdgePos(int edge) | Dots 成功返回点集对象 | 重载 . 获取网络边起始结点号 | edge ：网络边 ID |
| GetEdgeState( int edge, out NodEdgeState edgeState ) | int 成功返回大于 0 的值，失败返回小于等于 0 | 获取网络边状态 | edge ：网络边 ID edgeState ：【 out 】边状态 |
| GetElemByLayer( ElemType elemType, int layerID ) | List<int> 返回元素 ID 列表 | 通过图层 ID 获取元素 ID 列表 | elemType ：元素类型 layerID ：图层 ID |
| GetElemDefualtDemand( int elemID, ElemType elemtype ) | double 成功返回缺省需求值，失败返回小于等于 0 | 获取网络元素的缺省需求值 | elemID ：元素 ID elemtype ：元素类型 |
| GetElemDemand( int elemID, ElemType elemtype ) | double 成功返回需求值，失败返回小于等于 0 | 获取网络元素的需求值 | elemID ：元素 ID elemtype ：元素类型 |
| GetElement( int elemID, ElemType type, out int fclsID, out long fID, out short subID ) | bool 成功返回 true ；失败返回 false | 获取网络元素信息 | elemID ：元素 ID type ：元素类型 fclsID ：【 out 】对应的简单要素类 ID fID ：【 out 】元素 ID subID ：【 out 】子边（对于复杂边元素有效） |
| GetElementState( int elemID, ElemType elemtype ) | bool 激活 / 非激活 true/false | 获取网络元素状态 | elemID ：元素 ID elemtype ：元素类型 |
| GetFClsIDbyLayer(int layerID) | List<int> 返回网络类中包含的简单要素类的 ID 列表 | 通过图层 ID 获取网络类中的简单要素类 ID 列表 | layerID 图层 ID ，通过 GetLayerIDLst 获取 |
| GetFieldFunctionType( int clsid, FieldFunctionType type ) | string 返回字段名称 | 获取特殊网络字段 ( 使能 , 需求 , 方向 ) | clsid ：构成网络类的某个简单要素类 ID type ：对应的特殊网络字段类型 |
| GetLayerIDLst() | List<int> 返回图层 ID 列表 | 获取网络类的图层 ID 列表 | 无 |
| GetLayerName( int layerID, int nameLen ) | string 返回图层名称 | 获取图层名称 | layerID ：图层 ID nameLen ：名称 |
| GetlayerNum() | int 返回图层个数 | 获取图层个数 | 无 |
| GetMaxDegree() | int 返回结点最大度 | 获取结点最大度 | 无 |
| GetMetadata(bool isSync) | GeoMetadata 成功返回元数据类句柄，失败返回 nullptr | 获取元数据 | isSync ：是否先同步再获取元数据 |
| GetNearEdge ( Dot dot, double rad, out Dot vpot, out double perc ) | int 成功返回网络边 ID | 查找最近的网络边 | dot ：点位置 rad ：最大查找半径 vpot ：【 out 】垂点坐标 perc ：【 out 】垂点到起始结点距离占网络边距离的百分比 |
| GetNearNode ( Dot dot, double rad ) | int 成功返回网络结点 ID | 查找最近的网络结点 | dot ：点位置 rad ：最大查找半径 |
| GetNetSFCls ( int clsID ) | NetFeature 成功返回建网类结构信息 | 获取建网的简单要素类信息 | clsID ：简单要素类 ID |
| GetNod( NetElemGeom netElemGeom ) | int 成功返回网络结点 ID ，失败返回小于等于 0 | 根据网络元素几何信息获取结点 ID | netElemGeom ：网络元素几何信息 |
| GetNodConnEdgeNum( int nod, out int num ) | int 成功返回边条数目，失败返回小于等于 0 | 获取结点连接的边条数 | nod ：结点 ID num ：【 out 】返回边条数 |
| GetNodeConnEdgeIDs( int nod ) | List<int> 返回网络边 ID 列表 | 返回与指定结点相连的网标边 ID 列表 | nod ：结点 ID |
| GetNodeDefaultWgt( int nod ) | double 返回网络权值 | 获取结点的缺省权值 | nod ：网络结点 ID |
| GetNodeInfo ( int nod ) | NetNodeInfo 返回网络结点信息 | 获取网络结点信息 | nod ：网络结点 ID |
| GetNodePos( int nod ) | Dot 返回点对象 | 获取网络结点坐标位置 | nod ：网络结点 ID |
| GetNodState ( int edge, out NodEdgeState edgeState ) | int 成功返回大于 0 ，失败返回小于等于 0 | 获取结点的状态 | edge ：结点 ID edgeState ：【 out 】返回结点状态 |
| GetParentRelation( ElemType elemType, int elemID, out List<int> parElemIDs ) | int 成功返回大于 0 ，失败返回小于等于 0 | 获取网络元素关系 | elemType ：网络元素类型 elemID ：网络元素 ID parElemIDs ：【 out 】父级元素 ID 列表 |
| GetSFCls ( int clsid ) | SFeatureCls 成功返回简单要素类对象 | 取构网简单要素类 | clsid ：简单要素类 ID |
| GetSFClsExt( int fClsID ) | NetFeatureExt 成功返回构网的简单要素类信息 | 取某个要素类的信息 | fClsID ：简单要素类 ID |
| GetSubEdgeS( int clsID, long fID ) | List<int> 成功返回 ID 列表 | 取简单要素对应的网络边 ID 列表 | clsID ：简单要素类 ID fID ：要素 ID |
| GetTolerance ( out double tolerance ) | int 成功返回大于 0 ，失败返回小于等于 0 | 获取容差值 | tolerance ：【 out 】返回容差值 |
| GetTopoNodClsID( out int fclsID ) | int 成功返回大于 0 ，失败返回小于等于 0 | 获取构网的点简单要素类 ID | fclsID ：【 out 】简单要素类 ID |
| GetTurnAngle( int nod, int edge0, int edge1 ) | double 成功返回转角度数 | 获取结点转角度数 | nod ：结点 ID edge0 ：起始网络边 ID edge1 ：终止网络边 ID |
| GetTurnWgtList( int nod, out List<int> edges, out List<double> wgtArr ) | bool 成功 true/ 失败 false | 获取结点所有的转角权值 | nod ：结点 ID edges ：【 out 】边线 ID 列表 wgtArr ：【 out 】对应权值列表 |
| GetTurnWgtVal( int nod, int edge0, int edge1 ) | double 成功返回转角度数 | 取转角权值 | nod ：结点 ID edge0 ：起始网络边 ID edge1 ：终止网络边 ID |
| GetWeight( string name ) | NetWeight 成功返回网权对象 | 重载 . 获取网络权 | name ：网络权名称 |
| GetWeight( int id ) | NetWeight 成功返回网权对象 | 重载 . 获取网络权 | id ：网络权 ID |
| GetWeightFld( string name ) | NetWeightFld 成功返回网权字段对象 | 重载 . 获取网络权绑定字段 | name ：绑定字段名称 |
| GetWeightFld( int id ) | NetWeightFld 成功返回网权字段对象 | 重载 . 获取网络权绑定字段 | id ：绑定字段 ID |
| GetWeightFldID( int sfclsid, int wgtid ) | int 成功返回网权字段 ID | 获取网络权绑定字段 ID | sfclsid ：简单要素类 ID wgtid ：网权 ID |
| GetWeightFldIDList() | List<int> 返回所有网络权绑定字段 ID 列表 | 获取网络权绑定字段序号列表 | 无 |
| GetWeightIDList() | List<int> 返回所有网络权 ID 列表 | 获取网络权 ID 列表 | 无 |
| GetWeightValue( int elemID, int wgtID, ElemType elemtype ) | Object 成功返回对应的权值 | 获取元素对应的网络权值 | elemID ：元素 ID wgtID ：网络权 ID elemtype ：元素类型 |
| HasOpen() | bool 成功 / 失败 true/false | 类是否已打开 | 无 |
| Open ( string url ) | bool 成功 / 失败 true/false | 重载 . 打开网络类 | url ：类 URL |
| Open ( string name, int ver ) | bool 成功 / 失败 true/false | 重载 . 打开网络类 | name ：类名 ver ：版本号，默认为 1 |
| Open ( int id, int ver ) | bool 成功 / 失败 true/false | 重载 . 打开网络类 | id ：类 ID ver ：版本号，默认为 1 |
| Register( string name ) | int 成功返回注册的版本号 | 重载 . 注册版本 | name ：名称 |
| Register( int id ) | int 成功返回注册的版本号 | 重载 . 注册版本 | id ：编号 |
| Remove( DataBase gdb, string name ) | bool 成功 / 失败 true/false | 重载 . 删除类 | gdb ：地理数据库对象 name ：类名 |
| Remove( DataBase gdb, int id ) | bool 成功 / 失败 true/false | 重载 . 删除类 | gdb ：地理数据库对象 id ：类 ID |
| SearchElement( int fclsID, int fID, int subID, ElemType type ) | int 成功返回元素 ID | 查找网络元素 | fclsID ：简单要素类 ID fID ：要素 ID subID ：子边 ID, 对于复杂边元素有效 type ：元素类型 |
| SelectEdge( string ptWhereClause, out List<int> elemIDs ) | int 成功返回大于 0 的值 | 查询边 | ptWhereClause ：属性查询条件 elemIDs ：返回元素 ID 列表 |
| SelectNod( string ptWhereClause, out List<int> elemIDs ) | int 成功返回大于 0 的值 | 查询结点 | ptWhereClause ：属性查询条件 elemIDs ：返回查询的元素 ID 列表 |
| SetEdgeDefaultWgt ( int edge, bool isathwart, double ewgt ) | bool 成功 / 失败 true/fasle | 设网络边的缺省权值 | edge ：网络边 ID isathwart ：是否为逆权 ewgt ：网络边权值 |
| SetEdgeFromNod( int edge, int fromNod ) | int 成功返回大于 0 的值 | 设置边的起始结点 | edge ：边 ID fromNod ：边的起始结点 ID |
| SetEdgeToNod( int edge, int toNod ) | int 成功返回大于 0 的值 | 设置边终止结点 | edge ：边 ID toNod ：终止结点 ID |
| SetElemDefualtDemand( int elemID, ElemType elemtype, double demandval ) | bool 成功 / 失败 true/false | 设网络元素的缺省需求值 | elemID ：元素 ID elemtype ：元素类型 demandval ：需求值 |
| SetElemDemand( int elemID, ElemType elemtype, double demandval ) | bool 成功 / 失败 true/false | 设网络元素的需求值 | elemID ：元素 ID elemtype ：元素类型 demandval ：需求值 |
| SetFieldFunctionType( int clsid, string name, FieldFunctionType type ) | bool 成功 / 失败 true/false | 设置特殊网络字段 ( 使能 , 需求 , 方向 ) | clsid ：构成网络类的某个简单要素类 ID name ：属性字段名 type ：对应的特殊网络字段类型 |
| SetMetadata( GeoMetadata metadata ) | bool 成功 / 失败 true/false | 设置元数据 | metadata ：元数据类句柄 |
| SetNodConnEdgeS( int nod, List<int> edgeIDs ) | int 成功返回大于 0 的值 | 设置点连接的边 ID 列表 | nod ：点 ID edgeIDs ：点连接的边 ID 列表 |
| SetNodDefaultWgt( int nod, double nwgt ) | bool 成功 / 失败 true/false | 设结点的缺省权值 | nod ：结点 ID nwgt ：结点权值 |
| SetTolerance( double tolerance ) | int 成功返回大于 0 的值，失败返回小于或者等于 0 的值 | 设置容差 | tolerance ：容差值 |
| SetTurnWgtList( int nod, List<int> edges, List<double> tWgtS ) | bool 成功 / 失败 true/false | 设置结点的所有转角权值 | nod ：结点 ID edges ：对应的所有边线 ID 列表 tWgtS ：对应每条边的转角权值 |
| SetTurnWgtVal( int nod, int edge0, int edge1, double tWgt ) | bool 成功 / 失败 true/false | 设置转角权值 | nod ：结点 ID edge0 ：起始网标边 ID edge1 ：终止网络边 ID tWgt ：转角权值 |
| SyncMetadata() | bool 成功 / 失败 true/false | 同步元数据 | 无 |
| UnRegister( string name, int verID ) | bool 成功 / 失败 true/false | 重载 . 反注册版本 | name ：类名 verID ：版本编号 |
| UnRegister( int id, int verID ) | bool 成功 / 失败 true/false | 重载 . 反注册版本 | id ：类 ID verID ：版本编号 |
| UpdateLayer( int layerID, string layerName ) | int 成功返回大于 0 的值 | 更新网络类图层名称 | layerID ：图层 ID layerName ：图层名称 |

### 示例

#### AppendSFCls 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; NetCls _NetCls = null ; // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (rtn) { GDB = _GDBServer.OpenGDB( "DevelopDB" ); // 打开网络类 _NetCls = new NetCls(GDB); _NetCls.Open( "net" , 0); // // 变量初始化 int SFClsID = 18; // 若在数据库中存在 ID 为 18 的线简单要素类。 bool AsComplex = true ; // 作为复杂边 // 将 ID 为 18 的简单要素类添加到网络类中 rtn = _NetCls.AppendSFCls(SFClsID, AsComplex); if (rtn) { MessageBox.Show( " 添加成功！ " ); } else { MessageBox.Show( " 添加失败！ " ); } // 关闭类，数据库，断开数据源连接 _NetCls.Close(); GDB.Close(); _GDBServer.DisConnect(); } |  |

#### AppendWeight 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; Server svr = new Server(); // 连接数据源 , 打开数据库 svr.Connect( "MapGISlocal" , "" , "" ); DataBase db = svr.OpenGDB( "DevelopDB" ); NetCls netCls = new NetCls(db); // 打开组成网络类的简单要素类 SFeatureCls sfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls.Open(5, 0); // 添加简单要素类 , 设置权信息 netCls.AppendSFCls(sfcls.ClsID, false ); int wgtID = netCls.AppendWeight( "Length" , WgtType.Absolute, WgtDataType.WgtDouble, 16); netCls.AppendWeightFld(wgtID, sfcls.ClsID, " 类中属性字段名称 " ); // 设置网络要素信息 NetFeature netF = new NetFeature(); netF.FClsID = 7; netF.AsComplex = ComplexType.ComplexEdge; List<NetFeature> flist = new List<NetFeature>(); flist.Add(netF); // 创建网络类 netCls.Create( "net" , 1, false , 35, flist, null , null ); // 关闭类 , 数据库 , 断开数据源 sfcls.Close(); db.Close(); svr.DisConnect(); |  |

#### Close 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; Server svr = new Server(); // 连接数据源 , 打开数据库 svr.Connect( "MapGISlocal" , "" , "" ); DataBase db = svr.OpenGDB( "DevelopDB" ); NetCls netCls = null ; // 打开网络类 netCls = db.GetXClass(XClsType.GNet) as NetCls; netCls.Open(35, 0); // 关闭类 , 数据库 , 断开数据源 netCls.Close(); db.Close(); svr.DisConnect(); |  |

#### Create(String,Double,Boolean,Int32,List<NetFeature>,List<NetWeight>,List<NetWeightFld>) 示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; Server svr = new Server(); // 连接数据源 , 打开数据库 svr.Connect( "MapGISlocal" , "" , "" ); DataBase db = svr.OpenGDB( "DevelopDB" ); NetCls netCls = new NetCls(db); // 打开组成网络类的简单要素类 SFeatureCls sfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls.Open(5, 0); // 添加简单要素类 , 设置权信息 netCls.AppendSFCls(sfcls.ClsID, false ); netCls.AppendWeight( "Length" , WgtType.Absolute, WgtDataType.WgtDouble, 16); netCls.AppendWeightFld(0, sfcls.ClsID, "Length" ); // 设置网络要素信息 NetFeature netF = new NetFeature(); netF.FClsID = 5; // 构建网络类的简单要素类 ID netF.AsComplex = ComplexType.NONE; List<NetFeature> flist = new List<NetFeature>(); flist.Add(netF); // 创建网络类 , 第 4 个参数为要素数据集的 ID, 不能为 0 int id = netCls.Create( "net" , 1, false , 35, flist, null , null ); if (id > 0) MessageBox.Show( " 创建成功 " ); else MessageBox.Show( " 创建失败 " ); // 关闭类 , 数据库 , 断开数据源 sfcls.Close(); db.Close(); svr.DisConnect(); |  |

#### DeleteSFCls 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; Server svr = new Server(); // 连接数据源 , 打开数据库 svr.Connect( "MapGISlocal" , "" , "" ); DataBase db = svr.OpenGDB( "DevelopDB" ); NetCls netCls = new NetCls(db); // 打开组成网络类的简单要素类 SFeatureCls sfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls.Open(5, 0); // 添加简单要素类 , 设置权信息 netCls.AppendSFCls(sfcls.ClsID, false ); netCls.DeleteSFCls(sfcls.ClsID); netCls.AppendWeight( "weight1" , WgtType.Absolute, WgtDataType.WgtDouble, 16); netCls.DeleteWeight( "weight1" ); netCls.AppendWeightFld(0, sfcls.ClsID, "Length" ); netCls.DeleteWeight( "Length" ); // 设置网络要素信息 NetFeature netF = new NetFeature(); netF.FClsID = 7; netF.AsComplex = ComplexType.ComplexEdge; List<NetFeature> flist = new List<NetFeature>(); flist.Add(netF); // 创建网络类 //netCls.Create("net", 1, false, 35, flist, null, null); // 关闭类 , 数据库 , 断开数据源 sfcls.Close(); db.Close(); svr.DisConnect(); |  |

#### DeleteWeight(String) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; Server svr = new Server(); // 连接数据源 , 打开数据库 svr.Connect( "MapGISlocal" , "" , "" ); DataBase db = svr.OpenGDB( "DevelopDB" ); NetCls netCls = new NetCls(db); // 打开组成网络类的简单要素类 SFeatureCls sfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls.Open(5, 0); // 添加简单要素类 , 设置权信息 netCls.AppendSFCls(sfcls.ClsID, false ); netCls.DeleteSFCls(sfcls.ClsID); netCls.AppendWeight( "weight1" , WgtType.Absolute, WgtDataType.WgtDouble, 16); netCls.DeleteWeight( "weight1" ); netCls.AppendWeightFld(0, sfcls.ClsID, "Length" ); netCls.DeleteWeight( "Length" ); // 设置网络要素信息 NetFeature netF = new NetFeature(); netF.FClsID = 7; netF.AsComplex = ComplexType.ComplexEdge; List<NetFeature> flist = new List<NetFeature>(); flist.Add(netF); // 创建网络类 //netCls.Create("net", 1, false, 35, flist, null, null); // 关闭类 , 数据库 , 断开数据源 sfcls.Close(); db.Close(); svr.DisConnect(); |  |

#### DeleteWeight(Int32) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; Server svr = new Server(); // 连接数据源 , 打开数据库 svr.Connect( "MapGISlocal" , "" , "" ); DataBase db = svr.OpenGDB( "DevelopDB" ); NetCls netCls = new NetCls(db); // 打开组成网络类的简单要素类 SFeatureCls sfcls = db.GetXClass(XClsType.SFCls) as SFeatureCls; sfcls.Open(5, 0); // 添加简单要素类 , 设置权信息 netCls.AppendSFCls(sfcls.ClsID, false ); netCls.DeleteSFCls(sfcls.ClsID); netCls.AppendWeight( "weight1" , WgtType.Absolute, WgtDataType.WgtDouble, 16); netCls.DeleteWeight(0); netCls.AppendWeightFld(0, sfcls.ClsID, "Length" ); netCls.DeleteWeight(0); // 设置网络要素信息 NetFeature netF = new NetFeature(); netF.FClsID = 7; netF.AsComplex = ComplexType.ComplexEdge; List<NetFeature> flist = new List<NetFeature>(); flist.Add(netF); // 创建网络类 //netCls.Create("net", 1, false, 35, flist, null, null); // 关闭类 , 数据库 , 断开数据源 sfcls.Close(); db.Close(); svr.DisConnect(); |  |

#### GetAllSFeatureCls 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; NetCls netCls = null ; // 网络类对象 SFeatureCls[] sFeatureClses = null ; // 包含的简单要素类列表 netCls = new NetCls(); // 打开网络类图层 bool rtn = netCls.Open( "gdbp://MapGisLocal/world/ds/ds/ncls/ 武汉道路网 " ); int t = netCls.GetAllSFeatureCls( out sFeatureClses); // 获取简单要素类列表 SFeatureCls sFeatureCls=netCls.GetSFCls(sFeatureClses[0].ClsID); // 取简单要素类信息 |  |

#### GetNearEdge 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoObjects.Geometry; NetCls netCls = null ; // 网络类对象 netCls = new NetCls(); // 打开网络类图层 bool rtn = netCls.Open( "gdbp://MapGisLocal/world/ds/ds/ncls/ 武汉道路网 " ); Dot vpot; double per; Dot dot = new Dot(114.28, 30.57); // 取结点 ID int nod = netCls.GetNearEdge(dot, 0.5, out vpot, out per); // 通过坐标点取边 ID ，设置查询半径，返回垂点坐标，以及百分比 |  |

备注： 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll 。

#### GetNearNode 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoObjects.Geometry; NetCls netCls = null ; // 网络类对象 netCls = new NetCls(); // 打开网络类图层 bool rtn = netCls.Open( "gdbp://MapGisLocal/world/ds/ds/ncls/ 武汉道路网 " ); Dot dot = new Dot(114.28, 30.57); // 取结点 ID int nod = netCls.GetNearNode(dot, 0.5); // 通过坐标点取结点 ID ，设置查询半径 |  |

备注： 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll 。

#### GetNetSFCls 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; NetCls netCls = null ; // 网络类对象 netCls = new NetCls(); // 打开网络类图层 bool rtn = netCls.Open( "gdbp://MapGisLocal/world/ds/ds/ncls/ 武汉道路网 " ); // 获取网络类中关联的简单要素类 ID 为 36 的图层信息 NetFeature netFeature = netCls.GetNetSFCls(36); |  |

#### GetNodeInfo 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; NetCls netCls = null ; // 网络类对象 netCls = new NetCls(); // 打开网络类图层 bool rtn = netCls.Open( "gdbp://MapGisLocal/world/ds/ds/ncls/ 武汉道路网 " ); NetNodeInfo netNodeInfo = netCls.GetNodeInfo(956); // 获取结点 ID 为 956 的结点信息 |  |

#### GetNodState 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoObjects.Geometry; NetCls netCls = null ; // 网络类对象 netCls = new NetCls(); // 打开网络类图层 bool rtn = netCls.Open( "gdbp://MapGisLocal/world/ds/ds/ncls/ 武汉道路网 " ); Dot dot = new Dot(114.28, 30.57); // 取结点 ID int nod = netCls.GetNearNode(dot, 0.5); // 通过坐标点取结点 ID NodEdgeState nodEdgeState; int sta = netCls.GetNodState(nod, out nodEdgeState); // 取结点的状态 |  |

备注： 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll 。

#### GetSFCls 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; NetCls netCls = null ; // 网络类对象 SFeatureCls[] sFeatureClses = null ; // 包含的简单要素类列表 netCls = new NetCls(); // 打开网络类图层 bool rtn = netCls.Open( "gdbp://MapGisLocal/world/ds/ds/ncls/ 武汉道路网 " ); int t = netCls.GetAllSFeatureCls( out sFeatureClses); // 获取简单要素类列表 SFeatureCls sFeatureCls=netCls.GetSFCls(sFeatureClses[0].ClsID); // 取简单要素类信息 |  |

#### GetTolerance 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; NetCls netCls = null ; // 网络类对象 netCls = new NetCls(); // 打开网络类图层 bool rtn = netCls.Open( "gdbp://MapGisLocal/world/ds/ds/ncls/ 武汉道路网 " ); double s = 0; int irtn = netCls.GetTolerance( out s); // 获取网络类的容差值 |  |

#### Open(String) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; NetCls netCls = null ; // 网络类对象 netCls = new NetCls(); // 打开网络类图层 bool rtn = netCls.Open( "gdbp://MapGisLocal/world/ds/ds/ncls/ 武汉道路网 " ); |  |

#### Open(String,Int32) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; NetCls _NetCls = null ; // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); GDB = _GDBServer.OpenGDB( "DevelopDB" ); // 打开网络类 _NetCls = new NetCls(GDB); _NetCls.Open( "net" , 1); |  |

#### Open(Int32,Int32) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Net; using MapGIS.GeoDataBase; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; NetCls _NetCls = null ; // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); GDB = _GDBServer.OpenGDB( "DevelopDB" ); // 打开网络类 _NetCls = new NetCls(GDB); _NetCls.Open(55, 1); |  |

#### SetEdgeDefaultWgt 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoDataBase.Net; Server svr = new Server(); // 连接数据源 , 打开数据库 svr.Connect( "MapGISlocal" , "" , "" ); DataBase db = svr.OpenGDB( "DevelopDB" ); NetCls netCls = null ; // 打开网络类 netCls = db.GetXClass(XClsType.GNet) as NetCls; netCls.Open( "net" , 0); if (netCls.HasOpen()) { netCls.SetEdgeDefaultWgt(3548, false , 2.5); netCls.SetElemDefualtDemand(2458, ElemType.NodeElem, 3.5); netCls.SetElemDemand(2458, ElemType.NodeElem, 3.5); netCls.SetFieldFunctionType(35, "Length" , FieldFunctionType.DemandField); netCls.SetNodDefaultWgt(2458, 6.8); double wgt = netCls.GetTurnWgtVal(2568, 3475, 3476); netCls.SetTurnWgtVal(2568, 3475, 3476, wgt); List< int > edges = null ; List< double > wgtArr = null ; netCls.GetTurnWgtList(2346, out edges, out wgtArr); netCls.SetTurnWgtList(2346, edges, wgtArr); } // 关闭类 , 数据库 , 断开数据源 netCls.Close(); db.Close(); svr.DisConnect(); |  |

## NetEdgeInfo类

- Kind: `class`
- API name: `NetEdgeInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-NetEdgeInfo%E7%B1%BB.htm
- Content checksum: `2b2956013cec77cc73d3cd3fddd1a8e2d36f920e69cb7b70522ebe28e5cadeef`

## NetEdgeInfo 类

网络边信息

构造函数： public NetEdgeInfo();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EdgeDots | Dots | 网络边坐标点序列 |
| EdgeRcd | Record | 边属性 |
| FromNodRcd | Record | 边起始结点属性 |
| ID | int | 网络边 ID |
| ToNodRcd | Record | 边终止结点属性 |

## NetElement类

- Kind: `class`
- API name: `NetElement`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-NetElement%E7%B1%BB.htm
- Content checksum: `8c1fea870094d03f9c08cee1a10e12b030e84385c85f3a21a0dd1c0d8bd14130`

## NetElement 类

网络元素 ( 网标 / 障碍 ) 对象

构造函数： public NetElement();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ElemID | int | 可读写，所在的网络要素 ID |
| IsFlag | bool | 可读写，网标 -true ；障碍 -false |
| Label | string | 可读写，标签 |
| PosPercent | double | 可读写，在边要素上的位置百分比 ( 相对起点 ) |
| Type | ElemType | 可读写，元素类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | NetElement 成功 / 失败 新的对象 / 空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功 / 失败 true/false | 用二进制字节流初始化 | b ：二进制流数组 |
| Save() | byte[] 成功 / 失败 二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |

## NetElemGeom类

- Kind: `class`
- API name: `NetElemGeom`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-NetElemGeom%E7%B1%BB.htm
- Content checksum: `01ff65b404e3edd86b37bf63c93b78160b7583bd993b42fffa0bd45824ceafab`

## NetElemGeom 类

网络元素的几何信息

构造函数： public NetElemGeom();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| FClsID | int | 可读写，简单要素类 ID |
| FID | long | 可读写，要素 ID |
| SubID | short | 可读写，子边 ID ，对于复杂边元素有效 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | NetElemGeom 成功 / 失败 新的对象 / 空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## NetFeatureExt类

- Kind: `class`
- API name: `NetFeatureExt`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-NetFeatureExt%E7%B1%BB.htm
- Content checksum: `234a6ebdd25c4148d652c44ecb68008d10245625d8db62e52377f7a5b410c8ac`

## NetFeatureExt 类

参与构建网络类的简单要素类

构造函数： public NetFeatureExt();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AsComplex | ComplexTypeExt | 可读写，是否作为复杂边或点 |
| ConnLayerID | int | 可读写，模式连通点的目的图层 ID |
| FClsID | int | 可读写，简单要素类 ID |
| IsConnector | bool | 可读写，是否建立关联关系 |
| LayerID | int | 可读写，图层 ID |
| NetClsID | int | 可读写，网络类 ID |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | NetFeatureExt 成功 / 失败 新的对象 / 空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功 / 失败 true/false | 用二进制字节流初始化 | b ：二进制流数组 |
| Save() | byte[] 成功 / 失败 二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |

## NetFeature类

- Kind: `class`
- API name: `NetFeature`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-NetFeature%E7%B1%BB.htm
- Content checksum: `032e539a3f2bf1e6c6780acb6c5d079aa33d4933c2b34efbec5b868574450d91`

## NetFeature 类

参与构建网络类的简单要素类信息类

构造函数： public NetFeature();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AsComplex | ComplexType | 可读写，是否作为复杂边 |
| FClsID | int | 可读写，简单要素类 ID |
| NetClsID | int | 可读写，网络类 ID |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | NetFeature 成功 / 失败 新的对象 / 空 | 复制 | 无 |
| Dispose() | void | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功 / 失败 true/false | 用二进制字节流初始化 | b: 二进制流数组 |
| Save() | byte[] 成功 / 失败 二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |

## NetLayer类

- Kind: `class`
- API name: `NetLayer`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-NetLayer%E7%B1%BB.htm
- Content checksum: `894eeddee0763c7f264021a8bb8f52c54f2864d66d9de16e168fc3f967d98bff`

## NetLayer 类

网络类的层信息结构

构造函数： public NetLayer();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BuildNetMode | NetBuildMode | 可读写，构建网络类模式 |
| LayerID | int | 可读写，图层 ID |
| LayerName | string | 可读写，图层名称 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | NetLayer 成功 / 失败 新的对象 / 空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功 / 失败 true/false | 用二进制字节流初始化 | b ：二进制流数组 |
| Save() | byte[] 成功 / 失败 二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |

## NetNodeInfo类

- Kind: `class`
- API name: `NetNodeInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-NetNodeInfo%E7%B1%BB.htm
- Content checksum: `5a09b66101368f72771c28d1105bf1ade95ea7a0f8c9cbfeea36721e030cdf70`

## NetNodeInfo 类

网络点信息

构造函数： public NetNodeInfo();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EdgeIDList | List<int> | 与结点相连的网络边 ID 序列 |
| ID | int | 网络结点 ID |
| Pos | Dot | 网络结点坐标位置 |
| Rcd | Record | 结点属性 |

## NetWeightFld类

- Kind: `class`
- API name: `NetWeightFld`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-NetWeightFld%E7%B1%BB.htm
- Content checksum: `d7c9f513433d8427274f25de54928254cfd185eb1930a4f929666c72bdc1d8a8`

## NetWeightFld 类

网络权值字段对象

构造函数： public NetWeightFld();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| FClsID | int | 可读写，简单要素类 ID |
| FldName | string | 可读写，网络权字段名称 |
| NetClsID | int | 可读写，网络类 ID |
| WgtFldID | int | 可读写，网络权字段 ID |
| WgtID | int | 可读写，关联网络权 ID |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | NetWeightFld 成功 / 失败 新的对象 / 空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功 / 失败 true/false | 用二进制字节流初始化 | b ：二进制流数组 |
| Save() | byte[] 成功 / 失败 二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |

## NetWeight类

- Kind: `class`
- API name: `NetWeight`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-NetWeight%E7%B1%BB.htm
- Content checksum: `4fe5998ceb44f6d2ba0e8ea2a5daad4fbef3d8e1c5f9354fd0a9b169baf0b4df`

## NetWeight 类

网络权值对象

构造函数： public NetWeight();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BiteSize | int | 可读写，位数 |
| DataType | WgtDataType | 可读写，数据类型 |
| NetClsID | int | 可读写，网络类 ID |
| WgtID | int | 可读写，权 ID |
| WgtName | string | 可读写，权名称 |
| WgtType | WgtType | 可读写，权类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | NetWeight 成功 / 失败 新的对象 / 空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功 / 失败 true/false | 用二进制字节流初始化 | b ：二进制流数组 |
| Save() | byte[] 成功 / 失败 二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |

## PathInfo类

- Kind: `class`
- API name: `PathInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-PathInfo%E7%B1%BB.htm
- Content checksum: `10f2d0415ec7220b1c4503c01f8806dda08eae56bdcb43e99895d018b94bb201`

## PathInfo 类

路径信息

构造函数： public PathInfo();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Edges | List<int> | 网络边 ID 列表 |
| FromFlg | NetElement | 路径起始网标 |
| Nodes | List<int> | 网络结点 ID 列表 |
| PathWgt | double | 网络总权值 |
| ToFlg | NetElement | 路径目的网标 |

## PathWgtParam类

- Kind: `class`
- API name: `PathWgtParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-PathWgtParam%E7%B1%BB.htm
- Content checksum: `195cf5e250e60c8128b3eb4bc097ab4dad8ffc97e536508634ee289234dc250d`

## PathWgtParam 类

网络分析扩展参数 设置 对象

构造函数： public PathWgtParam();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Mode | PathMode | 可读写，路径分析模式 |
| WgtCount | int | 只读，权值个数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AppendWeight( WgtUsedType type, string name ) | bool 成功 / 失败 true/false | 添加网络权 | type ：网络权类型 name ：网络权名称 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetWeightName( int index ) | String 成功返回网络权名称，失败返回空 | 获取网络权名称 | index ：网络权索引值 |
| GetWeightType( int index ) | WgtUsedType 成功返回网络权的具体类型 | 获取网络权使用类型 | index ：网络权索引值 |
| Sort() | bool 成功 / 失败， true/false | 将权值类型按从小到达的顺序排序 | 无 |

## ResCenterInfo类

- Kind: `class`
- API name: `ResCenterInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-ResCenterInfo%E7%B1%BB.htm
- Content checksum: `2ba198095b4fe8be7198b4c18969a69f206df8b1fe67e51e4a055cde0a935f88`

## ResCenterInfo 类

资源分配中心信息

构造函数： public ResCenterInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AllocType | ResAllocType | 可读写，分配类型 |
| AverImped | double | 可读写，平均阻抗 |
| Capacity | double | 可读写，容量值 |
| Delay | double | 可读写，延迟值 |
| Limit | double | 可读写，限度值 |
| MaxImped | double | 可读写，最大阻抗 |
| NodeID | int | 可读写，节点 ID |
| PercentCapa | double | 可读写，容量分配百分比 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | ResCenterInfo 成功 / 失败 新的对象 / 空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功 / 失败 true/false | 用二进制字节流初始化 | b ：二进制流数组 |
| Save() | byte[] 成功 / 失败 二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |

## ResElemInfo类

- Kind: `class`
- API name: `ResElemInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-ResElemInfo%E7%B1%BB.htm
- Content checksum: `e6649cac2bc739558b27788bbfeba31d1d54a58556a1729da2f9e10f61ebfaa3`

## ResElemInfo 类

资源分配信息

构造函数： public ResElemInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AllocDirect | DirectType | 可读写，分配方向（该属性只有当 Type 为 EgdeElem 有效） |
| CenterNode | int | 可读写，分配中心 ID |
| CumuImped | double | 可读写，累计阻抗 |
| Demanded | double | 可读写，被满足的需求 |
| Demanding | double | 可读写，需求值 |
| ElemID | int | 可读写，元素 ID |
| PreEdge | int | 可读写，前一网线元素 ID |
| Type | ElemType | 可读写，网络元素类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | ResElemInfo 成功 / 失败 新的对象 / 空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功 / 失败 true/false | 用二进制字节流初始化 | b ：二进制流数组 |
| Save() | byte[] 成功 / 失败 二进制字节流数组 / 空 | 保存为二进制字节流 | 无 |

## RouteLocator类

- Kind: `class`
- API name: `RouteLocator`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-RouteLocator%E7%B1%BB.htm
- Content checksum: `ecb0fb2c20d72c043c103d5480980d264c8d0dda4df6d2cde032b1a2a1ddb5dd`

## RouteLocator 类

路径定位器

构造函数： public RouteLocator();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetReferRoute( int len, string rIDname ) | SFeatureCls 返回参照简单要素类 | 根据标识字段名获取简单要素类 | len ：标识路径名称长度 rIDname ：标识路径名称 |
| Locate( RouteMeasureLoc rmlVal, out IGeometry geom ) | bool 成功 / 失败 true/false | 定位 | rmlVal ：路径测量位置信息 geom ：【 out 】返回定位后的几何范围 |
| SetReferRoute( SFeatureCls fcls, string rIDname ) | int 成功返回路径编号，失败返回小于等于 0 | 设置参照路径标识字段 | fcls ：简单要素类 rIDname ：标识路径 ID 名称 |

## RouteMeasureLoc类

- Kind: `class`
- API name: `RouteMeasureLoc`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/1-RouteMeasureLoc%E7%B1%BB.htm
- Content checksum: `81e381fd6a284596e9a62f3abb1b02b5f3c9fc7a5b67de1365bc6c50fdce865b`

## RouteMeasureLoc 类

路径测量位置信息

构造函数： public RouteMeasureLoc();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| LateralOffset | double | 可读写，横向偏移 |
| LineFromMVal | double | 可读写，获取 / 设置线测量起始值 |
| LineToMVal | double | 可读写，获取 / 设置线测量终点值 |
| MDirectionOffsetting | bool | 可读写，是 / 否设置 M 值方向偏移量 |
| PntMVal | double | 可读写，获取 / 设置点测量值 |
| RouteID | int | 可读写，获取 / 设置路径 ID |
| Type | RouteType | 可读写，返回路径类型 |
| Units | int | 可读写，获取 / 设置路径单位 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | RouteMeasureLoc 成功返回此对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## ComplexTypeExt枚举

- Kind: `enum`
- API name: `ComplexTypeExt`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-ComplexTypeExt%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `054cbf05451fe08998cb3746f184cd3a1d6e4b7f11227a4f6b878d2ec7f5976b`

## ComplexTypeExt 枚举

新的点捏合策略

### 成员

| 成员 | 说明 |
| --- | --- |
| ComplexNode | 复杂点（ 1 ） |
| EndPntSnapEdge | 端点策略（ 3 ） |
| HonerNode | 依边策略（ 0 ） |
| NONE | 什么都不是（ -1 ） |
| OverRideNode | 优先策略（ 2 ） |
| VertexSnapEdge | 顶点策略（ 4 ） |

## DirectType枚举

- Kind: `enum`
- API name: `DirectType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-DirectType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `ad81ef7b02d29ce8491de577df1a5d1398872cc178b2cdcfd9cc9a19bfe8d902`

## DirectType 枚举

网络边方向类型

### 成员

| 成员 | 说明 |
| --- | --- |
| DirectBoth | 双向线 |
| DirectDown | 与数字化方向一致 |
| DirectIndeter | 不确定 |
| DirectNotConnect | 不通 |
| DirectNotInitial | 未初始化 |
| DirectUp | 与数字化方向相反 |

## ElemType枚举

- Kind: `enum`
- API name: `ElemType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-ElemType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `70227e6277a069d023d9d9133868dc03587dd6b19a11f16eca3c846f1c56d0a3`

## ElemType 枚举

网络元素类型

### 成员

| 成员 | 说明 |
| --- | --- |
| CenterElem | 中心元素 |
| ChainElem | 链元素 |
| CNodElem | 复杂结点元素 |
| EgdeElem | 边元素 |
| NodeElem | 节点元素 |
| SinkElem | 汇 |
| SourceElem | 源 |

## FieldFunctionType枚举

- Kind: `enum`
- API name: `FieldFunctionType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-FieldFunctionType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `5ca2a5f6d6336452a3427ab8a9d783de920b8749ee95798d20bb433d17788eda`

## FieldFunctionType 枚举

网络字段特定类型

### 成员

| 成员 | 说明 |
| --- | --- |
| DemandField | 需求字段（ -3 ） |
| EnableField | 使能字段（ -1 ） |
| FlowField | 流向字段（ -2 ） |

## FormType枚举

- Kind: `enum`
- API name: `FormType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-FormType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `61f9aaf5c9fb947d3e90093c62e3db850c0a1379d0e537cb711145040739ef97`

## FormType 枚举

组合类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Combine | 组合模式 |
| FixUp | 固定模式 |

## LenOrFldType枚举

- Kind: `enum`
- API name: `LenOrFldType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-LenOrFldType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `ed59fd9fc2d4ad590a4199f7e3c0be0c647191ccc693fab7f7596d19590b1d7e`

## LenOrFldType 枚举

量测值获得类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Fld | 通过字段获得 |
| Len | 初始化长度获得 |

## NetBuildMode枚举

- Kind: `enum`
- API name: `NetBuildMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-NetBuildMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `6b5ce8f148887ab5c06c9d3b3a65a0cd6ab3bec6fb21c54b3ca414204d86da5b`

## NetBuildMode 枚举

建网模式

### 成员

| 成员 | 说明 |
| --- | --- |
| AttMode | 属性建网 |
| GeomMode | 几何建网 |

## NodEdgeState枚举

- Kind: `enum`
- API name: `NodEdgeState`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-NodEdgeState%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `136674b9bca379224757d7d29fb603142002a12e6e5b848b18d6bbfebe7fa032`

## NodEdgeState 枚举

节点或边状态

### 成员

| 成员 | 说明 |
| --- | --- |
| DELETED | 删除状态 |
| DISABLE | 禁用状态 |
| ENABLE | 激活状态 |

## PathAnalyRtn枚举

- Kind: `enum`
- API name: `PathAnalyRtn`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-PathAnalyRtn%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `fd14e628821810073d69f8f00380ce8384898e313609fd2350a10bbc585a1607`

## PathAnalyRtn 枚举

路径分析返回码

### 成员

| 成员 | 说明 |
| --- | --- |
| BAD_TOPO | 拓扑信息损坏 |
| FLGS_NOT_CONNECT | 网标并不相通 |
| IMPROPER_END_FLG | 无法定位路径的终止网标 |
| IMPROPER_START_FLG | 无法定位路径的起始网标 |
| MEM_NOT_ENOUGH | 内存不够 |
| NOT_FOUND_TOUR | 无游历方案 |
| SUCCESS | 成功 |

## PathFlowType枚举

- Kind: `enum`
- API name: `PathFlowType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-PathFlowType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `870a841b685b69d9f51329b90d538830054b34c910226823fdb5d001c4f150ea`

## PathFlowType 枚举

根据流向查找路径的方法

### 成员

| 成员 | 说明 |
| --- | --- |
| FlowDownPath | 顺流路径 |
| FlowUpPath | 逆流路径 |

## PathMode枚举

- Kind: `enum`
- API name: `PathMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-PathMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `965388a2661fa1643bce6b24c2928488dcf95da81d3d941f92c829b3d44ad8d2`

## PathMode 枚举

路径分析模式

### 成员

| 成员 | 说明 |
| --- | --- |
| Anylyze_Vrp_MaxWgt_Min | 系统模式 ( 仅适用路径分析 ) ：普通公路优先 |
| Anylyze_Vrp_TotalWgt_Min | 系统模式 ( 仅适用路径分析 ) ：高速优先 |
| SystemMode_CommOnWay_Prefer | 系统模式 ( 仅适用路径分析 ) ：最少花费 |
| SystemMode_HighWay_Prefer | 系统模式 ( 仅适用路径分析 ) ：最短距离 |
| SystemMode_MinCost | 系统模式 ( 仅适用路径分析 ) ：最短时间 |
| SystemMode_MinDis | 系统模式 ( 仅适用路径分析 ) ：系统推荐 |
| SystemMode_MinTime | 用户定义：按照用户选择单一权值进行网络分析 |
| SystemMode_SysRecommed | 系统模式 ( 仅适用路径分析 ) ：普通公路优先 |
| UserDefine | 系统模式 ( 仅适用路径分析 ) ：高速优先 |

## ResAllocType枚举

- Kind: `enum`
- API name: `ResAllocType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-ResAllocType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `d141870d394aa647ee416c8b826012bbf42880bad128064feeb22be6f1a2d851`

## ResAllocType 枚举

资源分配类型

### 成员

| 成员 | 说明 |
| --- | --- |
| AllocSink | 汇 |
| AllocSource | 源 |

## ResElemType枚举

- Kind: `enum`
- API name: `ResElemType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-ResElemType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `5a540ce60dedf73dae8b924bfac4a5433276b9824237c1ee30bba46375c1362c`

## ResElemType 枚举

资源分配点类型

### 成员

| 成员 | 说明 |
| --- | --- |
| CenterFlag | 中心点 |
| SinkFlag | 汇 |
| SourceFlag | 源 |

## ResultType枚举

- Kind: `enum`
- API name: `ResultType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-ResultType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `114386f2a42bd2b36a999d2ccbc03df5c5b98070331aa67cab7ae4fcfd449e3b`

## ResultType 枚举

结果类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Conflict | 冲突 |
| Edit | 编辑 |
| Invalid | 非法 |
| PreEdit | 预编辑 |

## RouteType枚举

- Kind: `enum`
- API name: `RouteType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-RouteType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `51149e4d4a14b3b46b8712f5b3f4f6833ac34fadcb15cd96c3f291076b114a96`

## RouteType 枚举

测量路径类型

### 成员

| 成员 | 说明 |
| --- | --- |
| MValLin | 线量测值 |
| MValPnt | 点量测值 |

## TraceDir枚举

- Kind: `enum`
- API name: `TraceDir`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-TraceDir%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `2ad56bda86f2d4ce493a87f89e17e4f54b7488f772bb1df6e05712debc65f89a`

## TraceDir 枚举

追踪方向

### 成员

| 成员 | 说明 |
| --- | --- |
| BOTH | 全部 |
| DOWN | 向下 |
| UP | 向上 |

## TraceMethod枚举

- Kind: `enum`
- API name: `TraceMethod`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-TraceMethod%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `4379444c1699d566fc1badc4d0085ae1f7d9febfc14c3b7c0c0ac137c16ef165`

## TraceMethod 枚举

追踪方法

### 成员

| 成员 | 说明 |
| --- | --- |
| BREADTH | 广度 |
| DEPTH | 深度 |

## TraceType枚举

- Kind: `enum`
- API name: `TraceType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-TraceType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `c17d66dacf1a914d7ae10f448e973f272fa72bd4b70b6fbbf0335463f1f28478`

## TraceType 枚举

追踪类型

### 成员

| 成员 | 说明 |
| --- | --- |
| DIGITAL | 按数字化方向 |
| FLOW | 按流向 |
| INDICATE_FLD | 按属性 |

## WgtDataType枚举

- Kind: `enum`
- API name: `WgtDataType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-WgtDataType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `fef29fe40eeb3add83be0012b3472a96fe8fd9ca79103d9c7e40f9f7078bb0ce`

## WgtDataType 枚举

网络权重数据类型

### 成员

| 成员 | 说明 |
| --- | --- |
| WgtBit | 比特 |
| WgtBool | 布尔 |
| WgtDouble | 双精度 |
| WgtFloat | 浮点 |
| WgtLong | 长整型 |
| WgtShort | 短整形 |
| WgtUnknown | 未知 |

## WgtType枚举

- Kind: `enum`
- API name: `WgtType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-WgtType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `ce7316af38a81c6f066b0c3f2bf44d03fce6bcb22e35ba32f1a8f67a15eae9fd`

## WgtType 枚举

网络权类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Absolute | 绝对权 |
| Ratio | 比例权 |

## WgtUsedType枚举

- Kind: `enum`
- API name: `WgtUsedType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Net/4-WgtUsedType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `c5f49671c8d95937f2e7e8357b5f2836e1df6fda34c6b388f623481dd9d3082d`

## WgtUsedType 枚举

网络权的使用类型

### 成员

| 成员 | 说明 |
| --- | --- |
| UsedCharge | 收费权 |
| UsedDownedge | 顺权 |
| UsedGrade | 高速路权 |
| UsedLength | 距离权 |
| UsedNod | 结点 |
| UsedSpeed | 时间权 |
| UsedTurn | 转角权值 |
| UsedUpedge | 逆权 |
