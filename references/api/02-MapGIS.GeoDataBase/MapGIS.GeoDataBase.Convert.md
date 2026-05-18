# MapGIS.GeoDataBase.Convert

- Assembly: `02-MapGIS.GeoDataBase`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoDataBase.Convert命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoDataBase.Convert`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/0-MapGIS.GeoDataBase.Convert%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `7bdf4bdf2c3c006ffd5dcd647e56258e366c49925170d78fbcd0e7420a07f0a9`

# MapGIS.GeoDataBase.Convert 命名空间

数据转换组件，包括其他数据源的数据导入到平台数据、平台数据导出为其他数据源的数据、以及平台之间数据的转换功能

| 类 | 说明 |
| --- | --- |
| ConvertFieldInfo | 字段信息 |
| DataConvert | 数据转换 |
| DataConvertCommonFun | 数据库转换合法性检查类 |
| FeatureInfo | 要素类型信息 |
| MPDNativeInterface | 处理信息，注册回调函数 |
| SeparatorStru | 分隔符结构 |
| TableInfo | 表格信息 |
| Txt27xParamStruct | txt 转 7x 参数结构 |

| 委托 | 说明 |
| --- | --- |
| MPDNativeInterface.ProcCustomEvent | 处理自定义事件 |
| MPDNativeInterface.ProcCvtInfo | 处理已转换实体信息 |
| MPDNativeInterface.ProcLogInfo | 处理日志信息 |

| 枚举 | 说明 |
| --- | --- |
| ADODataType | 数据类型 |
| CADBlockProc | CAD 块实体处理类型 |
| ConvertOptionType | 设置数据转换选项类型 |
| DestInfoType | 目标信息类型 |
| RtnErrInfoType | 返回错误信息的类型 |
| SeparatorType | 分隔符类型 |
| SourceInfoType | 源信息类型 |

## ConvertFieldInfo类

- Kind: `class`
- API name: `ConvertFieldInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/1-ConvertFieldInfo%E7%B1%BB.htm
- Content checksum: `efb80c0d25394ba703e02462c59faf4d2fbd636df2e519359cfb538dd779293d`

## ConvertFieldInfo 类

字段信息

构造函数： public ConvertFieldInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| adoFldType | ADODataType | 可读写，字段类型 (ADO 类型 ) |
| bImport | bool | 可读写，是否参与转换 |
| bIsNull | bool | 可读写，字段是否为空 |
| byteLength | int | 可读写，字节长度 |
| fldName | string | 可读写，字段名称 |
| fldNameSrc | string | 可读写，源字段名，用于界面显示 |
| fldType | FieldType | 可读写，跟 70 相对应的字段类型 |
| fldTypeName | string | 可读写，字段类型字符串 ( 导出时用 ) |
| mskLength | int | 可读写，字符长度（初始化为 0 ） |
| pointLength | int | 可读写，小数位数（初始化为 0 ） |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | void | 销毁对象 | 无 |

## DataConvertCommonFun类

- Kind: `class`
- API name: `DataConvertCommonFun`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/1-DataConvertCommonFun%E7%B1%BB.htm
- Content checksum: `3a683dbcaf80c27a7512770db0f5bbac653cd27af9927a6a41ea6a88c7a20b27`

## DataConvertCommonFun 类

数据库转换合法性检查类

