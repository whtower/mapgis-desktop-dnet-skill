# MapGIS.G3DAnalysis.Topo

- Assembly: `06-MapGIS.G3DAnalysis`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.G3DAnalysis.Topo命名空间

- Kind: `namespace`
- API name: `MapGIS.G3DAnalysis.Topo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Topo/0-MapGIS.G3DAnalysis.Topo%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `1363e20779677cf2d5d3739e3e5b091f74abe5252a8636c276aede8e50a10304`

# MapGIS.G3DAnalysis.Topo 命名空间

三维拓扑分析

| 类 | 说明 |
| --- | --- |
| TopoCheck | 拓扑检查 |
| TopoCheckOption | 拓扑检查的选项开关 |
| TopoErrorInfo | 拓扑错误信息结构 |

| 委托 | 说明 |
| --- | --- |
| TopoCheck.ProHandler | 进度句柄，在 CLI 层进行要素类的 topo 检查或重建时用事件抛出进度信息，外面可以在事件中取消过程。 |

| 枚举 | 说明 |
| --- | --- |
| TopoErrorType | 拓扑错误类型 |

## TopoCheckOption类

- Kind: `class`
- API name: `TopoCheckOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Topo/1-TopoCheckOption%E7%B1%BB.htm
- Content checksum: `0401dd198f7dac4334ec7b67388afbe6667b499240ca3a89b724edb7a450c67c`

## TopoCheckOption 类

拓扑检查的选项开关

构造函数： public TopoCheckOption();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| degenerateTri | sbyte | 可读写，检查退化三角形 |
| discontiguous | sbyte | 可读写，检查曲面拓扑不连通 ( 可按三角形单元的邻接关系离散成多个各自连通的子曲面 ) |
| manifold | sbyte | 可读写，悬挂边 |
| multiContour | sbyte | 可读写，检查曲面包含多个轮廓 |
| nullDot | sbyte | 可读写，检查无用点 |
| repeatDot | sbyte | 可读写，检查重复点 |
| repeatTri | sbyte | 可读写，检查重复三角形 |
| selfIntersect | sbyte | 可读写，检查曲面自相交 |
| spinDiffer | sbyte | 可读写，检查曲面三角形单元法向不一致 |
| watertight | sbyte | 可读写，检查体封闭 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

### 示例

#### TopoCheckOption 类示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.G3DAnalysis.Topo; using MapGIS.GeoObjects.Geometry3D; // 打开模型 SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 测试数据库 /sfcls/ 景观 _ 模型 " ); if (rtn) { IGeometry3D geometry = sfcls.GetGeometry(1) as IGeometry3D; // 拓扑错误列表 List<TopoErrorInfo> errorList = new List<TopoErrorInfo>(); TopoCheckOption chekOpt = new TopoCheckOption(); TopoCheck topocheck = new TopoCheck(); // 拓扑检查指定的几何 int r = topocheck.TopoErrorCheck(geometry, out errorList, chekOpt, 0); // 拓扑检查整个简单要素类 //int l = topocheck.TopoErrorCheck(sfcls, out errorList, chekOpt, 0); if (r > 0) { MessageBox.Show( " 成功！ " ); } else { MessageBox.Show( " 失败！ " ); } } else { MessageBox.Show( " 打开失败！ " ); } sfcls.Close(); |

## TopoCheck类

- Kind: `class`
- API name: `TopoCheck`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Topo/1-TopoCheck%E7%B1%BB.htm
- Content checksum: `054b1c203446b6541ff54ddd00df7c8240c82c062438c5424aaa736bf2bc6386`

## TopoCheck 类

拓扑检查

