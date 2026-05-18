# MapGIS.Analysis.Correction

- Assembly: `04-MapGIS.SpatialAnalysis`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.Analysis.Correction命名空间

- Kind: `namespace`
- API name: `MapGIS.Analysis.Correction`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.Correction/0-MapGIS.Analysis.Correction%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `93f5460dc68205827959689fd13fa09db2aca880c903f179554d9ce18087265d`

# MapGIS.Analysis.Correction 命名空间

几何校正组件，主要用于简单要素类和注记类进行校正。

| 类 | 说明 |
| --- | --- |
| CorrectCls | 校正类（主要校正的是简单要素类以及注记类） |
| Tic | 控制点类 |

| 枚举 | 说明 |
| --- | --- |
| CorrectWay | 校正方法 |

## CorrectCls类

- Kind: `class`
- API name: `CorrectCls`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.Correction/1-CorrectCls%E7%B1%BB.htm
- Content checksum: `52babe81a75f9c6f86e6dca5ce518a1b41011c3cd99292b7d725c9276b11a130`

## CorrectCls 类

校正类（主要校正的是简单要素类以及注记类）

构造函数： public CorrectCls(

string xMath,

string[] xVars,

string yMath,

string[] yVars,

string zMath,

string[] zVars

) ;

根据公式校正

| 参数 | 描述 |
| --- | --- |
| xMath | xMath: x 坐标的校正公式，变量由 {"x","y","z"} 组成，例如 "x = x + y + z" xVars: nullptr( 参数无效 ) |
| xVars | xVars ： x 值 |
| yMath | yMath: y 坐标的校正公式，变量由 {"x","y","z"} 组成，例如 "y = x + y + z" |
| yVars | yVars ： y 值 |
| zMath | zMath: z 坐标的校正公式，变量由 {"x","y","z"} 组成（若校正二维坐标，该变量为 nullptr ），例如 "z = x + y + z" |
| zVars | zVars ： z 值 |

构造函数： public CorrectCls(Tic[] tics); 根据 Tic 点分块校正

| 参数 | 描述 |
| --- | --- |
| tics | Tic 点列表 |

构造函数： public CorrectCls(Tic[] tics,CorrectWay way); 根据 Tic 点校正

| 参数 | 描述 |
| --- | --- |
| tics | Tic 点数组 |
| way | 校正方法 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CorrectAnnotationCls( AnnotationCls aclsSource, AnnotationCls aclsDest ) | bool 成功返回 true ，失败返回 false | 重载 . 校正注记类 | aclsSource ：源注记类 aclsDest ：结果注记类 |
| CorrectAnnotationCls( AnnotationCls acls ) | bool 成功返回 true ，失败返回 false | 重载 . 校正注记类 | acls ：注记类 |
| CorrectGeometry( IGeometry geom ) | bool 成功返回 true ，失败返回 false | 校正几何 | geom ：几何图元 |
| CorrectPnt2D( Dot pnt ) | bool 成功返回 true ，失败返回 false | 校正二维点 | pnt ：二维点对象 |
| CorrectPnt3D( Dot3D pnt ) | bool 成功返回 true ，失败返回 false | 校正三维点 | pnt ：三维点对象 |
| CorrectSFeatureCls ( SFeatureCls sfclsSource, SFeatureCls sfclsDest ) | bool 成功返回 true ，失败返回 false | 重载 . 校正简单要素类 | sfclsSource ：源简单要素类 sfclsDest ：结果简单要素类 |
| CorrectSFeatureCls( SFeatureCls sfcls ) | bool 成功返回 true ，失败返回 false | 重载 . 校正简单要素类 | sfcls ：待校正的简单要素类 |
| Dispose() | 无 | 销毁对象 | 无 |
| static GetPracticeCtrlPntFrmSFCls( SFeatureCls sfcls, out Tic [] tics ) | int 成功返回大于 0 ，失败返回小于等于 0 | 自动获取实际控制点 | sfcls ：简单要素类 tics ：【输出】实际控制点数组 |
| static GetTheoryPntCtrlPntFrmSFCls( double matchScope, Tic [] tics, SFeatureCls sfcls, int matchType, int[] index, out int[] updateIndexes ) | int 成功返回大于 0 ，失败返回小于等于 0 | 重载 . 自动获取理论控制点 注意 :matchType==1 表示先定位后匹配 , 此时 index 才有意义 ,index 为匹配的 4 个点在 tics 中的序号 | matchScope ：自动采集搜索范围 ( 逻辑值 ) tics ：控制点 sfcls ：待采集的类 matchType ： 0 表示直接匹配 1 表示先定位后匹配 index ： matchType==1 时 index 才有意义 ,index 为匹配的 4 个点在 tics 中的序号 updateIndexes ：采集到的理论控制点 |
| GetTheoryPntCtrlPntFrmSFCls( Tic [] tics, SFeatureCls sfcls, int matchType, int[] index, out int[] updateIndexes ) | int 成功返回大于 0 ，失败返回小于等于 0 | 重载 . 自动获取理论控制点 ( 自动采集搜索范围为 5) 注意 :matchType==1 表示先定位后匹配 , 此时 index 才有意义 ,index 为匹配的 4 个点在 tics 中的序号 | tics ：控制点 sfcls ：待采集的类 matchType ： 0 表示直接匹配 1 表示先定位后匹配 index ： matchType==1 时 index 才有意义 ,index 为匹配的 4 个点在 tics 中的序号 updateIndexes ：采集到的理论控制点 |

