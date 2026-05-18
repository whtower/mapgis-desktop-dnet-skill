# MapGIS.GeoObjects.SpatialRef

- Assembly: `01-MapGIS.GeoObjects`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoObjects.SpatialRef命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoObjects.SpatialRef`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/0-MapGIS.GeoObjects.SpatialRef%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `7bb8773e85f35fdf010891a035a5c1fe0d1821000aa02fc66ba28a3e697ed90b`

# MapGIS.GeoObjects.SpatialRef 命名空间

空间参考系组件，提供空间参考系的定义及操作的功能。

| 类 | 说明 |
| --- | --- |
| AngleConvert | 角度转换类 |
| ElpCrtParam | 地球椭球控制参数 |
| ElpParam | 地球椭球参数 |
| ElpTransformation | 椭球变换对象 |
| ElpTransParam | 椭球坐标系变换参数对象 |
| Pnt3Struct | 控制点对象结构 |
| SRefData | 空间参考系对象 |
| TransParams | 全图变换参数对象 |

| 枚举 | 说明 |
| --- | --- |
| SRefAreaUnit | 坐标单位 - 面积单位 |
| SRefElevtype | 中国高程系 |
| SRefEPType | 参考椭球体参数类型 |
| SRefLenUnit | 坐标单位 - 长度单位 |
| SRefPrjType | 投影类型 |
| SRefType | 空间坐标系类型 |
| SRefVDatumType | 垂向数据类型 |
| SRefVolumeUnit | 坐标单位 - 体积单位 |
| SRefZoneType | 分度带类型 |
| TransType | 空间变换类型枚举类型 |

## AngleConvert类

- Kind: `class`
- API name: `AngleConvert`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/1-AngleConvert%E7%B1%BB.htm
- Content checksum: `748ec7aac59b16b47c39cc95d3ecb53ea16b640c76d597456534e18a13a6a92f`

## AngleConvert 类

角度转换类

构造函数： public AngleConvert();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static DMSToD( double dms ) | double 成功返回角度 ( 单位 D) 。 | 度分秒转为度 | dms ：角度 ( 单位 DMS) |
| static DMSToS( double dms ) | double 成功返回角度 ( 单位 S) 。 | 将 DMS 表示的数值转换成秒表示的数值 203048 --> 73848 | dms ：角度 ( 单位 DMS) |
| static DToDMS( double d ) | double 成功返回角度 ( 单位 DMS) | 重载 . D （度）转为 DMS （度分秒） | d ：角度 ( 单位 D) |
| static DToDMS( double d, ref int di, ref int mi, ref double si ) | bool 成功返回 true ，失败返回 false 。 | 重载 . 度分离成度 . 分 . 秒值 | d ：角度 ( 单位 D) di ：出口 : 角度 ( 单位 D) mi ：出口 : 角度 ( 单位 M) si ：出口 : 角度 ( 单位 S) |
| static DToHuD( double d ) | double 成功返回角度 ( 单位弧段 ) 。 | 度转为弧度 | d ：角度 ( 单位 D) |
| static HuDToD( double angle ) | double 成功返回角度 ( 单位 D) | 弧度转为度 | angle ：角度 ( 单位弧段 ) |
| static Paksz( double angle, int flag ) | double 成功返回角度 ( 单位秒 ) | 将 DMS 表示的数值转换成秒表示的数值 | angle ：角度 ( 单位 DMS) flag ： |
| static SeparateDMS( double angle, ref double d, ref double m, ref double s ) | bool 成功返回 true ，失败返回 false 。 | 度分离成度 . 分 . 秒值 | angle ：角度 ( 单位 D) d ：出口 : 角度 ( 单位 D) m ：出口 : 角度 ( 单位 S) s ：出口 : 角度 ( 单位 M) |
| static SToDMS( double s ) | double 成功则返回角度 ( 单位 DMS) 。 | 将秒表示的数值转换成 DMS 表示的数值 73848 --> 203048 | s ：角度 ( 单位 S) |

## ElpCrtParam类

- Kind: `class`
- API name: `ElpCrtParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/1-ElpCrtParam%E7%B1%BB.htm
- Content checksum: `997c8f95ed680b568d554783e16aef7c3762c5d2a334d6e1336f942820152a71`

## ElpCrtParam 类

地球椭球控制参数