构造函数： public TopoCheck();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static AnyEntity2Surface( GeoAnyEntity entity, ref GeoAnySurface surface ) | int 成功返回大于 0 ，失败返回 0 | AnyEntity 转换成 Surface | entity ：几何体对象 surface ：【输出】几何面对象 |
| CheckSameGeom( SFeatureCls sfcls, double tolerance, out Dictionary<long,List<long>> result ) | int 有重复模型返回 1 ，没有返回 0 。 | 重复模型检查函数 | sfcls ：重复模型检查对象 , 支持面或体。 tolerance ：容差 result ：【输出】重复模型对应关系，如 1 与 5 ， 7 相同。 |
| CloseGeometry3D( ref IGeometry3D geo ) | int 成功返回 1 ，失败返回 0 | 封闭面或体，计算面或体的轮廓，将轮廓处补上面。 | geo ：【输出】封闭处理的三维几何对象 |
| Dispose() | 无 | 销毁对象 | 无 |
| static GetSurfaceBound( GeoAnySurface surface, GeoLines lines, out byte bClosed ) 。 | int 成功返回 1 ，失败返回 0 | 计算面的轮廓 | surface ：输入面 lines ：输出轮廓线 bClosed ：【输出】 1 则面封闭 |
| static MergeSurface( List< GeoAnySurface > surfacelst, ref GeoAnySurface surface ) | int 成功返回大于 0 ，失败返回 0 | 多个面合并 | surfacelst ：几何面对象列表 surface ：【输出】几何面对象 |
| static MultiEntity2Surface( GeoMultiEntity multientity, ref GeoAnySurface surface ) | int 成功返回大于 0 ，失败返回 0 | MultiEntity 转换成 Surface | multientity ：几何多体对象 surface ：【输出】几何面对象 |
| static MultiSurface2Surface( GeoMultiSurface multisurface, ref GeoAnySurface surface ) | int 成功返回大于 0 ，失败返回 0 | MultiSurface 转换成 Surface | multisurface ：几何多面对象 surface ：【输出】几何面对象 |
| RepaireTop( SFeatureCls sfcls, TopoCheckOption chekOpt, double tolerance, out Dictionary< TopoErrorType ,int> result ) | int 成功返回 1 | 重载 . 拓扑修复函数 | sfcls ：拓扑修复对象 chekOpt ：检查开关 tolerance ：容差 result ：【输出】修复的拓扑错误类型及个数 |
| RepaireTop( SFeatureCls sfcls, List<long> objIDList, TopoCheckOption chekOpt, double tolerance, out Dictionary< TopoErrorType ,int> result ) | int 成功返回 1 | 重载 . 拓扑修复函数 | sfcls ：拓扑修复对象 objIDList ：修复的要素 ID 列表 chekOpt ：检查开关 tolerance ：容差 result ：【输出】修复的拓扑错误类型及个数 |
| ShowProgress( long oid, double dProgress, bool bCancel ) | 无 | 显示拓扑修复进度 | oid ：拓扑修复对象 oid dProgress ：该对象的修复进度 bCancel ：修复是否取消 |
| SwapSurEdge( ref GeoAnySurface anySur, Dot dot ) | int 成功返回 1 ，失败返回 0 | 交换曲面三角网边 | anySur ：【输出】三维面 dot ：点 |
| TopoErrorCheck( SFeatureCls sfcls, TopoCheckOption chekOpt, double tolerance, out List< TopoErrorInfo > errorList ) | int 成功返回 1 ，失败返回 0 | 重载 . 检查拓扑错误 | sfcls ：简单要素类对象 chekOpt ：检查开关 tolerance ：容差 errorList ：【输出】拓扑错误集合 |
| TopoErrorCheck( IGeometry3D geo, TopoCheckOption chekOpt, double tolerance, out List< TopoErrorInfo > errorList ) | int 成功返回 1 ，失败返回 0 | 重载 . 检查拓扑错误 | geo ：几何对象 chekOpt ：检查开关 tolerance ：容差 errorList ：【输出】拓扑错误集合 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event TopoCheck.ProHandler Progress | 拓扑检查的进度事件 | 无 |

## TopoErrorInfo类

- Kind: `class`
- API name: `TopoErrorInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Topo/1-TopoErrorInfo%E7%B1%BB.htm
- Content checksum: `1766f32eb54e6d1eb9f69f0faf04c81528993f14d4e2a33976f4716833dc7f72`

## TopoErrorInfo 类

拓扑错误信息结构

构造函数： public TopoErrorInfo();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| index | int | 出错的几何序号 |
| OID | long | 出错的 OID |
| pID | int | 出错的顶点序号 |
| segID | int[] | 出错的边序号 |
| subIndex | int | 体包含的面序号 |
| tID | int | 出错的三角形序号 |
| type | TopoErrorType | 错误类型 |

## TopoCheck.ProHandler委托

- Kind: `delegate`
- API name: `TopoCheck.ProHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Topo/3-TopoCheck.ProHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `21fe972014426ba84d03800660064bd6c295df78c21706abd3aa5def7748baf8`

## TopoCheck.ProHandler 委托

进度句柄，在 CLI 层进行要素类的 topo 检查或重建时用事件抛出进度信息，外面可以在事件中取消过程。

### 委托

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate TopoCheck.ProHandler( SFeatureCls sfcls, long oid, double progress, ref bool cancel, string msg ) | 无 | 进度句柄，在 CLI 层进行要素类的 topo 检查或重建时用事件抛出进度信息，外面可以在事件中取消过程。 | sfcls ：正在进行拓扑检查的要素类 oid ：正在进行检查的要素 ID ，约定 -1 表示检查结束 progress ：已完成拓扑检查的比重，区间为 0 到 1.0 cancel ：是否取消检查 msg ：扩展信息，暂时都为空。 |

## TopoErrorType枚举

- Kind: `enum`
- API name: `TopoErrorType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Topo/4-TopoErrorType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `f931d95d35e93280e73d60ef186b4f354260036fef010ddc86869aedef26b281`

## TopoErrorType 枚举

拓扑错误类型

### 成员

| 成员 | 说明 |
| --- | --- |
| DEGENERATE_TRI | 包含退化三角形 |
| DISCONTIGUOUS | 曲面拓扑不连通 ( 可按三角形单元的邻接关系离散成多个各自连通的子曲面 ) |
| MANIFOLD | 悬挂边 |
| MULTI_CONTOUR | 曲面包含多个轮廓 ( 有洞 ) |
| NOTWATERTIGHT | 体不封闭 |
| NULL_DOT | 包含冗余点 ( 未被任何三角形引用的点 ) |
| REPEAT_DOT | 包含重复点 |
| REPEAT_TRI | 包含重复三角形 |
| SELF_INTERSECT | 曲面自相交 |
| SPIN_DIFFER | 曲面三角形单元法向不一致 |
