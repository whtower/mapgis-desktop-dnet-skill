# MapGIS.PointCloudAnalysis

- Assembly: `05-MapGIS.RasAnalysis`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.PointCloudAnalysis命名空间

- Kind: `namespace`
- API name: `MapGIS.PointCloudAnalysis`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.PointCloudAnalysis/0-MapGIS.PointCloudAnalysis%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `74a0dfe2e40189922b695a335ef277214db456f46f5dc7d204d5ec9f3c98c79b`

# MapGIS.PointCloudAnalysis 命名空间

点云分析

| 类 | 说明 |
| --- | --- |
| PCInterpolationParam | 点云插值参数结构 |
| PointCloudOutput | 点云输出 |
| ProgressiveMorphologicalParam | 点云渐进式形态学滤波获参数结构 点云渐进式形态学滤波获采用的是渐进式形态学滤波的方法，对输入的点云数据进行过滤，得到地面点 |
| RadiusOutlierRemovalParam | 点云范围异常值滤波参数结构 点云范围异常值滤波采用的是范围异常值去除点方法，过滤点云中的粗差点，得到去除粗差点后的点云 |
| StatisticalOutlierRemovalParam | 点云统计异常值滤波参数结构 统计异常值滤波采用的是统计异常值去除点的方法，过滤点云中的粗差点，得到去除粗差点后的点云 |

| 接口 | 说明 |
| --- | --- |
| IFilterParam | 点云滤波接口类 |

| 枚举 | 说明 |
| --- | --- |
| PCFilterType | 点云滤波类型 |
| PCGridFuncType | 点云栅格化像元取值方法 |

## PCInterpolationParam类

- Kind: `class`
- API name: `PCInterpolationParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.PointCloudAnalysis/1-PCInterpolationParam%E7%B1%BB.htm
- Content checksum: `18ea5dbcf3a16d9a89861cf558a1a2844f7271b5e3b37e39f19c852bd4768186`

## PCInterpolationParam 类

点云插值参数结构

构造函数： public PCInterpolationParam();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CellType | PCGridFuncType | 可读写，点云栅格化方法 |
| DistX | double | 可读写， X 方向图像分辨率，一般激光雷达点云建议为 1( 以米为单位 ) |
| DistY | double | 可读写， Y 方向图像分辨率，一般激光雷达点云建议为 1( 以米为单位 ) |
| FileName | string | 可读写，输出 DEM 或者 DSM 文件路径 |
| Radius | double | 可读写，搜索半径，建议传： distX*sqrt(2) |

## PointCloudOutput类

- Kind: `class`
- API name: `PointCloudOutput`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.PointCloudAnalysis/1-PointCloudOutput%E7%B1%BB.htm
- Content checksum: `908052b89916b36af0d01b469bf1e9c52ec2e81f1a79fb604abe2a2a3c23c689`

## PointCloudOutput 类

点云输出

构造函数： public PointCloudOutput();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static OutputToDSMDEM( PointCloudCls cloudCls, IFilterParam noiseFilter, IFilterParam groundFilter, Rect range, PCInterpolationParam dsmRaster, PCInterpolationParam demRaster ) | bool 成功返回 true ；失败返回 false | 点云类栅格化生成 DSM 、 DEM | cloudCls: 点云类 noiseFilter: 粗差点滤波参数 groundFilter: 地面点滤波参数 range: 参与计算的范围 ( 为空时表示取整个点云数据范围 ) dsmRaster: 输出 DSM 影像栅格化参数 demRaster: 输出 DEM 影像栅格化参数 |

## ProgressiveMorphologicalParam类

- Kind: `class`
- API name: `ProgressiveMorphologicalParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.PointCloudAnalysis/1-ProgressiveMorphologicalParam%E7%B1%BB.htm
- Content checksum: `d818c69d0ed8097387a4e1ce03b1e8a1ad408782cb6ec7d76cd71eb24e6113aa`

## ProgressiveMorphologicalParam 类

点云渐进式形态学滤波获参数结构 点云渐进式形态学滤波获采用的是渐进式形态学滤波的方法，对输入的点云数据进行过滤，得到地面点

