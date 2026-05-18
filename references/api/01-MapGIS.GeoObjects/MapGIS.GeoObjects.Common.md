# MapGIS.GeoObjects.Common

- Assembly: `01-MapGIS.GeoObjects`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoObjects.Common命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoObjects.Common`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Common/0-MapGIS.GeoObjects.Common%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `d1afbe016ef0f54d7e7fe5bbc87f8d81beaa2b24aca0e8c3dfffd0febf2c02e7`

# MapGIS.GeoObjects.Common 命名空间

常用功能

| 类 | 说明 |
| --- | --- |
| GeoCommon | 常用静态方法类 |

## GeoCommon类

- Kind: `class`
- API name: `GeoCommon`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Common/1-GeoCommon%E7%B1%BB.htm
- Content checksum: `15948425aa9cdca5f60f8164c4e412ed29246dc39262c8822a82298ac93f2379`

## GeoCommon 类

常用静态方法类

构造函数： public GeoCommon();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static FeatureToGeoJSON( IGeometry geom, Record rcd ) | string 成功返回 GeoJSON 字符串，失败返回 null | 将单条要素转换为 GeoJSON 字符串 | geom: 指定的要素几何 rcd: 指定的要素属性 |
| static FeatureToGeoJSON( IGeometry geom, Record rcd, int coordPrecision ) | string 成功返回 GeoJSON 字符串，失败返回 null | 将单条要素转换为 GeoJSON 字符串 | geom: 指定的要素几何 rcd: 指定的要素属性 coordPrecision: 几何坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 |
| static FeatureToGeoJSON( IGeometry geom, Record rcd, int coordPrecision, long fid ) | string 成功返回 GeoJSON 字符串，失败返回 null | 将单条要素转换为 GeoJSON 字符串 | geom: 指定的要素几何 rcd: 指定的要素属性 coordPrecision: 几何坐标精度设置，当为 -1 时，坐标为默认保留最高精度 18 位 fid: 要素 id |
| static GeoJSONToGeometry( string geoJSON ) | IGeometry 成功返回几何要素对象，失败返回 null | 将 GeoJSON 字符串转换为点、线、区几何要素 | geoJSON: 指定的 GeoJSON 字符串 |
| static GetErrorMsg( int errorCode, out string msg ) | bool 成功返回 true ，失败返回 false | 根据错误码获取错误信息 | errorCode ：错误码 msg ：【输出】错误信息 |
| static GetLastAuxiliaryErrorMsg() | string 成功返回最后一个辅助错误信息 | 获取当前线程的最后一个辅助错误信息 | 无 |
| static GetLastError( out int errorCode ) | bool 成功返回 true ，失败返回 false | 获取当前线程最近一次错误码 | errorCode ：【输出】错误码 |