构造函数： public ElpCrtParam();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static AddCrtToParam( IntPtr ParamHandle, double dLat, double dLon, double dLatCrt, double dLonCrt ) | int 成功返回大于 0 ，失败返回小于等于 0 | 将单个点的个改正量添加到格网改正量对象 说明： .起始纬度、纬度的增长的步长、起始经度、经度的增长的步长的单位必须是度。 | ParamHandle: 改正量对象 handle dLat: 纬度 dLon: 精度 dLatCrt: 纬度改正量 dLonCrt: 精度改正量 |
| static AddCrtToParamWithUnit( IntPtr ParamHandle, double dLat, double dLon, double dLatCrt, double dLonCrt, SRefLenUnit elpUnit ) | int 成功返回大于 0 ，失败返回小于等于 0 | 将单个点的个改正量添加到格网改正量对象 说明：单位支持度、分、秒、弧度。 | ParamHandle: 改正量对象 handle dLat: 纬度 dLon: 精度 dLatCrt: 纬度改正量 dLonCrt: 精度改正量 elpUnit: 单位 |
| ClearAllParam() | int 成功返回大于 0 ，失败返回小于等于 0 | 清除全部格网改正量 | 无 |
| static CreateElpCrtParam( string name, double sLat, double dLatStep, int lLatNum, double sLon, double dLonStep, int lLonNum, short elpInId, short elpOutId ) | IntPtr 成功返回 格网改正量的 Handle | 创建格网改正量的对象 说明：起始纬度、纬度的增长的步长、起始经度、经度的增长的步长的单位必须是度。 | name: 名称 sLat: 起始纬度 dLatStep: 纬度的增长的步长 lLatNum: 格网纬度的个数 sLon: 起始经度 dLonStep: 经度的增长的步长 lLonNum: 格网经度的个数 elpInId: 源椭球编号 elpOutId: 目的椭球编号 |
| static CreateElpCrtParamWithUnit ( string name, double sLat, double dLatStep, int lLatNum, double sLon, double dLonStep, int lLonNum, short elpInId, short elpOutId, SRefLenUnit elpUnit ) | IntPtr 成功返回 格网改正量的 Handle | 创建格网改正量的对象 | name: 名称 sLat: 起始纬度 dLatStep: 纬度的增长的步长 lLatNum: 格网纬度的个数 sLon: 起始经度 dLonStep: 经度的增长的步长 lLonNum: 格网经度的个数 elpInId: 源椭球编号 elpOutId: 目的椭球编号 elpUnit: 单位 |
| static DelCorrectParam( int index ) | int 成功返回大于 0 ，失败返回小于等于 0 | 根据索引删除格网改正量 | index: 格网改正量的索引 |
| static DelCorrectParam0( string name ) | int 成功返回大于 0 ，失败返回小于等于 0 | 根据名称删除格网改正量 | name: 格网改正量的名称 |
| static GetElpCrtParam( int index ) | IntPtr 成功返回 格网改正量的 Handle | 通过索引获取格网改正量对象 | index: 格网改正量的索引 |
| static GetElpCrtParam0( string name ) | IntPtr 成功返回 格网改正量的 Handle | 通过名称获取格网改正量对象 | name: 格网改正量的名称 |
| GetElpCrtParamCount() | int 成功返回 格网改正量的个数 | 获取格网改正量的个数 | 无 |
| static GetElpCrtParamName( int index ) | string 成功返回 改正量的名称 | 通过索引获取格网改正量的名称 | index: 格网改正量的索引 |
| static LoadElpCrtParam( string filePath ) | int 成功返回大于 0 ，失败返回小于等于 0 | 加载格网改正量 | filePath: 改正量的存储路径 |
| static SaveElpCrtParam( string filePath ) | int 成功返回大于 0 ，失败返回小于等于 0 | 存储格网改正量 | filePath: 改正量的存储路径 |

## ElpParam类

