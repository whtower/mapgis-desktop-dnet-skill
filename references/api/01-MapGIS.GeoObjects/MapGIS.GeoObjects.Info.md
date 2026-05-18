# MapGIS.GeoObjects.Info

- Assembly: `01-MapGIS.GeoObjects`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoObjects.Info命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoObjects.Info`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/0-MapGIS.GeoObjects.Info%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `139d3c2deb365ac38d5d076b54cd59864ddf1aa00932fd6e59754cbc9802ffab`

# MapGIS.GeoObjects.Info 命名空间

几何实体参数信息对象组件，提供设置几何实体参数信息的功能。

| 类 | 说明 |
| --- | --- |
| ArcAnnInfo | 几何弧段参数对象 |
| CircleAnnInfo | 几何圆注记参数对象 |
| EntityInfo | 体图形参数对象 |
| HTMLAnnInfo | HTML 注记参数对象 |
| ImageAnnInfo | 图像注记参数对象 |
| LinInfo | 线图形参数对象 |
| LinInfo3D | 三维线图形参数对象 |
| LinInfoFlag | 判断是否修改线图形参数类 |
| PntInfo | 点图形参数对象 |
| PntInfo3D | 三维点图形参数对象 |
| PntInfoFlag | 判断是否修改点图形参数类 |
| RegInfo | 区图形参数对象 |
| RegInfoFlag | 判断是否修改区图形参数类 |
| SurfaceInfo | 面图形参数对象 (3D) |
| TextAnnInfo | Text 注记参数对象 |

| 接口 | 说明 |
| --- | --- |
| AnnInfo | 注记类图形信息抽象接口 |
| GeomInfo | 几何图形参数基类接口 |
| IGeomInfoFlag | 图形参数修改开关基类接口 |

| 枚举 | 说明 |
| --- | --- |
| LinAdjustType | 线型调整方法枚举 |
| LinDePntType | 修改线形状，如单箭头、双箭头等。 |
| LineMarkMode | 线型标记枚举 |
| LineStyle | 线模式，如箭头线、常规线、渐变线、标记线、电力线等。 |
| LineType | 线类型 |
| LinHeadType | 线头类型枚举定义 |
| LinJointType | 线拐角类型枚举 |
| LinPntType | 控制点形状 |
| LinStyleMakeType | 线型生成方法 |
| TextItalicType | 字形倾斜方式枚举 |

## ArcAnnInfo类

- Kind: `class`
- API name: `ArcAnnInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/1-ArcAnnInfo%E7%B1%BB.htm
- Content checksum: `c32192be23bb438c8767331cc315258c8418c45d13377746026246226dba5a4b`

## ArcAnnInfo 类

几何弧段参数对象

| 接口 | 描述 |
| --- | --- |
| AnnInfo | 注记类图形信息抽象接口 |
| GeomInfo | 几何图形参数基类接口 |

构造函数： public ArcAnnInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnnType | AnnType | 只读，几何注记类型 |
| BeginAngle | float | 可读写，起始角度，从水平线到圆心与起始点的连线之间的夹角（逆时针方向） |
| Color | int | 可读写，颜色 |
| EndAngle | float | 可读写，结束角度，从水平线到圆心与结束点的连线之间的夹角（逆时针方向） |
| LibID | int | 可读写，系统库的 ID 编号 |
| Ovprnt | bool | 可读写，覆盖方式， true/false ，覆盖 / 透明 |
| PenWidth | float | 可读写，笔宽 |
| Radius | double | 可读写，弧段所在圆的半径 |
| Type | GeomType | 只读，获取对象几何类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GeomInfo 成功则返回图形参数信息，失败则返回空，可根据几何参数类型强转为相应的图形参数信息。 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功返回 true ；失败返回 false | 加载二进制字节流 | b ：字节流 |
| Save() | byte[] 成功返回二进制字节流数组，失败返回空。 | 保存为二进制字节流 | 无 |

## CircleAnnInfo类

