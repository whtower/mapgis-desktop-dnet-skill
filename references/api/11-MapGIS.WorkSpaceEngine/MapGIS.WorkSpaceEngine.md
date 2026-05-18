# MapGIS.WorkSpaceEngine

- Assembly: `11-MapGIS.WorkSpaceEngine`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.WorkSpaceEngine命名空间

- Kind: `namespace`
- API name: `MapGIS.WorkSpaceEngine`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/11-MapGIS.WorkSpaceEngine/MapGIS.WorkSpaceEngine/0-MapGIS.WorkSpaceEngine%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `69e589d37d1dd550514b6f3036d6d0a1e46da1099bae83f2d9f79056a743b266`

# MapGIS.WorkSpaceEngine 命名空间

工作空间

| 接口 | 说明 |
| --- | --- |
| IMenuExtander | 菜单扩展接口，用户对 INodeStyle 中 IPopupMenu 进行扩展 |
| IMenuItem | 用户菜单项，用户勿直接实现，可以通过 ISingleMenuItem 和 IMultiMenuItem 来实现 |
| IMultiMenuItem | 复选节点右键菜单项 |
| IMultiPopMenu | 复选节点右键菜单 |
| INodeStyle | 节点样式 |
| IPopMenu | 用户右键菜单基接口，用户勿直接实现，可以通过 ISinglePopMenu 和 IMultiPopMenu 来实现 |
| ISingleMenuItem | 单选节点右键菜单项 |
| ISinglePopMenu | 单选节点右键菜单 |
| ISubItem | 含多级子菜单项的菜单项 |
| IWorkSpace | 工作空间引擎，负责样式的加载和菜单状态操作以及一些中间转储功能， 如需高级应用（截获或抛送消息时）可以将其转换为 MapGIS.WorkSpaceEngine.WorkSpace 对象 |

## IMenuExtander接口

- Kind: `interface`
- API name: `IMenuExtander`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/11-MapGIS.WorkSpaceEngine/MapGIS.WorkSpaceEngine/2-IMenuExtander%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `6b8b63ee59cb47d80984ed2b5bbbb4cd52e3189925fcb033079f24d384a444ce`

## IMenuExtander 接口

菜单扩展接口，用户对 INodeStyle 中 IPopupMenu 进行扩展

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ItemType | Type | 只读，节点类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddItem( IMenuItem item ) | int 返回正确索引（按总菜单项计算索引） | 添加菜单项 | item |
| ClearItems() | 无 | 清空扩展菜单项集合 | 无 |
| GetIndex( IMenuItem item ) | int 返回索引（按总菜单项计算索引） | 重载 . 获取索引（仅在扩展集合中计算） | item |
| GetIndex( string itemType ) | int 返回索引（按总菜单项计算索引） | 重载 . 获取索引（在整个集合中计算） | itemType ：菜单项的类型串： item.ToString() |
| GetItems() | IMenuItem [] | 获取菜单项总集合 ( 扩展项加固有项 ) 的副本 | 无 |
| InsertItem( IMenuItem item, int index ) | int 返回正确索引（按总菜单项计算索引） | 插入菜单项（一定会插入成功的，小于 0 则插入 0 号位置，大于 Max 则添加到末尾） | item index ：要插入的位置（按总菜单项计算索引） |
| RemoveItem( IMenuItem item ) | bool 菜单项位于扩展集合中返回 true ，否则返回 false | 重载 . 移除菜单项 | item |
| RemoveItem( int index ) | bool 菜单项位于扩展集合中返回 true ，否则返回 false | 重载 . 移除制定位置菜单项（按总菜单项计算索引） | index |

## IMenuItem接口

- Kind: `interface`
- API name: `IMenuItem`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/11-MapGIS.WorkSpaceEngine/MapGIS.WorkSpaceEngine/2-IMenuItem%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `b6b7a9ba34ed9e1949d3ce72afbc5eb2f09e151d8616fdaf7cd34408649b859b`

## IMenuItem 接口

用户菜单项，用户勿直接实现，可以通过 ISingleMenuItem 和 IMultiMenuItem 来实现

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BeginGroup | bool | 只读，是否启用分割符 |
| Bitmap | Bitmap | 只读，菜单项图标 |
| Caption | string | 只读，命令按钮的标题 |
| Checked | bool | 只读，命令按钮是否选中 |
| Enabled | bool | 只读，命令按钮是否可用 |
| Visible | bool | 只读，命令按钮是否可见 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| OnCreate( IWorkSpace ws ) | 无 | 创建后事件 | ws |

