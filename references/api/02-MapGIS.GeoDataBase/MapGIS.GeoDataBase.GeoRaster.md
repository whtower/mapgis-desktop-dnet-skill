# MapGIS.GeoDataBase.GeoRaster

- Assembly: `02-MapGIS.GeoDataBase`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoDataBase.GeoRaster命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoDataBase.GeoRaster`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoRaster/0-MapGIS.GeoDataBase.GeoRaster%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `00bcafecfcd2da0885356a2c6d9558e4e389a8ba8e30bbafb2214a666a7035ee`

# MapGIS.GeoDataBase.GeoRaster 命名空间

栅格数据组件

| 类 | 说明 |
| --- | --- |
| AOIPloygon | AOI 区 |
| ColorEntry | 色表 |
| GCP | 控制点信息 |
| RasImgDispInfo | 栅格显示信息 |
| RasterCatalog | 栅格目录 |
| RasterDataSet | 栅格数据集 |
| RasterStatistics | 栅格影像统计类 |

| 枚举 | 说明 |
| --- | --- |
| RasAccessType | 栅格打开方式 |
| RasDataType | Ras 像元值类型 |
| RasGrayConvertForm | 影像的灰度变换方式 |
| RasResampleType | 栅格重采样方式 |

| 结构体 | 说明 |
| --- | --- |
| RasFileExtInfo | 栅格数据文件信息 |

## AOIPloygon类

- Kind: `class`
- API name: `AOIPloygon`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoRaster/1-AOIPloygon%E7%B1%BB.htm
- Content checksum: `d157f2083e1cf9b75458557dca8fc4fd31463c532f51cb060fb0148a8c8147c2`

## AOIPloygon 类

AOI 区

### 构造函数

构造函数： public AOIPloygon();

### 属性

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| AoiAttri | int | 可读写， AOI 属性 |
| AoiName | string | 可读写， AOI 名字 |
| AoiNo | int | 可读写， AOI 编号 |
| AttDes | string | 可读写，属性描述 |
| B | byte | 可读写， B 值 |
| G | byte | 可读写， G 值 |
| PolygonNums | int | 可读写，多边形总数 |
| PolygonSet | Dots [] | 可读写，多边形集合 |
| R | byte | 可读写， R 值 |
| Reserved | string | 可读写， AOI 扩展位最大 384 个字节 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | AOIPloygon 成功返回 AOI 区对象，失败返回空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## ColorEntry类

- Kind: `class`
- API name: `ColorEntry`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoRaster/1-ColorEntry%E7%B1%BB.htm
- Content checksum: `4efe41307e7fa720450160df5ae4c5303a97d39506c04d17ff705c737e78b5aa`

## ColorEntry 类

色表

### 构造函数

构造函数： public ColorEntry();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Alpha | short | 可读写，透明属性 |
| Blue | short | 可读写，蓝色值 |
| Green | short | 可读写，绿色值 |
| Red | short | 可读写，红色值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | ColorEntry | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## GCP类

- Kind: `class`
- API name: `GCP`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoRaster/1-GCP%E7%B1%BB.htm
- Content checksum: `43c01898f08c5f26400af5b76c98b84604113e4d99abe6cc71bb9dcbc969ec59`

## GCP 类

控制点信息

### 构造函数

构造函数： public GCP();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| GCPLine | double | 可读写，控制点图象坐标 Y |
| GCPPixel | double | 可读写，控制点图象坐标 X |
| GCPX | double | 可读写，控制点地理参考坐标 X |
| GCPY | double | 可读写，控制点地理参考坐标 Y |
| GCPZ | double | 可读写，控制点高程值，或 0 ，或未知 |
| ID | string | 可读写，控制点 ID |
| Information | string | 可读写，控制点信息 |
| IsInUse | byte | 可读写，使用标志位 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GCP | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## RasImgDispInfo类

- Kind: `class`
- API name: `RasImgDispInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoRaster/1-RasImgDispInfo%E7%B1%BB.htm
- Content checksum: `af87e922c3f035ce339ae3a689c2099e1ef14a9a275feb28d00093a1876ce6b7`

## RasImgDispInfo 类

栅格显示信息

### 构造函数

构造函数： public RasImgDispInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BBandNo | int | 可读写， B 波段 |
| DispType | byte | 可读写，图像显示类型 |
| GBandNo | int | 可读写， G 波段 |
| RBandNo | int | 可读写， R 波段 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | RasImgDispInfo 成功返回 RasImgDispInfo ，失败返回空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## RasterCatalog类

- Kind: `class`
- API name: `RasterCatalog`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoRaster/1-RasterCatalog%E7%B1%BB.htm
- Content checksum: `7677480354e1e1e3bd021b45eb99f162b5dc63f570c01be2d0befb5ed4422203`

## RasterCatalog 类

栅格目录

### 构造函数

构造函数： public RasterCatalog();

构造函数： public RasterCatalog( DataBase gdb);

| 参数 | 描述 |
| --- | --- |
| gdb | 地理数据库对象 |

### 属性

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| ClsID | int | 只读，获取类 ID |
| ClsInfo | IXClsInfo | 只读，类信息 |
| ClsName | string | 可读写，类名 |
| ClsType | XClsType | 只读，获取类类型 |
| GDataBase | DataBase | 只读，获取地理数据库 |
| URL | string | 只读，栅格目录 Url 格式： gdbp://MapGisLocal/ 数据库名 /rcat/ 栅格目录名称，例如： gdbp://MapGisLocal/DevelopDB/rcat/racalag |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Close() | bool 成功 / 失败 : true/false | 关闭当前栅格目录 | 无 |
| CreateAndOpenRasterCatalog ( string name ) | int Int32, 成功 / 失败 : >0/0 | 创建并打开栅格目录 | name: 名字 |
| CreateRasterCatalog ( string name ) | int Int32, 成功 / 失败 : >0/0 | 创建栅格目录（不打开） | name: 名字 |
| static DeleteCatalog ( DataBase dataBase, int id ) | bool 成功 / 失败 : true/false | 重载，删除栅格目录 | dataBase: 数据库对象 id: 栅格目录 ID |
| static DeleteCatalog ( DataBase dataBase, int id, bool isDeleteItems ) | bool 成功 / 失败 : true/false | 重载，删除栅格目录 | dataBase: 数据库对象 id: 栅格目录 ID isDeleteItems ： |
| GetCellSize( ref double xCellSize, ref double yCellSize ) | int Int32, 成功 / 失败 : >0/0 | 获取影像的分辨率 | xCellSize ： X 大小 yCellSize ： Y 大小 |
| static GetClsID ( DataBase dataBase, string name ) | int Int32, 成功 / 失败 : >0/0 | 通过名字获取栅格目录 id | dataBase: 数据库对象 name: 名字 |
| GetItem ( int index ) | RasterDataSet 返回栅格数据集对象 | 获取指定序号的栅格数据集 ( 返回的栅格数据集需用户关闭 ) | index: 序号 |
| GetItemName( int index ) | string 返回栅格数据集名称 | 获取条目中指定序号的名字 | index: 序号 |
| GetItemNum () | int 成功返回个数，失败返回 0 | 获取栅格目录中栅格数据集的个数 | 无 |
| GetMetadata( bool isSync ) | GeoMetadata 成功返回元数据类句柄，失败返回空 | 获取元数据 | isSync: 是否先同步再获取元数据 |
| InsertItem ( string name ) | bool 成功 / 失败 : true/false | 增加栅格数据集到栅格目录 | name ：栅格数据集名称 |
| IsEmpty() | bool 成功 / 失败 : true/false | 目录是否为空 | 无 |
| Open( int id ) | bool 成功 / 失败 : true/false | 重载，通过 ID 打开栅格目录 | Id ：栅格目录 ID |
| Open( string name ) | bool 成功 / 失败 : true/false | 重载，通过名字打开栅格目录 | name ：栅格目录 name |
| OpenByURL ( string url ) | bool 成功 / 失败 : true/false | 通过 URL 打开栅格目录 | url ：栅格目录的 URL |
| RemoveAll () | bool 成功 / 失败 : true/false | 重载，清空栅格目录 | 无 |
| RemoveAll ( bool bDeleteItem ) | bool 成功 / 失败 : true/false | 重载，删除栅格目录 ( 是否删除栅格数据集 ) | bDeleteItem ：是否删除栅格数据集 |
| RemoveItem( int index ) | bool 成功 / 失败 : true/false | 重载，删除目录中的指定 id 栅格数据集 | index: 指定目录 |
| RemoveItem( int index, bool bDeleteItem ) | bool 成功 / 失败 : true/false | 重载，删除目录中指定序号的栅格数据集 | Index ：栅格数据集在栅格目录中的索引值（ [1,n] ） bDeleteItem ： true/false ：删除栅格数据集 / 只从栅格目录中移除栅格数据集，而不删除栅格数据集 |
| RemoveItem( string name ) | bool 成功 / 失败 : true/false | 重载，删除目录中的指定名字栅格数据集 | name ：栅格数据集名称 |
| RemoveItem( string name, bool bDeleteItem ) | bool 成功 / 失败 : true/false | 重载，删除目录中的指定名字栅格数据集 | Name ：栅格数据集名称 bDeleteItem ：是否删除栅格数据集 |
| SaveCatalogAs( DataBase outGDB, string newCatalogName ) | int 成功返回栅格目录 ID, 失败返回 0 | 栅格目录另存为 | outGDB ：输出数据集对应的地理数据库 newCatalogName ：输出栅格目录集名称 |
| SetInfo( RcatInfo rcatInfo ) | bool 成功 / 失败 : true/false | 设置栅格目录信息 | rcatInfo ：栅格目录信息 |
| SetMetadata( GeoMetadata metadata ) | bool 成功 / 失败 : true/false | 设置元数据 | Metadata ：元数据类句柄 |
| SyncMetadata() | bool 成功 / 失败 : true/false | 同步元数据 | 无 |