构造函数： public ProgressiveMorphologicalParam();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Approximate | bool | 可读写，否采用近似形态学滤波的方式进行滤波 |
| CellSize | double | 可读写，格网分辨率，一般取 >0 |
| Exponential | bool | 可读写，是否以指数形式进行窗口大小迭代 |
| FilterType | PCFilterType | 只读，滤波方法类型 |
| GridResolution | double | 可读写，格网分辨率，一般取 >1 |
| InitialDistance | double | 可读写，初始高程差，一般取 >0 |
| MaxDistance | double | 可读写，最大高程差，一般取 >0 |
| MaxWindowSize | int | 可读写，最大窗口大小，一般取 >3 |
| Slope | double | 可读写，坡率，一般取 >0 |

## RadiusOutlierRemovalParam类

- Kind: `class`
- API name: `RadiusOutlierRemovalParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.PointCloudAnalysis/1-RadiusOutlierRemovalParam%E7%B1%BB.htm
- Content checksum: `0e910dfdae460164e9f92698dea9af33f5f967ffd3fbeb429e405db8612eaec8`

## RadiusOutlierRemovalParam 类

点云范围异常值滤波参数结构 点云范围异常值滤波采用的是范围异常值去除点方法，过滤点云中的粗差点，得到去除粗差点后的点云

构造函数： public RadiusOutlierRemovalParam();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| FilterType | PCFilterType | 只读，滤波方法类型 |
| MinPoints | int | 可读写，范围内最少点数 |
| Radius | double | 可读写，搜索范围大小 |

## StatisticalOutlierRemovalParam类

- Kind: `class`
- API name: `StatisticalOutlierRemovalParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.PointCloudAnalysis/1-StatisticalOutlierRemovalParam%E7%B1%BB.htm
- Content checksum: `32c1323e1ab6e6fc689c82759deb5436210d6651c3598fe5e19f8967d5f0fc8f`

## StatisticalOutlierRemovalParam 类

点云统计异常值滤波参数结构 统计异常值滤波采用的是统计异常值去除点的方法，过滤点云中的粗差点，得到去除粗差点后的点云

构造函数： public StatisticalOutlierRemovalParam();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| FilterType | PCFilterType | 只读，滤波方法类型 |
| MeanK | int | 可读写，需要搜索的邻近点数 |
| StdMultDev | double | 可读写，标准差乘数 |

## IFilterParam接口

- Kind: `interface`
- API name: `IFilterParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.PointCloudAnalysis/2-IFilterParam%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `b7b6c7f52ea9bc8375577cca776aa94e454696b106583bab15166c34d072a6c8`

## IFilterParam 接口

点云滤波接口类

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| FilterType | PCFilterType | 只读，滤波方法类型 |

## PCFilterType枚举

- Kind: `enum`
- API name: `PCFilterType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.PointCloudAnalysis/4-PCFilterType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `8c2f6533eda3b9151bb2ecf4595a9b22b5b76189f3887f25d0a9c7e144392cd0`

## PCFilterType 枚举

点云滤波类型

### 成员

| 成员 | 说明 |
| --- | --- |
| ProgressiveMorphological | 渐进式形态学滤波 |
| RadiusOutlier | 范围异常值粗差点滤波 |
| StatisticalOutlier | 统计异常值粗差点滤波 |

## PCGridFuncType枚举

- Kind: `enum`
- API name: `PCGridFuncType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/05-MapGIS.RasAnalysis/MapGIS.PointCloudAnalysis/4-PCGridFuncType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `6ccbbdd7ffc28e2b72758dfd214c84dd14c5fc5b9e03fd61234c8297981ebaf5`

## PCGridFuncType 枚举

点云栅格化像元取值方法

### 成员

| 成员 | 说明 |
| --- | --- |
| DEN | 点密度统计值 |
| IDW | 反距离加权值 |
| MAX | 最大值 |
| MEAN | 平均值 |
| MIN | 最小值 |
| STD | 标准差 |
