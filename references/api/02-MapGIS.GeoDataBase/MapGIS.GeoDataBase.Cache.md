# MapGIS.GeoDataBase.Cache

- Assembly: `02-MapGIS.GeoDataBase`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoDataBase.Cache命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoDataBase.Cache`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Cache/0-MapGIS.GeoDataBase.Cache%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `6b003531409071522efde33bc64ff2960dd4f0fad4471104a6d023d640606646`

# MapGIS.GeoDataBase.Cache 命名空间

空间数据库缓存管理组件

| 类 | 说明 |
| --- | --- |
| LevelInfo | 级别信息类 |
| RasterCache | 栅格缓存类 |
| RasterCacheInfo | 栅格缓存信息类 |
| RasterCacheResult | 栅格缓存结果类 |
| RasterLODInfo | 栅格 LOD 信息类 |

| 枚举 | 说明 |
| --- | --- |
| CacheCompessType | 缓存压缩类型 |
| RasterCacheUpdateMode | 栅格缓存更新模式 |

## LevelInfo类

- Kind: `class`
- API name: `LevelInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Cache/1-LevelInfo%E7%B1%BB.htm
- Content checksum: `da8bc9119ebc8a9717fe2c2e0d0288a14ac0d4c4bb187f8469108a4a026611be`

## LevelInfo 类

级别信息类

构造函数： public LevelInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| LevelID | int | 可读写，级别 ID |
| Resolution | double | 可读写，分辨率 |
| Scale | double | 可读写，比例尺 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## RasterCacheInfo类

- Kind: `class`
- API name: `RasterCacheInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Cache/1-RasterCacheInfo%E7%B1%BB.htm
- Content checksum: `8c518c7113e646639f9194b90b716ce23dd11b01072cefcf449d3c9224610178`

## RasterCacheInfo 类

栅格缓存类

构造函数： public RasterCacheInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BandCount | int | 可读写，波段计数 |
| CacheHeight | int | 可读写，缓存图像高 |
| CacheRange | Rect | 可读写，缓存范围 |
| CacheWidth | int | 可读写，缓存图像宽 |
| CompessType | CacheCompessType | 可读写，缓存压缩类型 |
| DataType | RasDataType | 可读写，栅格数据类型 |
| EndLevel | int | 可读写，结束级别 |
| LevelInfos | List< LevelInfo > | 可读写，级别信息 |
| Levels | int | 可读写，级数 |
| Origin | Dot3D | 可读写，原点 |
| Quality | double | 可读写，图像质量 |
| SRef | SRefData | 可读写，空间参考系 |
| StartLevel | int | 可读写，开始级别 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## RasterCacheResult类

- Kind: `class`
- API name: `RasterCacheResult`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Cache/1-RasterCacheResult%E7%B1%BB.htm
- Content checksum: `347e1ae347bb62e599ff1059d000f980787f397c608323a83343ddb3a11c137c`

## RasterCacheResult 类

栅格缓存结果类

构造函数： public RasterCacheResult();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BandCount | int | 只读，波段计数 |
| CompessType | CacheCompessType | 只读，缓存压缩类型 |
| Data | byte[] | 只读，数据 |
| DataType | RasDataType | 只读，栅格数据类型 |
| Height | int | 只读，高 |
| Width | int | 只读，宽 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Create( byte[] datas, int nWidth, int nHeight, int nBandCount, RasDataType eType, CacheCompessType cmpressType ) | bool | 创建栅格缓存 | datas ：数据集 nWidth ：宽 nHeight ：高 nBandCount ：波段计数 eType ：栅格数据类型 cmpressType ： 缓存压缩类型 |
| CreateFromArray( byte[] datas, int nWidth, int nHeight, int nBandCount, RasDataType eType, byte[] validBytes, CacheCompessType cmpressType, double dCompressQuality ) | bool | 从数据创建栅格缓存 | datas ：数据集 nWidth ：宽 nHeight ：高 nBandCount ：波段计数 eType ：栅格数据类型 validBytes ：有效字节 cmpressType ： 缓存压缩类型 dCompressQuality ：强制图像质量 |
| Decode( ref byte[] datas, ref byte[] validBytes ) | int | 解码 | datas ：【输出】数据 validBytes ：【输出】有效字节 |
| Dispose() | 无 | 销毁对象 | 无 |
| Empty() | bool | 清空对象 | 无 |

## RasterCache类

- Kind: `class`
- API name: `RasterCache`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Cache/1-RasterCache%E7%B1%BB.htm
- Content checksum: `47bb4de43702f7a606698029bf74bdabc084d4231cb2f93e35e5cfa5c1a5b00b`

## RasterCache 类

栅格缓存类

构造函数： public RasterCache();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CacheInfo | RasterCacheInfo | 可读写，栅格缓存信息 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Close() | 无 | 关闭缓存 | 无 |
| Create( string url, RasterCacheInfo info ) | int 成功返回大于 0 ，失败返回小于等于 0 | 创建栅格缓存 | url ：缓存路径 info ：栅格缓存信息 |
| DelTile( int nLevel, long nRowTileNo, long nColTileNo ) | int 成功返回大于 0 ，失败返回小于等于 0 | 删除瓦片 | nLevel ：级别 nRowTileNo ：瓦片行号 nColTileNo ：瓦片列号 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetPath() | string 成功返回路径 | 获取路径 | 无 |
| GetTile( int nLevel, long nRowTileNo, long nColTileNo, RasterCacheResult pTile ) | int 成功返回大于 0 ，失败返回小于等于 0 | 获取瓦片 | nLevel ：级别 nRowTileNo ：瓦片行号 nColTileNo ：瓦片列号 pTile ：栅格缓存结果 |
| GetTileEnvelope( int nLevel, Rect rcRange, ref long nLeft, ref long nRight, ref long nTop, ref long nButtom ) | int 成功返回大于 0 ，失败返回小于等于 0 | 获取瓦片网格 | nLevel ：级别 rcRange ：瓦片范围 nLeft ：【输出】左侧 nRight ：【输出】右侧 nTop ：【输出】顶部 nButtom ：【输出】底部 |
| GetTileRange( int nLevel, long nRowTileNo, long nColTileNo, ref Rect rcRange ) | int 成功返回大于 0 ，失败返回小于等于 0 | 获取瓦片范围 | nLevel ：级别 nRowTileNo ：瓦片行号 nColTileNo ：瓦片列号 rcRange ：【输出】瓦片范围 |
| Open( string url, int nFalg ) | int 成功返回大于 0 ，失败返回小于等于 0 | 打开栅格缓存 | url ：缓存路径 nFalg ：标识 |
| PutTile( int nLevel, long nRowTileNo, long nColTileNo, RasterCacheResult pTile ) | int 成功返回大于 0 ，失败返回小于等于 0 | 贴瓦片 | nLevel ：级别 nRowTileNo ：瓦片行号 nColTileNo ：瓦片列号 pTile ：栅格缓存结果 |

## RasterLODInfo类

- Kind: `class`
- API name: `RasterLODInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Cache/1-RasterLODInfo%E7%B1%BB.htm
- Content checksum: `5a137b84d1683b85650e21376a7b64a2d411c4c9eb7a1b71a23174549e4a8ff6`