- Kind: `class`
- API name: `ElpParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/1-ElpParam%E7%B1%BB.htm
- Content checksum: `48ef1819b19934759b86db025d7d89a5a4b3a400c4c8e5dc92ab834014ffa049`

## ElpParam 类

地球椭球参数

构造函数： public ElpParam();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| A | double | 地球椭球长轴 |
| AF | double | 地球椭球扁率 |
| B | double | 地球椭球短轴 |
| Name | string | 地球椭球体名称 |
| R | double | 等面积球体半径 |

## ElpTransformation类

- Kind: `class`
- API name: `ElpTransformation`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/1-ElpTransformation%E7%B1%BB.htm
- Content checksum: `0b688ee2d4d5bf42bac3e53a6fdda42f8e234d22ecd4fe2e78fd81daba7bc9e7`

## ElpTransformation 类

椭球变换对象

构造函数： public ElpTransformation();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| static ElpCount | int | 只读，获取椭球个数 |
| static ElpTransParamCount | int | 只读，椭球坐标系变换参数对象个数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static AddElpTransParam( ElpTransParam param ) | int 成功则返回椭球参数对象索引。 | 添加椭球坐标系变换参数对象 | param ：椭球坐标系变换参数对象 |
| static ClearElpTransParam() | bool 成功返回 true ，失败返回 false 。 | 清空椭球坐标系变换参数对象 | 无 |
| static CountCoeByPntList( short TransWay, List< Pnt3Struct > list, short in_cord, short in_unit, short out_cord, short out_unit, out ElpTransParam param ) | int 成功返回大于 0 的整数，失败返回小于等于 0 的整数。 | 根据控制点结构对象序列，计算椭球参数转换对象 | TransWay ：转换类型 ,0/1/2/3: 三参数直角平移 / 七参数 / 微分 / 三参数经纬平移法 list ：控制点结构对象序列 in_cord ：源坐标系索引 in_unit ：输入数据单位 out_cord ：目的坐标系索引 out_unit ：输出数据单位 param ：椭球转换参数对象 |
| static DelElpTransParam( string name ) | bool 成功返回 true ，失败返回 false 。 | 重载 . 根据名称删除椭球坐标系变换参数对象 | name ：椭球转换参数对象名称 |
| static DelElpTransParam( int transNo ) | bool 成功返回 true ，失败返回 false 。 | 根据序号删除椭球坐标系变换参数对象 | transNo ：椭球转换参数对象索引 |
| Dispose() | 无 | 销毁对象 | 无 |
| static GetElpParam( string name ) | ElpParam 成功返回椭球参数对象，失败返回空。 | 重载 . 根据椭球名称，获取椭球参数 | name ：椭球名称 |
| static GetElpParam( int elpIndex ) | ElpParam 成功返回椭球参数对象，失败返回空。 | 重载 . 根据椭球索引，获取椭球参数 | elpIndex ：椭球索引 |
| static GetElpTransParam( string name ) | ElpTransParam 成功返回椭球转换参数对象，失败返回空。 | 重载 . 根据名称，获取椭球转换参数 | name ：椭球转换参数对象的名称 |
| static GetElpTransParam( int transIndex ) | ElpTransParam 成功返回椭球转换参数对象，失败返回空。 | 重载 . 根据索引，获取椭球转换参数对象 | transIndex ：转换参数的索引值 |
| static LoadElpTransParam( string filepath ) | bool 成功返回 true ，失败返回 false 。 | 导入椭球变换参数 | filepath ：文件 URL |
| static LoadElpTransParam0( string filepath ) | List< ElpTransParam > 成功返回椭球转换对象列表，失败返回空。 | 从文件导入椭球转换参数 | filepath ：文件 URL |
| static SaveElpTransParam( string filepath ) | bool 成功返回 true ，失败返回 false 。 | 导出椭球变换参数 | filepath ：文件 URL |
| static SetElpParam( int elpIndex, ElpParam param ) | 无 | 根据椭球索引，设置或替换椭球参数（不永久保存） | elpIndex ：椭球索引 param ：椭球参数 |
| static SetElpTransParam( string name, ElpTransParam param ) | bool 成功返回 true ，失败返回 false 。 | 重载 . 根据名称，修改 / 设置椭球转换参数 | name ：椭球转换参数对象名称 param ：椭球转换参数对象 |
| static SetElpTransParam( int transIndex, ElpTransParam param ) | bool 成功返回 true ，失败返回 false 。 | 重载 . 根据索引，修改 / 设置椭球转换参数 | transIndex ：椭球转换参数对象索引 param ：椭球转换参数对象 |

## ElpTransParam类

- Kind: `class`
- API name: `ElpTransParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/1-ElpTransParam%E7%B1%BB.htm
- Content checksum: `a53bd6d4235489be51f66b04ecdb446c40fb0c9432124971e2dc391e9f41722e`

## ElpTransParam 类

椭球坐标系变换参数对象

