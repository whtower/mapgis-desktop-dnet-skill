# MapGIS.GeoDataBase.Config

- Assembly: `02-MapGIS.GeoDataBase`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoDataBase.Config命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoDataBase.Config`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Config1/0-MapGIS.GeoDataBase.Config%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `0a7b194c7d74276d11c1b2f26c0702a196b107e2b2a840ca13071325f3c31c84`

# MapGIS.GeoDataBase.Config 命名空间

系统配置信息组件

| 类 | 说明 |
| --- | --- |
| ConfigOption | 系统配置信息对象 |
| EnvConfig | 环境配置对象 |
| GisEnv | 系统目录信息对象 |
| GISEnv6x | 6x 系统目录信息对象 |
| SQLSvrInfo | SQL 数据源结构信息类 |
| SQLSvrParser | SQL Server 数据源解析类 |
| SvcConfig | 数据源配置对象 |
| TNSDef | oracle 数据源结构 |
| TNSParser | oracle 本地命名解析类 |

| 枚举 | 说明 |
| --- | --- |
| SysConfigDirType | 系统配置项目录类型 |
| SysConfigType | 系统配置项类型 |

## ConfigOption类

- Kind: `class`
- API name: `ConfigOption`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Config1/1-ConfigOption%E7%B1%BB.htm
- Content checksum: `7029460fc9c4d49984ce81d6404318dd26c3ebc10560c5b97178e337f00a866a`

## ConfigOption 类

系统配置信息对象

构造函数： public ConfigOption();

构造函数： public ConfigOption(ConfigOption gisConfig);

| 参数 | 描述 |
| --- | --- |
| gisConfig | 系统配置信息对象 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Description | string | 可读写，描述信息 |
| Name | string | 可读写，配置参数名称 |
| Value | object | 可读写，配置项值 , 包括字符串 , 二进制内容 , 长整型值 , 双精度值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | ConfigOption | 克隆对象 | 无 |
| Dispose() | void | 销毁对象 | 无 |

## EnvConfig类

- Kind: `class`
- API name: `EnvConfig`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Config1/1-EnvConfig%E7%B1%BB.htm
- Content checksum: `0d22056b95650dcd1c6f75ccce759547e1d6d970436178f88662335f48be7115`

## EnvConfig 类

环境配置对象

构造函数： public EnvConfig();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，系统配置项项数 |
| GisEnv | GisEnv （ a ） | 可读写，获取或设置系统目录信息 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| GetConfigDirectory ( SysConfigDirType dirType ) | string 返回指定类型系统配置项的路径 | 获取指定类型系统配置项的目录路径 | dirType ：系统配置项目录类型 |
| GetConfigInfo( string name ) | ConfigOption 成功返回配置项信息 | 重载 . 获取系统配置项信息 | name ：名称 |
| GetConfigInfo ( SysConfigType configType ) | ConfigOption 成功返回配置项信息 | 重载 . 获取系统配置项信息 | configType ：系统配置类型对象 |
| SetConfigInfo( SysConfigType configType, ConfigOption info ) | bool 成功 / 失败 true/false | 设置系统配置项信息 | configType ：配置项类型 info ：配置项信息 |

### 示例

#### EnvConfig 类示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Config; // 初始化系统环境配置对象 EnvConfig envConfig = new EnvConfig(); // 获取现有系统目录信息 GisEnv gis2 = EnvConfig.GisEnv; // 取系统配置项信息 ConfigOption con = EnvConfig.GetConfigInfo(SysConfigType.Cache_Module); |  |

#### GisEnv 属性示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Config; // 实例化系统目录信息对象 GisEnv gis1 = new GisEnv(); // 设置符号库 gis1.Clib = @"F:\System\Clib" ; gis1.Slib = @"F:\System\Slib" ; // 设置系统库 EnvConfig.GisEnv = gis1; // 获取现有系统目录信息 GisEnv gis = EnvConfig.GisEnv; |  |

#### GetConfigDirectory 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Config; // 初始化系统环境配置对象 EnvConfig envConfig = new EnvConfig(); // 获取现有系统目录信息 GisEnv gis2 = EnvConfig.GisEnv; // 取系统配置项信息 string confile = EnvConfig.GetConfigInfo(SysConfigType.Cache_Module); |  |

#### GetConfigInfo(SysConfigType) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Config; // 初始化系统环境配置对象 EnvConfig envConfig = new EnvConfig(); // 获取现有系统目录信息 GisEnv gis2 = EnvConfig.GisEnv; // 取系统配置项信息 ConfigOption con = EnvConfig.GetConfigInfo(SysConfigType .Cache_Module); |  |

## GISEnv6x类

- Kind: `class`
- API name: `GISEnv6x`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Config1/1-GISEnv6x%E7%B1%BB.htm
- Content checksum: `41bfaefa7633bac31ef9818f48b3fcdb24793ad4609fd1b9bdd54ef35c74e3bb`

## GISEnv6x 类

6x 系统目录信息对象

构造函数： public GISEnv6x();

构造函数： public GISEnv6x(GISEnv6x hGISENV6x) ；

| 参数 | 描述 |
| --- | --- |
| hGISENV6x | 6x 系统目录信息对象 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| clib | string | 可读写， 6x 汉字库目录 |
| cur | string | 可读写， 6x 当前工作目录 |
| slib | string | 可读写， 6x 符号库目录 |
| sys | string | 可读写， 6x 系统目录 |
| temp | string | 可读写， 6x 系统临时目录 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GISEnv6x 成功返回此对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## GisEnv类

- Kind: `class`
- API name: `GisEnv`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Config1/1-GisEnv%E7%B1%BB.htm
- Content checksum: `c77fc986cfd4a15800eca91dac566fe528387b1a268651e197ad63da0590500f`

## GisEnv 类

系统目录信息对象

构造函数： public GisEnv();

构造函数： public GisEnv(GisEnv gisEnv) ；

| 参数 | 描述 |
| --- | --- |
| gisEnv | 系统目录信息对象 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Clib | string | 可读写，汉字库目录 |
| Cur | string | 可读写，当前工作目录 |
| Slib | string | 可读写，系统库目录 |
| Sys | string | 可读写，系统目录 |
| Temp | string | 可读写，临时工作目录 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GisEnv 成功返回此对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

### 示例

#### GisEnv 类示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Config; // 获取现有系统目录信息 GisEnv gis = EnvConfig.GisEnv; // 实例化系统目录信息对象 GisEnv gis1 = new GisEnv(); // 设置符号库路径 gis1.Clib = @"F:\System\Clib" ; gis1.Slib = @"F:\System\Slib" ; // 设置新的系统库 EnvConfig.GisEnv = gis1; |  |

## SQLSvrInfo类

- Kind: `class`
- API name: `SQLSvrInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Config1/1-SQLSvrInfo%E7%B1%BB.htm
- Content checksum: `6095dce6af8765364015605375b3a821f0b6f23fe670603a560e297eeed6e0f0`

