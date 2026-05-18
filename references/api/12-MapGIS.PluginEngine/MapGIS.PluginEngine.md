# MapGIS.PluginEngine

- Assembly: `12-MapGIS.PluginEngine`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.PluginEngine命名空间

- Kind: `namespace`
- API name: `MapGIS.PluginEngine`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/0-MapGIS.PluginEngine%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `dfebc94d93c187580a2c09b8a301e04533a85409bc930393c549dc76f1e170f0`

# MapGIS.PluginEngine 命名空间

插件引擎

| 类 | 说明 |
| --- | --- |
| AssemblyUpdateUrlAttribute | 定义程序集清单的工具更新地址自定义特性 |
| ComboBoxItem | 组合框插件项 |
| GalleryItem | 工具廊插件项 |
| StateEventArgs | 状态事件参数 |

| 接口 | 说明 |
| --- | --- |
| IApplication | 运行框架接口 |
| IAppLogManager | 系统日志管理接口 |
| IBar | 工具条接口 |
| ICheckBox | 复选框插件接口 |
| ICommand | 命令插件接口 |
| IConnect | 连接接口 |
| IContentsView | 内容视图接口 |
| IDockWindow | 停靠窗口接口 |
| IDropDown | 下拉框接口 |
| IDynamicMenuGroup | 动态菜单组接口 |
| IDynamicMenuManager | 动态菜单管理接口 |
| IEditCombobox | 可编辑下拉框接口 |
| IFunction | 功能插件接口 |
| IGallery | Gallery 接口 |
| IItem | 项接口 |
| ILayoutContentsView | 版面内容视图插件 |
| IMapContentsView | 地图内容视图插件 |
| IMenuBar | 菜单栏 |
| IPermissionManager | 权限验证接口 |
| IPlugin | 插件基接口 |
| IPluginContainer | 插件容器接口 |
| IProgress | 进度条接口 |
| IRecentFileGroup | 最近文件组接口 |
| IRecentFileManager | 最近文件管理对象 |
| IRibbonPage | Ribbon 风格页面插件 |
| IRibbonPageCategory | Ribbon 风格页面类别 |
| IRibbonPageGroup | Ribbon 风格页面组 |
| ISceneContentsView | 三维场景内容视图 |
| IStatesManager | 状态管理接口 |
| IStatic | 静态框接口 |
| IStatusBar | 状态栏接口 |
| ISubItem | 子项接口 |
| IToolBar | 工具条插件 |
| IWelcomeScreen | 欢迎屏接口 |

| 枚举 | 说明 |
| --- | --- |
| CheckState | 指定一个控件的状态，例如复选框可以是选中、未选中或设置为不确定状态。 |
| DockingStyle | 停靠面板插件停靠位置 |
| ProgressAlignment | 进度条插件对齐位置 |
| StaticAlignment | 静态框的水平对齐方式 |
| StaticItemSize | 静态框的尺寸控制方式 |

## AssemblyUpdateUrlAttribute类

- Kind: `class`
- API name: `AssemblyUpdateUrlAttribute`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/1-AssemblyUpdateUrlAttribute%E7%B1%BB.htm
- Content checksum: `9e38fe5e9cd1a464b15b778468962d71e03aa4759b3fd1bd7b398da215f35ee9`

## AssemblyUpdateUrlAttribute 类

定义程序集清单的工具更新地址自定义特性

构造函数： public AssemblyUpdateUrlAttribute(string updateUrl);

| 参数 | 描述 |
| --- | --- |
| updateUrl | 工具更新地址信息 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| UpdateUrl | string | 只读，获取工具更新地址信息 |

## ComboBoxItem类

- Kind: `class`
- API name: `ComboBoxItem`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/1-ComboBoxItem%E7%B1%BB.htm
- Content checksum: `70962047f067bfbd303f45e65f313b7fa1eedf94ae5c673001c08fb5a087dacd`

## ComboBoxItem 类

组合框插件项

构造函数： public ComboBoxItem(object value);

| 参数 | 描述 |
| --- | --- |
| value | 项值 |

构造函数： public ComboBoxItem(string description, object value);

| 参数 | 描述 |
| --- | --- |
| description | 项标题 ( 仅当 IEditCombobox 的 Editable 为 false 才有意义 ) |
| value | 项值 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| description | string | 项描述 ( 仅当 IEditCombobox 的 Editable 为 false 才有意义 ) |
| value | object | 项值 |

## GalleryItem类

- Kind: `class`
- API name: `GalleryItem`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/1-GalleryItem%E7%B1%BB.htm
- Content checksum: `0598ac0c902d64360a1f38ecc26ab934a5c3860c7369e849e0f635a08399b72c`

## GalleryItem 类

工具廊插件项

构造函数： public GalleryItem();

构造函数： public GalleryItem(string caption, string description, Bitmap image, Bitmap hoverimage, string groupname);

| 参数 | 描述 |
| --- | --- |
| caption | 标题 |
| description | 描述 |
| image | 图标 |
| hoverimage | Hover 图标与下拉图标 |
| groupname | 所属组名 |

构造函数： public GalleryItem(string caption, string description, Bitmap image, Bitmap hoverimage, string groupname, bool Checked);

| 参数 | 描述 |
| --- | --- |
| caption | 标题 |
| description | 描述 |
| image | 图标 |
| hoverimage | Hover 图标与下拉图标 |
| groupname | 所属组名 |
| Checked | 初始状态是否被按下 |

构造函数： public GalleryItem(string caption, string description, Bitmap image, Bitmap hoverimage, string groupname, string tooltip);

| 参数 | 描述 |
| --- | --- |
| caption | 标题 |
| description | 描述 |
| image | 图标 |
| hoverimage | Hover 图标与下拉图标 |
| groupname | 所属组名 |
| tooltip |  |

构造函数： public GalleryItem(string caption, string description, Bitmap image, Bitmap hoverimage, string groupname, string tooltip, object tag);

| 参数 | 描述 |
| --- | --- |
| caption | 标题 |
| description | 描述 |
| image | 图标 |
| hoverimage | Hover 图标与下拉图标 |
| groupname | 所属组名 |
| tooltip |  |
| tag | 获取或设置工具廊项有关数据的对象 |

构造函数： public GalleryItem(string caption, Bitmap image, string groupname);

| 参数 | 描述 |
| --- | --- |
| caption | 标题 |
| image | 图标 |
| groupname | 所属组名 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Caption | string | 可读写，标题 |
| Checked | bool | 可读写，初始状态是否被按下 |
| Description | string | 可读写，描述 |
| Groupname | string | 可读写，所属组名 |
| Hoverimage | Bitmap | 可读写， Hover 图标与下拉图标 |
| Image | Bitmap | 可读写，图标 |
| Tag | object | 可读写，获取或设置工具廊项有关数据的对象 |
| ToolTip | string | 可读写， ToolTip |