构造函数： public DataConvertCommonFun();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static CheckAccessNameValidity( string name ) | RtnErrInfoType 相应的错误类型 | 导出到 ACCESS 数据库时 , 检查字段名合法性 | name ：字段名 |
| static CheckAccessTbNameValidity( string name ) | RtnErrInfoType 相应的错误类型 | 导出到 ACCESS 数据库时 , 检查表名合法性 | name ：表名 |
| static CheckExcelNameValidity( string name ) | RtnErrInfoType 相应的错误类型 | 导出到 Excel 时 , 检查字段名合法性 | name ：字段名 |
| static CheckExcelTbNameValidity( string name ) | RtnErrInfoType 相应的错误类型 | 导出到 Excel 数据库时 , 检查表名合法性 | name ：表名 |
| static CheckFoxProNameValidity( string name ) | RtnErrInfoType 相应的错误类型 | 导出到 FoxPro 数据库时 , 检查字段名合法性 | name ：字段名 |
| static CheckFoxProTbNameValidity( string name ) | RtnErrInfoType 相应的错误类型 | 导出到 FoxPro 数据库时 , 检查表名合法性 | name ：表名 |
| static CheckOracleNameValidity( string name ) | RtnErrInfoType 相应的错误类型 | 导出到 Oracle 数据库时 , 检查字段名合法性 | name ：字段名 |
| static CheckOraTbNameValidity( string name ) | RtnErrInfoType 相应的错误类型 | 导出到 Oracle 数据库时 , 检查表名合法性 | name ：表名 |
| static CheckSQLServerNameValidity( string name ) | RtnErrInfoType 相应的错误类型 | 导出到 SQLServer 数据库时 , 检查字段名合法性 | name ：字段名 |
| static CheckSqlTbNameValidity( string name ) | RtnErrInfoType 相应的错误类型 | 导出到 SQLServer 数据库时 , 检查表名合法性 | name ：表名 |
| static GetFieldTypeName( FieldType fieldType ) | string 字段类型名 | 获取字段类型名 | fieldType ：字段类型 |
| static Parse6xPrj( string mpjPath ) | string[] 返回 6x 文件路径数组 | 获取 mpj 中的 6x 文件路径 | mpjPath ： mpj 路径 |
| static ParseCoverageCatalog( string strSrcPath ) | string[] 返回当前目录下包含的 coverage 文件路径数组 | 获取当前目录下所包含的 coverage 文件目录路径 | strSrcPath ：目录路径 |

## DataConvert类

- Kind: `class`
- API name: `DataConvert`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/1-DataConvert%E7%B1%BB.htm
- Content checksum: `875acb055a03997edaf9567d61c5a56954da10619a2fa45762cee266cf1b153e`

## DataConvert 类

数据转换类

构造函数： public DataConvert();

构造函数： public DataConvert(int lNum, bool __unnamed001);