## SQLSvrInfo 类

SQL 数据源配置信息结构

构造函数： public SQLSvrInfo();

### 字段

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Host | string | 数据源对应的服务名称 |
| ipAddress | string | 数据源服务器 IP 地址 |
| port | int | 端口号 |

## SQLSvrParser类

- Kind: `class`
- API name: `SQLSvrParser`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Config1/1-SQLSvrParser%E7%B1%BB.htm
- Content checksum: `acf9bf8614dc92688627e74e8d9df3f5fecfaeb856be2edccf1c4a9895c4b40c`

## SQLSvrParser 类

SQL Server 数据源解析类

构造函数： public SQLSvrParser();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读， SQL 数据源的个数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetItem(string serName) | SQLSvrInfo 成功返回 SQL Server 数据源配置信息 | 重载 . 获取单个 SQL Server 数据源配置信息 | serName ：数据源名称 |
| GetItem(int index) | SQLSvrInfo 成功返回 SQL Server 数据源配置信息 | 重载 . 获取单个 SQL Server 数据源配置信息 | index ：数据源 ID |
| Parse() | bool 成功 / 失败， true/false | 解析 SQL Server 数据源配置信息 | 无 |
| Reset() | 无 | 重置信息 | 无 |

## SvcConfig类

- Kind: `class`
- API name: `SvcConfig`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Config1/1-SvcConfig%E7%B1%BB.htm
- Content checksum: `1898fd92ea64bbcc3425ad5c6de58ddfcc50a85ebfc0884d8b34ccac352971ae`

