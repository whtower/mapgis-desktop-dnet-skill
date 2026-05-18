# MapGIS.GeoObjects

- Assembly: `01-MapGIS.GeoObjects`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoObjects命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoObjects`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects/0-MapGIS.GeoObjects%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `aa1953e1313bf6f040746a57986f8237427d6db5815bf4745588a0adc920e09f`

# MapGIS.GeoObjects 命名空间

几何类型枚举信息，主要定义了几何注记类型、几何对象类型等枚举。

| 枚举 | 说明 |
| --- | --- |
| AnnType | 注记类型枚举，如文本注记类型、图像注记类型、 HTML 版面注记类型等表示注记类型对应的枚举值。主要用于添加注记时使用。 |
| DistanceType | 距离类型枚举，包含中心点、最远点、最近点枚举类型，主要用于距离计算时标识具体的计算方式。 |
| GeometryDimension | 几何对象维数，包含二维、三维等枚举类型。 |
| GeometryType | 几何对象类型，包括注记、弧、点、线、面、体等对象的枚举类型，用于创建对应的几何对象。 |
| GeomType | 几何类类型，包括点、线、注记、体、区、面等类枚举类型，用于创建对应的类对象。 |

## AnnType枚举

- Kind: `enum`
- API name: `AnnType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects/4-AnnType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `8d03c55cf459dff7472c24698d5857498e790badf76aa0d18d69c4c3089a87e5`

## AnnType 枚举

注记类型枚举，如文本注记类型、图像注记类型、 HTML 版面注记类型等表示注记类型对应的枚举值。主要用于添加注记时使用。

### 成员

| 成员 | 说明 |
| --- | --- |
| Arc | 弧形注记 |
| Att | 属性注记 |
| CirCle | 圆形注记 |
| Dim | 维注记 |
| HTML | html 版面注记 |
| Image | 图像注记 |
| Text | 文本标注 |
| Unknown | 未知类型 |

## DistanceType枚举

- Kind: `enum`
- API name: `DistanceType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects/4-DistanceType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `736a8e47ba3423686fd001d0bf335b7f31ed3ad9da8d18188a3dacafb77cbf92`

## DistanceType 枚举

距离类型枚举，包含中心点、最远点、最近点枚举类型，主要用于距离计算时标识具体的计算方式。

### 成员

| 成员 | 说明 |
| --- | --- |
| Center | 几何中心点 |
| Max | 最远点 |
| Min | 最近点 |

## GeometryDimension枚举

- Kind: `enum`
- API name: `GeometryDimension`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects/4-GeometryDimension%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `ecb2a44021936f1095105a26db1bf141de90487ecd172ec92909b95f452afb0e`

## GeometryDimension 枚举

几何对象维数，包含二维、三维等枚举类型。

### 成员

| 成员 | 说明 |
| --- | --- |
| Dim2 | 二维 |
| Dim3 | 三维 |
| NoDim | 未知 |

## GeometryType枚举

- Kind: `enum`
- API name: `GeometryType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects/4-GeometryType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `8f30cbab5ed64326e08007f4803151c4780e448c929ef19dab69a1701eefd462`

## GeometryType 枚举

几何对象类型，包括注记、弧、点、线、面、体等对象的枚举类型，用于创建对应的几何对象。

### 成员

| 成员 | 说明 |
| --- | --- |
| Anno | 注记 |
| Anyentity | 单体类型 (3D) |
| Anysurface | 单面类型 (3D) |
| Arc | 弧 |
| Arc3 | 三点弧 |
| Bezier | Bezier 曲线 |
| Cir | 圆 |
| Cir3 | 三点圆 |
| Ellipse | 椭圆 |
| Geometrys | 多几何 |
| Lines | 多线 |
| Multientity | 多体类型 (3D) |
| Multisurface | 多面类型 (3D) |
| Point | 单点 |
| Points | 多点 |
| Polygon | 多边形 |
| Polygons | 多多边形 |
| Rect | 矩形 ( 对角点＋角度 ) |
| Rect1 | 矩形 1( 左下＋长宽＋角度 ) |
| Spline | 样条曲线 |
| Unknown | 未知类型 |
| VarLine | 折线 |

## GeomType枚举

- Kind: `enum`
- API name: `GeomType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects/4-GeomType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `2556a78e7e33b26f2c573f8f14eb54e2b6c931fed4b890379bc5a4351f083735`

## GeomType 枚举

几何类类型，包括点、线、注记、体、区、面等类枚举类型，用于创建对应的类对象

### 成员

| 成员 | 说明 |
| --- | --- |
| Ann | 注记 |
| Entity | 体类型 (3D) |
| Lin | 线 |
| Pnt | 点 |
| Reg | 区 |
| Surface | 面类型 (3D) |
| Unknown | 未知类型 |
