# 几何、空间分析、栅格分析与三维指南

## 几何对象入口

几何类型优先查 `MapGIS.GeoObjects.Geometry` 和 `MapGIS.GeoObjects.Geometry3D`。

常用检索：

```bash
python3 scripts/search_api.py IGeometry --namespace MapGIS.GeoObjects.Geometry --kind interface --show
python3 scripts/search_api.py GeoPoint --kind class --show
python3 scripts/search_api.py GeoArc --kind class --show
python3 scripts/search_api.py GeoPolygon --kind class --show
python3 scripts/search_api.py GeometryType --kind enum --show
```

常见二维几何：`GeoPoint`、`GeoPoints`、`GeoArc`、`GeoLines`、`GeoPolygon`、`GeoPolygons`、`GeoRect`、`GeoEllipse`、`GeoSpline`、`GeoAnno`。常见三维几何：`GeoAnyEntity`、`GeoAnySurface`、`GeoMultiEntity`、`GeoMultiSurface`、`Rect3D`。

## 几何信息和显示参数

几何对象只表达形状；符号和显示信息在 `MapGIS.GeoObjects.Info`：

- 点信息：`PntInfo`、`PntInfo3D`、`PntInfoFlag`。
- 线信息：`LinInfo`、`LinInfo3D`、`LinInfoFlag`。
- 区信息：`RegInfo`、`RegInfoFlag`。
- 注记信息：`TextAnnInfo`、`ArcAnnInfo`、`CircleAnnInfo`、`ImageAnnInfo`、`HTMLAnnInfo`。
- 通用接口：`GeomInfo`、`AnnInfo`、`IGeomInfoFlag`。

## 空间参考

坐标系、投影、椭球转换优先查 `MapGIS.GeoObjects.SpatialRef`：

```bash
python3 scripts/search_api.py SRefData --kind class --show
python3 scripts/search_api.py ElpTransformation --kind class --show
python3 scripts/search_api.py TransParams --kind class --show
python3 scripts/search_api.py SRefPrjType --kind enum --show
```

涉及距离、长度、投影转换时，必须确认方法参数是否要求 `SRefData`、转换参数或椭球参数。

## 空间分析与栅格分析

- 空间分析入口：`MapGIS.SpatialAnalysis`，包含叠加、裁剪、缓冲、拓扑处理等分析相关类型。
- 栅格分析入口：`MapGIS.RasAnalysis`，包含栅格运算、插值、地形因子、栅格处理等类型。
- 三维分析入口：`MapGIS.G3DAnalysis`，包含可视域、剖切、路径飞行、拓扑检查、三维数学等类型。

先按任务关键词查命名空间，再打开具体类：

```bash
python3 scripts/search_api.py Buffer --assembly 04-MapGIS.SpatialAnalysis
python3 scripts/search_api.py Terrain --assembly 05-MapGIS.RasAnalysis
python3 scripts/search_api.py ViewShed --assembly 06-MapGIS.G3DAnalysis
python3 scripts/search_api.py PathFly --assembly 06-MapGIS.G3DAnalysis
```

## 三维场景控件

三维视图控件在 `MapGIS.Scene3D`，不要和二维 `MapControl` 混用：

```bash
python3 scripts/search_api.py SceneControl --kind class --show
python3 scripts/search_api.py PickTool --kind class --show
python3 scripts/search_api.py SelectTool --kind class --show
python3 scripts/search_api.py Graphics3D --kind class --show
```

三维任务通常按“场景控件 -> 图层/渲染节点 -> 工具/事件 -> 分析参数”的顺序查 API。
