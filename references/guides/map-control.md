# MapControl 与地图交互指南

## 入口判断

二维地图控件优先查 `MapGIS.GISControl.MapControl`。它负责地图视图、显示范围、刷新、工具、闪烁/高亮、比例尺、坐标转换和地图交互事件。

常用检索：

```bash
python3 scripts/search_api.py MapControl --kind class --show
python3 scripts/search_api.py GISBasTool --kind class --show
python3 scripts/search_api.py SketchTool --kind class --show
python3 scripts/search_api.py FocusDataType --kind enum --show
```

## 常见任务

- 当前地图：查 `MapControl.ActiveMap`，返回或设置 `MapGIS.GeoMap.Map`。
- 显示对象：查 `MapControl.Display`，再进入 `MapGIS.GeoMap.Display`。
- 显示范围：查 `MapControl.DispRect`、`MapControl.DispScale`、`JumpTo(...)`。
- 刷新策略：查 `MapControl.MapRefreshMode` 和 `ViewRefreshMode`。
- 工具状态：查 `ActiveTool`、`OldTool`、`IsWndToolOper`、`GISBasTool`。
- 坐标转换：查 `MapControl.Transformation`。
- 闪烁/高亮：查 `PushFocusData(...)`、`ClearFocusData(...)`、`PauseFlash()`、`HoldOnFlash()`、`EndFlash(...)`。

## 闪烁与高亮流程

1. 明确目标是几何对象还是图层 OID。
2. 用 `search_api.py MapControl --kind class --member PushFocusData --show` 查重载。
3. 如果目标来自图层，继续查 `MapLayer` 和要素类/记录集 API。
4. 如果目标是内存几何，继续查 `IGeometry`、`GeomInfo`、`GeoPoint`、`GeoArc`、`GeoPolygon` 等。
5. 清理时查 `ClearFocusData` 或 `EndFlash`，避免视图残留高亮状态。

## 地图内容与制图对象

地图、图层、布局、专题图、图例、装饰元素主要在 `MapGIS.GeoMap`：

```bash
python3 scripts/search_api.py Map --namespace MapGIS.GeoMap --kind class --show
python3 scripts/search_api.py MapLayer --namespace MapGIS.GeoMap --kind class --show
python3 scripts/search_api.py Document --namespace MapGIS.GeoMap --kind class --show
python3 scripts/search_api.py Theme --namespace MapGIS.GeoMap
```

## 注意事项

`MapControl` 的点、矩形、范围参数有设备坐标和地图坐标之分。回答或写代码时必须查对应方法的参数说明，尤其是 `JumpTo`、`CrossLocationData`、`PushFocusData`、`Offset` 等容易混淆坐标系的方法。