### 示例

#### CorrectSFeatureCls(SFeatureCls,SFeatureCls) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Analysis.Correction; // 初始化校正点 Tic[] tics = new Tic[4]; Tic tic0 = new Tic(); // 实际点 tic0.PracticeDot = new Dot(63, 54.4); // 理论点 tic0.TheoryDot = new Dot(60.4, 51.2); tics[0] = tic0; Tic tic1 = new Tic(); // 实际点 tic1.PracticeDot = new Dot(63, 14.1); // 理论点 tic1.TheoryDot = new Dot(60.4, 12.8); tics[1] = tic1; Tic tic2 = new Tic(); // 实际点 tic2.PracticeDot = new Dot(15.42, 14.085); // 理论点 tic2.TheoryDot = new Dot(15.1, 12.8); tics[2] = tic2; Tic tic3 = new Tic(); // 实际点 tic3.PracticeDot = new Dot(15.22, 54.16); // 理论点 tic3.TheoryDot = new Dot(15.1, 51.2); tics[3] = tic3; // 分块校正 CorrectCls correctCls = new CorrectCls(tics, CorrectWay.BLOCK); // 打开待校正数据 SFeatureCls sfcls = new SFeatureCls(); if (sfcls.Open( @"gdbp://MapGisLocal/sample/ds/ 矢量校正 /sfcls/ 建筑物 " )) { // 创建结果数据 SFeatureCls deSfcls = new SFeatureCls(); string path = @"gdbp://MapGisLocal/sample/ds/ 矢量校正 /sfcls/ 建筑物校正 " ; if (deSfcls.Create(path, MapGIS.GeoObjects.GeomType.Reg) >= 0) { if (correctCls.CorrectSFeatureCls(sfcls, deSfcls)) MessageBox.Show( " 校正成功 " ); else MessageBox.Show( " 校正失败 " ); } else MessageBox.Show( " 未能成功创建数据 " ); deSfcls.Close(); } else MessageBox.Show( " 未能正常打开待校正数据 " ); sfcls.Close(); |  |

## Tic类

- Kind: `class`
- API name: `Tic`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.Correction/1-Tic%E7%B1%BB.htm
- Content checksum: `4bcd6a0b3004bf9e09edc8612660041264f5d807f52974af1e2ff4d29a38506c`

## Tic 类

控制点类

构造函数： public Tic();

构造函数： public Tic(Tic tic);

| 参数 | 描述 |
| --- | --- |
| tic | 控制点类对象 |

构造函数： public Tic(Dot theoryDot,Dot practiceDot);

| 参数 | 描述 |
| --- | --- |
| theoryDot | 理论点 |
| practiceDot | 实际点 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| PracticeDot | Dot | 可读写，实际点 |
| TheoryDot | Dot | 可读写，理论点 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | Tic 成功返回 Tic 对象，失败返回空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| ToString() | string 返回字符串 | 转为字符串 | 无 |

## CorrectWay枚举

- Kind: `enum`
- API name: `CorrectWay`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/04-MapGIS.SpatialAnalysis/MapGIS.Analysis.Correction/4-CorrectWay%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `1b9165fbe2b07f712bf1b9353a8b6ba7d43a259175e13945cc2f8be605456d5b`

## CorrectWay 枚举

校正方法

### 成员

| 成员 | 说明 |
| --- | --- |
| BLOCK | 分块校正 |
| DOUBLE_QUANTIC3 | 双三次多项式 |
| LINE | 双线性多项式 |
| QUANTIC2 | 二次多项式 |
| QUANTIC3 | 三次多项式 |
