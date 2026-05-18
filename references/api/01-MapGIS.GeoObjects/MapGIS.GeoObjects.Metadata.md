# MapGIS.GeoObjects.Metadata

- Assembly: `01-MapGIS.GeoObjects`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoObjects.Metadata命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoObjects.Metadata`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/0-MapGIS.GeoObjects.Metadata%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `94b2e7281f1b092f058fa4adcd68f15a786423fda0fd5aa9a03d11ee9f701ed0`

# MapGIS.GeoObjects.Metadata 命名空间

元数据，提供了元数据相关的功能。

| 类 | 说明 |
| --- | --- |
| AddData | 附件数据 |
| GeoMetadata | 元数据存储类 |
| MDAClsDesc | 注记类元数据 |
| MDContact | 元数据分发者的联系信息 |
| MDDistribution | 分发信息元数据 |
| MDDistributor | 分发者元数据 |
| MDDocument | 元数据文档元数据 |
| MDEntityType | 实体类型描述 |
| MDFDatasetDesc | 要素数据集元数据 |
| MDIdentification | 项目标志信息 |
| MDMapsetDesc | 地图集元数据 |
| MDMosaicDatasetDesc | 镶嵌数据集元数据 |
| MDNativeEnv | 环境描述 |
| MDNetClsDesc | 网络类元数据 |
| MDNetLayer | 网络类层元数据 |
| MDOClsDesc | 对象类元数据 |
| MDProduct | 产品元数据 |
| MDRCatalogDesc | 栅格目录元数据 |
| MDRClsDesc | 关系类元数据 |
| MDRDatasetDesc | 栅格数据集元数据 |
| MDRelObj | 关系类关联对象 |
| MDSFClsDesc | 简单要素类元数据 |

| 枚举 | 说明 |
| --- | --- |
| AddType | 附件数据类型 |
| SaveType | 存储类型 |

## AddData类

- Kind: `class`
- API name: `AddData`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-AddData%E7%B1%BB.htm
- Content checksum: `dac3346698b733a8921e00bc9b0c602f95b6c6d3a709a3f2d2f35b0745c403c3`

## AddData 类

附件数据

构造函数： public AddData();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Addtype | AddType | 附件数据类型 |
| BlobVal | byte[] | 二进制数据 |
| Savetype | SaveType | 存储类型 |

## GeoMetadata类

- Kind: `class`
- API name: `GeoMetadata`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-GeoMetadata%E7%B1%BB.htm
- Content checksum: `34fed710f119251e1c684c6bcd5879d652880ebbfae636fcc10560956e53cf44`

## GeoMetadata 类

元数据存储类

构造函数： public GeoMetadata();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Dist | MDDistribution | 可读写，分发信息 |
| Document | MDDocument | 可读写，元数据文档信息 |
| EntityDes | IEntityDesc | 可读写，实体描述 |
| EntityType | short | 只读，实体类型 |
| Environment | MDNativeEnv | 可读写，环境描述 |
| Fields | Fields | 可读写，属性结构 |
| GCSRange | Rect | 可读写，地理坐标 |
| Ident | MDIdentification | 可读写，项目标志信息 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | GeoMetadata 成功返回新的 GeoMetadata 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| FromXML( string strXML ) | bool 成功返回 true ，失败返回 False | 利用现有的 xml 文档字符串初始化元数据 | strXML: xml 文档字符串对象 |
| GetAttachment() | AddData 成功返回附件数据 | 得到附件 | 无 |
| SaveAsFile( string filePath ) | bool 成功返回 true ，失败返回 False | 导出元数据文档 | filePath: 导出路径 |
| SetAttachment( AddData data ) | bool 成功返回 true ，失败返回 false | 设置附件 | data: 附件数据 |
| ToXML() | string 成功返回 xml格式的元数据信息 | 获取 xml 格式的元数据信息 | 无 |
| UpdateMeta() | bool 成功返回 true ，失败返回 false | 更新元数据 | 无 |

## MDAClsDesc类

- Kind: `class`
- API name: `MDAClsDesc`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDAClsDesc%E7%B1%BB.htm
- Content checksum: `b2bec3bf915b5584a136e47a6190afc09631292c59842f8c791bd4f5a1ad5ba1`

## MDAClsDesc 类

注记类元数据

构造函数： public MDAClsDesc();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnnType | string | 可读写，注记类类型 |
| Count | long | 可读写，数据个数 |
| Name | string | 可读写，类名 |
| Type | MDEntityType | 可读写，类类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDAClsDesc 成功返回新的 MDAClsDesc 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDContact类

- Kind: `class`
- API name: `MDContact`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDContact%E7%B1%BB.htm
- Content checksum: `bbd32730bc44df5bae5f52b07be4cae7812f2de79e1c46453a7edc531c1d70b7`

## MDContact 类

元数据分发者的联系信息

构造函数： public MDContact();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Address | string | 可读写，地址 |
| City | string | 可读写，城市名称 |
| Country | string | 可读写，国家名称 |
| Email | string | 可读写，邮箱 |
| Fax | string | 可读写，传真 |
| Phone | string | 可读写，电话 |
| PostalCode | string | 可读写，邮编 |
| Province | string | 可读写，省名称 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDContact 成功返回新的 MDContact 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDDistribution类

- Kind: `class`
- API name: `MDDistribution`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDDistribution%E7%B1%BB.htm
- Content checksum: `0db555efc35b50f7eab0427e8fe02a44f5dad847a30be14a146aa784b3fa5495`

## MDDistribution 类

分发信息元数据

构造函数： public MDDistribution();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Distributor | MDDistributor | 可读写，分发者 |
| Format | string | 可读写，分发格式 |
| Medium | string | 可读写，分发介质 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDDistribution 成功返回新的 MDDistributio 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDDistributor类

- Kind: `class`
- API name: `MDDistributor`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDDistributor%E7%B1%BB.htm
- Content checksum: `9c5adc28c22e01f67f2fc85e1bf1c6d587f80a1d7aa1a4e9e41fd9c9f3781a6e`

## MDDistributor 类

分发者元数据

构造函数： public MDDistributor();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Contact | MDContact | 可读写，联系信息 |
| Name | string | 可读写，分发者姓名 |
| Organization | string | 可读写，分发者组织 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDDistributor 成功返回新的 MDDistributor 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDDocument类

- Kind: `class`
- API name: `MDDocument`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDDocument%E7%B1%BB.htm
- Content checksum: `287ce74092e78c59c6c301820fcf22ba441bbfd13746a1f1b7ade0ca67370c52`

## MDDocument 类

元数据文档元数据

构造函数： public MDDocument();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CreateTime | DateTime | 只读，创建时间 |
| Language | string | 可读写，元数据语言 |
| ModifyTime | DateTime | 只读，修改时间 |
| StandName | string | 可读写，元数据标准名 |
| StandVersion | string | 可读写，元数据标准版本 |
| SyncTime | DateTime | 只读，同步时间 |
| UseConstraint | string | 可读写，元数据使用限制 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDDocument 成功返回新的 MDDocument 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDEntityType类

- Kind: `class`
- API name: `MDEntityType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDEntityType%E7%B1%BB.htm
- Content checksum: `7d106e60b7ca0accb040512c16fe711e92faa7550f54e9f4ed6409b9b038d232`

