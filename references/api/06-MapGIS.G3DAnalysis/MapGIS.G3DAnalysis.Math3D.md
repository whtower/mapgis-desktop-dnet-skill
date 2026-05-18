# MapGIS.G3DAnalysis.Math3D

- Assembly: `06-MapGIS.G3DAnalysis`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.G3DAnalysis.Math3D命名空间

- Kind: `namespace`
- API name: `MapGIS.G3DAnalysis.Math3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Math3D/0-MapGIS.G3DAnalysis.Math3D%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `762e913a88459dc058b7e69c3b61f1dca222d36fa04fd6bffb7f9a7b683e91ad`

# MapGIS.G3DAnalysis.Math3D 命名空间

构建任意切割面

| 类 | 说明 |
| --- | --- |
| PosionCheck | 位置检查 |

## PosionCheck类

- Kind: `class`
- API name: `PosionCheck`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Math3D/1-PosionCheck%E7%B1%BB.htm
- Content checksum: `1d151173906ab18ad42a4bc76f633802f1056820e5277248b651e8da3486aae6`

## PosionCheck 类

位置检查

构造函数： public PosionCheck();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static CalcPlane( double a, double b, Rect3D rc, out Dots3D dots ) | bool 成功 / 失败 true/false | 构建一个任意的切割面 | a ：法向量角度 : 阿尔法 b ：法向量角度 : 贝塔 rc ：外包盒 dots ：【输出】切割面点集 |
| static CalSampDotPlane( Dots3D sampDots, out List<double> plane ) | int 成功返回 1 ，失败返回 0 | 计算离散点的平面方程 | sampDots ：离散点数据 plane ：【输出】平面方程， abcd ， 4 个值 |
| static CalSurNormal( GeoAnySurface geoSur, out Dot3D surDir ) | int 计算失败返回 0; 曲面为非平面，返回 1; 曲面为平面，返回 2 | 计算曲面的法向量 | geoSur ：曲面 surDir ：【输出】法向量，曲面为非平面时，值为（ 0 ， 0 ， 1 ） ; 曲面为平面时，值为平面的法向 |
| Dispose() | 无 | 销毁对象 | 无 |
| static ExtendFoldLinToBoxF( Rect3D box, ref Dots3D dots ) | bool 成功 / 失败 true/false | 延长线到外包盒 | box ：外包盒范围 dots ：【输出】延长线点集 |
| static HitBoundingBox( Rect3D box, Dot3D origin, Dot3D dir, out Dot3D cross ) | bool 成功 / 失败 true/false | 射线与外包盒求交 | box ：外包盒范围 origin ：起点 dir ：射线方向 cross ：交点 |