## IMultiMenuItem接口

- Kind: `interface`
- API name: `IMultiMenuItem`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/11-MapGIS.WorkSpaceEngine/MapGIS.WorkSpaceEngine/2-IMultiMenuItem%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `b21f04cc3128ec1599adb5297bcb9181063ba65a8a4e87675074e57540210d74`

## IMultiMenuItem 接口

复选节点右键菜单项

| 父类 | 描述 |
| --- | --- |
| IMenuItem | 用户菜单项 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| OnClick( DocumentItem [] items ) | 无 | 点击菜单项 | items |

## IMultiPopMenu接口

- Kind: `interface`
- API name: `IMultiPopMenu`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/11-MapGIS.WorkSpaceEngine/MapGIS.WorkSpaceEngine/2-IMultiPopMenu%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `6531adea2da84734155a761b0bae4346d7cccb67e23261c70a322f110984373a`

## IMultiPopMenu 接口

复选节点右键菜单

| 父类 | 描述 |
| --- | --- |
| IPopMenu | 用户右键菜单基接口 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Opening( DocumentItem [] items ) | 无 | 菜单展开前过程 | items |

## INodeStyle接口

- Kind: `interface`
- API name: `INodeStyle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/11-MapGIS.WorkSpaceEngine/MapGIS.WorkSpaceEngine/2-INodeStyle%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `7999fbd963d7a4983c30ae17881ed3be7e012f435f8b4295470eb72f04b025a5`

## INodeStyle 接口

节点样式

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Bitmap | Bitmap | 只读，节点图标 |
| ItemType | Type | 只读，节点类型 |
| PopMenu | IPopMenu | 只读，节点右键菜单 |
| SelectedBitmap | Bitmap | 只读，节点选中图标 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| GetSubTypeBitMap( DocumentItem item ) | Bitmap | 取子类型样式 | item |

## IPopMenu接口

- Kind: `interface`
- API name: `IPopMenu`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/11-MapGIS.WorkSpaceEngine/MapGIS.WorkSpaceEngine/2-IPopMenu%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `70d53df7f4dd5f7d1b0378ff5137777bd08ea84d6f79548cb4157fd5bbb3baa0`

## IPopMenu 接口

用户右键菜单基接口，用户勿直接实现，可以通过 ISinglePopMenu 和 IMultiPopMenu 来实现

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Items | IMenuItem [] | 只读，菜单栏插件功能项的集合 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| OnCreate( IWorkSpace ws ) | 无 | 创建后事件 | ws |

## ISingleMenuItem接口

- Kind: `interface`
- API name: `ISingleMenuItem`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/11-MapGIS.WorkSpaceEngine/MapGIS.WorkSpaceEngine/2-ISingleMenuItem%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `b33b099f4502c763f6858e23329b0d3d1423e0badca792518bcdcbf9d3dda284`

## ISingleMenuItem 接口

单选节点右键菜单项

| 父类 | 描述 |
| --- | --- |
| IMenuItem | 用户菜单项 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| OnClick( DocumentItem item ) | 无 | 点击菜单项 | item |

## ISinglePopMenu接口

- Kind: `interface`
- API name: `ISinglePopMenu`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/11-MapGIS.WorkSpaceEngine/MapGIS.WorkSpaceEngine/2-ISinglePopMenu%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `a59e4cddc97bdf104cf694d51d70863c512316390cdf465455e5562f691b22dd`

## ISinglePopMenu 接口

单选节点右键菜单

| 父类 | 描述 |
| --- | --- |
| IPopMenu | 用户右键菜单基接口 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Opening( DocumentItem item ) | 无 | 菜单展开前过程 | item |

## ISubItem接口

- Kind: `interface`
- API name: `ISubItem`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/11-MapGIS.WorkSpaceEngine/MapGIS.WorkSpaceEngine/2-ISubItem%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `2bf98bead08babbea0cfc3961db3649c5206180099b8df8a0ddcd9650c6416a5`

## ISubItem 接口

含多级子菜单项的菜单项

| 父类 | 描述 |
| --- | --- |
| IMenuItem | 用户菜单项 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Items | IMenuItem [] | 只读，菜单栏插件功能项的集合 |

## IWorkSpace接口

- Kind: `interface`
- API name: `IWorkSpace`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/11-MapGIS.WorkSpaceEngine/MapGIS.WorkSpaceEngine/2-IWorkSpace%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `cc665e445ba3fa89a2b5405f51525319af577e8bacf2198850bbdbc4af87f543`

## IWorkSpace 接口

工作空间引擎，负责样式的加载和菜单状态操作以及一些中间转储功能， 如需高级应用（截获或抛送消息时）可以将其转换为 MapGIS.WorkSpaceEngine.WorkSpace 对象

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| BeginUpdateTree() | 无 | 开始更新树界面 | 无 |
| ClearMapControl() | 无 | 清除所有 Map 和 MapControl 映射关系 | 无 |
| EndUpdateTree() | 无 | 结束更新树界面 | 无 |
| FireMenuItemClickEvent( string typeName, DocumentItem item ) | 无 | 触发 MenuItemOnClickEvent 事件 ( 通常由用户在 ISingleMenuItem 的 OnClick 中调用 ) | typeName item |
| FireMultiMenuItemClickEvent( string typeName, DocumentItem [] item ) | 无 | 触发 MultiMenuItemOnClickEvent 事件 ( 通常由用户在 IMultiMenuItem 的 OnClick 中调用 ) | typeName item |
| GetLayoutControl( Document doc ) | LayoutControl 对应的 LayoutControl | 根据 Map 获取 LayoutControl | doc ： doc 节点 |
| GetMapControl( Map map ) | MapControl 对应的 MapControl | 根据 Map 获取 MapControl | map ： Map 节点 |
| GetMenuExtand( Type type ) | IMenuExtander | 获取菜单扩展接口 | type |
| GetNodeStyle( Type type ) | INodeStyle 节点样式 | 获取节点样式 | type ：节点类型 |
| GetSceneControl( Scene scene ) | SceneControl 对应的 SceneControl | 根据 Scene 获取 SceneControl | scene ： Scene 节点 |
| LoadCustomWorkSpace( string AssemblyPath ) | 无 | 根据程序集部署工作空间 | AssemblyPath |
| SetLayoutControl( Document doc, LayoutControl layoutControl ) | 无 | 对 doc 设置 LayoutControl | doc ： doc 节点 layoutControl ：对应的 LayoutControl |
| SetMapControl( Map map, MapControl mapControl ) | 无 | 对 Map 设置 MapControl | map ： Map 节点 mapControl ：对应的 MapControl |
| SetMenuItemBeginGroup( IMenuItem item, bool bBeginGroup ) | bool 返回菜单项的 BeginGroup 属性 | 设置右键菜单项的 BeginGroup 属性 | item ：菜单项 bBeginGroup ：是否开始新的组 |
| SetMenuItemBitmap( IMenuItem item, Bitmap bitmap ) | Bitmap 返回菜单项最终图标 | 设置右键菜单图标 | item ：菜单项 bitmap ：图标 |
| SetMenuItemCaption( IMenuItem item, string caption ) | string 返回菜单项最终标题 | 设置右键菜单标题 | item ：菜单项 caption ：标题 |
| SetMenuItemChecked( IMenuItem item, bool bChecked ) | bool 返回菜单项最终是否选中 | 设置右键菜单是否选中 | item ：菜单项 bChecked ：是否选中 |
| SetMenuItemEnable( IMenuItem item, bool bEnable ) | bool 返回菜单项最终是否可用 | 设置右键菜单是否可用 | item ：菜单项 bEnable ：是否可用 |
| SetMenuItemVisible( IMenuItem item, bool bVisible ) | bool 返回菜单项最终是否可见 | 设置右键菜单是否可见 | item ：菜单项 bVisible ：是否可见 |
| SetSceneControl( Scene scene, SceneControl sceneControl ) | 无 | 对 Scene 设置 SceneControl | scene ： Scene 节点 sceneControl ：对应的 SceneControl |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| event ClickNodeHandler ClickNodeEvent | 单击节点事件 | 无 |
| event ClickNodeHandler DBClickNodeEvent | 双击节点事件 | 无 |
| event MenuItemOnClickHandler MenuItemOnClickEvent | 菜单项 Click 事件，由用户调用 FireMenuItemClickEvent 触发 ( 当用户不能在 Style 中实现 ISingleMenuItem 的 OnClick 方法时，便调用 FireMenuItemClickEvent 转发出去，由用户在别处处理 ) | 无 |
| event MultiMenuItemOnClickHandler MultiMenuItemOnClickEvent | 多选菜单项 Click 事件，由用户调用 FireMultiMenuItemClickEvent 触发 ( 当用户不能在 Style 中实现 IMultiMenuItem 的 OnClick 方法时，便调用 FireMultiMenuItemClickEvent 转发出去，由用户在别处处理 ) | 无 |