构造函数： public ElpTransParam();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Angunit | int | 角度单位 |
| Dx | double | ( 三参数 / 七参数 )x 方向平移值，单位为 m |
| Dy | double | ( 三参数 / 七参数 )y 方向平移值，单位为 m |
| Dz | double | ( 三参数 / 七参数 )z 方向平移值，单位为 m |
| EquationX | string | x 坐标的坐标变换公式，变量由 { "x","y","z" } 组成，例如 "x = x + y + z" |
| EquationY | string | y 坐标的坐标变换公式 |
| EquationZ | string | z 坐标的坐标变换公式 |
| InCord | int | 源坐标系索引 ( 从 0 开始 ) |
| InUnit | int | 输入数据单位 |
| Lenunit | int | 长度单位 |
| M | double | 七参数尺度比例因子，无单位 |
| OutCord | int | 目的坐标系索引 ( 从 0 开始 ) |
| OutUnit | int | 输出数据单位 |
| S2 | double | 由求系数公式算出的第二套系数 |
| TransName | string | 转换名称 可读写属性，转换名称，长度范围（ 1-63 字符）。 |
| Type | int | 转换类型 ,0/1/2/3: 三参数直角平移 / 七参数 / 微分 / 三参数经纬平移法 |
| Wx | double | ( 七参数 ) 绕 x 轴的旋转角，单位为弧度 |
| Wy | double | ( 七参数 ) 绕 y 轴的旋转角，单位为弧度 |
| Wz | double | ( 七参数 ) 绕 z 轴的旋转角，单位为弧度 |

## Pnt3Struct类

- Kind: `class`
- API name: `Pnt3Struct`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/1-Pnt3Struct%E7%B1%BB.htm
- Content checksum: `08196de505c53fee49101123c1ff93d058e826a69ac3dce139dfabb31899fe6a`

## Pnt3Struct 类

控制点对象结构

构造函数： public Pnt3Struct();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| x | double | x 坐标值 ( 实际值 ) |
| xp | double | X 坐标值 ( 理论值 ) |
| y | double | y 坐标值 ( 实际值 ) |
| yp | double | y 坐标值 ( 理论值 ) |
| z | double | z 坐标值 ( 实际值 ) |
| zp | double | z 坐标值 ( 理论值 ) |

## SRefData类

- Kind: `class`
- API name: `SRefData`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/1-SRefData%E7%B1%BB.htm
- Content checksum: `52aeff930436c784840e8a7c2decb0be32dc1b25c0810077a7f030f08377337a`

## SrefData 类

空间参考系对象

