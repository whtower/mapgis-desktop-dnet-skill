# MapGIS.GeoMap.Cache

- Assembly: `03-MapGIS.GeoMap`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoMap.Cache命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoMap.Cache`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.Cache/0-MapGIS.GeoMap.Cache%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `d34693d764b442d405a279d9388c79ec14e8a6b5b4376ed9b3ba8d028388235f`

# MapGIS.GeoMap.Cache 命名空间

地图缓存组件，提供地图缓存的相关功能。

| 类 | 说明 |
| --- | --- |
| M3DModelCache | 三维数据缓存类 |
| MapTileCache | 地图瓦片缓存类 |
| TileCacheInfo | 地图瓦片缓存头信息 |
| TileLevelInfo | 瓦片级数结构定义 |

| 枚举 | 说明 |
| --- | --- |
| CacheStorageType | 缓存存储类型 |

## M3DModelCache类

- Kind: `class`
- API name: `M3DModelCache`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.Cache/1-M3DModelCache%E7%B1%BB.htm
- Content checksum: `5c48239b1012f94cb90f6f6a20d1a9905406a7fff7987a886d11ed7a605b701f`

## M3DModelCache 类

三维数据缓存类

构造函数： public M3DModelCache();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Close() | int 0 失败 1 成功 | 关闭模型缓存 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetData( string strKey ) | byte[] 成功返回模型缓存数据 | 获取模型缓存数据 | strKey: 键值 |
| Open( string strCachePath ) | int 成功返回 1 ，失败返回 0 | 根据缓存路径和标记打开缓存 | strCachePath: 缓存路径 |

## MapTileCache类

- Kind: `class`
- API name: `MapTileCache`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.Cache/1-MapTileCache%E7%B1%BB.htm
- Content checksum: `f4bf5f4096ce0ff8a16ee890b4d895ffd3e1ba979880a5844dbd0236ca628422`

## MapTileCache 类

地图瓦片缓存类

构造函数： public MapTileCache();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Close() | int 成功返回大于 0 ，失败返回小于等于 0 | 关闭地图瓦片缓存 | 无 |
| Create( string pszCachePath, TileCacheInfo ptCacheInfo ) | int 成功返回大于 0 ，失败返回小于等于 0 | 缓存的存储路径。 对于 TDF 是 TDF 文件的绝对路径 ; 对于 mongoDB 存储需要传入 "mongodb://ip: 端口 ;dbName;collectionName" ， db 必须存在 , 例如 "mongodb://192.168.81.83:30000; cache1108; TileCache1108". | pszCachePath: 缓存存储路径 ptCacheInfo: 缓存元数据 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetCacheInfo( out TileCacheInfo tileCacheInfo ) | int 成功返回大于 0 ，失败返回小于等于 0 | 获取缓存元数据 | tileCacheInfo: 【输出】返出的缓存元数据 |
| GetCacheInfo( out ImageInfo tileCacheInfo ) | int 成功返回大于 0 ，失败返回小于等于 0 | 获取缓存元数据 | tileCacheInfo: 【输出】返出的缓存元数据 |
| GetData( int lLevel, int lRow, int lCol ) | byte[] 成功返回瓦片图像字节流 | 根据行列号获取瓦片图像 | lLevel: 对函数进行描述说明 lRow: 对函数进行描述说明 lCol: 对函数进行描述说明 |
| GetImgs( Rect dataRC, int lLevel, out int beginRow, out int beginCol, out int endRow, out int endCol ) | int 成功返回大于 0 ，失败返回小于等于 0 | 根据数据的逻辑范围取级数为 lLevel 的数据所覆盖的行列值 | dataRC: 逻辑范围 lLevel: 级数 beginRow: 【输出】起始行号 beginCol: 【输出】起始列号 endRow: 【输出】终止行号 endCol: 【输出】终止列号 |
| GetMetersPerUnit( out double metersPerUnit ) | int 成功返回大于 0 ，失败返回小于等于 0 | 获取米每单位的值 | metersPerUnit ：【输出】米每单位的值 |
| GetSRS( out SRefData srs ) | int 成功返回大于 0 ，失败返回等于 0 ，返回值为 -1 表示新瓦片 (TDF 格式 ) 文件中没有设置 SRS 信息 | 获取新瓦片 (TDF 格式 ) 文件中的 SRS 信息 | srs ：【输出】新瓦片 (TDF 格式 ) 文件中的 SRS 信息 |
| GetStorageType() | CacheStorageType 成功返回缓存存储类型对象 | 获取缓存存储类型 | 无 |
| GetVersion() | TileHDFVersion 成功返回瓦片版本 | 获得瓦片版本 | 无 |
| IsTileCacheFinish() | bool 成功返回 true ，失败返回 false | 判断上次瓦片裁图是否结束 | 无 |
| Open( string pszCachePath, int flag ) | int 成功返回大于 0 ，失败返回小于等于 0 | 根据缓存路径和标记打开缓存 | szCachePath: 地图瓦片缓存路径。 对于 TDF 是 TDF 文件的绝对路径 ; 对于 mongoDB 存储需要传入 "mongodb://ip: 端口 ;dbName;collectionName" ， db 必须存在 , 例如 "mongodb://192.168.81.83:30000; cache1108; TileCache1108". flag: 打开文件标记 : 0 是读写， 1 是只读 |
| ProjTrans( SRefData orgSrs, SRefData outputSrs, ElpTransParam elpTrans, string outputPath, TileCacheInfo tileCacheInfo, LogEventReceiver logEvtRcvr ) | int 成功返回大于 0 ，失败返回小于等于 0 | 瓦片投影变换 | orgSrs: 待转换的瓦片投影参考，默认传空即可 outputSrs: 输出瓦片投影参考 elpTrans: 投影变换七参数 outputPath: 转换结果存储路径 tileCacheInfo: 转换结果瓦片头信息，要保持和原有瓦片头信息一致，默认传空即可 logEvtRcvr: 日志事件记录 |
| ReadRTProgress( out int level, out int row ) | int 成功返回大于 0 ，失败返回小于等于 0 | 读运行进度 | level: 【输出】级数 row: 【输出】行号 |
| SaveData( int lLevel, int lRow, int lCol, byte[] data ) | int 成功返回大于 0 ，失败返回小于等于 0 | 根据行列号保存瓦片图像 | lLevel: 级数 lRow: 行号 lCol: 列号 data: 图片数据 ( 传 null 表示保存一张空图 ) |
| SetCacheInfo( TileCacheInfo ptCacheInfo ) | int 成功返回大于 0 ，失败返回小于等于 0 | 设置地图瓦片缓存元数据 | ptCacheInfo: 缓存元数据 |
| SetMetersPerUnit( double metersPerUnit ) | int 成功返回大于 0 ，失败返回小于等于 0 | 设置米每单位的值 | metersPerUnit ：米每单位的值 |
| SetSRS( SRefData srs ) | int 成功返回大于 0 ，失败返回小于等于 0 | 将 SRS 信息设置到新瓦片 (TDF 格式 ) 文件中 | srs ：空间参考系信息对象 |
| UpdateData( int lLevel, int lRow, int lCol, byte[] data ) | int 成功返回大于 0 ，失败返回小于等于 0 | 根据级数行列号更新瓦片内容 | lLevel: 级数 lRow: 行号 lCol: 列号 data: 图片数据 |
| WriteRTProgress( int level, int row ) | int 成功返回大于 0 ，失败返回小于等于 0 | 写运行进度 | level: 级数 row: 行号 |

## TileCacheInfo类

- Kind: `class`
- API name: `TileCacheInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.Cache/1-TileCacheInfo%E7%B1%BB.htm
- Content checksum: `93d63b7f6ee6e4138e454fb76583b07fa9650e1895d1fb2a1c9e9f1a732afa7f`