| 参数 | 描述 |
| --- | --- |
| lNum |  |
| __unnamed001 |  |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Close() | int 成功 / 失败 大于 0/ 小于等于 0 | 转换完成，关闭转换对象 | 无 |
| Convert () | int 成功 / 失败 大于 0/ 小于等于 0 | 数据转换 | 无 |
| Dispose() | void | 销毁对象 | 无 |
| GetDestAttStru( Fields attStru ) | int 成功 / 失败 大于 0/ 小于等于 0 | 获取目标数据信息 | attStru ：属性结构 |
| GetDestInfo( DestInfoType infoType, object obj ) | int 成功 / 失败 大于 0/ 小于等于 0 | 获取目标数据信息 | infoType ：目标信息类型 obj ：目标数据信息 |
| GetDestObjCount() | int 成功 / 失败 大于 0/ 小于等于 0 | 获取目标数据对象个数 | 无 |
| GetSourceAttStru( Fields attStru ) | int 成功 / 失败 大于 0/ 小于等于 0 | 获取源数据属性结构 | attStru ：属性结构 |
| GetSourceInfo( SourceInfoType infoType, object obj ) | int 成功 / 失败 大于 0/ 小于等于 0 | 获取源数据信息 , 当转换表格时 Object 参数接收外部 TableInfo 对象， 当转换 shp 等外部数据时， Object 参数接收外部创建的 FeatureInfo 对象，来获得数据要素类型 | infoType: 数据源类型 obj: 该参数为通用接口，存储数据源相应属性信息 |
| GetSourceObjCount() | int 成功返回个数，失败返回小于等于 0 | 获取源数据对象个数 | 无 |
| OpenDestination( IBasCls derivedCls ) | int 成功返回大于 0 ，失败返回小于等于 0 | 重载 . 设置目标数据接口 | derivedCls ：地理类对象基类接口 , 根据实际的情况转换成相应的派生类 |
| OpenDestination( SFeatureCls hSFClsPnt, SFeatureCls hSFClsLin, SFeatureCls hSFClsReg, AnnotationCls hAnnCls ) | int 成功返回大于 0 ，失败返回小于等于 0 | 重载 . 设置目标数据接口 | hSFClsPnt ：点简单要素类 hSFClsLin ：线简单要素类 hSFClsReg ：区简单要素类 hAnnCls ：注记类 |
| OpenDestination( short ai ) | int 成功返回大于 0 ，失败返回小于等于 0 | 重载 . 设置目标数据接口 | ai ： 6x 的工作区 |
| OpenDestination( string dstData ) | int 成功返回大于 0 ，失败返回小于等于 0 | 重载 . 设置目标数据接口 | dstData ：目标数据文件路径 |
| OpenSource( IBasCls derivedCls ) | int 成功返回大于 0 ，失败返回小于等于 0 | 重载 . 设置原始数据接口 | derivedCls: 地理类对象基类接口 , 根据实际的情况转换成相应的派生类 |
| OpenSource( RecordSet hRecordSet ) | int 成功返回大于 0 ，失败返回小于等于 0 | 重载 . 设置原始数据接口 | hRecordSet ：数据集 |
| OpenSource( short ai ) | int 成功返回大于 0 ，失败返回小于等于 0 | 重载 . 设置原始数据接口 | ai ： 6x 的工作区 |
| OpenSource( string srcData ) | int 成功返回大于 0 ，失败返回小于等于 0 | 重载 . 设置原始数据接口 | srcData: 原始数据 |
| SetAppendMode() | int 成功返回大于 0 ，失败返回小于等于 0 | 设置附加模式 | 无 |
| SetCopyMode() | int 成功返回大于 0 ，失败返回小于等于 0 | 设置复制模式 | 无 |
| SetExtractCondition( QueryDef hQueryCondition ) | int 成功返回大于 0 ，失败返回小于等于 0 | 设置提取条件（不作任何设置，默认提取全部实体） | hQueryCondition ：查询条件 |
| SetOption( ConvertOptionType optionType, object obj ) | int 成功返回大于 0 ，失败返回小于等于 0 | 设置转换选项 示例请参考 DataConvert 类的 Convert 方法 | optionType: 转换选项类型 obj: 转换对象 |
| SetProcessCallback( LogEventReceiver hCallBackProc ) | int 成功返回大于 0 ，失败返回小于等于 0 | 设置转换回调函数 | hCallBackProc: 处理信息，注册回调函数 |

### 示例

#### Convert 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoDataBase.Convert; // 定义变量 Server Svr = null ; DataBase GDB = null ; // 初始化数据源 Svr = new Server(); // 连接数据源 , 打开数据库 bool brtn = Svr.Connect( "MapGISLocal" , "" , "" ); if (brtn) { MessageBox.Show( " 连接数据源失败 " ); return ; } GDB = Svr.OpenGDB( "Develop" ); // 设置转换后要素类的名称 SFeatureCls pntsfcls = new SFeatureCls(GDB); SFeatureCls linsfcls = new SFeatureCls(GDB); SFeatureCls regsfcls = new SFeatureCls(GDB); AnnotationCls Anncls = new AnnotationCls(GDB); string pntName = "convert_pnt" ; string linName = "convert_lin" ; string regName = "convert_reg" ; string annName = "convert_ann" ; // 创建转换后的要素类 pntsfcls.Create(pntName, GeomType.Pnt, 0, 0, null ); linsfcls.Create(linName, GeomType.Lin, 0, 0, null ); regsfcls.Create(regName, GeomType.Reg, 0, 0, null ); Anncls.Create(annName, AnnType.Text, 0, 0, null ); if (pntsfcls == null || linsfcls == null || Anncls == null || regsfcls == null ) return ; // 设置转换类型 DataConvert DataCvr = new DataConvert(); DataCvr.SetOption(ConvertOptionType.OPT_DXF_BLKPROC, true ); // 打开 DXF 文件的绝对路径 string Str = @"C:\temp.dxf" ; // 打开源数据和目的数据 , 打开目的数据的时候 , 一定要打开 4 个不为空的要素类 int sur = DataCvr.OpenSource(Str); int des = DataCvr.OpenDestination(pntsfcls, linsfcls, regsfcls, Anncls); // 控制是否转换成功 bool rtn = false ; if (sur > 0 && des > 0) { // 转换数据 rtn = DataCvr.Convert() > 0; if (rtn) MessageBox.Show( " 数据迁移成功 " ); else MessageBox.Show( " 数据转换失败 " ); } // 关闭数据，成功转换后有可能 4 个要素类中有为空的要素类 , 此时可以通过判断类中对象的数目来进行有目的的删除 pntsfcls.Close(); linsfcls.Close(); regsfcls.Close(); Anncls.Close(); GDB.Close(); svr.DisConnect(); |