### 示例

#### CreateAndOpenRasterCatalog 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoDataBase; Server Svr = null ; DataBase gdb = null ; // 连接数据源，打开数据库 Svr = new Server(); bool rtn = Svr.Connect( "MapGisLocal" , "" , "" ); if (rtn) { gdb = Svr.OpenGDB( " 示例数据 " ); // 初始化栅格目录对象 RasterCatalog _RasterCatalog = new RasterCatalog(gdb); // 创建并打开 int flg = _RasterCatalog.CreateAndOpenRasterCatalog( "ts1" ); if (flg > 0) { int id = _RasterCatalog.ClsID; MessageBox.Show( " 数据目录创建成功 " ); } else { MessageBox.Show( " 数据目录创建失败 " ); } // 关闭数据 _RasterCatalog.Close(); gdb.Close(); Svr.DisConnect(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### CreateRasterCatalog 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoDataBase; Server Svr = null ; DataBase gdb = null ; // 连接数据源，打开数据库 Svr = new Server(); bool rtn = Svr.Connect( "MapGisLocal" , "" , "" ); if (rtn) { gdb = Svr.OpenGDB( " 示例数据 " ); // 初始化栅格目录对象 RasterCatalog _RasterCatalog = new RasterCatalog(gdb); // 创建不打开 int flg = _RasterCatalog.CreateRasterCatalog( "test3" ); if (flg > 0) { MessageBox.Show( " 数据目录创建成功 " ); } else { MessageBox.Show( " 数据目录创建失败 " ); } // 关闭数据 gdb.Close(); Svr.DisConnect(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### DeleteCatalog 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoDataBase.GeoRaster; // 栅格目录的 ID, 假定为 2 int id = 2; DataBase gdb = null ; // 连接数据源 , 打开数据库 Server svr = new Server(); svr.Connect( "MapGISLocal" , "" , "" ); gdb = svr.OpenGDB( " 示例数据 " ); bool rtn= RasterCatalog.DeleteCatalog(gdb, id); if (rtn) { MessageBox.Show( "DeleteCatalog 成功！ " ); } else { MessageBox.Show( "DeleteCatalog 失败！ " ); } // 关闭数据库 gdb.Close(); svr.DisConnect(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetClsID 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoDataBase.GeoRaster; // 连接数据源 , 打开数据库 Server svr = new Server(); bool flag = svr.Connect( "MapGISLocal" , "" , "" ); DataBase gdb = svr.OpenGDB( " 示例数据 " ); // 打开名称为 "test" 的栅格目录 string name = "test" ; int id = RasterCatalog.GetClsID(gdb, name); if (id > 0) { MessageBox.Show(id.ToString()); } else { MessageBox.Show( "GetClsID(gdb,name) 失败！ " ); } // 关闭数据库 gdb.Close(); svr.DisConnect(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetItem 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoDataBase; // 创建栅格目录对象 RasterCatalog _RasterCatalog = new RasterCatalog(); //url 打开栅格目录 _RasterCatalog.OpenByURL( "gdbp://MapGisLocal/DevelopDB/rcat/racalag" ); // 获取栅格数据集个数 int count = _RasterCatalog.GetItemNum(); // 获取第一个栅格数据集信息 RasterDataSet DSet = _RasterCatalog.GetItem(1); // 关闭数据 _RasterCatalog.Close(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetItemNum 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoDataBase; // 创建栅格目录对象 RasterCatalog _RasterCatalog = new RasterCatalog(0); //url 打开栅格目录 bool d = _RasterCatalog.OpenByURL( "gdbp://MapGisLocal/DevelopDB/rcat/racalag" ); // 获取栅格数据集个数 int count = _RasterCatalog.GetItemNum(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### InsertItem 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoDataBase; // 定义变量 RasterCatalog CRasCtg = null ; String name = null ; String strName = null ; DataBase db = null ; bool flag; // 连接数据源 , 打开数据库 Server svr = new Server(); flag = svr.Connect( "MapGISLocal" , "" , "" ); if (!flag) { MessageBox.Show( " 数据源连接失败 " ); return ; } db = svr.OpenGDB( " 示例数据 " ); CRasCtg = new RasterCatalog(db); // 打开栅格目录 CRasCtg.Open( "test" ); // 设置本地栅格数据 strName = "file:///f://1.tif" ; // 设置数据库里的栅格数据（该数据需在打开的数据库中），直接传 GDB 里面的栅格数据集的名字，不传 URL //strName = "result"; //flag = CRasCtg.InsertItem(strName); flag = CRasCtg.InsertItem(strName); if (flag) { MessageBox.Show( "InsertItem 成功！ " ); } else { MessageBox.Show( "InsertItem 失败！ " ); return ; } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### OpenByURL 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoDataBase; // 创建栅格目录对象 RasterCatalog _RasterCatalog = new RasterCatalog(); //url 打开栅格目录 _RasterCatalog.OpenByURL( "gdbp://MapGisLocal/DevelopDB/rcat/racalag" ); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### RemoveAll 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoDataBase; // 创建栅格目录对象 RasterCatalog _RasterCatalog = new RasterCatalog(); //url 打开栅格目录 _RasterCatalog.OpenByURL( "gdbp://MapGisLocal/ 示例数据 /rcat/racalag" ); // 删除栅格数据集 _RasterCatalog.RemoveAll(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

## RasterDataSet类

- Kind: `class`
- API name: `RasterDataSet`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoRaster/1-RasterDataSet%E7%B1%BB.htm
- Content checksum: `ab3a821ff6679c38d39df3edb309722d0ec762ae2a317a6cb28985789aed1d57`

## RasterDataSet 类

栅格数据集

### 构造函数

构造函数： public RasterDataSet();

构造函数： public RasterDataSet( DataBase gdb);

| 参数 | 描述 |
| --- | --- |
| gdb | 地理数据库对象 |

