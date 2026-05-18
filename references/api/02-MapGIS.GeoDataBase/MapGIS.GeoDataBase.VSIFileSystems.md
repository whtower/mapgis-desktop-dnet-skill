# MapGIS.GeoDataBase.VSIFileSystems

- Assembly: `02-MapGIS.GeoDataBase`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoDataBase.VSIFileSystems命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoDataBase.VSIFileSystems`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.VSIFileSystems/0-MapGIS.GeoDataBase.VSIFileSystems%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `87d61b461beedcb45b2bfba8c02905b15f7ac03315f98d97895d815fa43b94c0`

# MapGIS.GeoDataBase.VSIFileSystems 命名空间

| 类 | 说明 |
| --- | --- |
| VSIFile |  |
| VSIFileSystem |  |

## VSIFileSystem类

- Kind: `class`
- API name: `VSIFileSystem`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.VSIFileSystems/1-VSIFileSystem%E7%B1%BB.htm
- Content checksum: `c52ebee4eae0f24b7fb723859b577c42911486c841c464b86c9cf46387fb44f4`

## VSIFileSystem 类

VSI 文件系统

构造函数： public VSIFileSystem();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static VSIFileMkdir( string filePath, int mode ) | int 成功返回 1 |  | filePath ：文件路径 mode ：模式 |
| static VSIFileReadDir( string filePath, bool bFolder ) | List<string> 成功返回文件目录列表 | 重载 . 读取目录 | filePath ：文件路径 bFolder ：是否为文件夹 |
| static VSIFileReadDir( string filePath, List<string> fileTypeList ) | List<string> 成功返回文件目录列表 | 重载 . 读取目录 | filePath ：文件路径 fileTypeList ：文件类型列表 |
| static VSIFileReadDirEx( string filePath, List<string> fileTypeList, int nMaxFiles ) | List<string> 成功返回文件目录列表 | 读取目录 | filePath ：文件路径 fileTypeList ：文件类型列表 nMaxFiles ：最大文件数 |
| static VSIFileReadDirRecursive( string filePath, List<string> fileTypeList ) | List<string> 成功返回文件目录列表 | 递归读取目录 | filePath ：文件路径 fileTypeList ：文件类型列表 |
| static VSIFileRename( string filePath1, string filePath2 ) | int 成功返回 1 | 重命名 | filePath1: 原文件的路径 filePath2: 新文件的路径 |
| static VSIFileRmdir(string filePath) | int 成功返回 1 | 删除目录 | filePath: 输入目录的路径 |
| static VSIFileStat(string filePath) | int 1 文件； 2 文件夹；其他失败 | 判断是文件 , 还是文件夹 | filePath: 文件的路径 |
| static VSIFileUnlink(string filePath) | int 成功返回 1 | 删除文件 | filePath: 输入文件的路径 |

## VSIFile类

- Kind: `class`
- API name: `VSIFile`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/02-MapGIS.GeoDataBase/MapGIS.GeoDataBase.VSIFileSystems/1-VSIFile%E7%B1%BB.htm
- Content checksum: `003e6517b8254b254335559b5fe0171dedad1400792885bab47b9284ad9f3910`

## VSIFile 类

VSI 文件类

构造函数： public VSIFile();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Close() | 无 | 关闭文件 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Flush() | 无 | 刷新写入的数据 | 无 |
| IsEof() | bool 文件尾返回 true | 判断是否是文件尾 | 无 |
| Open( string filePath, string access ) | int 成功返回 1 | 打开文件 | filePath ：文件路径 access ： |
| Read( long nSize, long nCount, ref byte[] pBuffer ) | long 返回读取的字节数 | 读文件 | nSize: 数据的字节大小 nCount: 数据量 pBuffer: 读取文件的缓冲，大小是 nCount * nSize |
| Rewind() | 无 | 定位文件开始位置 | 无 |
| Seek( long nOffset, int nWhence ) | long 新的位置 | 定位文件到指定位置 | nOffset: 偏移 nWhence: 偏移位置， 0 ：文件头， 1 ：当前位置， 2 ：文件末尾 |
| Tell() | long 返回文件当前位置 | 获取文件当前位置 | 无 |
| Write( long nSize, long nCount, byte[] pBuffer ) | long 返回写的字节数 | 写文件 | nSize: 数据的字节大小 nCount: 数据量 pBuffer: 写文件的数据，大小是 nCount * nSize |