备注

1. 当进行 DXF 、 MIF 、 E00 、 SHP 、 VCT 转换到平台数据时，需要将 4 个要素类都要进行创建，不能传入空值。

2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

3. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

## FeatureInfo类

- Kind: `class`
- API name: `FeatureInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/1-FeatureInfo%E7%B1%BB.htm
- Content checksum: `69729d081a37d1d098903ecd75a389381a1a2f0b103ad62956bf07ff0d6ed9f0`

## FeatureInfo 类

要素类型信息

构造函数： public FeatureInfo();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| geoType | GeomType | 几何类类型 |

## MPDNativeInterface类

- Kind: `class`
- API name: `MPDNativeInterface`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/1-MPDNativeInterface%E7%B1%BB.htm
- Content checksum: `51ff2f77a8ba12a0c2c7db8562c1de19c6f5bfca707e3d1b8f89c15484fef9bf`

## MPDNativeInterface 类

处理信息，注册回调函数

构造函数： public MPDNativeInterface();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | void | 销毁对象 | 无 |
| RegisterCallback() | void | 注册回调函数 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public ProcCustomEvent CustomEventCallback | 自定义事件回调 | 无 |
| public ProcCvtInfo CvtInfoCallback | 已转换实体信息回调 | 无 |
| public ProcLogInfo LogInfoCallback | 日志信息回调 | 无 |

## SeparatorStru类

- Kind: `class`
- API name: `SeparatorStru`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/1-SeparatorStru%E7%B1%BB.htm
- Content checksum: `14dc42788216519335ef8d1d36fa0241386f0b4cea69f2407524adcd655d4566`

## SeparatorStru 类

分隔符结构

构造函数： public SeparatorStru();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| ch | sbyte | 其他符号 |
| comma | bool | 逗号 |
| other | bool | 其他 |
| semi | bool | 分号 |
| space | bool | 空格 |
| suc | bool | 连续分分隔符号参与分隔 |
| tab | bool | TAB 键 |

## TableInfo类

- Kind: `class`
- API name: `TableInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/1-TableInfo%E7%B1%BB.htm
- Content checksum: `d655fcff21e9d016d8f3edd41411f313cb248e00284208056d0bb538979637f5`

## TableInfo 类

表格信息

构造函数： public TableInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| fldNum | int | 可读写，字段数目 |
| ptStru | Fields | 可读写，属性结构 |
| sepNo | SeparatorType | 只读， txt 导入导出时，选择的分隔符编号， 0 逗号， 1 分号， 2 tab 符号 |
| strTabNameArr | List<string> | 可读写，当前数据库已经存在的表名 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | void | 销毁对象 | 无 |
| GetConvertFieldInfo(int index) | ConvertFieldInfo | 获取转换字段信息 | index ：索引 |

## Txt27xParamStruct类

- Kind: `class`
- API name: `Txt27xParamStruct`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/1-Txt27xParamStruct%E7%B1%BB.htm
- Content checksum: `b99ce6fd239c7e0eac7cece3be5c5446205edee45a91212e168b6e1ab17a951e`

## Txt27xParamStruct 类

txt 转 7x 参数结构