## SvcConfig 类

数据源配置对象

构造函数： public SvcConfig();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，数据源数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append ( SvcInfo info) | bool 成功 / 失败 true/false | 添加数据源 | info ：数据源信息 |
| Exist(string name) | bool 存在 / 不存在 true/false | 判断数据源是否存在 | name ：数据源名 |
| Get(string svcName) | SvcInfo 成功返回数据源信息 | 重载 . 获取数据源信息 | svcName ：数据源名称 |
| Get (int index) | SvcInfo 成功返回数据源信息 | 重载 . 获取数据源信息 | index ：数据源 ID |
| Remove (int index) | bool 成功 / 失败， true/false | 移除数据源 | index ：数据源索引号，根据数据源顺序排列从 0 开始 |
| Set( string svcName, SvcInfo info ) | bool 成功 / 失败， true/false | 重载 . 设置数据源信息 | svcName ：数据源名称 info ：数据源信息对象 |
| Set( int index, SvcInfo info ) | bool 成功 / 失败， true/false | 重载 . 设置数据源信息 | index ：序号 info ：数据源信息对象 |

### 示例

#### Append 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Config; using MapGIS.GeoDataBase; SvcInfo DSInfo = null ; // 数据源信息对象 int Count; // 数据源数目 Count = SvcConfig.Count; // 获取数据源数目 // 设置新数据源信息，添加数据源 DSInfo = new SvcInfo(); DSInfo.DNSName = "local" ; // 数据源对应的服务名 DSInfo.IpAdd = "192.168.10.201" ; // 服务器主机地址 DSInfo.Port = 0; // 服务端口号 DSInfo.PtcType = 0; // 服务协议类型 DSInfo.Name = "local" ; // 数据源名 DSInfo.Type = ConnectType.DBSQL; // 数据源连接类型，设置为 SQL SERVER 数据库型连接 bool rtn=SvcConfig.Append(DSInfo); // 添加数据源，成功则返回所加数据源的索引值 Count = SvcConfig.Count; // 获取数据源数目 |  |

#### Get 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Config; bool rtn = false ; int svrCount = SvcConfig.Count; // 获取服务个数 SvcInfo svcInfo = new SvcInfo(); // 创建服务配置信息对象，设置服务信息 svcInfo.Name = "testDNS" ; svcInfo.DNSName = "Win10g" ; svcInfo.Port = 1033; rtn = SvcConfig.Append(svcInfo); // 添加服务信息 svcInfo = SvcConfig.Get(11); // 获取对应序号的数据信息 svcInfo = SvcConfig.Get(10); svcInfo = SvcConfig.Get(0); |  |

#### Remove 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase.Config; using MapGIS.GeoDataBase; bool rtn = false ; int svrCount = SvcConfig.Count; // 获取服务个数 rtn = SvcConfig.Remove(11); // 移除索引为 11 的数据源 |  |

## TNSDef类

- Kind: `class`
- API name: `TNSDef`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Config1/1-TNSDef%E7%B1%BB.htm
- Content checksum: `10ae9f2e2ef64748e1ae39c20b3d58890fed19e9496be71b5df4469b71063b44`

## TNSDef 类

oracle 数据源配置信息结构

构造函数： public TNSDef();

### 字段

| 字段 | 类型 | 描述 |
| --- | --- | --- |
| host | string | IP 或主机名 |
| key | string | 密码 |
| port | string | 端口号 |
| Presentation | string | 描述 |
| prtclName | string | 网络协议 |
| res | string |  |
| SID | string | 要连接的 Oracle 服务器上 Oracle 数据库的 ORACLE_SID |
| srvName | string | 数据库标志名 |
| svr | string | 连接类型（专用服务器为 DEDICATED 、共享服务器为 SHARED ） |
| tnsName | string | 服务命名（连接描述符） |