## TileCacheInfo 类

地图瓦片缓存头信息

构造函数： public TileCacheInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Author | string | 可读写， 作者 |
| BackClr | int | 可读写，背景色 |
| BeginLevel | int | 可读写，开始级数 |
| ChgPal | bool | 可读写，是否使用调色板 |
| DegreeToMeter | double | 可读写，图像信息，一度等于多少米 |
| EndLevel | int | 可读写，终止级数 |
| Format | int | 可读写，格式 (1:GIF 2:PNG 3:JPG) |
| GifTransparentFlag | int | 可读写，图片透明标志 |
| GroupSize | int | 可读写，大图裁剪时的大小 1024/2048/4096 |
| ImgQuality | int | 可读写，图片品质 |
| JpgCompactRate | int | 可读写，图片压缩比 |
| Levels | int | 可读写，定义总级数为 20 级 (1-20) ，超过此级数则无效 |
| MmPerInch | double | 可读写，图像信息，图像信息，英寸等于多少毫米 |
| Origin | Dot3D | 可读写，原点坐标 |
| QualityMode | int | 可读写，图片生成质量 |
| Range | Rect3D | 可读写，地理范围 |
| Remark | string | 可读写，备注 |
| SRSInfo | SRefData | 可读写，设置缓存参考系 |
| TileHeight | int | 可读写，瓦片高 ( 像素 ) |
| TileWidth | int | 可读写，瓦片宽 ( 像素 ) |
| Title | string | 可读写，标题 |
| Version | string | 可读写，版本 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | TileCacheInfo 成功返回地图瓦片缓存对象 | 复制对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| get_Levels( int index ) | TileLevelInfo 成功返回瓦片级数结构对象 | 获取瓦片级数结构 | index : 瓦片索引 |
| set_Levels( int index, TileLevelInfo newx ) | 无 | 设置瓦片级数结构 | index : 瓦片索引 newx ：瓦片级数结构对象 |

## TileLevelInfo类

- Kind: `class`
- API name: `TileLevelInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.Cache/1-TileLevelInfo%E7%B1%BB.htm
- Content checksum: `d8c3a3332674b7ebccbec8f4a33043026b7a330fee45d98a71c319e608df9f4d`

## TileLevelInfo 类

瓦片级数结构定义

构造函数： public TileLevelInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BeginRow | int | 可读写，当前级要裁剪的开始行 ( 从 0 行开始，包含该行 ) |
| EndRow | int | 可读写，当前级要裁剪的终止行 ( 包含该行 ) |
| Scale | double | 可读写，当前级数的比例尺分母 |
| TileLogicRect | Rect | 可读写，瓦片对应的逻辑范围 |
| XTileLogic | double | 可读写，当前网格每格逻辑 X 大小 |
| YTileLogic | double | 可读写，当前网格每格逻辑 Y 大小 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | TileLevelInfo 成功返回瓦片级数结构对象 | 复制对象 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## CacheStorageType枚举

- Kind: `enum`
- API name: `CacheStorageType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.GeoMap.Cache/4-CacheStorageType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `4a088ba9351e2443e7e200f5192406d4df4776c22bc55c1b90b2b1b3983a0189`

## CacheStorageType 枚举

缓存存储类型

### 成员

| 成员 | 说明 |
| --- | --- |
| ERR_CACHE | 未知类型 |
| LOCAL_FILE_CAHCE | 本地文件缓存 |
| MONGO_CACHE | Mongo 缓存 |
| TDF_CACHE | TDF 缓存 |