构造函数： public Txt27xParamStruct();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| attNameNum | int | 可读写，属性名称所在行编号 |
| destClsType | int | 可读写，目的类类型： 0- 要素类、 1- 简单要素类 |
| destProjTrans | SRefData | 可读写，目的参照系 |
| dimNum | int | 可读写，维数 |
| editStartX | string | 可读写，编辑起始坐标：横坐标 |
| editStartY | string | 可读写，编辑起始坐标：纵坐标 |
| fieldNameArr | List<string> | 可读写，属性字段名 |
| fieldTypeArr | List<int> | 可读写，属性字段类型 |
| genLineStatus | int | 可读写， 0: 不生成线 1: 生成线 |
| lineAttPosNum | int | 可读写，图元属性位置 |
| lineSeparator | string | 可读写，线分隔符 |
| linInfo | LinInfo | 可读写，线图形参数 |
| pntInfo | PntInfo | 可读写，点图形参数 |
| projStatus | int | 可读写， 0: 不启用投影变换 1: 启用投影变换 |
| projTrans | SRefData | 可读写，源参照系 |
| readType | int | 可读写，读取文件类型 |
| separator | string | 可读写，指定分隔符 |
| sepStru | SeparatorStru | 可读写，分隔符号 |
| skipLess | int | 可读写，保留单列忽略单列 |
| startLine | int | 可读写，起始行 |
| str7xName | string | 可读写， 7x 类名 |
| strDestPath | string | 可读写，目的路径 |
| strSrcPath | string | 可读写，源路径 |
| x | int | 可读写，横坐标个数 |
| y | int | 可读写，纵坐标个数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | void | 销毁对象 | 无 |

## MPDNativeInterface.ProcCustomEvent委托

- Kind: `delegate`
- API name: `MPDNativeInterface.ProcCustomEvent`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/3-MPDNativeInterface.ProcCustomEvent%E5%A7%94%E6%89%98.htm
- Content checksum: `c58f76521ef2049ea092d01815c8795a37426674c99c5d2baf7eb9322340a4c2`

## MPDNativeInterface.ProcCustomEvent 委托

处理自定义事件

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate ProcCustomEvent( int etType, string etVal, int etLeng ) | int | 含义由功能调用者决定 | etType: 自定义事件类型 etVal: 自定义事件值地址 etLeng: 自定义事件值内存长度 |

## MPDNativeInterface.ProcCvtInfo委托

- Kind: `delegate`
- API name: `MPDNativeInterface.ProcCvtInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/3-MPDNativeInterface.ProcCvtInfo%E5%A7%94%E6%89%98.htm
- Content checksum: `ab18857226eeb7d1b070d30ed57252629b31810f496409184798e4d9e99645ce`

## MPDNativeInterface.ProcCvtInfo 委托

处理已转换实体信息

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate ProcCvtInfo( int cvtnum, int minfo ) | int | 处理已转换实体信息 | cvtnum: 已转换实体数目 minfo: 附加信息（不特别说明，表示转换失败的实体数目） |

## MPDNativeInterface.ProcLogInfo委托

- Kind: `delegate`
- API name: `MPDNativeInterface.ProcLogInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/3-MPDNativeInterface.ProcLogInfo%E5%A7%94%E6%89%98.htm
- Content checksum: `cb77e59bfd8c67fc80219a81cc49feb6bb548036afe320cea79ccb3a6c5771a9`

## MPDNativeInterface.ProcLogInfo 委托

处理日志信息

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate ProcLogInfo( string strLog ) | int | 处理日志信息 | strLog: 最新的日志信息 |

## ADODataType枚举