## TNSParser类

- Kind: `class`
- API name: `TNSParser`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Config1/1-TNSParser%E7%B1%BB.htm
- Content checksum: `09248a19423df7289878cb97b31dce76498738023ce12b2d557b14ce924da80b`

## TNSParser 类

oracle 本地命名解析类

构造函数： public TNSParser();

构造函数： public TNSParser(string fileName);

| 参数 | 描述 |
| --- | --- |
| fileName | oracle 本地文件名称 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读， Oracle 数据源配置信息个数 |
| Items | List< TNSDef > | 只读， Oracle 数据源配置信息列表 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetItem(int index) | TNSDef 成功返回 Oracle 数据源配置信息，失败返回空 | 重载 . 获取指定的 Oracle 数据源配置信息 | index ：数据源的 ID |
| GetItem(string name) | TNSDef 成功返回 Oracle 数据源配置信息，失败返回空 | 重载 . 获取指定的 Oracle 数据源配置信息 | name ：数据源名称 |
| ParseFile(string fileName) | bool 成功返回 true, 失败返回 false | 解析指定的配置文件 | fileName ：文件路径 |
| ParseSys() | bool 成功返回 true, 失败返回 false | 解析系统默认文件 | 无 |
| Reset() | 无 | 重置信息 | 无 |

## SysConfigDirType枚举

- Kind: `enum`
- API name: `SysConfigDirType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Config1/4-SysConfigDirType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `3b28db420ab484a06d30478851698778a8ba5740065b1360d37ed7d1c1737129`

## SysConfigDirType 枚举

系统配置项目录类型

### 成员

| 成员 | 说明 |
| --- | --- |
| BlankSysLib | 空白系统库 |
| CoordinateSystem | 参照系子目录 |
| DefaultSysLib | 缺省系统库 |
| HyperFile | 高光谱数据光谱库 |
| ImgConvertion | 影像数据转换配置 |
| lut | 色表文件 |
| MapDecoration | 地图整饰相关配置 |
| MapGeneralization | 地图综合相关配置 |
| MapRepresent | 制图表达相关配置 |
| MapTemplate | 地图模板相关配置 |
| Modis | 指数生产配置 |
| Projection | 地图投影 |
| ProjInfo | 本地影像投影信息 |
| Raster | 栅格相关配置 |
| Root | 配置文件根目录 |
| SARFiles | 雷达模块数据信息 |

## SysConfigType枚举

- Kind: `enum`
- API name: `SysConfigType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.Config1/4-SysConfigType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `0c762c6f12a55856603601ea660473ef775d356357ea327679009855474f8803`

## SysConfigType 枚举

系统配置项类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Cache_Module | 客户端缓存模式 |
| Cache_Pagepoolsize | 客户端缓存规模 |
| CLib6x_Directory | 6x 数据字体库目录 |
| Display_Field | 字段显示方式 |
| Empty | 空项 |
| GDBSERVER_DM_CONNECTPOOL_SIZE | DM 数据源单用户占用连接数 |
| GDBSERVER_KBS_CONNECTPOOL_SIZE | KingBase 数据源单用户占用连接数 |
| GDBSERVER_MYSQL_CONNECTPOOL_SIZE | MYSQL 数据源单用户占用连接数 |
| GDBSERVER_PG_CONNECTPOOL_SIZE | PG 数据源单用户占用连接数 |
| GDBSERVER_SQLITE_CONNECTPOOL_SIZE | SQLITE 数据源单用户占用连接数 |
| GDBSERVER_SQLITE_UPLOADMODE | SQLITE 数据源上载模式 |
| Graph_Cache | 是否缓冲图形信息 |
| MultiMedia_Directory | 多媒体数据存储目录 |
| Set_Cache_Size | 查询结果集缓存大小 |
| SLib6x_Directory | 6x 数据系统库目录 |