### 属性

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| AccessType | RasAccessType | 只读，打开方式 |
| BandCount | int | 只读，影像波段数 |
| ClsID | int | 只读， 获取类 ID |
| ClsInfo | IXClsInfo | 只读， 类信息 |
| ClsName | string | 可读写，类名 |
| ClsType | XClsType | 只读，获取类类型 |
| DataType | RasDataType | 只读，像元类型 |
| GDataBase | DataBase | 只读，获取地理数据库 |
| DataType | RasDataType | 只读，像元类型 |
| HasSubset | bool | 只读，是否含有子集 (hdf,h5 文件含有子集 ) |
| Height | int | 只读，影像高度 |
| RasImgType | ImgType | 只读，影像类型 |
| SubsetNum | int | 只读，子集数目 |
| Width | int | 只读，影像宽度 |
| XResolution | double | 只读， x 方向分辨率 |
| YResolution | double | 只读， y 方向分辨率 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| BuildPyLayerVAT ( int pyNo ) | bool 成功 / 失败 : true/false | 创建 VAT | pyNo: 波段号 |
| BuildPyramidLayer( RasPyramidType PyType, double XCellSize, double YcellSize ) | bool 成功 / 失败 : true/false | 重载，批量建金字塔 | PyType: 重采样类型 XCellSize: 顶层金字塔 x 方向分辨率 YCellSize: 顶层金字塔 y 方向分辨率 |
| BuildPyramidLayer( RasPyramidType PyType, int PyamidLayerNum ) | bool 成功 / 失败 : true/false | 重载，批量建金字塔 | PyType: 重采样类型 PyamidLayerNum: 金字塔层数 |
| BuildPyramidLayer( RasPyramidType PyType, int PyLayerNO, double XCellSize, double YCellSize ) | bool 成功 / 失败 : true/false | 重载，建金字塔 | PyType: 重采样类型 PyLayerNO: 当前金子塔层 XCellSize: 顶层金字 x 分辨率 YCellSize: 顶层金字 y 分辨率 |
| BuildPyramidLayer( RasPyramidType PyType, int Lines, int LineCells ) | bool 成功 / 失败 : true/false | 重载， 批量建金字塔 | PyType: 重采样类型 Lines: 顶层金字行值 LineCells: 顶层金字列值 |
| BuildPyramidLayer( RasPyramidType PyType, int PyLayerNO, int Lines, int LineCells ) | bool 成功 / 失败 : true/false | 重载， 建金字塔 | PyType: 重采样类型 PyLayerNO: 当前金子塔层 Lines: 顶层金字行值 LineCells: 顶层金字列值 |
| BuildPyramidLayer( RasPyramidType PyType, uint[] OverviewList ) | bool 成功 / 失败 : true/false | 重载，建金字塔 | PyType: 重采样类型 OverviewList: 金字塔层信息 ( 当前待建金字塔行列值相对于原数据行列值缩小的倍数 , 从第 2 层金字塔开始 ), 传空的情况下会删除所有金字塔 |
| Close () | bool 成功 / 失败 : true/false | 关闭栅格数据集 | 无 |
| ClosePyramidLayer() | bool 成功 / 失败 : true/false | 关闭金字塔图层 | 无 |
| ConvertTo ( string formatStr, string name, DataBase dataBase ) | bool 成功 / 失败 : true/false | 创建并打开栅格数据集 rasbase | formatStr: 结果影像数据格式类型 name: 结果影像全路径文件名 ,MapGIS7 GDB 中栅格数据集名称 dataBase: 目标栅格 GDB |
| CopyInfo ( RasterDataSet desDataSet, int x, int y ) | bool 成功 / 失败 : true/false | 拷贝栅格信息 | desDataSet: 目标影像数据集句柄 x: 结果影像的第 0 行在源影像中的行数 y: 结果影像的第 0 列在源影像中的列数 |
| Create ( string name, int xSize, int ySize, int bandCount, RasDataType rasDataType ) | bool 成功 / 失败 : true/false | 创建栅格数据 | name: 影像全路径文件名或 MapGIS7 GDB 中栅格数据集名称 xSize: 影像的列数 ySize: 影像的行数 bandCount: 影像的波段数 rasDataType: 影像数据类型 |
| DeleteAllPyramidLayer() | bool 成功 / 失败 : true/false | 删除所有的金字塔图层 | 无 |
| static DeleteFromGDB ( DataBase dataBase, int id ) | bool 成功 / 失败 : true/false | 删除栅格数据集 | dataBase ：数据库 id ：栅格数据集 ID |
| DeletePyramidLayer( int PyLayerNO ) | bool 成功 / 失败 : true/false | 删除指定 ID 的金字塔图层 | PyLayerNO ：金字塔图层 ID |
| GetAccess() | RasAccessType 成功返回枚举类型 | 获取访问类型 | 无 |
| GetAOIs () | AOIPloygon[] 返回 AOIPloygon 数组 | 获取影像 AOI | 无 |
| GetBandNum() | int 成功返回波段数，失败返回 0 | 获取波段数目格目录 | 无 |
| GetCellSize( ref double xCellSize, ref double yCellSize ) | int 成功返回大于 0 的值，失败返回小于或者等于 0 的值 | 获取影像的分辨率 | xCellSize ： X 分辨率 yCellSize ： Y 分辨率 |
| GetCellType() | RasDataType 成功返回枚举类型 | 获取数据类型 | 无 |
| GetCoordinate( double srcX, double srcY, out double desX, out double desY, int form ) | bool 成功 / 失败 : true/false | 重载，坐标转换 (form 为 0 时表示逻辑坐标到图像坐标 ,form 为 1 时表示图像坐标到逻辑坐标 ) | srcX ： form=0,srcX 为被参照图上点的 X 坐标； form=1,srcX 为参照图上点 X 坐标 srcY ： form=0,srcY 为被参照图上点的 Y 坐标； form=1,srcY 为参照图上点 Y 坐标 desX ： form=0,desX 为参照图上点的 Y 坐标； form=1,desX 为被参照图上点的 X 坐标 desY ： form=0,desY 为参照图上点的 Y 坐标； form=1,desY 为被参照图上点的 Y 坐标 form ： 0 取参照图上的点在被参照图上的坐标位置 ,1 取被参照图上的点在参照图上的坐标位置 |
| GetCoordinate( Dot srcPoint, ref Dot desPoint, int form ) | bool 成功 / 失败 : true/false | 重载，坐标转换 | srcPoint: 被参照图上点的坐标 (lForm=0); 参照图上点坐标 (lForm=1) desPoint: 参照图上点坐标 (lForm=0); 被参照图上点坐标 (lForm=1) form: 0 取参照图上的点在被参照图上的坐标位置 ,1 取被参照图上的点在参照图上的坐标位置 |
| GetDatasetDriverName() | string 成功返回 ImgType 枚举类型值 | 获取栅格数据集驱动类型 | 无 |
| GetDispRGB () | RasImgDispInfo 成功 / 失败 : RASImgDispInfo /nullptr | 获取 RGB 显示 | 无 |
| static GetDriverName( RasFileFormat format ) | string 返回驱动类型名称 | 获取驱动类型名称 | format ：栅格数据驱动类型 |
| static GetExt( string name ) | string 成功返回影像数据格式名称 | 获取影像数据格式 | name: 数据后缀名 |
| GetGCPInfo() | GCP [] 成功返回控制点信息数组，失败返回空 | 获取控制点信息 | 无 |
| GetLUTs () | ColorEntry [] 类型，成功返回色表信息 | 获取影像色表 | 无 |
| GetMapRange() | Rect 成功 / 失败 rect/null | 获取影像图形范围 ( 即空间范围 ) | 无 |
| GetMetadata( bool isSync ) | GeoMetadata 成功返回元数据类句柄，失败返回空 | 获取元数据 | isSync ：是否先同步再获取元数据 |
| GetNullVal () | double 成功 / 失败 : 无效值信息 /0 | 获取无效值 | 无 |
| GetPixel( int PyLayerNO, int BandNO, int XOff, int YOff, ref double Value ) | bool 成功 / 失败 : true/false | 获取像元值 | PyLayerNO: 金字塔号 [1-n] BandNO: 波段号 [1-n] XOff: 列值偏移 YOff: 行值偏移 Value: 像元值 |
| GetPixelHeight() | int 成功 / 失败 : 栅格数据集行数 /0 | 获取栅格数据集高度 | 无 |
| GetPixels( int PyLayerNO, int BandNO, int XOff, int YOff, int XSize, int YSize, ref double[,] Values ) | bool 成功 / 失败 true/false | 获取像元值 | PyLayerNO: 金字塔号 [1-n] BandNO: 波段号 [1-n] XOff: 列值偏移 YOff: 行值偏移 XSize: 列大小 YSize: 行大小 Values: 像元值 |
| GetPixelWidth() | int 成功 / 失败 : 栅格数据集列数 /0 | 获取栅格数据集宽度 | 无 |
| GetProj () | SrefData 返回参考系对象 | 获取影像投影 | 无 |
| GetPyLayerCellNum( int PyLayerNO, ref int Lines, ref int LineCells ) | bool 成功 / 失败， true/false | 根据金字塔图层 ID 获取该层的行列数 | PyLayerNO ：金字塔图层 ID Lines ：行数 LineCells ：列数 |
| GetPyLayerCellSize( int PyLayerNO, ref double XCellSize, ref double YcellSize ) | bool 成功 / 失败， true/false | 根据金字塔图层 ID 获取该层的分辨率 | PyLayerNO ：金字塔图层 ID XCellSize ： X 分辨率 YCellSize ： Y 分辨率 |
| GetPyramidLayerNum( ref int PyLayerNum ) | bool 成功 / 失败， true/false | 获取金字塔图层的个数 | PyLayerNum 返回金字塔图层的个数值 |
| GetRasConvInfo( int BandKNo, int BandLNo, ref double dCvtValue, ref double dEVector ) | bool 成功 / 失败， true/false | 获取指定波段间的协方差与特征值 | BandKNo: 栅格数据集中的一个波段 BandLNo: 栅格数据集中的一个波段 dCvtValue: 输出波段间协方差 dEVector: 输出波段间特征向量 |
| static GetRasFileExtInfo( RasFileExtType rasFileExtType ) | RasFileExtInfo [] 返回栅格数据文件信息数组 | 获取 MapGIS 支持的栅格文件信息 | rasFileExtType ：栅格数据文件类型 |
| GetRasterBand ( int bandNo ) | RasterBand 成功 / 失败 : RasterBand/nullptr | 获取波段 | bandNo: 波段 ID |
| GetRasType() | ImgType 成功返回影像枚举类型 | 获取影像类型 | 无 |
| GetResolutionX() | double 成功 / 失败 : dXCellSize/-1 | 获取 X 分辨率 | 无 |
| GetResolutionY() | double 成功 / 失败 : dYCellSize/-1 | 获取 Y 分辨率 | 无 |
| GetSubsetDescription( int index ) | string 成功 / 失败 : 子集的描述信息 /"" | 获取子集的描述信息 | index: 子集编号 [0,n-1] |
| GetSubsetURL( int index ) | string 成功 / 失败 : 子集 URL/"" | 获取子集的 URL | index: 子集编号 [0,n-1] |
| GetVAT( int pyNo ) | int 成功 / 失败 : VAT( 对象类 )ID 号 /0 | 获取 VAT( 对象类 )ID | pyNo: 波段号 |
| HasNullVal() | bool 成功 / 失败 : true/false | 是否含有无效值 | 无 |
| IsEmpty() | bool 空 / 不为空， true/false | 判断栅格数据集是否为空 | 无 |
| MsComImgAdaptiveALayer( int bandNo, ushort[] histReMapTab, uint[] hist ) | int 成功返回大于 0 的值，失败返回小于等于 0 的值 | 通用影像和对其指定波段的增强处理功能 (histReMapTab: 直方图重映射表 halfWidth: 标准差 grayLt: 拉伸区间的左端点 grayRt: 拉伸区间的右端点 x: 尾部去除的左端点 y: 尾部去除的右端点 ) | bandNo ：波段 ID histReMapTab ：直方图重映射表 hist ：修改原始色表，改变映射参数 |
| MsComImgEqualizeALayer( int bandNo, ushort[] histReMapTab, uint[] hist ) | int 成功返回大于 0 的值，失败返回小于等于 0 的值 | 通用影像和对其指定波段的增强处理功能 (histReMapTab: 直方图重映射表 halfWidth: 标准差 grayLt: 拉伸区间的左端点 grayRt: 拉伸区间的右端点 x: 尾部去除的左端点 y: 尾部去除的右端点 ) | bandNo ：波段 ID histReMapTab ：直方图重映射表 hist ：修改原始色表，改变映射参数 |
| MsComImgInvertALayer( int bandNo, ushort[] histReMapTab, int grayLt, int grayRt, float x, float y, uint[] hist ) | int 成功返回大于 0 的值，失败返回小于等于 0 的值 | 通用影像和对其指定波段的增强处理功能 (histReMapTab: 直方图重映射表 halfWidth: 标准差 grayLt: 拉伸区间的左端点 grayRt: 拉伸区间的右端点 x: 尾部去除的左端点 y: 尾部去除的右端点 ) | bandNo ：波段 ID histReMapTab ：直方图重映射表 grayLt ：拉伸区间的左端点 grayRt ：拉伸区间的右端点 x ：尾部去除的左端点 y ：尾部去除的右端点 hist ：修改原始色表，改变映射参数 |
| MsComImgLinearALayer( int bandNo, ushort[] histReMapTab, int grayLt, int grayRt, float x, float y, uint[] hist ) | int 成功返回大于 0 的值，失败返回小于等于 0 的值 | 通用影像和对其指定波段的增强处理功能 (histReMapTab: 直方图重映射表 halfWidth: 标准差 grayLt: 拉伸区间的左端点 grayRt: 拉伸区间的右端点 x: 尾部去除的左端点 y: 尾部去除的右端点 ) | bandNo ：波段 ID histReMapTab ：直方图重映射表 grayLt ：拉伸区间的左端点 grayRt ：拉伸区间的右端点 x ：尾部去除的左端点 y ：尾部去除的右端点 hist ：修改原始色表，改变映射参数 |
| MsComImgNoneALayer( int bandNo, ushort[] histReMapTab ) | int 成功返回大于 0 的值，失败返回小于等于 0 的值 | 通用影像和对其指定波段的增强处理功能 (histReMapTab: 直方图重映射表 halfWidth: 标准差 grayLt: 拉伸区间的左端点 grayRt: 拉伸区间的右端点 x: 尾部去除的左端点 y: 尾部去除的右端点 ) | bandNo ：波段 ID histReMapTab ：直方图重映射表 |
| MsComImgNormalizeALayer( int bandNo, ushort[] histReMapTab, float halfWidth, uint[] hist ) | int 成功返回大于 0 的值，失败返回小于等于 0 的值 | 通用影像和对其指定波段的增强处理功能 (histReMapTab: 直方图重映射表 halfWidth: 标准差 grayLt: 拉伸区间的左端点 grayRt: 拉伸区间的右端点 x: 尾部去除的左端点 y: 尾部去除的右端点 ) | bandNo ：波段 ID histReMapTab ：直方图重映射表 halfWidth ：标准差 hist ：修改原始色表，改变映射参数 |
| MsComImgRootALayer( int bandNo, ushort[] histReMapTab, int grayLt, int grayRt, float x, float y, uint[] hist ) | int 成功返回大于 0 的值，失败返回小于等于 0 的值 |  | bandNo ：波段 ID histReMapTab ：直方图重映射表 grayLt ：拉伸区间的左端点 grayRt ：拉伸区间的右端点 x ：尾部去除的左端点 y ：尾部去除的右端点 hist ：修改原始色表，改变映射参数 |
| MsComImgSquareALayer( int bandNo, ushort[] histReMapTab, int grayLt, int grayRt, float x, float y, uint[] hist ) | int 成功返回大于 0 的值，失败返回小于等于 0 的值 | 通用影像和对其指定波段的增强处理功能 (histReMapTab: 直方图重映射表 halfWidth: 标准差 grayLt: 拉伸区间的左端点 grayRt: 拉伸区间的右端点 x: 尾部去除的左端点 y: 尾部去除的右端点 ) | bandNo ：波段 ID histReMapTab ：直方图重映射表 grayLt ：拉伸区间的左端点 grayRt ：拉伸区间的右端点 x ：尾部去除的左端点 y ：尾部去除的右端点 hist ：修改原始色表，改变映射参数 |
| Open ( string filePath, RasAccessType accType ) | bool 成功 / 失败， true/false | 打开栅格数据集 | filePath: 文件路径 accType: 访问类型 注解 : filePath 支持 : 1. 若采用无参构造函数构造 , 此时 filePath 可以为地理数据中栅格数据集 URL( 此时第二个参数 accType 无效 ) 或者为本地影像数据绝对路径 ( 可以不以 "file:///" 开头 ); 2. 若采用带 GDB 的构造函数构造 , 此时 filePath 可以为地理数据库中栅格数据集类名或者为地理数据中栅格数据集 URL. |
| OpenByURL ( string url, RasAccessType accType ) | Int32 成功 / 失败 : 0/-1 | 根据 URL 打开栅格数据集 | url: URL accType: 访问类型 |
| OpenPyramidLayer( int PyLayerNO ) | bool 成功 / 失败， true/false | 打开指定 ID 的金字塔图层 | PyLayerNO ：图层 ID |
| RasFlushCache() | bool 成功 / 失败， true/false | 缓冲数据写盘 | 无 |
| RasGetOIFBandsNo( int[] BandArray, ref int BandR, ref int BandG, ref int BandB, bool IsRtnDetail, out List< RsMsOIFInfo > OIFInfo ) | bool 成功 / 失败 : true/false | 获取最佳组合 R 、 G 、 B 波段 , 波段号从 1 开始 (3 波段以上的影像才可以使用 ) | BandArray: 波段列表 BandR: 最佳 R 波段 BandG: 最佳 G 波段 BandB: 最佳 B 波段 OIFInfo: 所有波段组合详细信息列表 |
| SetAOIs ( AOIPloygon [] aoiArray ) | bool 成功 / 失败 : true/false | 设置影像 AOI | aoiArray: aoiArray 影像 aoi |
| SetDefaultDisp() | bool 成功 / 失败 : true/false | 设置默认显示 | 无 |
| SetDispRGB ( RasImgDispInfo rasImgDispInfo ) | bool 成功 / 失败 : true/false | 设置 RGB 显示 | rasImgDispInfo: 影像显示信息项 |
| SetGCPInfo( GCP [] gcpArray ) | bool 成功 / 失败 : true/false | 设置控制点信息 | gcpArray: 控制点信息 |
| SetInfo( RdsInfo rdsInfo ) | bool 成功 / 失败 : true/false | 设置栅格数据集信息 | rdsInfo: 栅格信息 |
| SetLUTs ( ColorEntry [] colorEntry ) | bool 成功 / 失败 : true/false | 设置影像色表 | colorEntry ：颜色表数组 |
| SetMapRange ( Rect rect ) | bool 成功 / 失败 : true/false | 设置影像图形范围 ( 即空间范围 ) | rect: 影像图形范围 |
| SetMetadata( GeoMetadata metadata ) | bool 成功 / 失败 : true/false | 设置元数据 | metadata: 元数据类句柄 |
| SetNullVal ( double Value, bool hasNullValue ) | bool 成功 / 失败 : true/false | 设置无效值 | Value: 无效值 hasNullValue: 是否含有无效值 |
| SetPixel( int BandNO, int XOff, int YOff, double Value ) | bool 成功 / 失败 : true/false | 设置像元值 ( 只能修改原始数据的值，即第一层金字塔的值 ) | BandNO: 波段号 [1-n] XOff: 列值偏移 YOff: 行值偏移 Value: 像元值 |
| SetPixels( int BandNO, int XOff, int YOff, int XSize, int YSize, double[,] Values ) | bool 成功 / 失败 : true/false | 设置像元值 ( 只能修改原始数据的值，即第一层金字塔的值 ) | BandNO: 波段号 [1-n] XOff: 列值偏移 YOff: 行值偏移 XSize: 列大小 YSize: 行大小 Values: 像元值 |
| SetProj ( SRefData srs_Stru ) | bool 成功 / 失败 : true/false | 设置影像投影 | srs_Stru: 影像投影信息 |
| SyncMetadata() | bool 成功 / 失败 : true/false | 同步元数据 | 无 |
| Transfrom( TransParams params, Dot oriDot, bool chgParam ) | bool 成功 / 失败 : true/false | 图形变换 ( 不支持 TransParams 中旋转角度 Angle 参数 ) | params: 图形变换对象 oriDot ：原始点坐标 chgParam ：这个对栅格数据无效 |