- Kind: `enum`
- API name: `ADODataType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/4-ADODataType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `96a94de811b123ab88776a84d1ac2f743d45f04e912ad2634bd3db465aeacbed`

## ADODataType 枚举

数据类型

### 成员

| 成员 | 说明 |
| --- | --- |
| AdoArray | 8192 |
| AdoBigInt | 20 |
| AdoBinary | 128 |
| AdoBoolean | 11 |
| AdoBSTR | 8 |
| AdoChapter | 136 |
| AdoChar | 129 |
| AdoCurrency | 6 |
| AdoDate | 7 |
| AdoDBDate | 133 |
| AdoDBTime | 134 |
| AdoDBTimeStamp | 135 |
| AdoDecimal | 14 |
| AdoDouble | 5 |
| AdoEmpty | 0 |
| AdoError | 10 |
| AdoFileTime | 64 |
| AdoGUID | 72 |
| AdoIDispatch | 9 |
| AdoInteger | 3 |
| AdoIUnknown | 13 |
| AdoLongVarBinary | 205 |
| AdoLongVarChar | 201 |
| AdoLongVarWChar | 203 |
| AdoNumeric | 131 |
| AdoPropVariant | 138 |
| AdoSingle | 4 |
| AdoSmallInt | 2 |
| AdoTinyInt | 16 |
| AdoUnsignedBigInt | 21 |
| AdoUnsignedInt | 19 |
| AdoUnsignedSmallInt | 18 |
| AdoUnsignedTinyInt | 17 |
| AdoUserDefined | 132 |
| AdoVarBinary | 204 |
| AdoVarChar | 200 |
| AdoVariant | 12 |
| AdoVarNumeric | 139 |
| AdoVarWChar | 202 |
| AdoWChar | 130 |

## CADBlockProc枚举

- Kind: `enum`
- API name: `CADBlockProc`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/4-CADBlockProc%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `fd19861de05cafe2a96d87c99f237c2116ccdf6d0a60a9003782d80437e2d485`

## CADBlockProc 枚举

CAD 块实体处理类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Explode | 分解为子实体 |
| Symbol | 作为子图符号 |

## ConvertOptionType枚举

- Kind: `enum`
- API name: `ConvertOptionType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/4-ConvertOptionType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `42500525617e91f58c4370695380b9cf2d6bcd816f98a190f8946912886e7fd7`

## ConvertOptionType 枚举

设置数据转换选项类型

### 成员