## StateEventArgs类

- Kind: `class`
- API name: `StateEventArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/1-StateEventArgs%E7%B1%BB.htm
- Content checksum: `c76bce778027882e8eed2f53316f391b06ae1b353e0ff6c39d3f728b3aa89b01`

## StateEventArgs 类

状态事件参数类

构造函数： public StateEventArgs();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| _Dictionary | Dictionary<object, object> |  |

## IApplication接口

- Kind: `interface`
- API name: `IApplication`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IApplication%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `8d3f97c2b116b548f7fdc4dd8fccc168bf6e559c8041227b739afeedb756a697`

## IApplication 接口

运行框架接口

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ActiveContentsView | IContentsView | 只读，获取当前激活的内容视图 |
| AppLogManager | IAppLogManager | 只读，框架日志管理对象 备注：所有应用程序的日志均从应用程序的 exe.config 中获取配置信息，所以必须保证 exe.config 中的信息正确可用。需要强调几点（我们约定的以及 exe.config 和 Log4net 要求）： 1 、用户生成的 EXE 已经被我们嵌入了 [assembly: log4net.Config.XmlConfigurator(ConfigFileExtension = "config", Watch = false)] ； 2 、同时我们在生成时也生成了良好的 exe.config ，里面根据应用程序名称（小写）创建了一个 Logger ，该 Logger 最好不要删除，否则可能导致系统无法记录错误日志； 3 、用户在扩展日志时调用该方法得必须修改 exe.config ，如果 exe.config 已经存在 name 的 Logger ，那么则会返回次 Logger 对象，否则返回新建 Logger （该 Logger 继承 Root 属性）； 4 、特别注意 exe.config 中 log4net 必须放在 configuration 下的第一个子节点（ configSections 必须有但不计为第一个子节点）。 |
| args | string[] | 只读，获取参数 |
| Document | Document | 只读，获取地图文档对象 |
| DynamicMenuManager | IDynamicMenuManager | 只读，获取动态菜单组 |
| PermissionManager | IPermissionManager | 只读，权限验证接口 |
| PluginContainer | IPluginContainer | 只读，获取插件容器对象 备注：此对象可用于获取运行时管理的各种插件对象（ ICommand 、 IDockWindow 、 IMenuBar 等等）。 |
| RecentFileManager | IRecentFileManager | 只读，获取最近文件管理对象 |
| StateManager | IStatesManager | 只读，获取状态管理对象 |
| TabbedMdi | bool | 可读写，获取 / 设置应用程序标签模式 |
| Title | string | 可读写，系统框架名称 |
| WorkSpaceEngine | IWorkSpace | 只读，工作空间引擎 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CloseApplication() | 无 | 关闭应用程序 | 无 |
| LayoutMdi( MdiLayout value ) | 无 | 在 MDI 父窗体内排列多文档界面 (MDI) 子窗体。 | value ：布局方式 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| event ApplicationClosedHandler ApplicationClosedEvent | 关闭应用程序后事件 | 无 |
| event ApplicationClosingHandler ApplicationClosingEvent | 关闭应用程序前事件 | 无 |
| event ApplicationLoadedHandler ApplicationLoadedEvent | 应用程序启动后事件 | 无 |

## IAppLogManager接口

- Kind: `interface`
- API name: `IAppLogManager`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IAppLogManager%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `f980e5acb81ff2b7d911789de0947c2060e267d1c694d292c2e1f1e0a177e2f3`

## IAppLogManager 接口

系统日志管理接口

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| GetLogger( string name ) | IAppLog | 根据名称来获取 IAppLog ，所有应用程序的日志均从应用程序的 exe.config 中获取配置信息，所以必须保证 exe.config 中的信息正确可用。 需要强调几点（我们约定的以及 exe.config 和 Log4net 要求）： 1. 用户生成的 EXE 已经被我们嵌入了 [assembly: log4net.Config.XmlConfigurator(ConfigFileExtension = "config", Watch = false)] ； 2. 同时我们在生成时也生成了良好的 exe.config ，里面根据应用程序名称（小写）创建了一个 Logger ，该 Logger 最好不要删除，否则可能导致系统无法记录错误日志； 3. 用户在扩展日志时调用该方法得必须修改 exe.config ，如果 exe.config 已经存在 name 的 Logger ，那么则会返回次 Logger 对象，否则返回新建 Logger （该 Logger 继承 Root 属性）； 4. 特别注意 exe.config 中 log4net 必须放在 configuration 下的第一个子节点（ configSections 必须有但不计为第一个子节点）。 | name |

## IBar接口

- Kind: `interface`
- API name: `IBar`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IBar%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `845e83dd3ffa45f5cfcdefef86a7c81ff4c9dafeb4c27cf9946d0580e611a727`

## IBar 接口

工具条接口

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AttachContentsViewKey | string | 只读，菜单栏、工具条或者状态栏的绑定的视图的 Key 。 备注：其格式为“ [ 命名空间 ].[ 视图的类名 ]” |
| Caption | string | 只读，菜单栏、工具条或者状态栏的标题 |
| IItems | IItem [] | 只读，菜单栏、工具条或者状态栏上的插件功能项的集合 |

## ICheckBox接口

- Kind: `interface`
- API name: `ICheckBox`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-ICheckBox%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `199b19da9a6d577b6297fb95c104f67b0ae4a7e97d308dbb2f6049ab2f5f297a`

## ICheckBox 接口

复选框插件接口

| 父类 | 描述 |
| --- | --- |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AllowThreeState | bool | 只读，复选框是否支持三种选择状态 |
| Caption | string | 只读，复选框的标题 |
| Category | string | 只读，复选框所属的类别 |
| Enabled | bool | 只读，复选框是否可用 |
| InitState | CheckState | 只读，复选框的初始选择状态 |
| Message | string | 只读，鼠标移到复选框上时状态栏上显示的文本 |
| Name | string | 只读，复选框的名称，无实际意义 |
| Tooltip | string | 只读，鼠标停留在复选框上时弹出的提示文本 |
| Width | int | 只读，复选框界面对象的宽度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| OnCheckStateChanged( CheckState newCheckState, CheckState oldCheckState ) | 无 | 复选框的选择状态改变时引发的事件 | newCheckState ：改变后的选择状态 oldCheckState ：改变前的选择状态 |
| OnCreate( IApplication app ) | 无 | 复选框被创建时引发的事件 | app ：框架的宿主对象 |

## ICommand接口

- Kind: `interface`
- API name: `ICommand`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-ICommand%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `dfe703a647ae1b191c72030817aa6e9bbbf6fd7f79542af456133ec257f3b9aa`

## ICommand 接口

命令插件接口

| 父类 | 描述 |
| --- | --- |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Bitmap | Bitmap | 只读，命令按钮的图标 |
| Caption | string | 只读，命令按钮的标题 |
| Category | string | 只读，命令按钮所属的类别 |
| Checked | bool | 只读，命令按钮是否处于按下状态 |
| Enabled | bool | 只读，命令按钮是否可用 |
| Message | string | 只读，鼠标移到命令按钮上时状态栏上显示的文本 |
| Name | string | 只读，命令按钮的名称，无实际意义 |
| Tooltip | string | 只读，鼠标停留在命令按钮上时弹出的提示文本 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| OnClick() | 无 | 命令按钮被单击时引发的事件 | 无 |
| OnCreate( IApplication app ) | 无 | 命令按钮被创建时引发的事件 | app ：框架的宿主对象 |

## IConnect接口

- Kind: `interface`
- API name: `IConnect`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IConnect%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `02f54f8cd141c66b932f1ed98a01a83be6b604937bf26366fb08e7b7ea5a5402`

## IConnect 接口

连接接口

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| OnConnection( IApplication app ) | 无 | 当框架准备加载此 DLL 时，首先调用此方法 | app |
| OnDisconnection() | 无 | 当框架卸载此 DLL 后，调用此方法 | 无 |

## IContentsView接口

- Kind: `interface`
- API name: `IContentsView`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IContentsView%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `3578361137f9e2f8a183966dac23c687f2e6988d2b0edaa9535200819832d0a8`

## IContentsView 接口

内容视图接口

| 父类 | 描述 |
| --- | --- |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Bitmap | Bitmap | 只读，内容视图的图标 |
| Caption | string | 只读，内容视图的标题 |
| ControlBox | bool | 只读，在内容视图的标题栏是否显示控件框，即是否显示关闭按钮 |
| InitCreate | bool | 只读，内容视图是否初始加载 |
| Name | string | 只读，内容视图的名称，无实际意义 |
| ObjecthWnd | Control | 只读，停靠在内容视图上的用户控件 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| OnActive( bool isActive ) | 无 | 内容视图的激活状态发生改变时引发的事件 | isActive ：内容视图的激活状态 |
| OnClose() | 无 | 内容视图被关闭时引发的事件 | 无 |
| OnCreate( IApplication app ) | 无 | 内容视图被创建时引发的事件 | app ：框架的宿主对象 |

## IDockWindow接口

- Kind: `interface`
- API name: `IDockWindow`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IDockWindow%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `af9a7dd9dc46fe0dde10fe7396651355cbb9ebaa970c6f263d57e21fd93d7d11`

## IDockWindow 接口

停靠窗口接口

| 父类 | 描述 |
| --- | --- |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Bitmap | Bitmap | 只读，停靠窗口的图标 |
| Caption | string | 只读，停靠窗口的标题 |
| ChildHWND | Control | 只读，停靠窗口上停靠的用户控件 |
| DefaultDock | DockingStyle | 只读，停靠窗口的默认停靠位置 |
| InitCreate | bool | 只读，停靠窗口是否初始加载 |
| Name | string | 只读，停靠窗口的名称，无实际意义 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| OnActive( bool isActive ) | 无 | 停靠窗口的激活状态发生改变时引发的事件 | isActive ：停靠窗口的激活状态 |
| OnCreate( IApplication app ) | 无 | 停靠窗口被创建时引发的事件 | app ：框架的宿主对象 |
| OnDestroy() | 无 | 停靠窗口被销毁时引发的事件 | 无 |

## IDropDown接口

- Kind: `interface`
- API name: `IDropDown`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IDropDown%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `0ad9b5ec976216c073343be65650abc62efb32c9c429ae78e2ccbba0324a8ca7`

## IDropDown 接口

下拉框接口

| 父类 | 描述 |
| --- | --- |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Bitmap | Bitmap | 只读，命令按钮的图标 |
| Caption | string | 只读，命令按钮的标题 |
| Category | string | 只读，命令按钮所属的类别 |
| DropDownControl | Control | 只读，下拉控件 |
| Enabled | bool | 只读，命令按钮是否可用 |
| Message | string | 只读，鼠标移到命令按钮上时状态栏上显示的文本 |
| Name | string | 只读，命令按钮的名称，无实际意义 |
| ShowCloseButton | bool | 只读，是否显示 DropDownControl 的关闭按钮 |
| ShowSizeGrip | bool | 只读，是否显示 DropDownControl 的更改大小的握力按钮 |
| Tooltip | string | 只读，鼠标停留在命令按钮上时弹出的提示文本 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| OnClick() | 无 | 命令按钮被单击时引发的事件 | 无 |
| OnCreate( IApplication app ) | 无 | 命令按钮被创建时引发的事件 | app ：框架的宿主对象 |

## IDynamicMenuGroup接口

- Kind: `interface`
- API name: `IDynamicMenuGroup`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IDynamicMenuGroup%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `e6544280cb1823d7af146199d5c5a7a2e91c2f6d4e3fc2ac1e2969a26d513822`

## IDynamicMenuGroup 接口

动态菜单组接口

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，获取动态菜单组中菜单项的个数 |
| Key | string | 只读，动态菜单组的 Key |
| Title | string | 只读，动态菜单组的标题 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Add( string caption, object value, bool isChecked, Image glyph ) | bool 成功 /true ，失败 /false | 向动态菜单组中增加一个菜单项 ( 菜单项以 value 唯一标识 ) | caption ：菜单项标题 ( 为 null 时，取 value.ToString() 值 ) value ：菜单项值，不能为 null isChecked ：菜单项是否为 Checked 状态 glyph ：菜单项图标 ( 可以为 null) |
| Clear() | bool 成功 /true ，失败 /false | 清空此动态菜单组中所有菜单项 | 无 |
| GetCaption( object value ) | string 标题 | 根据菜单项值获取菜单项的标题 | value ：值 |
| GetChecked( object value ) | bool Checked 返回真，否则假 | 根据菜单项值获取菜单项的状态 | value ：值 |
| GetImage( object value ) | Image 图标 | 根据菜单项的值获取菜单项的图标 | value ：值 |
| Insert( int index, string caption, object value, bool isChecked, Image glyph ) | bool 成功 /true ，失败 /false | 向动态菜单组中插入一个菜单项 ( 菜单项以 value 唯一标识 ) | index ：插入位置 caption ：菜单项标题 ( 为 null 时，取 value.ToString() 值 ) value ：菜单项值，不能为 null isChecked ：菜单项是否为 Checked 状态 glyph ：菜单项图标 ( 可以为 null) |
| Remove( object value ) | bool 成功 /true ，失败 /false | 根据菜单项值删除菜单项 | value ：菜单项值 |
| RemoveAt( int index ) | bool 成功 /true ，失败 /false | 根据菜单项 Index 删除菜单项 | index ：菜单项 Index |
| RemoveRange( int startIndex, int count ) | bool 成功 /true ，失败 /false | 批量删除菜单项 | startIndex ：起始位置 count ：删除个数 |
| SetCaption( object value, string caption ) | bool 成功 /true ，失败 /false | 根据菜单项值设置菜单项的标题 | value ：值 caption ：标题 |
| SetChecked( object value, bool isChecked ) | bool 成功 /true ，失败 /false | 根据菜单项值设置菜单项的 Check 状态 | value ：菜单项值 isChecked ：状态 |
| SetImage( object value, Image image ) | bool 成功 /true ，失败 /false | 根据菜单项的值设置菜单项的图标 | value ：值 image ：图片 |
| ToString() | string | ToString | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| event DynamicMenuClickHandler DynamicMenuClickEvent | 动态菜单组中菜单项的 Click 事件 | 无 |

## IDynamicMenuManager接口

- Kind: `interface`
- API name: `IDynamicMenuManager`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IDynamicMenuManager%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `699fb413bbe8ab0d226be74085a74de82f816523f714f9338960ae7d7261efb8`

## IDynamicMenuManager 接口

动态菜单管理接口

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，动态菜单组数量 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Add( string groupKey, string groupTitle ) | IDynamicMenuGroup 动态菜单组 | 增加一个动态菜单组 | groupKey ：组 Key groupTitle ：组标题 |
| Clear() | bool | 清空动态菜单组 | 无 |
| Insert( int index, string groupKey, string groupTitle ) | IDynamicMenuGroup 动态菜单组 | 插入一个动态菜单组 | index ：插入位置 groupKey ：组 Key groupTitle ：组标题 |
| Remove( string groupKey ) | bool 成功 /true ，失败 /false | 重载 . 根据动态菜单组 Key 删除 | groupKey ：欲删除的动态菜单组 Key |
| Remove( IDynamicMenuGroup group ) | bool 成功 /true ，失败 /false | 重载 . 删除一个动态菜单组 | group ：欲删除的动态菜单组 |
| RemoveAt( int index ) | bool 成功 /true ，失败 /false | 根据动态菜单组 Index 删除 | index ：序号 |
| RemoveRange( int startIndex, int count ) | bool 成功 /true ，失败 /false | 批量删除动态菜单组 | startIndex ：起始位置 count ：删除个数 |

## IEditCombobox接口

- Kind: `interface`
- API name: `IEditCombobox`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IEditCombobox%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `45f0801a211744a89fcd9baba57553913c9ab5313811405ff15cbec9823f3987`

## IEditCombobox 接口

可编辑下拉框接口

| 父类 | 描述 |
| --- | --- |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Caption | string | 只读， 组合框的标题 |
| Category | string | 只读， 组合框所属的类别 |
| DropDownRows | int | 只读， 组合框下拉时显示的最多的项数 |
| Editable | bool | 只读， 组合框是否可编辑输入（ IsDropDown 属性设为 true 时，此属性才有意义） |
| Enabled | bool | 只读， 组合框是否可用 |
| IsDropDown | bool | 只读， 组合框是否为 Combobox 。为 true ，则为 Combobox ，否则为 TextBox 。 |
| Items | ComboBoxItem[] | 只读， 组合框的下拉项的集合（ IsDropDown 属性设为 true 时，此属性才有意义） |
| Message | string | 只读， 鼠标移到组合框上时状态栏上出现的文本 |
| Name | string | 只读， 组合框的名称，无实际意义 |
| Tooltip | string | 只读， 鼠标停留在组合框上时弹出的提示文本 |
| Value | object | 只读， 组合框的初始显示值 |
| Width | int | 只读， 组合框界面对象的宽度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| EditValueChanged( object value ) | 无 | 组合框的 EditValue 修改时引发的事件 | value ：值 |
| OnCreate( IApplication app ) | 无 | 组合框被创建时引发的事件 | app ：框架的宿主对象 |

## IFunction接口

- Kind: `interface`
- API name: `IFunction`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IFunction%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `e15f005195bf04a190f2063adeebb9d1ca30cbefc9b531cf3bd2b3ef8acf9859`

## IFunction 接口

功能插件接口

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Invoke( object obj, object arg ) | object | 功能调用 | obj ：调用对象 arg ：参数 |

## IGallery接口

- Kind: `interface`
- API name: `IGallery`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IGallery%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `42b430b03515875c3d3c2c5816d18a6351812dc109dd7d7902ab019631cc2bc7`

## IGallery 接口

Gallery 接口

备注：此插件仅能在 Ribbon 框架中使用

| 父类 | 描述 |
| --- | --- |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AllowHoverImages | bool | 只读， 工具廊是否显示 HoverImage |
| Caption | string | 只读， 工具廊的标题 |
| ColumnCount | int | 只读， 工具廊显示的列的数量 |
| DrawImageBackground | bool | 只读， 绘制 GalleryItem 时是否绘制背景 |
| Enabled | bool | 只读， Gallery 是否可用 |
| GalleryItems | GalleryItem [] | 只读， 工具廊中的 GalleryItem 的集合 |
| HoverImageSize | Size | 只读， 工具廊中的 HoverImage 的大小 |
| IItems | IItem [] | 只读， 工具廊中功能项的集合 |
| ImageSize | Size | 只读， 工具廊中项的图像的大小 |
| Message | string | 只读， 鼠标移到工具廊上时状态栏上出现的文本 |
| Name | string | 只读， 工具廊的名称，无实际意义 |
| PopupColumnCount | int | 只读， 工具廊下拉时显示的列的数量 |
| PopupImageSize | Size | 只读， 工具廊下拉时图像的大小 |
| PopupRowCount | int | 只读， 工具廊下拉时显示的行的数量 |
| RowCount | int | 只读， 工具廊显示的行的数量 |
| ShowGroupCaption | bool | 只读， 是否显示工具廊的组标题 |
| ShowItemText | bool | 只读， 是否显示 GalleryItem 的 Text( 包括 GalleryItem 的 Caption 和 Description) |
| Tooltip | string | 只读， 鼠标停留在工具廊上时弹出的提示文本 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| ItemClick( GalleryItem item ) | 无 | 工具廊中的项被单击时引发的事件 | item ：项 |
| OnCreate( IApplication app ) | 无 | 工具廊被创建时引发的事件 | app ：框架的宿主对象 |

## IItem接口

- Kind: `interface`
- API name: `IItem`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IItem%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `8c13a1a80d33d8f051b13897d3b3525b1b0b23a35465712c2a66c3f7b99202c0`

## IItem 接口

项接口

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Group | bool | 可读写，确定是否从此项开始一个新的组 |
| Key | string | 可读写，此项的功能 Key ，一般是某个插件项的 ID ，格式为 [ 插件项的命名空间 ].[ 插件项的类名 ] |
| ShowLargeImage | bool | 可读写，是否显示大图标 |

## ILayoutContentsView接口

- Kind: `interface`
- API name: `ILayoutContentsView`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-ILayoutContentsView%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `50edf568edb742fa05ada9593eef928d0a56665964e1602b46f9da97a545362e`

## ILayoutContentsView 接口

版面内容视图插件

| 接口 | 描述 |
| --- | --- |
| IContentsView | 内容视图接口 |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| LayoutControl | LayoutControl | 只读，版面视图控件 |

## IMapContentsView接口

- Kind: `interface`
- API name: `IMapContentsView`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IMapContentsView%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `2d950d1447c553291a2a0028fffd61db8b08bbeca8e63895200d1d5b219fecb3`

## IMapContentsView 接口

地图内容视图插件

| 接口 | 描述 |
| --- | --- |
| IContentsView | 内容视图接口 |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ActiveTool | ITool | 可读写，当前的激活工具按钮 |
| MapControl | MapControl | 只读，内容视图中的地图控制控件 |

## IMenuBar接口

- Kind: `interface`
- API name: `IMenuBar`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IMenuBar%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `348ff9d8915836e011aa103ce8bb153b4ac04e894ae109369fa75504ab8b4d30`

## IMenuBar 接口

菜单栏

| 接口 | 描述 |
| --- | --- |
| IBar | 工具条接口 |
| IPlugin | 插件基接口 |

## IPermissionManager接口

- Kind: `interface`
- API name: `IPermissionManager`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IPermissionManager%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `f90ac2e44320d52bde7e393ac056734df26f6e08986619e5cb908c326eda5748`

## IPermissionManager 接口

权限验证接口

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CheckData( string url, string mode ) | int 大于 0: 有此数据权限 | 验证数据权限 | url ：数据 url mode |
| CheckFunction( string url ) | int 大于 0: 有此功能权限 | 验证功能权限 | url ：功能 url |
| Login( string user, string password ) | int 大于 0 登陆成功 | 登陆方法 | user ：用户名 password ：密码 |

## IPluginContainer接口

- Kind: `interface`
- API name: `IPluginContainer`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IPluginContainer%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `4d08a3fcb32ca72aee8165403e797a0135580d783d0e3a7fe0d2beb5759f49cb`

## IPluginContainer 接口

插件容器接口

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AssemblyArray | ArrayList | 只读，获得已经加载的程序集绝对路径集合 |
| CheckBoxes | Dictionary<string, ICheckBox > | 只读，获得 CheckBox 集合 |
| Commands | Dictionary<string, ICommand > | 只读，获得 Command 集合 |
| ContentsViews | Dictionary<string, IContentsView > | 只读，获得内容视窗集合 |
| DockWindows | Dictionary<string, IDockWindow > | 只读，获得浮动窗口集合 |
| DropDowns | Dictionary<string, IDropDown > | 只读，获得 DropDown 集合 |
| EditComboboxes | Dictionary<string, IEditCombobox > | 只读，获得 EditCombobox 集合 |
| Functions | Dictionary<string, IFunction > | 只读，获得 Bitmap 集合 |
| Galleries | Dictionary<string, IGallery > | 只读，获得 Gallery 集合 |
| MenuBars | Dictionary<string, IMenuBar > | 只读，获得菜单集合 |
| PackageArray | ArrayList | 只读，获得已经加载扩展包路径集合 |
| Progresses | Dictionary<string, IProgress > | 只读，获得 Progress 集合 |
| RibbonPageCategories | Dictionary<string, IRibbonPageCategory > | 只读，获得 RibbonPageCategory 集合 |
| RibbonPageGroups | Dictionary<string, IRibbonPageGroup > | 只读，获得 RibbonPageGroup 集合 |
| RibbonPages | Dictionary<string, IRibbonPage > | 只读，获得 RibbonPage 集合 |
| Statics | Dictionary<string, IStatic > | 只读，获得 Static 集合 |
| StatusBars | Dictionary<string, IStatusBar > | 只读，获得状态栏集合 |
| SubItems | Dictionary<string, ISubItem > | 只读，获得 ISubItem 集合 |
| ToolBars | Dictionary<string, IToolBar > | 只读，获得工具栏集合 |
| Tools | Dictionary<string, ITool > | 只读，获得 Tool 集合 |
| WelcomeScreens | Dictionary<string, IWelcomeScreen > | 只读，获得 WelcomeScreen 集合 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| ActiveContentsView( IContentsView contentsView ) | 无 | 激活内容视图插件 | contentsView ：内容视图插件 |
| ActiveDockWindow( IDockWindow dockWindow ) | 无 | 激活停靠窗口插件 | dockWindow ：停靠窗口插件 |
| AddComboBoxItem( IEditCombobox editCombobox, ComboBoxItem comboBoxItem ) | int 返回大于 0 的整数，失败返回 -1 。 | 添加下拉框插件项 备注：当 IEditCombobox 的 IsDropDown 为 true 时，此方法才有意义 | editCombobox ：编辑下拉框插件 comboBoxItem ：下拉框项 |
| CloseContentsView( IContentsView contentsView ) | 无 | 关闭内容视图插件 | contentsView ：内容视图插件 |
| CloseUpDropDownControl( IDropDown dropDowm ) | 无 | 关闭下拉插件 | dropDowm ：下拉插件 |
| CreateContentsView( string typeName, string key ) | IContentsView 内容视图对象 | 创建内容视图插件 | typeName ：内容视图类型 key ：内容视图 key |
| CreateDockWindow( string typeName ) | IDockWindow 停靠窗口对象 | 创建停靠窗口插件 | typeName ：类型名 |
| DestroyDockWindow( IDockWindow dockWindow ) | 无 | 销毁停靠窗口插件 | dockWindow ：停靠窗口插件 |
| GetContentsViewText( IContentsView contentsView ) | string 若不存在 contentsView ，返回 null ，否则返回其标题 | 获取内容视图插件标题 | contentsView ：内容视图插件 |
| IncrementProgress( IProgress progress, int value ) | 无 | 按指定的数量增加进度栏的当前位置 | progress ：进度条插件 value ：增加的值 |
| PerformStepProgress( IProgress progress ) | 无 | 按照 Step 属性的数量增加进度栏的当前位置 | progress ：进度条插件 |
| PluginEnable( IPlugin plugin, bool enable ) | 无 | 重载 . 设置插件是否可用。 支持插件类型为： ICommand 、 ITool 、 IEditCombobox 、 ICheckBox 、 IGallery 、 IStatic 、 IProgress 、 IMenuBar 、 IToolBar( 工具条下所有控件 Enable) | plugin enable |
| PluginEnable( string pluginTypeName, bool enable ) | 无 | 重载 . 设置插件是否可用。 支持插件类型为： ICommand 、 ITool 、 IEditCombobox 、 ICheckBox 、 IGallery 、 IStatic 、 IProgress 、 IMenuBar 、 IToolBar( 工具条下所有控件 Enable) | pluginTypeName ：插件类型名 ( 支持通过设计器自定义的插件 ( 以 guid 开头 )) enable |
| PluginIsEnable( IPlugin plugin ) | bool 获取使能状态 | 获取插件使能状态 备注：支持插件类型为： ICommand 、 ITool 、 IEditCombobox 、 ICheckBox 、 IGallery 、 IStatic 、 IProgress | plugin ：目标插件 |
| PluginIsVisible( IPlugin plugin ) | bool 可见 /true ，不可见 /false | 获取插件可见属性 支持插件类型为： ICommand 、 ITool 、 IEditCombobox 、 ICheckBox 、 IGallery 、 IStatic 、 IProgress 、 IMenuBar 、 IToolBar 、 IRibbonPageCategory 、 IRibbonPage 、 IRibbonPageGroup 、 IDockWindow | plugin ：目标插件 |
| PluginVisible( IPlugin plugin, bool visible ) | 无 | 重载 . 设置插件是否可见 设置插件 Visible ，支持插件类型为： ICommand 、 ITool 、 IEditCombobox 、 ICheckBox 、 IGallery 、 IStatic 、 IProgress 、 IMenuBar 、 IToolBar 、 IRibbonPageCategory 、 IRibbonPage 、 IRibbonPageGroup 、 IDockWindow 、 IContentsView | plugin visible |
| PluginVisible( string pluginTypeName, bool visible ) | 无 | 重载 . 设置插件是否可见 设置插件 Visible ，支持插件类型为： ICommand 、 ITool 、 IEditCombobox 、 ICheckBox 、 IGallery 、 IStatic 、 IProgress 、 IMenuBar 、 IToolBar 、 IRibbonPageCategory 、 IRibbonPage 、 IRibbonPageGroup 、 IDockWindow 、 IContentsView | pluginTypeName ：插件类型名 ( 支持通过设计器自定义的插件 ( 以 guid 开头 )) visible |
| RemoveComboBoxItem( IEditCombobox editCombobox, object value ) | 无 | 移除编辑下拉框插件中的项 备注：当 IEditCombobox 的 IsDropDown 为 true 时，此方法才有意义 | editCombobox ：编辑下拉框插件对象 value ：项 |
| SelectPage( IRibbonPage ribbonPage ) | 无 | 选中 RibbonPage | ribbonPage ribbonPage |
| SetCheckBoxState( ICheckBox checkBox, CheckState newCheckState ) | 无 | 设置 CheckBox 状态 | checkBox ： checkBox 接口 newCheckState ：状态 |
| SetCommandCheckState( ICommand command, bool checkState ) | 无 | 设置 command 插件是否处于选中状态 | command ：命令插件 checkState ：状态 |
| SetContentsViewText( IContentsView contentsView, string contentsViewText ) | 无 | 设置 ContentsView 标题 | contentsView ：内容视图插件 contentsViewText ：标题 |
| SetEditComboboxText( IEditCombobox editCombobox, string text ) | 无 | 设置 IEditCombobox 的 Text 备注：当 IEditCombobox 的 IsDropDown 为 true 、 Editable 为 false 时此方法无效 | editCombobox ：可编辑下拉框插件 text ：显示文本 |
| SetGalleryItemCheckState( GalleryItem galleryItem, bool checkState ) | 无 | 设置 GalleryItem 的 Check 状态 | galleryItem ： GalleryItem 插件 checkState ：选中状态 |
| SetPluginCaption( IPlugin plugin, string caption ) | 无 | 设置插件标题 ( 支持 ICommand 插件、 IDockWindow 插件 ) | plugin caption |
| SetPluginImage( IPlugin plugin, Image image ) | 无 | 设置插件图标 备注：支持 ICommand 、 IDropDown 插件 | plugin ：目标插件 image ：图标对象 |
| SetProgressValue( IProgress progress, int value ) | 无 | 设置进度条值 | progress ：进度条插件 value ：进度条值 |
| SetStaticCaption( IStatic staticPlugin, string caption ) | 无 | 设置静态框标题 | staticPlugin ：静态框插件 caption ：标题 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| event CanPluginEnableEventHandler CanPluginEnableEvent | 插件是否可用事件 , 用户通过此事件设置插件的可用状态 ( 支持 ICommand 、 ITool 、 IEditCombobox 、 ICheckBox 、 IGallery 、 IStatic 、 IProgress 插件 ) | CanEnable Plugin |
| event CommandClickedHandler CommandClickedEvent | Command 插件点击事件 | 无 |
| event ContentsViewChangedHandler ContentsViewChangedEvent | 激活内容视图改变事件 | 无 |
| event ContentsViewClosingHandler ContentsViewClosingEvent | 内容视图关闭前事件 | Cancel CloseReason |
| event DockWindowChangedHandler DockWindowChangedEvent | 激活停靠面板改变事件 | 无 |
| event PluginLoadedHandler PluginLoadedEvent | 插件加载事件 | 无 |
| event PluginUnLoadedHandler PluginUnLoadedEvent | 插件卸载事件 | 无 |

## IPlugin接口

- Kind: `interface`
- API name: `IPlugin`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IPlugin%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `d98b7b3547beb28b122660dc6cd0e45aab02208c414d8f0a2436bd9fc46bf0f0`

## IPlugin 接口

插件基接口

## IProgress接口

- Kind: `interface`
- API name: `IProgress`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IProgress%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `8707f4d48341f92855eb5b05e6729926e577cefdd7b1700e1a74d6e3dfde251a`

## IProgress 接口

进度条接口

此插件仅能在状态栏中使用

| 父类 | 描述 |
| --- | --- |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Alignment | ProgressAlignment | 只读，进度条的水平对齐方式 |
| Caption | string | 只读，进度条的标题 |
| Category | string | 只读，进度条所属的类别 |
| Height | int | 只读，进度条界面对象的高度 |
| Maximum | int | 只读，进度条的最大进度值 |
| Minimum | int | 只读，进度条的最小进度值 |
| Name | string | 只读，进度条的名称，无实际意义 |
| Step | int | 只读，进度条移动的布值 |
| Width | int | 只读，进度条界面对象的宽度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| OnCreate( IApplication app ) | 无 | 进度条被创建时引发的事件 | app ：框架的宿主对象 |

## IRecentFileGroup接口

- Kind: `interface`
- API name: `IRecentFileGroup`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IRecentFileGroup%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `338d332de5b671c00cb0fe32845c2e68831b2de6752b2f5081751c47fe6e7b60`

## IRecentFileGroup 接口

最近文件组接口

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，个数 |
| Item | string | 只读，成员项 |
| Key | int | 只读，键值 |
| MaxCount | int | 只读，最大值 |
| Title | string | 只读，标题 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clear() | bool 成功 /true ，失败 /false | 清空 | 无 |
| GetChecked( string filePath ) | bool 成功 /true ，失败 /false | 获取被选中项 | filePath ：文件路径 |
| Insert( int index, string filePath ) | bool 成功 /true ，失败 /false | 插入项 | index ：序号 filePath ：文件路径 |
| Remove( string filePath ) | bool 成功 /true ，失败 /false | 移除 | filePath ：文件路径 |
| RemoveAt( int index ) | bool 成功 /true ，失败 /false | 移除指定序号项 | index ：序号 |
| RemoveRange( int startIndex, int count ) | bool 成功 /true ，失败 /false | 移除指定序号段 | startIndex ：起始位置 count ：个数 |
| SetChecked( string filePath, bool isChecked ) | bool 成功 /true ，失败 /false | 设置选中项 | filePath ：文件路径 isChecked ：是否选中 |
| ToString() | string | 转为字符串 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| event RecentFileClickHandler RecentFileClickEvent | 最近文件项单击事件 | 无 |

## IRecentFileManager接口

- Kind: `interface`
- API name: `IRecentFileManager`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IRecentFileManager%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `5ebb489e3ebc66fcce3b7b87aaa90e686bc720466e702e811936ebc8bfb5c4cd`

## IRecentFileManager 接口

最近文件管理对象

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，个数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Add( string groupKey, string groupTitle, int maxCount ) | IRecentFileGroup 最近文件组 | 添加 | groupKey ：组键 groupTitle ：组标题 maxCount ：最大数目 |
| Clear() | bool 成功 /true ，失败 /false | 清空 | 无 |
| Insert( int index, string groupKey, string groupTitle, int maxCount ) | IRecentFileGroup 最近文件组 | 插入 | index ：序号 groupKey ：组键 groupTitle ：组标题 maxCount ：最大数 |
| Remove( string groupKey ) | bool 成功 /true ，失败 /false | 重载 . 移除 | groupKey ：组键 |
| Remove( IRecentFileGroup group ) | bool 成功 /true ，失败 /false | 重载 . 移除 | group ：最近文件组 |
| RemoveAt( int index ) | bool 成功 /true ，失败 /false | 移除指定序号项 | index ：序号 |
| RemoveRange( int startIndex, int count ) | bool 成功 /true ，失败 /false | 批量移除 | startIndex ：起始位置 count ：个数 |

## IRibbonPageCategory接口

- Kind: `interface`
- API name: `IRibbonPageCategory`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IRibbonPageCategory%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `8a53188ec67589d921fd47c1b0f0afe97b5b39a2d1f83a5f73a4772ce2d4aa07`

## IRibbonPageCategory 接口

Ribbon 风格页面类别

| 父类 | 描述 |
| --- | --- |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AttachContentsViewKey | string | 只读， 页面类别绑定的视图的 Key ，其格式为“ [ 命名空间 ].[ 视图的类名 ] ” |
| Color | Color | 只读， 页面类别的背景色 ( 常用 Color.FromArgb(231, 193, 253)) |
| Name | string | 只读， 页面类别的名称，无实际意义 |
| Text | string | 只读， 页面类别的标题 |
| Visible | bool | 只读， 页面类别是否可见 |

## IRibbonPageGroup接口

- Kind: `interface`
- API name: `IRibbonPageGroup`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IRibbonPageGroup%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `80e3273790a0c7af7d5e170dd7768a8b5a276075acda1ce5d7d8ffcc49f1d04c`

## IRibbonPageGroup 接口

Ribbon 风格页面组

| 父类 | 描述 |
| --- | --- |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ClickKey | string | 只读， 单击 RibbonPageGroup 的 CaptionButton 时执行的功能 (ShowCaptionButton 属性为 true 时才有意义 ) |
| IItems | IItem [] | 只读， 页面组中的插件功能项的集合 |
| Name | string | 只读， 页面组的名称，无实际意义 |
| PageKey | string | 只读， 页面组所属的页面的 Key ，其格式为“ [ 命名空间 ].[ 页面的类名 ] ” |
| ShowCaptionButton | bool | 只读， 页面组上是否显示 CaptionButton 。所谓 CaptionButton 是指页面组右下角的功能按钮。 |
| Text | string | 只读， 页面组的标题 |

## IRibbonPage接口

- Kind: `interface`
- API name: `IRibbonPage`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IRibbonPage%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `737c8dd4a9389c5ce27a345869e7b075e9b7e0d8d5e4121ccea291fa343d6974`

## IRibbonPage 接口

Ribbon 风格页面插件

| 父类 | 描述 |
| --- | --- |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CategoryKey | string | 只读， 页面所属的页面类别的 Key ，其格式为“ [ 命名空间 ].[ 页面类别的类名 ] ” |
| Name | string | 只读， 页面的名称，无实际意义 |
| Selected | bool | 只读， 初始是否选中 |
| Text | string | 只读， 页面的标题 |

## ISceneContentsView接口

- Kind: `interface`
- API name: `ISceneContentsView`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-ISceneContentsView%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `060fadf83dc1b24ea8843cabceecac6bf377ea78c0260c58624bee17a61e64e1`

## ISceneContentsView 接口

三维场景内容视图

| 接口 | 描述 |
| --- | --- |
| IContentsView | 内容视图接口 |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SceneControl | SceneControl | 只读，内容视图中的场景控制控件 |

## IStatesManager接口

- Kind: `interface`
- API name: `IStatesManager`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IStatesManager%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `8f8cf5b0b6ff2a9a8ba03ecb4507acee7e0a33b153ee47ad571a877179bf8982`

## IStatesManager 接口

状态管理接口

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| OnStateChanged( object sender, StateEventArgs e ) | 无 | 状态正在改变时执行 | sender ：对象 e ：状态参数 |
| PluginStateChanged( object Key, object Value ) | 无 | 插件状态改变后执行 | Key ：键 Value ：值 |
| SetEnableState( IPlugin plugin, object Key, object Value ) | 无 | 设置插件使能状态 | plugin ：目标插件 Key ：键 Value ：值 |
| SetVisableState( IPlugin plugin, object Key, object Value ) | 无 | 设置插件可见状态 | plugin ：目标插件 Key ：键 Value ：值 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| event StateChangedTimeHandler BeginStateChangedEvent |  | 无 |
| event StateChangedTimeHandler EndStateChangedEvent |  | 无 |
| event StateChangedHandler StateChangedEvent |  | 无 |

## IStatic接口

- Kind: `interface`
- API name: `IStatic`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IStatic%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `38b5168d5f3587946e666fae46deeabca86b22c81bb653a2d488e0118d1295c3`

## IStatic 接口

静态框接口

此插件仅能在状态栏中使用

| 父类 | 描述 |
| --- | --- |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Alignment | StaticAlignment | 只读，静态框的水平对齐方式 |
| AutoSize | StaticItemSize | 只读，静态框的尺寸控制方式 |
| Caption | string | 只读，静态框的标题 |
| Category | string | 只读，静态框所属的类别 |
| Name | string | 只读，静态框的名称，无实际意义 |
| Width | int | 只读，静态框的界面对象的宽度（只有在 AutoSize 设为 None 时，此属性才有意义） |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| OnCreate( IApplication app ) | 无 | 静态框被创建时引发的事件 | app ：框架的宿主对象 |
| OnDoubleClick() | 无 | 双击静态框引发的事件 | 无 |

## IStatusBar接口

- Kind: `interface`
- API name: `IStatusBar`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IStatusBar%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `9340db0652d38e046fe76f48c850b70cc28758d9ea956ea1a0bb31db5e0794d8`

## IStatusBar 接口

状态栏接口

| 接口 | 描述 |
| --- | --- |
| IBar | 工具条接口 |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| IsDefaultStatusBar | bool | 只读，状态栏是否是默认状态栏。在当前激活视图没有被绑定到指定状态栏时，显示默认状态栏。 |

## ISubItem接口

- Kind: `interface`
- API name: `ISubItem`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-ISubItem%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `0157770d316a0063f57e81c977472f1b042acb65171610c51751930466ee9436`

## ISubItem 接口

子项接口

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Bitmap | Bitmap | 只读，图标 |
| Caption | string | 只读，标题 |
| Group | bool | 只读，该按钮是否属于一个新组 |
| Message | string | 只读，鼠标移到命令按钮上时状态栏上显示的文本 |
| Name | string | 只读，无实际意义 |
| Tooltip | string | 只读，鼠标停留在命令按钮上时弹出的提示文本 |

## IToolBar接口

- Kind: `interface`
- API name: `IToolBar`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IToolBar%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `80d5658781cce043cce3488fc2650c6b536ada88503546c7ff485164180f37fc`

## IToolBar 接口

工具条插件

| 接口 | 描述 |
| --- | --- |
| IBar | 工具条接口 |
| IPlugin | 插件基接口 |

## IWelcomeScreen接口

- Kind: `interface`
- API name: `IWelcomeScreen`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/2-IWelcomeScreen%E6%8E%A5%E5%8F%A3.htm
- Content checksum: `9ac57f8000ed6c7bbe2d1b37439d44850b2833572dd0f0aa78be4b8545e83031`

## IWelcomeScreen 接口

欢迎屏接口

| 父类 | 描述 |
| --- | --- |
| IPlugin | 插件基接口 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Result | DialogResult | 只读，欢迎屏显示框的返回值 |
| ScreenImage | Image | 只读，欢迎屏中显示的图片 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Close() | 无 | 关闭欢迎屏 | 无 |
| Show() | 无 | 显示欢迎屏 | 无 |

## CheckState枚举

- Kind: `enum`
- API name: `CheckState`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/4-CheckState%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `acf4b2f2c98cb8c38cf5edcee54a8d0b1fab6d7ae7a26a4a345d6a8722fae18e`

## CheckState 枚举

指定一个控件的状态，例如复选框可以是选中、未选中或设置为不确定状态。

### 成员

| 成员 | 说明 |
| --- | --- |
| Checked | 该控件处于选中状态。 |
| Indeterminate | 该控件处于不确定状态。一个不确定的控件通常具有灰色的外观。 |
| Unchecked | 该控件处于未选中状态 |

## DockingStyle枚举

- Kind: `enum`
- API name: `DockingStyle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/4-DockingStyle%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `864dbd28400aab4c796ec314144a4ec2d2b470ec669f5499007abe57be82dbdb`