### 示例

#### BuildPyLayerVAT 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; // 打开数据集 RasterDataSet rasterDataSet = new RasterDataSet(); rasterDataSet.Open( "gdbp://MapGisLocal/sample/ras/ 影像数据 " , RasAccessType.RasAccessType_Update); // 给波段 1 创建 VAT bool flag = rasterDataSet.BuildPyLayerVAT(1); if (flag) { MessageBox.Show( "BuildPyLayerVAT 成功！ " ); } else { MessageBox.Show( "BuildPyLayerVAT 失败！ " ); return ; } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Close 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoDataBase.GeoRaster; // 定义变量 Server srv = new Server(); DataBase gdb = new DataBase(); RasterDataSet ras = new RasterDataSet(); RasterBand RasBand = new RasterBand(); // 连接数据源 , 打开数据库 srv.Connect( "MapGISLocal" , "" , "" ); gdb = srv.OpenGDB( "sample" ); // 打开栅格数据集 ras = new RasterDataSet(gdb); ras.Open( " 影像数据 " , RasAccessType.RasAccessType_ReadOnly); bool flag = ras.Close(); if (flag) { MessageBox.Show( " 关闭成功！ " ); } else { MessageBox.Show( " 关闭失败！ " ); return ; } // 关闭数据库 ras.Close(); gdb.Close(); srv.DisConnect(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### ConvertTo 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoDataBase.GeoRaster; RasterDataSet cRasDataSet = null ; // 栅格数据集 bool m_bOpen = false ; // 判断数据集是否打开 bool rtn = false ; string frm = "JPEG" ; string name = "f://2.jpg" ; DataBase database = null ; Server srv = new Server(); // 连接数据源 , 打开数据库 srv.Connect( "MapGISLocal" , "" , "" ); database = srv.OpenGDB( "SK" ); cRasDataSet= new RasterDataSet(database); cRasDataSet.Open( "tempRaster" ,RasAccessType.RasAccessType_ReadOnly); rtn = cRasDataSet.ConvertTo(frm, name, database); if (rtn) { MessageBox.Show( "ConvertTo 成功！ " ); } else { MessageBox.Show( "ConvertTo 失败！ " ); return ; } // 关闭数据库 database.Close(); srv.DisConnect(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### CopyInfo 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; // 打开数据集 RasterDataSet rasterDataSet = new RasterDataSet(); bool t=rasterDataSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_Update); // 打开目的数据集 RasterDataSet rasterDataSetNew = new RasterDataSet(); bool tt = rasterDataSetNew.Open( @"gdbp://MapGisLocal/sample/ras/r" , RasAccessType.RasAccessType_Update); // 拷贝数据集信息 bool rtn = rasterDataSetNew.CopyInfo(rasterDataSet, 1, 1); // 关闭数据集 rasterDataSet.Close(); rasterDataSetNew.Close(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Create 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoDataBase.GeoRaster; // 初始化数据源 Server svr = new Server(); // 连接数据源 bool rtn = svr.Connect( "MapGisLocal" , "" , "" ); RasterDataSet rds = null ; if (rtn) { // 打开数据库 DataBase gdb = svr.OpenGDB( "sample" ); if (gdb == null ) { MessageBox.Show( " 没有该数据库！ " ); return ; } // 打开栅格数据集 rds = new RasterDataSet(gdb); int height =4801 ; // 行数 int width = 6001; // 列数 int bandCount=3; // 波段数 string rasName= " 测试栅格 " ; bool rr=rds.Create(rasName, width, height, bandCount, RasDataType.RasDataType_Byte); if (rr) { // 设置左下角坐标 double xMin = 562999.06; double yMin = 4747999.69; double xResolution = 2.494531; // 行向分辨率 double yResolution = 2.495625; // 列向分辨率 Rect rect = new Rect(xMin, yMin, xMin + (width * xResolution), yMin + (height * yResolution)); bool aaaa = rds.SetMapRange(rect); RdsInfo rdsInfo = rds.ClsInfo as RdsInfo; if (rdsInfo == null ) { rdsInfo = new RdsInfo(); } // 设置栅格数据集信息 rdsInfo.AliasName = " 别名 " ; rdsInfo.SrID = 80; bool ll= rds.SetInfo(rdsInfo); if (ll) { MessageBox.Show( " 创建栅格数据集成功！ " ); } } } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### DeleteFromGDB 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoDataBase.GeoRaster; // 定义变量 Server Svr= null ; DataBase GDB = null ; // 初始化变量 Svr = new Server(); // 连接数据源，打开数据库 bool flag = Svr.Connect( "MapGISLocal" , "" , "" ); if (!flag) { MessageBox.Show( " 数据源连接失败 " ); return ; } GDB = Svr.OpenGDB( "DevelopDB" ); // 获得栅格数据集的 ID, 假定为 1 int RasterID = 1; bool rtn = RasterDataSet.DeleteFromGDB(GDB, RasterID); if (rtn) { MessageBox.Show( "DeleteFromGDB 成功！ " ); } else MessageBox.Show( "DeleteFromGDB 失败！ " ); // 关闭数据源和数据库 GDB.Close(); Svr.DisConnect(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetAOIs 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoDataBase; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (rtn) { GDB = _GDBServer.OpenGDB( "sample" ); // 打开数据集 RasterDataSet _RasterDataSet = new RasterDataSet(GDB); // 通过 URl 打开地理数据库中的已有的栅格数据 rtn = _RasterDataSet.Open( " 影像数据 " , RasAccessType.RasAccessType_ReadOnly); if (rtn) { // 获取 AOI 信息 AOIPloygon[] Aois = _RasterDataSet.GetAOIs(); if (Aois != null && Aois.Length > 0) { MessageBox.Show( " 获取 Aoi 信息成功 " ); } else { MessageBox.Show( " 获取失败 " ); } // 关闭数据集 _RasterDataSet.Close(); } else { MessageBox.Show( " 打开栅格失败 " ); } GDB.Close(); _GDBServer.DisConnect(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetDispRGB 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; // 打开数据集 RasterDataSet _RasterDataSet = new RasterDataSet(); // 通过 URl 打开地理数据库中的已有的栅格数据 bool rtn = _RasterDataSet.OpenByURL( "gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_Update); if (rtn) { // 获取显示信息 RasImgDispInfo DisInfo = _RasterDataSet.GetDispRGB(); if (DisInfo != null ) { MessageBox.Show( "G 波段值为 " +DisInfo.GBandNo); } else { MessageBox.Show( " 获取失败 " ); } // 关闭数据集 _RasterDataSet.Close(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetLUTs 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoDataBase; // 定义变量 Server srv = new Server(); DataBase gdb = new DataBase(); RasterDataSet ras = new RasterDataSet(); // 连接数据源 , 打开数据库 srv.Connect( "MapGISLocal" , "" , "" ); gdb = srv.OpenGDB( "sample" ); // 打开栅格数据集 ras = new RasterDataSet(gdb); bool rtn = ras.Open( " 影像数据 " , RasAccessType.RasAccessType_ReadOnly); if (rtn) { ColorEntry[] colos = ras.GetLUTs(); } // 关闭数据集 ras.Close(); gdb.Close(); srv.DisConnect(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetNullVal 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; // 打开数据集 RasterDataSet _RasterDataSet = new RasterDataSet(); // 第二种方式：通过 URl 打开地理数据库中的已有的栅格数据 bool rtn = _RasterDataSet.OpenByURL( "gdbp://MapGisLocal/sample/ras/ 影像数据 " , RasAccessType.RasAccessType_ReadOnly); if (rtn) { // 获取无效值信息 double info = _RasterDataSet.GetNullVal(); if (info != 0) { MessageBox.Show( " 无效值为 " + info); } else { MessageBox.Show( " 获取失败 " ); } // 关闭数据集 _RasterDataSet.Close(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetProj 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoObjects.SpatialRef; // 打开数据集 RasterDataSet _RasterDataSet = new RasterDataSet(); // 第二种方式：通过 URl 打开地理数据库中的已有的栅格数据 bool rtn = _RasterDataSet.OpenByURL( "gdbp://MapGisLocal/sample/ras/ 影像数据 " , RasAccessType.RasAccessType_ReadOnly); if (rtn) { // 获取投影信息 SRefData _SrefData = new SRefData(); _SrefData = _RasterDataSet.GetProj(); if (_SrefData != null ) { MessageBox.Show( " 地理坐标系名称为 " + _SrefData.GCSName); } else { MessageBox.Show( " 获取失败 " ); } // 关闭数据集 _RasterDataSet.Close(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### GetRasterBand 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoObjects.SpatialRef; using MapGIS.GeoDataBase; // 定义变量 Server srv = new Server(); DataBase gdb = new DataBase(); RasterDataSet ras = new RasterDataSet(); RasterBand RasBand = new RasterBand(); // 连接数据源 , 打开数据库 srv.Connect( "MapGISLocal" , "" , "" ); gdb = srv.OpenGDB( "sample" ); ras = new RasterDataSet(gdb); ras.Open( " 影像数据 " , RasAccessType.RasAccessType_ReadOnly); // 获取 ID 为 1 的波段 int bandNo = 1; RasBand = ras.GetRasterBand(bandNo); if (RasBand != null ) { MessageBox.Show( "GetRasterBand 成功！ " ); } else { MessageBox.Show( "GetRasterBand 失败！ " ); } ras.Close(); srv.DisConnect(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### Open 方法示例