## MDEntityType 类

实体类型描述

构造函数： public MDEntityType();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Code | int | 可读写，实体类编码 |
| Description | string | 可读写，实体类型描述 |
| Name | string | 可读写，实体类型名 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDEntityType 成功返回新的 MDEntityType 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDFDatasetDesc类

- Kind: `class`
- API name: `MDFDatasetDesc`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDFDatasetDesc%E7%B1%BB.htm
- Content checksum: `2b21759f2a20b881fdd72578403037a84fd7f8a7416a48fbbe55f50f42d07f1b`

## MDFDatasetDesc 类

要素数据集元数据

构造函数： public MDFDatasetDesc();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AClsCount | int | 可读写，注记类个数 |
| Name | string | 可读写，类名 |
| NClsCount | int | 可读写，网络类个数 |
| OClsCount | int | 可读写，对象类个数 |
| RClsCount | int | 可读写，关系类个数 |
| SFClsCount | int | 可读写，简单要素类个数 |
| Type | MDEntityType | 可读写，类类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDFDatasetDesc 成功返回新的 MDFDatasetDesc 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDIdentification类

- Kind: `class`
- API name: `MDIdentification`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDIdentification%E7%B1%BB.htm
- Content checksum: `4b87571b96ae87bf87b58118c4c4ee03258cc82cbc6d98f43bd907eee84757d9`

## MDIdentification 类

要素数据集元数据

构造函数： public MDIdentification();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Abstract | string | 可读写，摘要 |
| Location | string | 可读写，数据位置 |
| SubTitle | string | 可读写，子标题 |
| Tags | string | 可读写，标签 |
| Title | string | 可读写，标题 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDIdentification 成功返回新的 MDIdentification 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDMapsetDesc类

- Kind: `class`
- API name: `MDMapsetDesc`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDMapsetDesc%E7%B1%BB.htm
- Content checksum: `acf15a8fd32b3d41ae6b959daea6074c8d2307e5f9bf7509bb5478e58b3f9041`

## MDMapsetDesc 类

地图集元数据

构造函数： public MDMapsetDesc();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Combine | string | 可读写，地图集类型 |
| FrameCount | int | 可读写，图幅个数 |
| LayerCount | int | 可读写，层类个数 |
| Name | string | 可读写，类名 |
| Type | MDEntityType | 可读写，类类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDMapsetDesc 成功返回新的 MDMapsetDesc 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDMosaicDatasetDesc类