- Kind: `class`
- API name: `CircleAnnInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/1-CircleAnnInfo%E7%B1%BB.htm
- Content checksum: `2c59834a1e0a8bbcb1648ca444e7459413bc44b52745339330d2fc627a5fd28f`

## CircleAnnInfo 类

几何圆注记参数对象

| 接口 | 描述 |
| --- | --- |
| AnnInfo | 注记类图形信息抽象接口 |
| GeomInfo | 几何图形参数基类接口 |

构造函数： public CircleAnnInfo ();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnnType | AnnType | 只读，几何注记类型 |
| Color | int | 可读写，颜色 |
| IsFill | bool | 可读写，自动压背景颜色标志 |
| LibID | int | 可读写，系统库的 ID 编号 |
| LineColor | int | 可读写，线颜色 |
| Ovprnt | bool | 可读写，覆盖方式， true/false ，覆盖 / 透明 |
| PenWidth | float | 可读写，笔宽 |
| Radius | double | 可读写，圆半径 |
| Type | GeomType | 只读，获取对象几何类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GeomInfo 成功则返回图形参数信息，失败则返回空，可根据几何参数类型强转为相应的图形参数信息。 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功返回 true ；失败返回 false | 加载二进制字节流 | b ：字节流 |
| Save() | byte[] 成功返回二进制字节流数组，失败返回空。 | 保存为二进制字节流 | 无 |

## EntityInfo类

- Kind: `class`
- API name: `EntityInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/1-EntityInfo%E7%B1%BB.htm
- Content checksum: `331724ae01d889650651fc18b573cb069e05474fc02986aa648ed5b8d603ad9f`

## EntityInfo 类

体图形参数对象

| 接口 | 描述 |
| --- | --- |
| GeomInfo | 几何图形参数基类接口 |

构造函数： public EntityInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| FillColor | int | 可读写，填充颜色 |
| LibID | int | 可读写，系统库的 ID 编号 |
| ObjectOffset | float | 可读写，对象场景偏移 |
| Ovprnt | bool | 可读写，覆盖方式， true/false ，覆盖 / 透明 |
| PatID | int | 可读写，图案编号 , 仅当填充模式为 0( 常规填充 ) 才有意义 |
| TextureScale | float | 可读写，纹理 x 缩放比 |
| TextureScaleY | float | 可读写，纹理 y 缩放比 |
| TransparentColor | short | 可读写，透明度 |
| Type | GeomType | 只读，获取对象几何类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GeomInfo 成功则返回图形参数信息，失败则返回空，可根据几何参数类型强转为相应的图形参数信息。 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功返回 true ；失败返回 false | 加载二进制字节流 | b ：字节流 |
| Save() | byte[] 成功返回二进制字节流数组，失败返回空。 | 保存为二进制字节流 | 无 |

## HTMLAnnInfo类

- Kind: `class`
- API name: `HTMLAnnInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/1-HTMLAnnInfo%E7%B1%BB.htm
- Content checksum: `fb29ac9c46981696608895ae62d56758cb478d0750fcc3798b57ddf81b4a9fd2`

## HTMLAnnInfo 类

HTML 注记参数对象

| 接口 | 描述 |
| --- | --- |
| AnnInfo | 注记类图形信息抽象接口 |
| GeomInfo | 几何图形参数基类接口 |

构造函数： public HTMLAnnInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnnType | AnnType | 只读，几何注记类型 |
| Height | float | 可读写，高度 |
| LibID | int | 可读写，系统库的 ID 编号 |
| Ovprnt | bool | 可读写，覆盖方式，覆盖或透明两种方式 true/false ：当为 true 时则为覆盖，当为 false 时则为透明。 |
| Type | GeomType | 只读，获取对象几何类型 |
| Width | float | 可读写，宽度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GeomInfo 成功则返回图形参数信息，失败则返回空，可根据几何参数类型强转为相应的图形参数信息。 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功返回 true ；失败返回 false | 加载二进制字节流 | b ：字节流 |
| Save() | byte[] 成功返回二进制字节流数组，失败返回空。 | 保存为二进制字节流 | 无 |

## ImageAnnInfo类

- Kind: `class`
- API name: `ImageAnnInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/1-ImageAnnInfo%E7%B1%BB.htm
- Content checksum: `64e39ec9318c3d44f395d301bbe0d58683f51770faf1f28b7a1cf771b66f95b8`

## ImageAnnInfo 类

图像注记参数对象

| 接口 | 描述 |
| --- | --- |
| AnnInfo | 注记类图形信息抽象接口 |
| GeomInfo | 几何图形参数基类接口 |

构造函数： public ImageAnnInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnnType | AnnType | 只读，几何注记类型 |
| Height | float | 可读写，高度 |
| LibID | int | 可读写，系统库的 ID 编号 |
| Ovprnt | bool | 可读写，覆盖方式，覆盖或透明两种方式 true/false ：当为 true 时则为覆盖，当为 false 时则为透明。 |
| Type | GeomType | 只读，获取对象几何类型 |
| Width | float | 可读写，宽度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GeomInfo 成功则返回图形参数信息，失败则返回空，可根据几何参数类型强转为相应的图形参数信息。 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功返回 true ；失败返回 false | 加载二进制字节流 | b ：字节流 |
| Save() | byte[] 成功返回二进制字节流数组，失败返回空。 | 保存为二进制字节流 | 无 |