构造函数： public SRefData();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| A | double | 可读写，地球椭球长轴 |
| Abbreviation | string | 可读写，缩写 |
| Af | double | 可读写，地球椭球扁率 |
| Alias | string | 可读写，别名，长度范围（ 1-63 字符） |
| AngUnit | SRefLenUnit | 可读写，水平坐标单位：角度 , 只能为 SRefLenUnit 的相关角度单位 |
| AngUnitFactor | double | 可读写，弧度 /unit |
| AxisMax0 | double | 可读写， 0 轴最大值 |
| AxisMax1 | double | 可读写， 1 轴最大值 |
| AxisMax2 | double | 可读写， 2 轴最大值 |
| AxisMax3 | double | 可读写， 3 轴最大值 |
| AxisMin0 | double | 可读写， 0 轴最小值 |
| AxisMin1 | double | 可读写， 1 轴最小值 |
| AxisMin2 | double | 可读写， 2 轴最小值 |
| AxisMin3 | double | 可读写， 3 轴最小值 |
| AxisName0 | string | 可读写， 0 轴名 |
| AxisName1 | string | 可读写， 1 轴名 |
| AxisName2 | string | 可读写， 2 轴名 |
| AxisName3 | string | 可读写， 3 轴名 |
| AxisUnit0 | SRefLenUnit | 可读写， 0 轴单位 |
| AxisUnit1 | SRefLenUnit | 可读写， 1 轴单位 |
| AxisUnit2 | SRefLenUnit | 可读写， 2 轴单位 |
| AxisUnit3 | SRefLenUnit | 可读写， 3 轴单位 |
| B | double | 可读写，地球椭球短轴 |
| Dimension | byte | 可读写，数据维数 2-4 |
| FalseE | double | 可读写，投影东偏 |
| FalseN | double | 可读写，投影北偏 |
| GCSName | string | 可读写，地理坐标系名称，长度范围（ 1-63 字符） |
| GeoCode | string | 可读写，几何码，长度范围（ 1-31 字符）。 |
| H | double | 可读写，投影平面与大地水准面的高差 |
| Lat | double | 可读写，空间数据投影原点纬度，数据单位统一采用 UNIT_DMS 格式 |
| Lat1 | double | 可读写，空间数据双纬线 1 纬度，数据单位统一采用 UNIT_DMS 格式。 |
| Lat2 | double | 可读写，空间数据双纬线 2 纬度，数据单位统一采用 UNIT_DMS 格式。 |
| LevelName | string | 可读写，空间数据大地水准面名称 |
| LevelOffset | double | 可读写，当前高程类型 -85 黄海高程的偏移量 |
| LevelType | SRefElevtype | 可读写，空间数据大地水准面类型 |
| Lon | double | 可读写，空间数据中央经线经度，数据单位统一采用 UNIT_DMS 格式 |
| Lon1 | double | 可读写，空间数据双经线 1 经度 |
| Lon2 | double | 可读写，空间数据双经线 2 经度 |
| N | double | 可读写，大地水准面与参考椭球面之间的高差 |
| PCSName | string | 可读写，投影坐标系名称，长度范围（ 1-63 字符）。 |
| PMName | string | 可读写，本初子午线 (Prime Meridian) 名称，长度范围（ 1-31 个字符）。 |
| PMOffset | double | 可读写，本初子午线与国标偏移量 DMS |
| Precision0 | double | 可读写， 0 轴精度 |
| Precision1 | double | 可读写， 1 轴精度 |
| Precision2 | double | 可读写， 2 轴精度 |
| Precision3 | double | 可读写， 3 轴精度 |
| ProjName | string | 可读写，投影名，长度范围（ 1-63 字符）。 |
| ProjType | SRefPrjType | 可读写，空间数据投影类型 |
| Rate | double | 可读写，水平比例尺倒数 |
| Remark | string | 可读写，备注 |
| Spheroid | SRefEPType | 可读写，椭球体索引 |
| SRSID | int | 可读写，空间坐标系在地理数据库中的唯一标识 |
| SRSName | string | 可读写，空间参照系名称，长度范围（ 1-95 字符）。 |
| Type | SRefType | 可读写，空间参照系类型 |
| Unit | SRefLenUnit | 可读写，空间数据水平坐标单位：长度。 |
| UnitFactor | double | 可读写，米 /unit |
| VerticalDatumType | SRefVDatumType | 可读写，垂直数据类型 |
| VRate | double | 可读写，垂向比例尺倒数 |
| VUnit | SRefLenUnit | 可读写，垂向数据单位 |
| X | double | 可读写，图纸坐标原点在投影坐标系中的 x 值 |
| Y | double | 可读写，图纸坐标原点在投影坐标系中的 y 值 |
| Zone | int | 可读写，投影分带号 |
| ZoneType | SRefZoneType | 可读写，投影分带类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | SRefData 成功返回新的 SRefData 对象，失败返回空。 | 复制 | 无 |
| static CountBLH2XYZ( double[] bb, out double[] xx, double a, double b ) | 无 | 地心大地坐标系 (b,l,h)--> 空间直角坐标系 (x,y,h) 单位：弧度 --> 米 | bb: 地心大地坐标系 (B,L,H) xx: 地心空间直角坐标系 (X,Y,Z) a: 椭球的长半轴 b: 椭球的短半轴 |
| static CountXYZ2BLH( double[] xx, out double[] bb, double a, double b ) | 无 | 地心空间直角坐标系 (x,y,z)--> 地心大地坐标系 (b,l,h) 单位：米 --> 弧度 | xx: 地心空间直角坐标系 (X,Y,Z) bb: 地心大地坐标系 (B,L,H) a: 椭球的长半轴 b: 椭球的短半轴 |
| Dispose() | 无 | 释放资源 | 无 |
| GetJWD() | SRefData 成功返回新的 SRefData 对象 , 空间参照系类型为地理参照系 | 获取地理参照系 | 无 |
| static H1985ToOther( SRefElevtype sret ) | double 成功返回高程差，失败返回空。 | 1985 高程转换到其他高程差 | sret ：高程系类型 |
| IsIdentical( SRefData sref ) | bool 成功返回 true ，失败返回 false 。 | 判断是否是同一种参考系，注意该函数只判断参考系的具体参数 不判断参考系名称。 | sref ：要比较的参考系 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false 。 | 用二进制字节流初始化 | b ：二进制字节流数组 |
| static OtherToH1985( SRefElevtype sret ) | double 成功返回高程值，失败返回空。 | 其他高程转换到 1985 高程 | sret ：高程系类型 |
| Save() | byte[] 成功返回二进制字节流数组，失败返回空。 | 保存为二进制字节流 | 无 |
| SRSToWKT( bool isESRIFormat, out string wkt ) | int 成功返回 1 ，失败返回 0 | 将 MapGIS 的空间参照系转换转换为 WKT 格式 | isESRIFormat: true 表示导出的形式为 ESRI 软件的 WKT 格式 ,false 表示标准 WKT 格式 wkt: 【输出】要返回的 WKT 格式的字符串 |
| static UnitConvert( SRefLenUnit srsUnit, SRefLenUnit dstUnit ) | double 返回单位转换比例值，失败返回空。 | 单位转换 | srsUnit ：原始长度单位 dstUnit ：目的长度单位 |
| static WKTToSRS( string wkt, bool isESRIFormat, ref SRefData sref ) | int 成功返回 1 ，失败返回 0 | 将 WKT 转换为 MapGIS 的参照系 | wkt: WKT 格式参照系字符串 isESRIFormat: true 表示导出的形式为 ESRI 软件的 WKT 格式 ,false 表示标准 WKT 格式 sref: 【输出】 MapGIS 参照系 |