第一种打开方式：通过栅格数据集名称打开 GDB 已有的数据

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoDataBase.GeoRaster; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); GDB = _GDBServer.OpenGDB( "DevelopDB" ); // 打开数据集 RasterDataSet _RasterDataSet = new RasterDataSet(GDB); rtn = _RasterDataSet.Open( "Landsat_TM_year_1985.MSI" , RasAccessType.RasAccessType_ReadOnly); // 关闭数据集 _RasterDataSet.Close(); GDB.Close(); _GDBServer.DisConnect(); |

第二种方式：打开本地栅格数据文件

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; RasterDataSet _RasterDataSet = new RasterDataSet(); // 第一种方式：栅格数据不在地理数据库中，使用栅格文件的存储路径打开栅格文件， bool rtn=_RasterDataSet.Open( @"D:\Program Files\MapGIS10.2\Sample\test.msi" , RasAccessType.RasAccessType_ReadOnly); // 关闭数据集 _RasterDataSet.Close(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件；

3.filePath 支持 : 1. 若采用无参构造函数构造，此时 filePath 可以为地理数据中栅格数据集 URL( 此时第二个参数 accType 无效 ) 或者为本地影像数据绝对路径 ( 可以不以 "file:///" 开头 ); 2. 若采用带 GDB 的构造函数构造，此时 filePath 可以为地理数据库中栅格数据集类名或者为地理数据中栅格数据集 URL