| 成员 | 说明 |
| --- | --- |
| OPT_6TO7 | 6x 数据以全局 URL 定位方式上载 , 第二个参数类型 :Long |
| OPT_6X_PROC_I64FLD | 设置 70 数据中 int64 类型数据在 6x 数据中处理方式 , 在 SetOption() 中传入第二个参数类型 :Int32,0 表示将 int64 类型字段转换为字符串字段 ,1 表示删除该 int64 类型字段 |
| OPT_7XTO6XSRSID | 7x 到 6x 时空间参照系 ID, 在 SetOption() 中传入第二个参数类型 :Int32 |
| OPT_ARCGEO | ArcGIS MDB 转换工具传递的宏 |
| OPT_BATINSERT | 上载、迁移、追加到 Oracle 数据源时设置此参数可以保证图幅 , 第二个参数类型 :Long |
| OPT_CAD_VERSION | 设置导出的 CAD 文件的版本号，在 SetOption() 中传入第二个参数类型 :String,2013 表示 CAD2013 版本， 2010 表示 CAD2010 版本， 2007 表示 CAD2007 版本， 2004 表示 CAD2004 版本， 2000 表示 CAD2000 版本 |
| OPT_CHECK_STR | 设置字符串右截位处理标识 , 在 setOption() 中传入第二个参数类型 :Boolean |
| OPT_CLS_RENAME | 修改导出文件中的类名，在 SetOption() 中传入第二个参数类型 :MPDC_NAME_MAP |
| OPT_CLUSTERNDX | 上载聚集索引 , 在 SetOption() 中传入第二个参数类型 :Boolean |
| OPT_CONVTABLE | 表格数据转换 , 在 SetOption() 中传入第二个参数类型 :TableInfo |
| OPT_CONVTABLE_SETFLD | 设置表格字段 , 在 SetOption() 中传入第二个参数类型 :TableInfo |
| OPT_COORDS_ORDER | 设置导出 GML 时，空间信息坐标的输出顺序 , 在 SetOption() 中传入第二个参数类型 :Boolean |
| OPT_COV_INFO | 设置是否由用户设置图形参数信息 , 在 SetOption() 中传入第二个参数类型 :Bool |
| OPT_COV_MAPLAYER | 设置是否处理图幅号信息 , 在 Setoption() 中传入第二个参数类型 :Boolean |
| OPT_CVTLAYERINFO | 上载图形信息 , 在 SetOption() 中传入第二个参数类型 :Boolean |
| OPT_DGN_MAPFILE | Dgn 文件路径 , 在 SetOption() 中传入第二个参数类型 :String |
| OPT_DIR | 迁移操作目的数据源是 ArcGIS 中间件时是否纠正区弧段绕排方向默认纠正，用于判断中间件数据库类型 , 第二个参数类型 :Long |
| OPT_DWG_VISIBILITY | 设置是否导入 DWG 数据是否导入不可见图层，在 SetOption() 中传入第二个参数类型 :bool,true 表示导入不可见图层， false 表示不导入不可见图层 |
| OPT_DXF_ADJUST_FONT | 调整字体 , 在 SetOption() 中传入第二个参数类型 :Boolean |
| OPT_DXF_ADJUST_POS | 调整字体位置 , 在 SetOption() 中传入第二个参数类型 :Boolean |
| OPT_DXF_BLKPROC | 设置导入 dxf 文件时块实体的处理策略 ( 默认为将块转换为子图 ), 在 SetOption() 中传入第二个参数类型 Boolean |
| OPT_DXF_MAPFILE | AutoCAD 文件路径 , 在 SetOption() 中传入第二个参数类型 :String |
| OPT_DXF_SHEIGHT | 高程值 , 在 SetOption() 中传入第二个参数类型 :String |
| OPT_DXF_THICKNESS | 厚度 , 在 SetOption() 中传入第二个参数类型 :String |
| OPT_FLDUPDATE_RECALC_AREA | 上载时重算面积 , 第二个参数类型 :Byte |
| OPT_GISENV6X | 设置 6x 符号库 , 在 SetOption() 中传入第二个参数类型 :GISEnv6x |
| OPT_GML_CVTMODE | 设置导出 GML 的模式 (copy/append/update), 在 SetOption() 中传入第二个参数类型 :Int32, 拷贝模式 0X0001000A, 追加模式 0X0001000B, 更新模式 0X0001001B |
| OPT_GML_PARAM | 导出 GML 到字符串流中，设置接收参数 , 在 SetOption() 中传入第二个参数类型 :GmlStrInfo |
| OPT_GML_VERSION | 设置导出 GML 时，使用的 GML 版本 , 在 SetOption() 中传入第二个参数类型 :Boolean |
| OPT_GRAPHPARAM_CONFIG | 上载时定制图形参数 , 第二个参数类型 :Byte |
| OPT_INCLUDEGEOM | 设置导出 GML 时，是否导出空间信息 , 在 SetOption() 中传入第二个参数类型 :Boolean |
| OPT_KEEP6XSRS | 保存 6x 空间参照系 , 在 SetOption() 中传入第二个参数类型 :Boolean |
| OPT_MIF_MAPFILE | MIF 文件路径 , 在 SetOption() 中传入第二个参数类型 :String |
| OPT_PGDB_VERSION | 导出为 ArcGIS Personal GDB 时，标识导出的 PGDB 版本 . 在 SetOption() 中传入第二个参数类型 :Int32,1 标识 9.x 版本 ,2 表示 10.x 版本 |
| OPT_PROCRIGHTSTR | 字符串右截位处理标志 , 在 SetOption() 中传入第二个参数类型 :Boolean |
| OPT_S57_FIDNINFO | 海图序列发生器信息 |
| OPT_S57_UPDATEINFO | 海图导入更新选项 |
| OPT_SHP_ZINFO | 设置是否导出带 z 坐标的 shp 文件，在 SetOption() 中传入第二个参数类型 :bool,true 表示导出带 z 坐标的 shp 文件， false 表示导出不带 z 坐标的 shp 文件 |
| OPT_SHPDB | 用户自定义数据源迁移时，用于判断中间件数据库类型 , 第二个参数类型 :Long |
| OPT_SREF_ID | 7X 空间参照系 ID, 在 SetOption() 中传入第二个参数类型 :Int32 |
| OPT_TXT_PARAM | txt 转换相关参数 , 在 SetOption() 中传入第二个参数类型 :Txt27xParamStruct |
| OPT_USESRCOID | 使用原始简单要素类 OID, 第二个参数类型 :Boolean |
| PROC_INFO | 设置图形参数信息 , 在 Setoption() 中传入第二个参数类型 :Record |
| PROC_MPLAYER | 设置是否处理图幅号信息 , 在 Setoption() 中传入第二个参数类型 :Boolean |
| PROC_STRU | 设置属性结构 , 在 Setoption() 中传入第二个参数类型 :Fields |