## TransParams类

- Kind: `class`
- API name: `TransParams`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/1-TransParams%E7%B1%BB.htm
- Content checksum: `c98e445beb5b3d561cacdc029e95e366a38062aeae10a53a82642b67d86ee178`

## TransParams 类

全图变换参数对象

构造函数： public TransParams();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Angle | double | 可读写，旋转角度 |
| Dx | double | 可读写，水平方向平移距离 |
| Dy | double | 可读写，垂直方向平移距离 |
| Rx | double | 可读写，水平方向缩放比例 |
| Ry | double | 可读写，垂直方向缩放比例 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | TransParams 成功返回新的 TransParams 对象，失败返回空。 | 复制 | 无 |
| Dispose() | 无 | 释放资源 | 无 |
| SetTransTypes( TransType [] Types ) | bool 成功返回 true ，失败返回 false 。 | 设置变换类型 , 根据数组中的先后顺序进行变换 | Types ：变换类型数组 |

## SRefAreaUnit枚举

- Kind: `enum`
- API name: `SRefAreaUnit`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/4-SRefAreaUnit%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `88dc6880e50ecd531a2db59cd7a641b3c0bba08494939fc6e9affe35fb068e8b`

## SRefAreaUnit 枚举

坐标单位 - 面积单位

### 成员

| 成员 | 说明 |
| --- | --- |
| Acre | 英亩 (Acre) |
| Are | 公亩 (Are) |
| Hectare | 公顷 (Hectare) |
| SqCM | 平方厘米 (Square Centimeter) |
| SqDM | 平方分米 (Square Millimeter) |
| SqFoot | 平方英尺 (Square Foot) |
| SqInch | 平方英寸 (Square Inch) |
| SqKM | 平方公里 (Square KiloMeter) |
| SqM | 平方米 (Square DeciMeter) |
| SqMile | 平方英里 (Square Mile) |
| SqMM | 平方毫米 (Square Millimeter) |
| SqYard | 平方码 (Square Yard) |

## SRefElevtype枚举

- Kind: `enum`
- API name: `SRefElevtype`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/4-SRefElevtype%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `213ae380090b8e2faa6a20de79663b5c473633c3f898e0b9950f941d3585c815`

## SRefElevtype 枚举

中国高程系

### 成员

| 成员 | 说明 |
| --- | --- |
| DaGu | 大沽平均海面 |
| DaGuZero | 大沽零点 |
| DaLian | 大连平均海面 |
| FeiHHeZero | 废黄河零点 |
| HH1954 | 1954 年黄海平均海水面 |
| HH1956 | 1956 年黄海平均海水面 青岛原点高程 72.289 米 北京坐标系用 |
| HH1985 | 1985 国家高程基准 青岛原点高程 72.260 米 西安坐标系用 |
| KanMen | 坎门平均海面 |
| LuoXTaZero | 罗星塔零点 |
| User | 自定义基面 |
| WuSong | 吴淞平均海面 |
| WuSongZero | 吴淞零点 |
| ZhuJiang | 珠江基面 |

## SRefEPType枚举