#### OpenByURL 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; // 打开数据集 RasterDataSet _RasterDataSet = new RasterDataSet(); // 第二种方式：通过 URl 打开地理数据库中的已有的栅格数据 bool rtn= _RasterDataSet.OpenByURL( "gdbp://MapGisLocal/sample/ras/ 影像数据 " , RasAccessType.RasAccessType_Update); // 关闭数据集 _RasterDataSet.Close(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### SetAOIs 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoDataBase; // 定义变量 DataBase GDB = null ; Server _GDBServer = null ; // 连接数据源，打开数据库 _GDBServer = new Server(); bool rtn = _GDBServer.Connect( "MapGisLocal" , "" , "" ); if (rtn) { GDB = _GDBServer.OpenGDB( "sample" ); // 打开数据集 RasterDataSet _RasterDataSet = new RasterDataSet(GDB); rtn = _RasterDataSet.Open( " 影像数据 " , RasAccessType.RasAccessType_Update); if (rtn) { // 设置 AOI 信息 AOIPloygon[] aois = _RasterDataSet.GetAOIs(); AOIPloygon aoi = new AOIPloygon(); for ( int i = 0; i < aois.Length; i++) { aois[i].R = ( byte )11; aois[i].G = ( byte )11; aois[i].B = ( byte )11; } bool flg = _RasterDataSet.SetAOIs(aois); if (flg) { MessageBox.Show( "AOI 信息设置成功 " ); } else { MessageBox.Show( "AOI 信息设置失败 " ); } // 关闭数据集 _RasterDataSet.Close(); GDB.Close(); _GDBServer.DisConnect(); } } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### SetDispRGB 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; // 打开数据集 RasterDataSet _RasterDataSet = new RasterDataSet(); // 第二种方式：通过 URl 打开地理数据库中的已有的栅格数据 bool rtn = _RasterDataSet.OpenByURL( "gdbp://MapGisLocal/sample/ras/ 影像数据 " , RasAccessType.RasAccessType_Update); // 设置显示信息 RasImgDispInfo dis = _RasterDataSet.GetDispRGB(); dis.DispType = 1; dis.RBandNo = 1; dis.GBandNo = 2; dis.BBandNo = 3; rtn = _RasterDataSet. SetDispRGB (dis); // 关闭数据集 _RasterDataSet.Close(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### SetLUTs 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoDataBase; using MapGIS.GeoMap; // 打开数据集 RasterDataSet _RasterDataSet = new RasterDataSet(); // 第二种方式：通过 URl 打开地理数据库中的已有的栅格数据 bool rtn = _RasterDataSet.OpenByURL( "gdbp://MapGisLocal/sample/ras/ 影像数据 " , RasAccessType.RasAccessType_ReadOnly); RasterLut rlt = new RasterLut(); rlt.SetLutNum(256); int num = rlt.GetLutNum(); int count = rlt.GetLutFileNum(); System.Drawing.Color[] clrs = rlt.GetLutByIndex(3); if (clrs == null | count == 0 | num == 0) return ; int n = clrs.Length; ColorEntry[] NewColors = new ColorEntry[n]; for ( int i = 0; i < n; i++) { NewColors[i] = new ColorEntry(); NewColors[i].Red = clrs[i].R; NewColors[i].Green = clrs[i].G; NewColors[i].Blue = clrs[i].B; NewColors[i].Alpha = clrs[i].A; } rtn = _RasterDataSet.SetLUTs(NewColors); // 关闭数据集 _RasterDataSet.Close(); |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### SetMapRange 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoObjects.Geometry; // 打开数据集 RasterDataSet _RasterDataSet = new RasterDataSet(); bool rtn=_RasterDataSet.OpenByURL( "gdbp://MapGisLocal/sample/ras/ 影像数据 " , RasAccessType.RasAccessType_Update); if (rtn) { // 设置地理范围 Rect r = new Rect(); r.XMin = 0; r.YMin = 0; r.YMax = r.XMax = 100; bool flg = _RasterDataSet.SetMapRange(r); if (flg) { MessageBox.Show( " 地理范围设置成功 " ); } else { MessageBox.Show( " 地理范围设置失败 " ); } // 关闭数据集 _RasterDataSet.Close(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### SetNullVal 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; // 打开数据集 RasterDataSet _RasterDataSet = new RasterDataSet(); bool rtn = _RasterDataSet.OpenByURL( "gdbp://MapGisLocal/sample/ras/ 影像数据 " , RasAccessType.RasAccessType_Update); if (rtn) { // 设置无效值 double nullval = 100; bool flg = _RasterDataSet.SetNullVal(nullval, true ); if (flg) { MessageBox.Show( " 无效值设置成功 " ); } else { MessageBox.Show( " 无效值设置失败 " ); } // 关闭数据集 _RasterDataSet.Close(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