## DockingStyle 枚举

停靠面板插件停靠位置

### 成员

| 成员 | 说明 |
| --- | --- |
| Bottom | 底端 |
| Float | 悬浮 |
| Left | 左边 |
| Right | 右边 |
| Top | 顶端 |

## ProgressAlignment枚举

- Kind: `enum`
- API name: `ProgressAlignment`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/4-ProgressAlignment%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `fc05b21ba7e43a2a4ec94fffa96adcec56df909267dd41f029805aa08d7a5aca`

## ProgressAlignment 枚举

进度条插件对齐位置

### 成员

| 成员 | 说明 |
| --- | --- |
| Default | 默认位置 |
| Left | 靠左 |
| Right | 靠右 |

## StaticAlignment枚举

- Kind: `enum`
- API name: `StaticAlignment`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/4-StaticAlignment%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `69d3f446c61a07196db5f7bd7d8cb5164f3c9bc21802bc901f4a422a55b8599a`

## StaticAlignment 枚举

静态框的水平对齐方式

### 成员

| 成员 | 说明 |
| --- | --- |
| Default | 默认对齐 |
| Left | 左侧对齐 |
| Right | 右侧对齐 |

## StaticItemSize枚举

- Kind: `enum`
- API name: `StaticItemSize`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/12-MapGIS.PluginEngine/MapGIS.PluginEngine/4-StaticItemSize%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `2affdf4f5d98f04c3e91de6af4c5b5e87f6ceb39141e1acb3fadfb3bc972b694`

## StaticItemSize 枚举

静态框的尺寸控制方式

### 成员

| 成员 | 说明 |
| --- | --- |
| Content | 内容长度控制 |
| None | 无 , 根据静态文本框插件 Width 属性控制 |
| Spring | 弹性控制 |