- Kind: `enum`
- API name: `SRefEPType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/4-SRefEPType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `03221ab155792b93185de3241d1f617247e24986b4ab21522575789c887935b0`

## SRefEPType 枚举

参考椭球体参数类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Australia1965 | 10: 澳大利亚 1965 年椭球 |
| Beijing54 | 1: 北京 54/ 克拉索夫斯基 (1940 年 ) 椭球 |
| GRS80 | 8:GRS-80 |
| IUGG1967 | 6:1967 年 I.U.G.G 推荐椭球 |
| IUGG1975 | 2: 西安 80/1975 年 I.U.G.G 推荐椭球 |
| IUGG1979 | 3:1979 年 I.U.G.G 推荐椭球 |
| IUGG1983 | 4:1983 年 I.U.G.G 推荐椭球 |
| Krasovsky | 1: 北京 54/ 克拉索夫斯基 (1940 年 ) 椭球 |
| UnDefine | 未指定 " 参考椭球体参数类型 |
| UserDefine | 5: 新的椭球参数 ( 自定义 ) |
| WGS72 | 9:WGS-72 |
| WGS84 | 7:WGS-84 |
| Xian80 | 2: 西安 80/1975 年 I.U.G.G 推荐椭球 |

## SRefLenUnit枚举

- Kind: `enum`
- API name: `SRefLenUnit`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/4-SRefLenUnit%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `6bf522b38303d23f52bc5258c8f8f7ee699ead9efde5ccdf0a484982383ed986`

## SRefLenUnit 枚举

坐标单位 - 长度单位

### 成员

| 成员 | 说明 |
| --- | --- |
| CentiMeter | 厘米 |
| D_MS | D.MS |
| DeciMeter | 分米 |
| Degree | 度 |
| DM_S | DM.S |
| DMS | 度分秒 , 即± DDDMMSS.SSSS 格式 |
| Foot | 英尺 |
| Grad | 梯度 ,1 梯度 =0.015707963267949 弧度 |
| Inch | 英寸 |
| KiloMeter | 公里 |
| Meter | 米 |
| Mile | 英里 |
| MilliMeter | 毫米 |
| Minute | 分 (60 分之一度 ) |
| Radian | 弧度 |
| SeaMile | 海里 |
| Second | 秒 |
| Unknown | 空 |
| Yard | 码 |

## SRefPrjType枚举

- Kind: `enum`
- API name: `SRefPrjType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/4-SRefPrjType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `7619ed9b5deb1c94f61a146a91597a0c5b2c757df6be7f8e979b6475aabab0fe`

## SRefPrjType 枚举