#### SetProj 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoObjects.SpatialRef; // 打开数据集 RasterDataSet _RasterDataSet = new RasterDataSet(); bool rtn = _RasterDataSet.OpenByURL( "gdbp://MapGisLocal/sample/ras/ 影像数据 " , RasAccessType.RasAccessType_Update); if (rtn) { // 设置投影信息 SRefData _SrefData = new SRefData(); _SrefData.AxisMax0 = 4.0; bool flg = _RasterDataSet.SetProj(_SrefData); if (flg) { MessageBox.Show( " 地理坐标系设置成功 " ); } else { MessageBox.Show( " 获取地理坐标系设置失败 " ); } // 关闭数据集 _RasterDataSet.Close(); } |

备注

1. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll ；

2. 可以在平台安装目录下面的 Program 文件夹下面找到对应的组件。

## RasterStatistics类

- Kind: `class`
- API name: `RasterStatistics`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoRaster/1-RasterStatistics%E7%B1%BB.htm
- Content checksum: `c899f1e01132a4ffffb334eeb94c4a16854839562ad301e095e068287e157d47`

## RasterStatistics 类

栅格影像统计类

构造函数： public RasterStatistics ();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static RsAggregateLayerStatistic( RasterDataSet SrcRas, int SrcRasBandNo, RasAnalyzeType StatisticType, short RectWidth, short RectHeight, sbyte BlockType, sbyte IgnoreNullValue, string DstURL ) | Int32 成功 / 失败 1/0 | 像元聚集统计 | SrcRas ：输入栅格数据 SrcRasBandNo ：输入栅格数据的波段 StatisticType ：统计方式 RectWidth ：分块统计宽度 RectHeight ：分块统计高度 BlockType ：分块处理方式 IgnoreNullValue ：标识是否忽略无效值 DstURL ：输出栅格 URL |
| static RsCellAccumStatistic( RasterDataSet SrcRas, int SrcRasBandNo, string Expression, sbyte AccumType, ref double OutValue ) | Int32 成功 / 失败 1/0 结果数据溢出： MS_OVERFLOW_OUTPUT_DATA(10400704L) | 像元累计计算 | SrcRas ：输入栅格数据 SrcRasBandNo ：输入栅格数据波段 Expression ：操作表达式字符串指针 AccumType ：累积操作类型 1/2/3/4 累加 / 累减 / 累乘 / 累除 OutValue ：输出计算的值 |
| static RsClassStatistic( RasterDataSet SrcRas, int SrcRasBandNo, SFeatureCls RefSFCls, string FieldName, RasAnalyzeType StatisticItem, sbyte OutFileType, string OutFile ) | Int32 成功 / 失败 1/0 | 重载 . 通过区简单要素类进行像元分类统计 | SrcRas ： SrcRas SrcRasBandNo ：原始栅格数据波段号 RefSFCls ：区简单要素类 FieldName ： StatisticItem ：统计方式 (0x0001 / 0x0002 / 0x0004 / 0x0008 / 0x0010 / 0x0020 平均值 / 最小值 / 最大值 / 高程范围 / 高程和 / 高程标准差 ) OutFileType ：输出文件类型 (TEXTFILE = 0,EXCELFILE = 1) OutFile ：输出文件路径 |
| static RsClassStatistic( RasterDataSet SrcRas, int SrcRasBandNo, RasterDataSet ClassRas, int ClassRasBandNo, RasAnalyzeType StatisticItem, sbyte OutFileType, string OutFile ) | Int32 成功 / 失败 1/0 | 重载 . 通过分类影像进行像元分类统计 | SrcRas ： SrcRas SrcRasBandNo ：原始栅格数据波段号 ClassRas ：分类栅格数据 ClassRasBandNo ：分类栅格波段号 StatisticItem ：统计方式 OutFileType ：输出文件类型 (TEXTFILE = 0,EXCELFILE = 1) OutFile ：输出文件路径 |
| static RsClassStatisticToBuffer( RasterDataSet SrcRas, int SrcRasBandNo, RasterDataSet ClassRas, int ClassRasBandNo, RasAnalyzeType StatisticItem, out ClassSta_Stru [] ClassStaticStru, bool bIsProg ) | Int32 成功 / 失败 1/0 | 通过分类影像进行像元分类统计 - 输出到内存中 | SrcRas: 原始栅格数据 SrcRasBandNo: 原始栅格数据波段号 ClassRas: 分类栅格数据 ClassRasBandNo: 分类栅格波段号 StatisticItem: 统计方式 ( 支持 : 平均值 / 最小值 / 最大值 / 高程范围 / 高程和 / 高程标准差 ) ClassStaticStru: 计算分类数据结果 bIsProg: 是否显示进度条 |
| static RsDataCompare( RasterDataSet SrcRas, int SrcRasBandNo, RasterDataSet TargetRas, int TargetRasBandNo, RasCompareType CompareItems, string OutFilePath ) | Int32 成功 / 失败 1/0 | 栅格数据比较 | SrcRas ：原始栅格数据 SrcRasBandNo ：原始栅格数据波段号 TargetRas ：目标栅格数据 TargetRasBandNo ：目标栅格数据波段号 CompareItems ：比较项目 OutFilePath ：输出文件路径 |
| static RsFocalRegStatistic( RasterDataSet SrcRas, int SrcRasBandNo, StaShape_Stru Shape, RasAnalyzeType StatisticType, sbyte IgnoreNullValue, string DstURL ) | Int32 成功 / 失败 1/0 | 数据层像元邻域统计 | SrcRas ：原始栅格数据 SrcRasBandNo ：邻域统计方式 Shape ：统计区域窗口参数， nStatShape=0/1/2/3: 矩形 / 圆形 / 楔形 / 环形 StatisticType ：邻域统计类型 IgnoreNullValue ：标识是否忽略无效值 DstURL ：输出栅格 URL |
| static RsFrequencyStatistic( RasterDataSet [] RasObjArray, int[][] lBandNoArray, RasStatisticType StatisticType, double FrequencyNum, string DstURL ) | Int32 成功 / 失败 1/0 | 重载 . 按值频率统计 | RasObjArray: 输入栅格数据数组 lBandNoArray: 栅格数据的波段数组 StatisticType: 统计类型 FrequencyNum: 参照值 DstURL: 输出影像 URL |
| static RsFrequencyStatistic( RasterDataSet [] RasObjArray, int[][] lBandNoArray, RasStatisticType StatisticType, RasterDataSet FrequencyRas, int lFrequencyBandNo, string DstURL ) | Int32 成功 / 失败 1/0 | 重载 . 按数据层频率统计 | RasObjArray: 输入栅格数据数组 lBandNoArray: 栅格数据的波段数组 StatisticType: 统计类型 FrequencyRas: 参照栅格数据 lFrequencyBandNo: 参照栅格数据波段 DstURL: 输出影像 URL |
| static RsMultiLayersStatistic( RasterDataSet [] SrcRasArray, int[][] BandNoArray, RasAnalyzeType StatisticType, string DstURL ) | Int32 成功 / 失败 1/0 | 多层叠加统计 | SrcRasArray: 输入栅格数据数组 BandNoArray: 栅格数据的波段 StatisticType: 统计方式 DstURL: 输出栅格 URL |
| static RsPolygonStatistic( RasterDataSet SrcRas, int SrcRasBandNo, IGeometry Reg, ref int CellNum, ref double MinValue, ref Dot MinValuePosition, ref double MaxValue, ref Dot MaxValuePosition, ref double MeanValue, ref double StdValue ) | Int32 成功 / 失败 1/0 | 矢量区统计 ( 统计区域内像元个数、最小值、最小值位置、最大值、最大值位置、平均值、标准差 ) | SrcRas ：原始栅格数据 SrcRasBandNo ：原始栅格数据波段号 Reg ：矢量区 ( 支持单区和多区 ) CellNum ：像元个数 MinValue ：最小值 MinValuePosition ：最小值位置 MaxValue ：最大值 MaxValuePosition ：最大值位置 MeanValue ：平均值 StdValue ：标准差 |
| static RsSFClsStatistic( RasterDataSet SrcRas, int SrcRasBandNo, SFeatureCls RegSFCls, string ResultFileName, string DstURL ) | Int32 成功 / 失败 1/0 | 区要素像元统计 | SrcRas ：输入栅格数据 SrcRasBandNo ：输入栅格数据波段 RegSFCls ：区简单要素类 ResultFileName ：统计结果文本文件名 DstURL ：输出栅格 ( 可以为空不输出 ) |
| static RsZonalStatistic( RasterDataSet SrcRas, int SrcRasBandNo, sbyte StatisticType, double MaxThickness, string DstURL ) | Int32 成功 / 失败 1/0 | 区域几何统计 | SrcRas ：输入栅格数据 SrcRasBandNo ：输入栅格数据的波段 StatisticType ： ( 面积 / 周长 / 质心 / 厚度四种 ) MaxThickness ：厚度统计时才有效，其值为最大厚度 DstURL ：输出栅格 URL |