## RasterLODInfo 类

栅格 LOD 信息类

构造函数： public RasterLODInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| LevelInfos | List< LevelInfo > | 可读写，级别信息 |
| Levels | int | 可读写，级数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## CacheCompessType枚举

- Kind: `enum`
- API name: `CacheCompessType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Cache/4-CacheCompessType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `129c04d43d76f77ea6ad432f68a14430ce3ef654a1426cf93099fd1a4a7a787c`

## CacheCompessType 枚举

缓存压缩类型

### 成员

| 成员 | 说明 |
| --- | --- |
| RAS_COMPRESS_Defalut | 默认 |
| RAS_COMPRESS_DeflateAdobe | Adobe 压缩 |
| RAS_COMPRESS_ECW | ECW 压缩 |
| RAS_COMPRESS_Jepg | Jepg |
| RAS_COMPRESS_Jpeg2000 | Jpeg2000 |
| RAS_COMPRESS_LERC | lERC 压缩 |
| RAS_COMPRESS_MASK | MASK 压缩 |
| RAS_COMPRESS_None | 无 |

## RasterCacheUpdateMode枚举

- Kind: `enum`
- API name: `RasterCacheUpdateMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Cache/4-RasterCacheUpdateMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `99e2209755aea4411e91d040030e4fec86773b8f53502050c405782a3e895a5e`

## RasterCacheUpdateMode 枚举

栅格缓存更新模式

### 成员

| 成员 | 说明 |
| --- | --- |
| RAS_CACHE_Delete | 删除 |
| RAS_CACHE_RecreateAll | 重建所有 |
| RAS_CACHE_RecreateMissing | 缺失则创建 |