投影类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Aitoff | 埃托夫投影 ,PRJ_Aitoff |
| Albers_CEQA | 亚尔勃斯等积圆锥投影坐标系 ,ALBERS CONICAL EQUAL AREA |
| Azimuthal_EQD | 等距方位投影坐标系 ,AZIMUTHAL EQUIDISTANT |
| Bonne_Ellipsolid | 彭纳 ( 椭球 ) 投影 ,PRJ_Bonne_Ellipsolid |
| Bonne_Sphere | 彭纳 ( 球 ) 投影 ,PRJ_Bonne_Sphere |
| EQ_DC | 等距圆锥投影坐标系 ,EQUIDISTANT CONIC |
| EQ_Diff_Woof | 等差分纬线多圆锥投影 ,PRJ_EQUAL_DIFF_Woof |
| Equirectangular | 等距离切圆柱 ( 方格 ) 投影坐标系 ,EQUIRECTANGULAR |
| GaussKruger | 高斯 - 克吕格 ( 横切椭圆柱等角 投影 ,GAUSS-KRUGER |
| General_VNSP | 通用垂直近距透视 ( 外心 ) 投影 ,GENERAL VERTICAL NEAR_SIDE PERSPECTIVE |
| Gnomonic | 心射切面 ( 球心 ) 投影坐标系 ,GNOMONIC |
| Lambert_AEQA | 兰伯特等积方位投影坐标系 ,LAMBERT AZIMUTHAL EQUAL_AREA |
| Lambert_CC | 兰伯特等角圆锥投影坐标系 ,LAMBERT CONFORMAL CONIC |
| LonLat | 地理坐标系 ( 经纬度 ) |
| Mercator | 墨卡托 ( 正轴等角圆柱 ) 投影坐标系 ,MERCATOR |
| Mercator_Oblique | 斜轴墨卡托投影坐标系 ,OBLIQUE MERCATOR (HOTINE) |
| Mercator_Transverse | 横向墨卡托 ( 横切圆柱等角 ) 投影 ,TRANSVERSE MECATOR |
| Miller_Cylindrical | 米勒圆柱 ( 透视正圆柱 ) 投影坐标系 ,MILLER CYLINDRICAL |
| Orthographic | 正射投影 ( 视点无穷远 ) 坐标系 ,ORTHOGRAPHIC |
| Polar_Srereographic | 极点球面投影坐标系 ,POLAR SREREOGRAPHIC |
| Polyconic | 普通多圆锥投影坐标系 ,POLYCONIC |
| Sinusoidal | 正弦投影 ( 伪圆柱 ) 坐标系 ,SINUSOIDAL |
| StereoGraphic | 球面投影 ( 视点在球面 ) 坐标系 ,STEREOGRAPHIC |
| Tan_Diff_Woof | 正切差分纬线多圆锥投影 ,PRJ_TAN_DIFF_Woof |
| UTM | 通用横向墨卡托投影坐标系 (UTM) |
| VDG_I | 范德格林顿 I 投影坐标系 ,VAN DER GRINTEN I |
| Web_Mercator | WEB 墨卡托投影 ,PRJ_WEB_Mercator |
| Winkel_II | Winkel II 投影 ,PRJ_Winkel_II |

## SRefType枚举

- Kind: `enum`
- API name: `SRefType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/4-SRefType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `be5d8ae55b626d498710e625f51888251f364694fb80432458faf751bbc00ff8`

## SRefType 枚举

空间坐标系类型

### 成员

| 成员 | 说明 |
| --- | --- |
| DSP | display coordinates 显示坐标 |
| JWD | 地理坐标系 |
| LOC | 地方坐标 |
| MGC | military grid coordinates |
| NOPAR | 用户自定义坐标系 |
| PHG | 像平面坐标系 |
| PRJ | 投影平面直角坐标系 |
| SOS | stereo-object-space coordinates |
| VTC | vertical coordinates 纵坐标 |
| XYZ | 地心大地直角坐标系 |

## SRefVDatumType枚举

- Kind: `enum`
- API name: `SRefVDatumType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/4-SRefVDatumType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `1637fede9f78475a20fa70ba9e0a2f46ac165612a7800042540fee0f5f1079c3`

## SRefVDatumType 枚举

垂向数据类型

### 成员

| 成员 | 说明 |
| --- | --- |
| AltitudeBarometric | 海拔 / 压力 / 气压 |
| DepthDatum | 航海 |
| Ellipsoidal | 椭球中心 h |
| GeoidModelDerived | H=h-N( 大地水准面 ) |
| Orthometric | 铅垂线 H |

## SRefVolumeUnit枚举

- Kind: `enum`
- API name: `SRefVolumeUnit`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/4-SRefVolumeUnit%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `8efc80ef93a1bee768be8e53684613c366f66a9b2709d5ce5cba67781873c458`

## SRefVolumeUnit 枚举

坐标单位 - 体积单位

### 成员

| 成员 | 说明 |
| --- | --- |
| CuCM | 立方厘米 (Cubic Centimeter) |
| CuDM | 立方分米 (Cubic Millimeter) |
| CuFoot | 立方英尺 (Cubic Foot) |
| CuInch | 立方英寸 (Cubic Inch) |
| CuM | 立方米 (Cubic DeciMeter) |
| CuMM | 立方毫米 (Cubic Millimeter) |
| CuYard | 立方码 (Cubic Yard) |

## SRefZoneType枚举

- Kind: `enum`
- API name: `SRefZoneType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/4-SRefZoneType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `549b3d866ee15b1ec9c3bbd2e71adec4f42eeb1f51681b459bd10db6de9213de`

## SRefZoneType 枚举

分度带类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Degree1P5 | 1.5 度分带 |
| Degree3 | 3 度分带 |
| Degree6 | 6 度分带 |
| Unknown | 未知 |

## TransType枚举

- Kind: `enum`
- API name: `TransType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.SpatialRef/4-TransType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `87c9fee38e44299fb3649d9e479b3a6d7f46c5144ba8af46fbcbe70589731b88`

## TransType 枚举

空间变换类型枚举类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Enlarge | 缩放 |
| Move | 平移 |
| NoTrans | 空变换 |
| Rotate | 旋转 |
