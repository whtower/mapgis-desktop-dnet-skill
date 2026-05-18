# MapGIS.GeoMap.VectorTile

- Assembly: `03-MapGIS.GeoMap`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoMap.VectorTile命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoMap.VectorTile`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.VectorTile/0-MapGIS.GeoMap.VectorTile%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `9e7b1dea0618b49861d6a5e397c824e04b63f04942d9a32a51ca8e6563f6fdcf`

# MapGIS.GeoMap.VectorTile 命名空间

矢量瓦片组件，提供矢量瓦片相关功能。

| 类 | 说明 |
| --- | --- |
| FilterData | 矢量瓦片过滤化简信息，用来传入过滤化简参数 |
| FixData | 矢量瓦片修正信息，针对异常形态与密集形态的特殊处理方式 |
| LayerData | 矢量瓦片图层信息 |
| MetaData | 矢量切片元数据信息 |
| VectorTileWraper | 矢量瓦片裁剪类 |
| ViewData | 矢量瓦片视图参数配置，用来兼容浏览器，压缩规则，缓冲范围 |

| 枚举 | 说明 |
| --- | --- |
| VectorTileFormat | 矢量切片编码方式 |
| VectorTileHdf | 中间数据存储介质 |
| VectorTileOutput | 矢量切片输出格式 |
| VectorTileProjection | 矢量切片投影方式 |

## FilterData类

- Kind: `class`
- API name: `FilterData`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.VectorTile/1-FilterData%E7%B1%BB.htm
- Content checksum: `dda0a6a109a6ea55598cd0b69a1af34b6f6952acf988a14e4dbb545da22d6fa0`

## FilterData 类

矢量瓦片过滤化简信息，用来传入过滤化简参数

构造函数： public FilterData();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| LinDp | double | 可读写，作用于图元形态，线抽稀阈值，数值越大线的形变越大，数值越小线的形变越小 |
| LinDropRate | double | 可读写，作用于单张瓦片体积，线抽稀阈值权重值，该数值决定了过滤值与抽稀值的权重， 数值越大，过滤值与抽稀值也会对应增加，用于压缩瓦片体积 |
| LinLengthFilter | double | 可读写，线长度过滤参数，过滤长度小于该数据的图元，不写入到矢量瓦片中 |
| PntFilter | double | 可读写，点过滤数量，该参数控制一张瓦片内的最多显示点数量 |
| RegAreaFilter | double | 可读写，区面积过滤参数，过滤面积小于该数据的图元，不写入到矢量瓦片中 |
| RegDp | double | 可读写，作用于图元形态，区抽稀阈值，数值越大区的形变越大，数值越小区的形变越小 |
| RegDropRate | double | 可读写，作用于单张瓦片体积，区抽稀阈值权重值，该数值决定了过滤值与抽稀值的权重， 数值越大，过滤值与抽稀值也会对应增加，用于压缩瓦片体积 |
| RegLengthFilter | double | 可读写，区周长过滤参数，过滤周长小于该数据的图元，不写入到矢量瓦片中 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## FixData类

- Kind: `class`
- API name: `FixData`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.VectorTile/1-FixData%E7%B1%BB.htm
- Content checksum: `4a6eaeaf146dcbace70dee6bc0e30d2e466494f975674f024067997b6e007258`

## FixData 类

矢量瓦片修正信息，针对异常形态与密集形态的特殊处理方式

构造函数： public FixData();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| MaxLinePointCount | int | 可读写，单线的最大保留点数，只有外包矩形小于瓦片范围的 1/16 才生效 |
| MaxPointPointCount | int | 可读写，单点的最大保留点数，只有外包矩形小于瓦片范围的 1/16 才生效 |
| MaxPolygonPointCount | int | 可读写，单区的最大保留点数，只有外包矩形小于瓦片范围的 1/16 才生效 |
| MinInnerHoleLevel | int | 可读写，前 n 级自动忽视带洞区内圈 |
| MinTileBlock | double | 可读写，前 n 级碎小多边形的显示比例，默认 1/16 ，针对大数据应用前 MinTileLevel 级高密集形态 |
| MinTileLevel | int | 可读写，前 n 级碎小多边形别没有必要非得考虑多边形的轮廓，用个三角形代替都可以，密集在一起就是个点 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## LayerData类

- Kind: `class`
- API name: `LayerData`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.VectorTile/1-LayerData%E7%B1%BB.htm
- Content checksum: `955e106ef41aba0a9dd5c7ae553917f44f633ac33e811f22739b0ab77ef2140a`

## LayerData 类

矢量瓦片图层信息

构造函数： public LayerData();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DefaultFields | string | 可读写，全局默认保留字段，用 ; 号分割 " 编码 ; 地类编码 ; 地类名称 " |
| LayerFields | string[] | 可读写，多个图层的保留的字段，用 ; 号分割 |
| LayerNames | string[] | 可读写，多个图层的名字 |
| LayerTypes | string[] | 可读写，多个图层的类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## MetaData类

- Kind: `class`
- API name: `MetaData`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.VectorTile/1-MetaData%E7%B1%BB.htm
- Content checksum: `6dfeba82385079a925fa32e793d0971733fdf1e9750255646944948ecb9ba100`

## MetaData 类

矢量切片元数据信息

构造函数： public MetaData();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DataOutputPath | string | 可读写，文档各级别配置信息输出路径 |
| FilterInfo | FilterData | 可读写，过滤化简参数 |
| FixInfo | FixData | 可读写，修正参数 |
| IndexClipPath | string | 可读写，智能索引 url ，智能索引只能在 mapbox 上生效 ,leaflet,openlayers 都无效 |
| LayerInfo | LayerData | 可读写，图层信息 |
| MapName | string | 可读写，地图文档的名字 |
| MapxOutPutPath | string | 可读写，文档 json 输出路径 |
| MaxLevel | int | 可读写，裁剪最大级别 |
| MinLevel | int | 可读写，裁剪最小级别 |
| OutputFilePath | string | 可读写，输出文件路径 |
| OutputMongoPath | string | 可读写，输出 mongodb 的路径 |
| OutputTdfPath | string | 可读写，输出 tdf 路径 |
| OutputType | VectorTileOutput | 可读写，输出文件类型 |
| ProjType | VectorTileProjection | 可读写，投影类型 |
| TempType | VectorTileHdf | 可读写，中间数据生成类型 |
| ThreadCount | int | 可读写，线程数量 |
| TileFormat | VectorTileFormat | 可读写，编码方式 |
| TilePointMax | int | 可读写，默认每张瓦片的最大点数量 |
| TileRect | Rect | 可读写，整个地图文档的空间范围 |
| TilesClipPath | string | 可读写，全图索引 url |
| ViewInfo | ViewData | 可读写，可视域参数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## VectorTileWraper类

- Kind: `class`
- API name: `VectorTileWraper`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.VectorTile/1-VectorTileWraper%E7%B1%BB.htm
- Content checksum: `02226e97ee2304d96acdb7f8d35b4afca12750d0533c5442d1edefce8dcbebbd`

## VectorTileWraper 类

矢量瓦片裁剪类

构造函数： public VectorTileWraper();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ProcessCallback | LogEventReceiver2 | 可读写，进度回调 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CacheTile( Map map, MetaData metadata ) | int 成功返回大于 0 ，失败返回小于等于 0 | 缓存瓦片 | map ：地图对象 metadata ：元数据 |
| CacheTileByRange( Map map, MetaData metadata, Rect range ) | int 成功返回大于 0 ，失败返回小于等于 0 | 按范围缓存瓦片 | map ：地图对象 metadata ：元数据 range ：范围 |
| CacheTileIndex( Map map, MetaData metadata ) | int 成功返回大于 0 ，失败返回小于等于 0 | 瓦片缓存索引 | map ：地图对象 metadata ：元数据 |
| Cancel() | 无 | 取消 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| JsonToMetadata( string jsonPath, out MetaData metadata ) | int 成功返回大于 0 ，失败返回小于等于 0 | 将 Json 文件导入为元数据 | jsonPath ： json 文件路径 metadata ：【输出】元数据 |
| MetadataToJson( MetaData metadata, string jsonPath ) | int 成功返回大于 0 ，失败返回小于等于 0 | 将元数据导出为 Json 文件 | metadata ：元数据 jsonPath ： json 文件路径 |

## ViewData类

- Kind: `class`
- API name: `ViewData`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.VectorTile/1-ViewData%E7%B1%BB.htm
- Content checksum: `88dadef13d3d978bf996b6ce8ffe4c4054bb9b0649b8efc0bafd396e86a52126`

## ViewData 类

矢量瓦片视图参数配置，用来兼容浏览器，压缩规则，缓冲范围

构造函数： public ViewData();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| IsAllField | bool | 可读写，是否全属性字段转换， true 表示转换全部属性字段， false 表示只转换必须得类型字段：点、线、区等 |
| IsCompress | bool | 可读写，是否压缩传输，如果启用该项，则矢量瓦片属性字段的大小会大大压缩，但是无法再 ie6 等老浏览器上使用 |
| IsFlat | bool | 可读写，智能裁图模式 / 全裁图模式 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## VectorTileFormat枚举

- Kind: `enum`
- API name: `VectorTileFormat`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.VectorTile/4-VectorTileFormat%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `f1fa207294108dc3455044d90533176d42a96a03f5a659cf6e1cd74783755699`

## VectorTileFormat 枚举

矢量切片编码方式

### 成员

| 成员 | 说明 |
| --- | --- |
| Geojson | Geojson |
| XProtoBuf | XProtoBuf |

## VectorTileHdf枚举

- Kind: `enum`
- API name: `VectorTileHdf`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.VectorTile/4-VectorTileHdf%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `986afb6f0bc5e8182fd83f192c5a27f1eccd2923eb12157ed835b5e96685f17b`

## VectorTileHdf 枚举

中间数据存储介质

### 成员

| 成员 | 说明 |
| --- | --- |
| Memery | 内存 |
| TempHdf | 临时数据库 |

## VectorTileOutput枚举

- Kind: `enum`
- API name: `VectorTileOutput`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.VectorTile/4-VectorTileOutput%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `efca09c1e6b76abbb3ca9171703e877ed8d9af0d87b8de6d4560946fb3722445`

## VectorTileOutput 枚举

矢量切片输出格式

### 成员

| 成员 | 说明 |
| --- | --- |
| FileBase | 文件目录 |
| MongoDb | MongoDb |
| MUT | MUT |
| Tdf | TDF |

## VectorTileProjection枚举

- Kind: `enum`
- API name: `VectorTileProjection`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.VectorTile/4-VectorTileProjection%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `a328c13aedfd080c14319c56e9f80de5fd8347cd231aff07aa9176e7d0f09638`

## VectorTileProjection 枚举

矢量切片投影方式

### 成员

| 成员 | 说明 |
| --- | --- |
| Custom | 自定义参考系 |
| LonLat | 经纬度 |
| WebMkt | Web 墨卡托 |