## LinInfo3D类

- Kind: `class`
- API name: `LinInfo3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/1-LinInfo3D%E7%B1%BB.htm
- Content checksum: `f9718f45339aae47474506b8aae5da56a647175ace686e26cc5ee35bcd0c442e`

## LinInfo3D 类

三维线图形参数对象

| 接口 | 描述 |
| --- | --- |
| GeomInfo | 几何图形参数基类接口 |

构造函数： public LinInfo3D();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| FillColor | int | 可读写，漫反射颜色 |
| LibID | int | 可读写，库 ID |
| SymID | int | 可读写，符号编号 |
| TextureScale | float | 可读写，纹理 x 缩放比 |
| TextureScaleY | float | 可读写，纹理 y 缩放比 |
| TransparentColor | short | 可读写，透明度 |
| Type | GeomType | 只读，类型 |
| Width | float | 可读写，线宽度或半径 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GeomInfo 成功则返回图形参数信息，失败则返回空，可根据几何参数类型强转为相应的图形参数信息。 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功返回 true ；失败返回 false | 加载二进制字节流 | b ：字节流 |
| Save() | byte[] 成功返回二进制字节流数组，失败返回空。 | 保存为二进制字节流 | 无 |

## LinInfoFlag类

- Kind: `class`
- API name: `LinInfoFlag`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/1-LinInfoFlag%E7%B1%BB.htm
- Content checksum: `a4bb3d38f1e88ae8ed5858d5fc79451efbca3e39e55fbd34e0e55709e083f492`

## LinInfoFlag 类

判断是否修改线图形参数类

| 接口 | 描述 |
| --- | --- |
| IGeomInfoFlag | 图形参数修改开关基类接口 |

构造函数： public LinInfoFlag();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AdjustFlag | bool | 可读写，是否修改线形调整方法 |
| HeadType | bool | 可读写，是否修改线头类型 |
| JointType | bool | 可读写，是否修改拐角类型 |
| LibID | bool | 可读写，是否修改库编号 |
| MakeMethod | bool | 可读写，是否修改线形生成方法 |
| OutPenColor1 | bool | 可读写，是否修改外部笔颜色 1 |
| OutPenColor2 | bool | 可读写，是否修改外部笔颜色 2 |
| OutPenColor3 | bool | 可读写，是否修改外部笔颜色 3 |
| OutPenWidth1 | bool | 可读写，是否修改外部笔宽 1 |
| OutPenWidth2 | bool | 可读写，是否修改外部笔宽 2 |
| OutPenWidth3 | bool | 可读写，是否修改外部笔宽 3 |
| Ovprnt | bool | 可读写，是否修改覆盖方式 |
| SymID | bool | 可读写，是否修改符号编号 |
| XScale | bool | 可读写，是否修改 X 系数 |
| YScale | bool | 可读写，是否修改 Y 系数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## LinInfo类

- Kind: `class`
- API name: `LinInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/1-LinInfo%E7%B1%BB.htm
- Content checksum: `46ccee9022319e75cd56cb43f993cdd01c72a9fd4151a7b1f72557491230c366`

## LinInfo 类

线图形参数对象

| 接口 | 描述 |
| --- | --- |
| GeomInfo | 几何图形参数基类接口 |