## RasAccessType枚举

- Kind: `enum`
- API name: `RasAccessType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoRaster/4-RasAccessType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `f09231bcbd4ede44b40e884e1c2dfa798a808bcda780ccec67e3ac49c5e0a442`

## RasAccessType 枚举

栅格打开方式

### 成员

| 成员 | 说明 |
| --- | --- |
| RasAccessType_ReadOnly | 只读，只读方式 |
| RasAccessType_Update | 读写，更新 |

## RasDataType枚举

- Kind: `enum`
- API name: `RasDataType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoRaster/4-RasDataType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `97a231dc4b3dde70fe850851c89c89dd80bc3746256bcdbec1f74e1b15ff45ef`

## RasDataType 枚举

Ras 像元值类型

### 成员

| 成员 | 说明 |
| --- | --- |
| RasDataType_1Bit | 1 位二值图的数据 |
| RasDataType_Byte | 8 位无符号整数 |
| RasDataType_CFloat32 | 32 位浮点复数 |
| RasDataType_CFloat64 | 64 位浮点复数 |
| RasDataType_CInt16 | 16 位整型复数 |
| RasDataType_CInt32 | 32 位整型复数 |
| RasDataType_Float32 | 32 位浮点数据 |
| RasDataType_Float64 | 64 位浮点数据 |
| RasDataType_Int16 | 16 位有符号整数 |
| RasDataType_Int32 | 32 位有符号整数 |
| RasDataType_Int8 | 8 位有符号整数 |
| RasDataType_TypeCount | 类型总数 |
| RasDataType_UInt16 | 16 位无符号整数 |
| RasDataType_UInt32 | 32 位无符号整数 |
| RasDataType_Unknown | 未知数据类型 |

## RasGrayConvertForm枚举

- Kind: `enum`
- API name: `RasGrayConvertForm`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoRaster/4-RasGrayConvertForm%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `d7d75c17e4707a792ce49f2990ecd589cbe086af76f6f31cd2162181e37c585d`

## RasGrayConvertForm 枚举

影像的灰度变换方式

### 成员

| 成员 | 说明 |
| --- | --- |
| RasGrayConvertForm_ADAPTIVE_CONVERT | 自适应显示 |
| RasGrayConvertForm_BOOT_CONVERT | 平方根显示 |
| RasGrayConvertForm_EQUALIZE_CONVERT | 均衡化显示 |
| RasGrayConvertForm_INVERT_CONVERT | 反转显示 |
| RasGrayConvertForm_LINEAR_CONVERT | 线性显示 |
| RasGrayConvertForm_MinMax | 最大最小值拉伸 |
| RasGrayConvertForm_NONE_CONVERT | 原始显示 |
| RasGrayConvertForm_NORMALIZE_CONVERT | 归一化显示 |
| RasGrayConvertForm_SQUARE_CONVERT | 平方显示 |
| RasGrayConvertForm_StandardDeviations | 标准差拉伸 |
| RasGrayConvertForm_USERDEFINE_CONVERT | 用户自定义 |
| RasGrayConvertFormPercentMinMax | 百分比拉伸 |

## RasResampleType枚举

- Kind: `enum`
- API name: `RasResampleType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoRaster/4-RasResampleType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `fc335d57c636e14d8445d593de125ec770fd09bf94d0d52c38f65f243a88b1ec`

## RasResampleType 枚举

栅格重采样方式

### 成员

| 成员 | 说明 |
| --- | --- |
| RasResampleType_Average | 平局值 |
| RasResampleType_BilinearInterpolation | 双线性 |
| RasResampleType_CubicConvolution | 双三次 |
| RasResampleType_Mode | 模型 |
| RasResampleType_NearestNeighbor | 最邻近 |

## RasFileExtInfo结构体

- Kind: `struct`
- API name: `RasFileExtInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.GeoRaster/5-RasFileExtInfo%E7%BB%93%E6%9E%84%E4%BD%93.htm
- Content checksum: `839e3609ae63dc9bdeff29b38f7a60f463cad612d45a33dfa09de5f51eeda82a`

## RasFileExtInfo 结构体

栅格数据文件信息

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Descripe | string | 描述 |
| Driver | string | 驱动名 |
| FileExt1 | string | 扩展名 1 |
| FileExt2 | string | 扩展名 2 |
| Filter | string | 文件打开对话框过滤符 |
| Kind | int | 种类 ID |