- Kind: `class`
- API name: `MDMosaicDatasetDesc`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDMosaicDatasetDesc%E7%B1%BB.htm
- Content checksum: `60f6856447a2ef9fecd10cbb257c1bb944c73d5e319b5212c3240c3abd85737d`

## MDMosaicDatasetDesc 类

镶嵌数据集元数据

构造函数： public MDMosaicDatasetDesc();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BandCount | Short | 可读写，波段数 |
| CellType | string | 可读写，像元类型 |
| ColumnCount | int | 可读写，列数 |
| Name | string | 可读写，类名 |
| RowCount | int | 可读写，行数 |
| Type | MDEntityType | 可读写，类类型 |
| XResolution | double | 可读写， X 方向分辨率 |
| YResolution | double | 可读写， Y 方向分辨率 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDMosaicDatasetDesc 成功返回新的 MDMosaicDatasetDesc 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDNativeEnv类

- Kind: `class`
- API name: `MDNativeEnv`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDNativeEnv%E7%B1%BB.htm
- Content checksum: `877956e292dae38281aaf6cde0f0d464b3235cc93054e3834b439e618a7ad51a`

## MDNativeEnv 类

环境描述

构造函数： public MDNativeEnv();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| OSCharset | string | 可读写，字符集 |
| OSLanguage | string | 可读写，语言 |
| OSVersion | string | 可读写，系统版本 |
| SoftwareInfo | string | 可读写，软件版本 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDNativeEnv 成功返回新的 MDNativeEnv 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDNetClsDesc类

- Kind: `class`
- API name: `MDNetClsDesc`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDNetClsDesc%E7%B1%BB.htm
- Content checksum: `27491b2613c4df279f56c9125b537ee77a9f3b340c15f7c7dcc1390481a877fa`

## MDNetClsDesc 类

网络类元数据

构造函数： public MDNetClsDesc();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| LayerCount | int | 只读，层个数 |
| Name | string | 可读写，类名 |
| Type | MDEntityType | 可读写，类类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddLayer( MDNetLayer layer ) | bool 成功返回 true ，失败返回 False | 增加网络类层元数据 | layer: 网络类层元数据 |
| Clone() | MDNetClsDesc 成功返回新的 MDNetClsDesc 对象，失败返回 null | 复制 | 无 |
| DeleteLayer( int index ) | bool 成功返回 true ，失败返回 False | 删除网络类层元数据 | index: 层索引 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetLayer( int index ) | MDNetLayer 成功返回层类 | 得到网络类层元数据 | index: 层索引 |
| SetLayer( int index, MDNetLayer layer ) | bool 成功返回 true ，失败返回 False | 设置网络类层元数据 | index: 层索引 layer: 网络类层元数据 |

## MDNetLayer类

- Kind: `class`
- API name: `MDNetLayer`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDNetLayer%E7%B1%BB.htm
- Content checksum: `6c5efd8dd305c6823409c357d238bc6bc6e461170dbdafe979681b1b7a419d44`

## MDNetLayer 类

网络类层元数据

构造函数： public MDNetLayer();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Name | string | 可读写，层名称 |
| NetPolicy | string | 可读写，建网策略 |
| SFClsCount | long | 只读，层包含简单要素类元数据个数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddSFClsInfo( MDSFClsDesc mdsfcls ) | bool 成功返回 true ，失败返回 False | 增加简单要素类元数据 | mdsfcls: 简单要素类元数据 |
| Clone() | MDNetLayer 成功返回新的 MDNetLayer 对象，失败返回 null | 复制 | 无 |
| DeleteSFClsInfo( int index ) | bool 成功返回 true ，失败返回 False | 删除简单要素类元数据 | index: 数据索引 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetSFClsInfo( int index ) | MDSFClsDesc 成功返回 简单要素类元数据 | 得到简单要素类元数据 | index: 数据索引 |
| SetSFClsInfo( int index, MDSFClsDesc mdsfcls ) | bool 成功返回 true ，失败返回 False | 设置简单要素类元数据 | index: 数据索引 mdsfcls: 简单要素类元数据 |

## MDOClsDesc类

- Kind: `class`
- API name: `MDOClsDesc`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDOClsDesc%E7%B1%BB.htm
- Content checksum: `1b4ba81e28a738a6a1470dd7f533a51bf57a1bc43e86d42b769038d709dec510`

## MDOClsDesc 类

对象类元数据

构造函数： public MDOClsDesc();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | long | 可读写，数据个数 |
| Name | string | 可读写，类名 |
| Type | MDEntityType | 可读写，类类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDOClsDesc 成功返回新的 MDOClsDesc 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDProduct类