构造函数： public LinInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AdjustFlg | LinAdjustType | 可读写，线型调整类型 |
| DePntDisOfPnt | byte | 可读写，修饰点与控制点距离 ( 仅 LinStyle=Telegraphic 时有效 ) |
| DePntGap | byte | 可读写，修饰点内间距 ( 仅 LinStyle=Telegraphic 时有效 ) |
| DePntType | LinDePntType | 可读写，修饰点形状 ( 仅 LinStyle=Telegraphic 时有效 ) |
| HeadType | LinHeadType | 可读写，线头类型 (0: 圆头 1: 平头 2: 方头，仅 LinStyle=General 或 Mark 时有效 ) |
| JointType | LinJointType | 可读写，拐角类型 ( 仅 LinStyle=General 或 Mark 时有效 ) |
| LibID | int | 可读写，辅助线型号 |
| LinBodyRatio | byte | 可读写，线中长度百分比 (0~100% ，仅 LinStyle=Arrow 时且为三段变化线有效 ) |
| LineType | LineType | 可读写，线类型 |
| LinHeadRatio | byte | 可读写，线头长度百分比 (0~100% ，仅 LinStyle=Arrow 时且为三段变化线有效 ) |
| LinMode | LineMarkMode | 可读写，标记方式（仅 LinStyle=General 或 Mark 时，设置 adjustflg 高四位，否则无效） |
| LinStyID | int | 可读写，线型号 ( 大于零有意义；小于等于零有特殊意义，会影响线模式 { 常规，渐变，电力，标记，箭头 }) 常规线或标记线： LinStyID>0 ； 渐变线： LinStyID{-1 实线渐变线 -2 虚线渐变线 -3 点线渐变线 } ； 电力线： LinStyID{-11 电力线 -12 通信线 } ； 箭头线： LinStyID{-21 等宽线 -22 渐变线 -23 三段变化线 } |
| LinStyle | LineStyle | 可读写，线模式（渐变线： LinStyID{-1 -2 -3} ； 电力线： LinStyID{-11 -12} ； 箭头线： LinStyID{-21 -22 -23} ； 标记线： LinStyID>0 并且 MarkMode 不为 GeneralMode ； 常规线： LinStyID>0 并且 MarkMode 为 GeneralMode ） |
| LinTailRatio | byte | 可读写，线尾长度百分比 (0~100% ，仅 LinStyle=Arrow 时且为三段变化线有效 ) |
| LinTailType | LinHeadType | 可读写，线尾的样式 ( 仅 LinStyle=Arrow 时有效 ) |
| MakeMethod | LinStyleMakeType | 可读写，线型生成方法 ( 仅 LinStyle=General 或 Mark 时有效 ) |
| OutClr | int[] | 可读写，颜色 , 数组长度为 3(LinStyle 等于： General ， [0]: 线颜色、 [1]: 可变颜色 1 、 [2]: 可变颜色 2 ； Mark ， [0]: 线颜色、 [1]: 子图号、 [2]: 子图颜色 Gradual ， [0]: 线颜色； Telegraphic ， [0]: 主线颜色、 [1]: 修饰点角度、 [2]: 修饰点长度； Arrow ， [0]: 线填充颜色 |
| OutPenW | float[] | 可读写，线宽 , 数组长度为 3(LinStyle 等于： General ， [0]: 线宽、 [1]: 可变线宽 1 、 [2]: 可变线宽 2 ； Mark ， [0]: 线宽、 [1]: 子图线宽、 [2]: 子图大小 Gradual ，在 LinStyID=-2 虚线渐变线或 -3 点线渐变线时有效， [0]: 虚部线宽、 [1]: 实部线宽； Telegraphic ， [0]: 主线宽度； Arrow ， [0]: 线头宽、 [1]: 线中宽 ( 只有 LinStyID=-23 三段变化线有效 ) 、 [2]: 线尾宽 |
| Ovprnt | bool | 可读写，覆盖方式，覆盖或透明两种方式 true/false ：当为 true 时则为覆盖，当为 false 时则为透明。 |
| PntRadius | byte | 可读写，控制点半径 ( 仅 LinStyle=Telegraphic 时有效 ) |
| PntType | LinPntType | 可读写，控制点形状 ( 仅 LinStyle=Telegraphic 时有效 ) |
| Type | GeomType | 只读，获取对象几何类型 |
| XScale | float | 可读写， X 方向的显示系数。 系数值越大，图形显示越大 |
| YScale | float | 可读写， Y 方向的显示系数。 系数值越大，图形显示越大 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GeomInfo 成功则返回图形参数信息，失败则返回空，可根据几何参数类型强转为相应的图形参数信息。 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功返回 true ；失败返回 false | 加载二进制字节流 | b ：字节流 |
| Save() | byte[] 成功返回二进制字节流数组，失败返回空。 | 保存为二进制字节流 | 无 |

## PntInfo3D类

- Kind: `class`
- API name: `PntInfo3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/1-PntInfo3D%E7%B1%BB.htm
- Content checksum: `7e4ac4944faf237259c850773091e377268ae5b229c99c95b78edb117c177c1b`

## PntInfo3D 类

三维点图形参数对象

| 接口 | 描述 |
| --- | --- |
| GeomInfo | 几何图形参数基类接口 |

构造函数： public PntInfo3D();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AngleX | float | 可读写，符号 X 旋转角度 |
| AngleY | float | 可读写，符号 Y 旋转角度 |
| AngleZ | float | 可读写，符号 Z 旋转角度 |
| FillColor | int | 可读写，填充颜色 |
| IsFrontDisplay | bool | 可读写，是否前置显示 |
| LibID | int | 可读写，库 ID |
| ScaleX | float | 可读写，符号 X 缩放比 |
| ScaleY | float | 可读写，符号 Y 缩放比 |
| ScaleZ | float | 可读写，符号 Z 缩放比 |
| SymID | int | 可读写，符号编号 |
| TransparentColor | short | 可读写，透明度 |
| Type | GeomType | 只读，类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GeomInfo 成功则返回图形参数信息，失败则返回空，可根据几何参数类型强转为相应的图形参数信息。 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功返回 true ；失败返回 false | 加载二进制字节流 | b ：字节流 |
| Save() | byte[] 成功返回二进制字节流数组，失败返回空。 | 保存为二进制字节流 | 无 |

## PntInfoFlag类

- Kind: `class`
- API name: `PntInfoFlag`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/1-PntInfoFlag%E7%B1%BB.htm
- Content checksum: `feaf4bd8b56f9752c4525986be9b41fa87356798a3033de676813ade755d7c5d`

## PntInfoFlag 类

判断是否修改点图形参数类

| 接口 | 描述 |
| --- | --- |
| IGeomInfoFlag | 图形参数修改开关基类接口 |

构造函数： public PntInfoFlag();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Angle | bool | 可读写，是否修改角度 |
| BackColor | bool | 可读写，是否修改覆盖的背景颜色 |
| BackExp | bool | 可读写，是否修改范围扩展 |
| FillFlag | bool | 可读写，是否修改自动压背景颜色标志 |
| Height | bool | 可读写，是否修改高度 |
| LibID | bool | 可读写，是否修改库编号 |
| OutPenColor1 | bool | 可读写，是否修改外部笔颜色 1 |
| OutPenColor2 | bool | 可读写，是否修改外部笔颜色 2 |
| OutPenColor3 | bool | 可读写，是否修改外部笔颜色 3 |
| OutPenWidth1 | bool | 可读写，是否修改外部笔宽 1 |
| OutPenWidth2 | bool | 可读写，是否修改外部笔宽 2 |
| OutPenWidth3 | bool | 可读写，是否修改外部笔宽 3 |
| Ovprnt | bool | 可读写，是否修改覆盖方式 |
| SymID | bool | 可读写，是否修改符号编号 |
| Width | bool | 可读写，是否修改宽度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## PntInfo类

- Kind: `class`
- API name: `PntInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/1-PntInfo%E7%B1%BB.htm
- Content checksum: `49b2a99f5ca2d2dcdd74335244c71a36d72558b16d87839cd0d61ef56eec1ea5`

## PntInfo 类

点图形参数对象

| 接口 | 描述 |
| --- | --- |
| GeomInfo | 几何图形参数基类接口 |

构造函数： public PntInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Angle | float | 可读写，点的角度，单位为度 |
| BackClr | int | 可读写，覆盖的背景颜色 ，参考系统颜色库颜色编号 |
| BackExp | float | 可读写，背景的范围扩展 |
| FillFlg | int | 可读写，表示自动压背景颜色标志， 1/0 ：是 / 否。 |
| Height | float | 可读写，点的高度，单位与其所处坐标系单位一致 |
| LibID | int | 可读写，系统库 ID 编号 |
| OutClr | int[] | 可读写，颜色 , 数组长度为 3,OutClr[0]: 子图颜色、 OutClr[1]: 可变颜色 1 、 OutClr[2]: 可变颜色 2 |
| OutPenW | float[] | 可读写，笔宽 , 数组长度为 3,OutPenW[0]: 笔宽、 OutPenW[1]: 可变笔宽 1 、 OutPenW[2]: 可变笔宽 2 |
| SymID | int | 可读写，子图编号 |
| Type | GeomType | 只读，获取对象几何类型 |
| Width | float | 可读写，点宽度，单位与其所处坐标系单位一致 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GeomInfo 成功则返回图形参数信息，失败则返回空，可根据几何参数类型强转为相应的图形参数信息。 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功返回 true ；失败返回 false | 加载二进制字节流 | b ：字节流 |
| Save() | byte[] 成功返回二进制字节流数组，失败返回空。 | 保存为二进制字节流 | 无 |

## RegInfoFlag类

- Kind: `class`
- API name: `RegInfoFlag`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/1-RegInfoFlag%E7%B1%BB.htm
- Content checksum: `8a508b1033aaece6ab525cee28b249cf4503e3f1a6d7e49e2628e3c9563d4b7b`

## RegInfoFlag 类

判断是否修改区图形参数类

| 接口 | 描述 |
| --- | --- |
| IGeomInfoFlag | 图形参数修改开关基类接口 |

构造函数： public RegInfoFlag();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| EndColor | bool | 可读写，是否修改结束填充颜色 |
| FillColor | bool | 可读写，是否修改填充颜色 |
| FillMode | bool | 可读写，是否修改填充模式 |
| FullPatFlag | bool | 可读写，是否修改需要完整的图案填充 |
| LibID | bool | 可读写，是否修改库编号 |
| OutPenWidth | bool | 可读写，是否修改外部笔宽 |
| Ovprnt | bool | 可读写，是否修改覆盖方式 |
| PatAngle | bool | 可读写，是否修改图案角度 |
| PatColor | bool | 可读写，是否修改图案颜色 |
| PatHeight | bool | 可读写，是否修改图案高度 |
| PatWidth | bool | 可读写，是否修改图案宽度 |
| SymID | bool | 可读写，是否修改符号编号 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## RegInfo类

- Kind: `class`
- API name: `RegInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/1-RegInfo%E7%B1%BB.htm
- Content checksum: `775a5cc8b0a9aa54676c199d5b3ced84561dd179a2948e93b6975fe92108ead5`

## RegInfo 类

区图形参数对象

| 接口 | 描述 |
| --- | --- |
| GeomInfo | 几何图形参数基类接口 |

构造函数： public RegInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Angle | float | 可读写，图案角度或渐变角度 , 当填充模式为 0( 常规填充 ) 时 , 表示图案角度 ; 当填充模式为 1( 线性渐变填充 ) 或 2( 矩形渐变填充 ) 时 , 表示渐变角度 ; 当填充模式为 3( 圆形渐变填充 ) 时 , 此属性无意义 |
| EndClr | int | 可读写，终止色 , 仅当填充模式为 1( 线性渐变填充 ) 或 2( 矩形渐变填充 ) 或 3( 圆形渐变填充 ) 时才有意义 |
| FillClr | int | 可读写，填充色或起始色 , 当填充模式为 0( 常规填充 ) 时 , 表示区填充色 ; 当填充模式为 1( 线性渐变填充 ) 或 2( 矩形渐变填充 ) 或 3( 圆形渐变填充 ) 时 , 表示起始色 |
| FillMode | int | 可读写，填充模式 ,0: 常规填充、 1: 线性渐变填充、 2: 矩形渐变填充、 3: 圆形渐变填充 |
| FullPatFlg | bool | 可读写，是否需要完整图案填充。 >=1 ：需要 ； <=0 ：不需要。 |
| LibID | int | 可读写，库 ID |
| OutPenW | float | 可读写，图案笔宽 , 仅当填充模式为 0( 常规填充 ) 才有意义 |
| PatClr | int | 可读写，图案颜色 , 仅当填充模式为 0( 常规填充 ) 才有意义 |
| PatHeight | float | 可读写，图案高 , 仅当填充模式为 0( 常规填充 ) 才有意义 |
| PatID | int | 可读写，图案编号 , 仅当填充模式为 0( 常规填充 ) 才有意义 |
| PatWidth | float | 可读写，图案宽 , 仅当填充模式为 0( 常规填充 ) 才有意义 |
| Transparency | sbyte | 可读写，透明度 ( 值为 0-100) |
| Type | GeomType | 只读，获取对象几何类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GeomInfo 成功则返回图形参数信息，失败则返回空，可根据几何参数类型强转为相应的图形参数信息。 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功返回 true ；失败返回 false | 加载二进制字节流 | b ：字节流 |
| Save() | byte[] 成功返回二进制字节流数组，失败返回空。 | 保存为二进制字节流 | 无 |

## SurfaceInfo类

- Kind: `class`
- API name: `SurfaceInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/1-SurfaceInfo%E7%B1%BB.htm
- Content checksum: `c19876be5d1c6a2f9cd169867bfe006f0addde16ab8323bc4642cb1224150c4b`

## SurfaceInfo 类

面图形参数对象 (3D)

| 接口 | 描述 |
| --- | --- |
| GeomInfo | 几何图形参数基类接口 |

构造函数： public SurfaceInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| FillColor | int | 可读写，填充颜色 |
| LibID | int | 可读写，系统库的 ID 编号 |
| ObjectOffset | float | 可读写，对象场景偏移 |
| PatID | int | 可读写，图案编号 , 仅当填充模式为 0( 常规填充 ) 才有意义 |
| TextureScale | float | 可读写，纹理 x 缩放比 |
| TextureScaleY | float | 可读写，纹理 y 缩放比 |
| TransparentColor | short | 可读写，透明度 |
| Type | GeomType | 只读，获取对象几何类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GeomInfo 成功则返回图形参数信息，失败则返回空，可根据几何参数类型强转为相应的图形参数信息。 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功返回 true ；失败返回 false | 加载二进制字节流 | b ：字节流 |
| Save() | byte[] 成功返回二进制字节流数组，失败返回空。 | 保存为二进制字节流 | 无 |

## TextAnnInfo类

- Kind: `class`
- API name: `TextAnnInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/1-TextAnnInfo%E7%B1%BB.htm
- Content checksum: `5ff4e7f67b6bbd89dd79a60b66297666683b3aa9c4a5fde6f255e57d8d2fff75`

## TextAnnInfo 类

Text 注记参数对象

| 接口 | 描述 |
| --- | --- |
| AnnInfo | 注记类图形信息抽象接口 |
| GeomInfo | 几何图形参数基类接口 |

构造函数： public TextAnnInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Angle | float | 可读写，字串角度 |
| AnnType | AnnType | 只读，注记类型 |
| Back | bool | 可读写，是否设置背景 |
| BackClr | int | 可读写，背景颜色或轮廓颜色 |
| BackExp | float | 可读写，背景扩展或轮廓宽度 |
| Bold | float | 可读写，粗体 |
| Chnt | int | 可读写，西文字体 |
| Color | int | 可读写，颜色 |
| FontAngle | float | 可读写，字角度 |
| Height | float | 可读写，高度 |
| Hollow | bool | 可读写，空心 |
| Ifnt | int | 可读写，中文字体 |
| Ifnx | int | 可读写，字形 ,0: 正体 1: 左斜 2: 右斜 3: 左耸 4: 右耸 |
| IsFilled | bool | 可读写，是否自动压背景颜色 |
| IsHzpl | bool | 可读写，排列方式 ,true: 水平排列 ,false: 垂直排列 |
| Italic | bool | 可读写，是否倾斜 |
| ItalicType | TextItalicType | 可读写，倾斜方式 |
| LibID | int | 可读写，库 ID, 该属性对注记无效 |
| OffsetX | float | 可读写， X 方向的偏移 |
| OffsetY | float | 可读写， Y 方向的偏移 |
| OutLine | bool | 可读写，是否设置轮廓 |
| Shadow | bool | 可读写，阴影 |
| Space | float | 可读写，间隔值 |
| StrikeOut | bool | 可读写，删除线 |
| Type | GeomType | 只读，获取对象几何类型 |
| UnderLine | bool | 可读写，下划线 |
| Width | float | 可读写，宽度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GeomInfo 成功则返回图形参数信息，失败则返回空，可根据几何参数类型强转为相应的图形参数信息。 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Load( byte[] b ) | bool 成功返回 true ；失败返回 false | 加载二进制字节流 | b ：字节流 |
| Save() | byte[] 成功返回二进制字节流数组，失败返回空。 | 保存为二进制字节流 | 无 |

## AnnInfo接口

- Kind: `interface`
- API name: `AnnInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/2-AnnInfo%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `fc44596e5e4d3db07370e3ff406eb84d8648c96097359348c0b46c022e5eb156`

## AnnInfo 接口

注记类图形信息抽象接口

| 接口 | 描述 |
| --- | --- |
| GeomInfo | 几何图形参数基类接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnnType | AnnType | 只读，注记类型 |

## GeomInfo接口

- Kind: `interface`
- API name: `GeomInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/2-GeomInfo%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `be81dfb74b0836f19d8424d6018ff02d75c47cc627bfdedbd79debed64e3d89d`

## GeomInfo 接口

几何图形参数基类接口

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| LibID | int | 可读写，库 ID |
| Ovprnt | bool | 可读写，覆盖方式，覆盖或透明两种方式 true/false ：当为 true 时则为覆盖，当为 false 时则为透明。 |
| Type | GeomType | 只读，获取对象几何类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GeomInfo 成功则返回图形参数信息，失败则返回空，可根据几何参数类型强转为相应的图形参数信息。 | 复制 | 无 |
| Load( byte[] b ) | bool 成功返回 true ；失败返回 false | 加载二进制字节流 | b ：字节流 |
| Save() | byte[] 成功返回二进制字节流数组，失败返回空。 | 保存为二进制字节流 | 无 |

## IGeomInfoFlag接口

- Kind: `interface`
- API name: `IGeomInfoFlag`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/2-IGeomInfoFlag%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `515cdc7a29fdc3a81e53f66a5f060a34dbf67715ede6d4eb91430bc4ba65c35f`

## IGeomInfoFlag 接口

图形参数修改开关基类接口

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| LibID | bool | 可读写，是否修改库编号 |
| Ovprnt | bool | 可读写，是否修改覆盖方式 |
| SymID | bool | 可读写，是否修改符号编号 |

## LinAdjustType枚举

- Kind: `enum`
- API name: `LinAdjustType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/4-LinAdjustType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `541d0c2cbbcfed6cd297e8be720a99fe57e4655deba481fc659b4ad63fa13fd1`

## LinAdjustType 枚举

线型调整方法枚举

### 成员

| 成员 | 说明 |
| --- | --- |
| Adjust | 调整 |
| NoAdjust | 不调整 |

## LinDePntType枚举

- Kind: `enum`
- API name: `LinDePntType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/4-LinDePntType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `7b50658d64fa541855009c181e709650853db41b61ab1cf4de2a3f7645da1b22`

## LinDePntType 枚举

修改线形状，如单箭头、双箭头等。

### 成员

| 成员 | 说明 |
| --- | --- |
| Arrow | 单箭头 |
| DoubleArrow | 双箭头 |
| None | 无 |

## LineMarkMode枚举

- Kind: `enum`
- API name: `LineMarkMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/4-LineMarkMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `b809c30e29df0f2ac4aaf1cd17dac28a1f8ae5b6e26fb0bf9a83e077bf513213`

## LineMarkMode 枚举

线型标记枚举

### 成员

| 成员 | 说明 |
| --- | --- |
| BeginAndEndMarkMode | 始终点标记 |
| BeginMarkMode | 始点标记 |
| EndMarkMode | 终点标记 |
| EveryOneMarkMode | 每个坐标点标记 |
| GeneralMode | 常规 |
| MiddleMarkMode | 中点标记 |
| MiddleOfTwoMarkMode | 两点间中点标记 |

## LineStyle枚举

- Kind: `enum`
- API name: `LineStyle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/4-LineStyle%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `fd870995253c967aa88dbf8142592dfc971661483b84663ae4bda06a9997a03d`

## LineStyle 枚举

线模式，如箭头线、常规线、渐变线、标记线、电力线等。

### 成员

| 成员 | 说明 |
| --- | --- |
| Arrow | 箭头线 |
| General | 常规线 |
| Gradual | 渐变线 |
| Mark | 标记线 |
| Telegraphic | 电力线 |

## LineType枚举

- Kind: `enum`
- API name: `LineType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/4-LineType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `d0f8ccd69870df8728cefd511ee31f966340f3eceda38bc79663ed807217d06f`

## LineType 枚举

线类型

### 成员

| 成员 | 说明 |
| --- | --- |
| BreakLin | 折线 |
| SmoothLin | 光滑线 |

## LinHeadType枚举

- Kind: `enum`
- API name: `LinHeadType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/4-LinHeadType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `1c6663ce15ee495e04e7d42a7227433df3ad66c8a6e149820f7da415b231637e`

## LinHeadType 枚举

线头类型枚举定义

### 成员

| 成员 | 说明 |
| --- | --- |
| Butt | 尖头 |
| Round | 圆头 |
| Square | 平头 |

## LinJointType枚举

- Kind: `enum`
- API name: `LinJointType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/4-LinJointType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `1c9ba6935f1fb309e9cccaf13d9003e8a03bf5d6ea92f53f96687ad04752ae13`

## LinJointType 枚举

线拐角类型枚举

### 成员

| 成员 | 说明 |
| --- | --- |
| Butt | 尖角 |
| Round | 圆角 |
| Square | 平角 |

## LinPntType枚举

- Kind: `enum`
- API name: `LinPntType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/4-LinPntType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `f91067da7adfe15d106875907aa3f0724cfd1582da90075698b2084658a43f5f`

## LinPntType 枚举

控制点形状

### 成员

| 成员 | 说明 |
| --- | --- |
| Circle | 实心圆 |
| None | 无 |
| UnCircle | 空心圆 |

## LinStyleMakeType枚举

- Kind: `enum`
- API name: `LinStyleMakeType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/4-LinStyleMakeType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `d3bda7ada95d66890ba68bcbf227999d8020a714a2a88ae5fb46452c7965d079`

## LinStyleMakeType 枚举

线型生成方法

### 成员

| 成员 | 说明 |
| --- | --- |
| Bypoint | 按控制点生成线型 |
| Byrule | 规律性生成线型 |

## TextItalicType枚举

- Kind: `enum`
- API name: `TextItalicType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Info/4-TextItalicType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `91b2962fc1b4080aa6df32647740fd546ff72ee0c08661d798be9a7ad124b394`

## TextItalicType 枚举

字形倾斜方式枚举

### 成员

| 成员 | 说明 |
| --- | --- |
| LeftItalic | 左斜 |
| LeftTowerAloft | 左耸 |
| Normal | 正体 |
| RightItalic | 右斜 |
| RightTowerAloft | 右耸 |