## DestInfoType枚举

- Kind: `enum`
- API name: `DestInfoType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/4-DestInfoType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `7ea976f7cb09cc47bcd4faf50edb3ccddd708b09157dd2c081f7ca909a6d2125`

## DestInfoType 枚举

目标信息类型

### 成员

| 成员 | 说明 |
| --- | --- |
| CONVERT_MPDOPT_CONVTABLE | 表格数据转换 , 在 GetDestInfo() 中传入第二个参数类型 :TableInfo |

## RtnErrInfoType枚举

- Kind: `enum`
- API name: `RtnErrInfoType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/4-RtnErrInfoType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `af1b7941987df7aaec641d11dec5b9768b89c44f19baa68d2630331a7a79cddd`

## RtnErrInfoType 枚举

返回错误信息的类型

### 成员

| 成员 | 说明 |
| --- | --- |
| ExportErr_Fld_FSTCHAR_NOT_LETTER | 字段名首字符非字母 |
| ExportErr_Fld_FSTCHAR_NOT_LETTER_UNDERLINE | 字段名首字符非字母或下划线 |
| ExportErr_Fld_FSTCHAR_NOT_LETTER_UNDERLINE_VALIDSYMBOL | 字段名首字符非字母、下划线或 @# 符号 |
| ExportErr_Fld_HAS_SPACE | 字段名有空格 |
| ExportErr_Fld_HAS_SPECIAL_SIMBOL | 字段名有特殊符号 |
| ExportErr_Fld_KEYWORD_CONFLICT | 字段名与保留字冲突 |
| ExportErr_Fld_LEN_EMPTY | 字段名称为空 |
| ExportErr_Fld_LEN_LONGER | 字段名称过长 |
| ExportErr_Tb_FSTCHAR_NOT_LETTER | 表名首字符非字母或汉字 |
| ExportErr_Tb_FSTCHAR_NOT_LETTER_UNDERLINE | 表名首字符非字母或下划线 |
| ExportErr_Tb_FSTCHAR_NOT_LETTER_UNDERLINE_VALIDSYMBOL | 表名首字符非字母、下划线或 @# 符号 |
| ExportErr_Tb_HAS_SPECIAL_SIMBOL | 表名有特殊符号 |
| ExportErr_Tb_KEYWORD_CONFLICT | 表名与保留字冲突 |
| ExportErr_Tb_LEN_EMPTY | 表名称为空 |
| ExportErr_Tb_LEN_LONGER | 表名称过长 |
| Has_NoError | 无错误 |

## SeparatorType枚举

- Kind: `enum`
- API name: `SeparatorType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/4-SeparatorType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `50f29f0c0387a1fb52df729bc2f95b4f7e3ac7963b56d331b4705e00909b9c55`

## SeparatorType 枚举

分隔符类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Blank | 空格分隔符 |
| CommaSeparator | 逗号分隔符 |
| SemicolonSeparator | 分号分隔符 |
| TabSeparator | tab 分隔符 |

## SourceInfoType枚举

- Kind: `enum`
- API name: `SourceInfoType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Convert/4-SourceInfoType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `022c6e39120b9f0a024185fdd8896c8c2d8d5659bcb5d78d435355242eb0f71f`

## SourceInfoType 枚举

源信息类型

### 成员

| 成员 | 说明 |
| --- | --- |
| CONVERT_MPDOPT_CONVTABLE | 表格数据转换 , 在 GetSourceInfo() 中传入第二个参数类型 :TableInfo |
| FEATURE_INFO | Shp 转矢量类时 , 在 GetSourceInfo() 中传入第二个参数类型 :FeatureInfo, 即可获取 Shp 数据几何类型 |
