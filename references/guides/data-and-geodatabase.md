# GeoDataBase 与空间数据指南

## 入口判断

数据源、数据库、要素类、记录集、查询、空间参考、栅格数据集和网络类优先查 `MapGIS.GeoDataBase` 及其子命名空间。

常用检索：

```bash
python3 scripts/search_api.py DataBase --namespace MapGIS.GeoDataBase --kind class --show
python3 scripts/search_api.py DataStore --namespace MapGIS.GeoDataBase --kind class --show
python3 scripts/search_api.py SFeatureCls --namespace MapGIS.GeoDataBase --kind class --show
python3 scripts/search_api.py RecordSet --namespace MapGIS.GeoDataBase --kind class --show
python3 scripts/search_api.py QueryDef --namespace MapGIS.GeoDataBase --kind class --show
```

## 核心对象分层

- 数据源连接和数据库：`Server`、`DataStore`、`DataBase`、`DBInfo`、`SvcInfo`。
- 类信息和数据集描述：`SFClsInfo`、`OClsInfo`、`AClsInfo`、`FDsInfo`、`IXClsInfo`。
- 简单要素类：`SFeatureCls`，通常和 `RecordSet`、`QueryDef`、`Fields`、`Record` 联动。
- 关系、拓扑、网络：`RelationCls`、`TopoRule`、`NetCls`、`NetAnalyse`。
- 空间参考管理：`SpatialRefMng`，坐标系对象还要查 `MapGIS.GeoObjects.SpatialRef`。

## 查询与记录处理

查要素记录时不要只找字段名；先确认数据容器和查询对象：

1. 查 `SFeatureCls` 了解要素类打开、查询、更新能力。
2. 查 `QueryDef` 了解查询条件、字段和空间约束。
3. 查 `RecordSet` 了解结果遍历、记录读取和释放方式。
4. 查 `MapGIS.GeoObjects.Att.Fields`、`Field`、`Record` 处理属性结构和值。
5. 需要几何时查 `MapGIS.GeoObjects.Geometry` 下的 `IGeometry` 和具体几何类型。

## 栅格和镶嵌数据

- 普通栅格：查 `MapGIS.GeoDataBase.GeoRaster`，重点对象包括 `RasterDataSet`、`RasterCatalog`、`RasterStatistics`。
- 镶嵌数据集：查 `MapGIS.GeoDataBase.GeoMosaicRaster`，重点对象包括 `MosaicDataSet`、`MosaicRaster`、`MDRasterBuilder`。
- 缓存：查 `MapGIS.GeoDataBase.Cache`，重点对象包括 `RasterCache`、`RasterLODInfo`、`LevelInfo`。

## 转换与配置

- 数据转换查 `MapGIS.GeoDataBase.Convert`，如 `DataConvert`、`ConvertFieldInfo`、`MPDNativeInterface`。
- 环境和服务配置查 `MapGIS.GeoDataBase.Config`，如 `EnvConfig`、`GisEnv`、`SvcConfig`。

## 回答要求

涉及打开数据、查询记录、更新要素时，必须从离线 API 中确认返回值、失败返回约定和参数类型。MapGIS API 中有些方法用 `out` 参数表达结果，不能按普通 .NET 集合接口臆造。