- Kind: `class`
- API name: `MDProduct`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDProduct%E7%B1%BB.htm
- Content checksum: `47d4ce9df4aba382f1d85572064a9e46f09b9b7f83413e5a3177a83b140603eb`

## MDProduct 类

产品元数据

构造函数： public MDProduct();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ModifyDate | DateTime | 可读写，修改时间 |
| OwnerUnit | string | 可读写，所有者单位 |
| ProduceDate | DateTime | 可读写，生产时间 |
| ProduceUnit | string | 可读写，生产单位 |
| PublishDate | DateTime | 可读写，出版时间 |
| PublishUnit | string | 可读写，出版单位 |
| Version | string | 可读写，版本 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDProduct 成功返回新的 MDProduct 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDRCatalogDesc类

- Kind: `class`
- API name: `MDRCatalogDesc`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDRCatalogDesc%E7%B1%BB.htm
- Content checksum: `d80646109498d6f138c80b0661bd627e74b362d025865e57f4cb887ec18c44c9`

## MDRCatalogDesc 类

栅格目录元数据

构造函数： public MDRCatalogDesc();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Name | string | 可读写，类名 |
| RDatasetCount | int | 可读写，栅格数据集个数 |
| Type | MDEntityType | 可读写，类类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDRCatalogDesc 成功返回新的 MDRCatalogDesc 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDRClsDesc类

- Kind: `class`
- API name: `MDRClsDesc`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDRClsDesc%E7%B1%BB.htm
- Content checksum: `d9bf22e6cf440dc85864867d1a2b2107a83df1f392f8543089b0b67d5b21c3b7`

## MDRClsDesc 类

关系类元数据

构造函数： public MDRClsDesc();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DestCls | MDRelObj | 可读写，目的类对象 |
| MappingType | string | 可读写，映射类型 |
| Name | string | 可读写，类名 |
| OriCls | MDRelObj | 可读写，源类对象 |
| RelType | string | 可读写，关系类型 |
| Type | MDEntityType | 可读写，类类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDRClsDesc 成功返回新的 MDRClsDesc 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDRDatasetDesc类

- Kind: `class`
- API name: `MDRDatasetDesc`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDRDatasetDesc%E7%B1%BB.htm
- Content checksum: `75e6f2b10ff5f5b80d3ea30530ac315935e2aa621f1860731ced00fc7eadec11`

## MDRDatasetDesc 类

栅格数据集元数据

构造函数： public MDRDatasetDesc();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BandCount | short | 可读写，波段数 |
| CellType | string | 可读写，像元类型 |
| ColumnCount | int | 可读写，列数 |
| CompressType | string | 可读写，压缩类型 |
| DataType | string | 可读写，数据类型， DEM/IMG |
| Name | string | 可读写，类名 |
| PyramidCount | short | 可读写，金字塔层数 |
| RowCount | int | 可读写，行数 |
| Type | MDEntityType | 可读写，类类型 |
| XResolution | double | 可读写，行向分辨率 |
| YResolution | double | 可读写，列向分辨率 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDRDatasetDesc 成功返回新的 MDRDatasetDesc 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDRelObj类

- Kind: `class`
- API name: `MDRelObj`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDRelObj%E7%B1%BB.htm
- Content checksum: `b0de88ab585e7b6d96c4fe8f90851dc8ca141f27f9a5475f443aba7cb3b0d7af`

## MDRelObj 类

关系类元数据

构造函数： public MDRelObj();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ClsName | string | 可读写，类名称 |
| FKey | string | 可读写，外关键字 |
| PKey | string | 可读写，主关键字 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDRelObj 成功返回新的 MDRelObj 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## MDSFClsDesc类

- Kind: `class`
- API name: `MDSFClsDesc`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/1-MDSFClsDesc%E7%B1%BB.htm
- Content checksum: `490946f1a3775a19640d2aedf76bed1dc127f10f9d77cc60669433fdb3589e03`

## MDSFClsDesc 类

简单要素类元数据

构造函数： public MDSFClsDesc();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | long | 可读写，数据个数 |
| GeomType | string | 可读写，几何类型 |
| Name | string | 可读写，类名 |
| Type | MDEntityType | 可读写，类类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | MDSFClsDesc 成功返回新的 MDSFClsDesc 对象，失败返回 null | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |

## AddType枚举

- Kind: `enum`
- API name: `AddType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/4-AddType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `e086cf3c9ccae819710f1ca44c5956465a55b3d380bd7f9da23f73dc727ca2c3`

## AddType 枚举

附件数据类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Picture | 图片 |

## SaveType枚举

- Kind: `enum`
- API name: `SaveType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Metadata/4-SaveType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `c86e1972e2150a9358d9827767ef1527e53b32b66578c37223a811736a4c322a`

## SaveType 枚举

存储类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Data | 数据 |
| FilePath | 路径 |
