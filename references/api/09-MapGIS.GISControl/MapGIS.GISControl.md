# MapGIS.GISControl

- Assembly: `09-MapGIS.GISControl`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GISControl命名空间

- Kind: `namespace`
- API name: `MapGIS.GISControl`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/0-MapGIS.GISControl%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `713d2124d58757923036409127ae6cdef5c9df1fba0339213e64f766d7ea51e9`

# MapGIS.GISControl 命名空间

视图控件，包括地图显示控件、属性视图显示控件、版面视图显示控件。

| 类 | 说明 |
| --- | --- |
| AttCommEventArgs | 属性视图事件 |
| AttControl | 属性视图控件 |
| AttSelRowEventArgs | 属性视图选择行改变事件 |
| BasToolChangedEventArgs | 交互工具发生改变时事件 |
| GeometrySelectEventArgs | 选择图元发生改变时 |
| GISBasTool | GIS 工具类基类 |
| HotKeyMng | 热键管理类 |
| LayoutControl | 版面视图控件 |
| MapControl | 地图视图控件 |
| PaperInfo | 纸张信息类 |
| PreviewControl | 打印预览视图 |
| RefreshDisplayScaleEventArgs | 刷新显示比例事件 |
| SketchTool | 草图工具 |
| SnapTool | 捕捉辅助工具，主要用于辅助 GISBasTool 在内部实现自动捕捉功能及效果 |

| 委托 | 说明 |
| --- | --- |
| AttControl.AttEndEditEventHandler | 属性视图控件的结束属性编辑事件委托 |
| AttControl.AttLBtDownEventHandler | 属性视图控件的鼠标左键按下事件委托 |
| AttControl.AttLBtUpEventHandler | 属性视图控件的鼠标左键松开事件委托 |
| AttControl.AttLDbClickEventHandler | 属性视图控件的鼠标左键双击事件委托 |
| AttControl.AttMouseMoveEventHandler | 属性视图控件的鼠标移动事件委托 |
| AttControl.AttRBtDownEventHandler | 属性视图控件的鼠标右键按下事件委托 |
| AttControl.AttRBtUpEventHandler | 属性视图控件的鼠标右键松开事件委托 |
| AttControl.AttSelRowChangedEventHandler | 属性视图控件的选择行发生变化事件委托 |
| LayoutControl.BasToolChangedEventHandle | 版面视图控件的交互工具发生改变时的事件委托 |
| LayoutControl.EditHistoryHandle | 版面视图控件的编辑历史事件委托 |
| LayoutControl.LayoutViewPostRefreshEventHandle | 版面视图控件的版面视图刷新之后响应事件委托 |
| LayoutControl.LayoutViewPreRefreshEventHandle | 版面视图控件的版面视图刷新之前响应事件委托 |
| LayoutControl.RefreshStateBarDisplayScaleEventHandle | 版面视图控件的地图显示比改变时响应事件委托 |
| LayoutControl.RefreshStateBarPositionDotEventHandle | 版面视图控件的状态栏显示坐标改变时响应事件委托 |
| MapControl.ActiveMapChangedEventHandle | 地图视图控件的当前激活地图改变时响应事件委托 |
| MapControl.BasToolChangedEventHandle | 地图视图控件的交互工具发生改变时响应事件委托 |
| MapControl.BeginDrawingEventHandle | 地图视图控件的开始绘制事件委托 |
| MapControl.DataViewGetBoundEventHandle | 地图视图控件的复位时获取自定义显示范围事件委托 |
| MapControl.DoingWheelEventHandle | 地图视图控件的鼠标滚轮缩放地图其地图刷新之前响应事件委托 |
| MapControl.EditHistoryHandle | 地图视图控件的编辑历史事件委托 |
| MapControl.EndDrawEventHandle | 地图视图控件的结束绘制时响应事件委托 |
| MapControl.FinishDrawingEventHandle | 地图视图控件的鼠标绘制之后响应事件 |
| MapControl.GeometrySelectEventHandle | 地图视图控件的鼠标点击图层进行属性联动时响应事件委托 |
| MapControl.PostMoveMapEventHandle | 地图视图控件的鼠标移动地图其地图刷新之后响应事件委托 |
| MapControl.PostRefreshEventHandle | 地图视图控件的数据视图刷新之后响应事件委托 |
| MapControl.PostZoomInMapEventHandle | 地图视图控件的鼠标放大地图其地图刷新之后响应事件委托 |
| MapControl.PostZoomOutMapEventHandle | 地图视图控件的鼠标缩小地图其地图刷新之后响应事件委托 |
| MapControl.PreDrawLableEventHandle | 地图视图控件的绘制动态注记时响应事件委托 |
| MapControl.PreDrawthemeEventHandle | 地图视图控件的绘制专题图时响应事件委托 |
| MapControl.PreFinishWheelEventHandle | 地图视图控件的鼠标滚轮缩放地图其地图刷新之后响应事件委托 |
| MapControl.PreMoveMapEventHandle | 地图视图控件的鼠标移动地图其地图刷新之前响应事件委托 |
| MapControl.PreRefreshEventHandle | 地图视图控件的数据视图刷新之前响应事件委托 |
| MapControl.PreZoomInMapEventHandle | 地图视图控件的鼠标放大地图其地图刷新之前响应事件委托 |
| MapControl.PreZoomOutMapEventHandle | 地图视图控件的鼠标缩小地图其地图刷新之前响应事件委托 |
| MapControl.ProgressChangedHandle | 地图视图控件的绘制进度发生改变时响应事件委托 |
| MapControl.RefreshStateBarDisplayScaleEventHandle | 地图视图控件的地图显示比改变时响应事件委托 |
| MapControl.RefreshStateBarPositionDotEventHandle | 地图视图控件的状态栏显示坐标改变时响应事件委托 |

| 枚举 | 说明 |
| --- | --- |
| FocusDataType | 闪烁高亮类型 |
| LayoutViewRefreshMode | 版面视图刷新模式 |
| ViewRefreshMode | 视图刷新模式 |

| 结构体 | 说明 |
| --- | --- |
| PreviewInfo | 预览视图信息类 |

## AttCommEventArgs类

- Kind: `class`
- API name: `AttCommEventArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/1-AttCommEventArgs%E7%B1%BB.htm
- Content checksum: `23bce8174bbb78650bfe3b7ab42268b50acabf803788863f0b47a5171100f94c`

## AttCommEventArgs 类

属性视图事件

构造函数： public AttCommEventArgs();

构造函数： public AttCommEventArgs (double x, double y, int row, int col);

| 参数 | 描述 |
| --- | --- |
| x | 坐标 X |
| y | 坐标 Y |
| row | 行号 |
| col | 列号 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CurCol | int | 只读，当前选择列 |
| CurRow | int | 只读，当前选择行 |
| Position | Dot | 只读，鼠标位置 |

## AttControl类

- Kind: `class`
- API name: `AttControl`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/1-AttControl%E7%B1%BB.htm
- Content checksum: `0f2962b812220cde55ef08bf3023580a0b27280bff6ac69c0903b2c9f0f4fc8a`

## AttControl 类

属性视图控件

构造函数： public AttControl();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AllowHideCol | bool | 可读写，设置 / 获取允许隐藏列 |
| BkColor | Color | 可读写，设置 / 获取控件背景颜色 |
| ColumnWidth | int | 可读写，设置 / 获取列宽 |
| EditEnable | bool | 可读写，设置 / 获取属性能否进行编辑 |
| FocusTextBkColor | Color | 可读写，设置 / 获取当前项文本背景颜色 |
| FocusTextColor | Color | 可读写，设置 / 获取当前项文本颜色 |
| GridLineColor | Color | 可读写，设置 / 获取网格线颜色 |
| RowHeight | int | 可读写，设置 / 获取行高 |
| SelectionAlways | bool | 可读写，设置 / 获取是否选择行是否总是高亮 |
| SelectTextBkColor | Color | 可读写，设置 / 获取选中文本背景颜色 |
| SelectTextColor | Color | 可读写，设置 / 获取选中文本颜色 |
| TextBkColor | Color | 可读写，设置 / 获取文本背景色 |
| TextColor | Color | 可读写，设置 / 获取文本颜色 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CustomizeColumns() | bool 成 功返回 true ，失败返回 false | 自定义列的显示方式，调用该函数会弹出一个设置界面 | 无 |
| GetOIDByRow( int row ) | Int32 成功返回行号取对应的OID | 根据行号取对应的 OID | row: 行号 |
| GetRowByOID ( long oid ) | Int32 成功返回要素所处的行号 | 根据 OID 取所处的行号 | oid: 要素 OID |
| GetSelectOIDs() | List<Int64> 成功选中的OID列表 | 取选中的 OID 列表 | 无 |
| GetSelectRows() | List<Int32> 成功选中的行序号列表 | 取选中行序号列表 | 无 |
| GetXCls( ref IVectorCls cls, ref RecordSet rset ) | bool 成 功返回 true ，失败返回 false | 获取矢量类以及数据集 | cls: 【输出】获得的要素类 rset: 【输出】获得的数据集 |
| HideCol( int col ) | bool 成 功返回 true ，失败返回 false | 隐藏列 | col: 列号 |
| SetSelectOIDs( List<long> oidLst ) | bool 成 功返回 true ，失败返回 false | 设置选中的行 OID 列表 | oidLst: 选中的行 OID 列表 |
| SetSelectRows( List<int> indexLst ) | bool 成 功返回 true ，失败返回 false | 设置选中的行序号列表 | indexLst: 选中的行序号列表 |
| SetXCls( IVectorCls cls, RecordSet rset ) | bool 成 功返回 true ，失败返回 false | 设置数据来源对象 | cls: 数据来源类对象指针 rset: 数据来源数据集 |
| ShowCol( int col ) | bool 成 功返回 true ，失败返回 false | 显示列 | col: 列号 |
| ShowSaveDlg() | 无 | 显示数据保存对话框 | 无 |
| ShowSummaryDlg() | 无 | 显示字段汇总对话框 | 无 |
| UpdateAtt( int row, int col, string val ) | bool 成 功返回 true ，失败返回 false | 更新对应行列属性值 | row: 行号 col: 列号 val: 属性值 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event AttControl.AttEndEditEventHandler AttEndEditr | 单元格结束编辑事件 | CurCol ：当前选择列 CurRow ：当前选择行 Position ：鼠标位置 |
| public event AttControl.AttLBtDownEventHandler AttLButtonDown | 鼠标左键按下事件 | CurCol ：当前选择列 CurRow ：当前选择行 Position ：鼠标位置 |
| public event AttControl.AttLBtUpEventHandler AttLButtonUp | 鼠标左键放开事件 | CurCol ：当前选择列 CurRow ：当前选择行 Position ：鼠标位置 |
| public event AttControl.AttLDbClickEventHandler AttLDbClick | 鼠标双击事件 | CurCol ：当前选择列 CurRow ：当前选择行 Position ：鼠标位置 |
| public event AttControl.AttMouseMoveEventHandler AttMouseMove | 鼠标移动事件 | CurCol ：当前选择列 CurRow ：当前选择行 Position ：鼠标位置 |
| public event AttControl.AttRBtDownEventHandler AttRButtonDown | 鼠标右键按下事件 | CurCol ：当前选择列 CurRow ：当前选择行 Position ：鼠标位置 |
| public event AttControl.AttRBtUpEventHandler AttRButtonUp | 鼠标右键放开事件 | CurCol ：当前选择列 CurRow ：当前选择行 Position ：鼠标位置 |
| public event AttControl.AttSelRowChangedEventHandler AttSelRowChanged | 选择行发生变化事件 | Cls ：当前选择的要素类对象 oid ：当前的要素 OID |

## AttSelRowEventArgs类

- Kind: `class`
- API name: `AttSelRowEventArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/1-AttSelRowEventArgs%E7%B1%BB.htm
- Content checksum: `12138ada04bc27e927bb60b5a1546cbad4e8e18cb5b5375939e289aa0bdf889b`

## AttSelRowEventArgs 类

属性视图选择行改变事件

构造函数： public AttSelRowEventArgs();

构造函数： public AttSelRowEventA rgs(CAttribute Space* cls, long oid);

| 参数 | 描述 |
| --- | --- |
| cls | 当前选择的要素类对象 |
| oid | 当前的要素 OID |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Cls | IVectorCls | 只读，当前选择的要素类对象 |
| oid | long | 只读，当前的要素 OID |

## BasToolChangedEventArgs类

- Kind: `class`
- API name: `BasToolChangedEventArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/1-BasToolChangedEventArgs%E7%B1%BB.htm
- Content checksum: `c248cef33b4ed0c12d02ac8f91e9246da42b64111f5c33fc7190defa440b8594`

## BasToolChangedEventArgs 类

交互工具发生改变时事件

构造函数： public BasToolChangedEventArgs(GISBasTool newTool,GISBasTool oldTool);

| 参数 | 描述 |
| --- | --- |
| newTool | 新的交互工具 |
| oldTool | 旧的交互工具 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| newTool | GISBasTool | 只读，新的交互工具 |
| oldTool | GISBasTool | 只读，旧的交互工具 |

## GeometrySelectEventArgs类

- Kind: `class`
- API name: `GeometrySelectEventArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/1-GeometrySelectEventArgs%E7%B1%BB.htm
- Content checksum: `66f3daac2a420bfadfa2df5fbb9ff6eb8be2e03ac122cfd33be99fade23798e5`

## GeometrySelectEventArgs 类

选择图元发生改变时

构造函数： public GeometrySelectEventArgs(long id, MapLayer layer);

| 参数 | 描述 |
| --- | --- |
| id | 图元元素 ID |
| layer | 图元元素所在的图层 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| OID | long | 只读，对象 ID |
| SelectLayer | MapLayer | 只读，选择图层 |

## GISBasTool类

- Kind: `class`
- API name: `GISBasTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/1-GISBasTool%E7%B1%BB.htm
- Content checksum: `5a969284d86ea59a29827311959f9fe7f2d8c87a9a1851eba86f54b602cc69e6`

## GISBasTool 类

GIS 工具类基类

构造函数： public GISBasTool();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读， 子类别 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘按下 | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标按下 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标弹起 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event MapGIS.GeoMap.ToolEventHandler Active | 激活事件 | 无 |
| public event MapGIS.GeoMap.ToolEventHandler Cancel | 取消事件 | 无 |
| public event MapGIS.GeoMap.ToolEventHandler Finish | 完成事件 | 无 |
| public event MapGIS.GeoMap.ToolEventHandler PostRefresh | 视图刷新之后响应 | 无 |
| public event MapGIS.GeoMap.ToolEventHandler PreRefresh | 视图刷新之前响应 | 无 |
| public event MapGIS.GeoMap.ToolEventHandler Unactive | 关闭激活事件 | 无 |

## HotKeyMng类

- Kind: `class`
- API name: `HotKeyMng`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/1-HotKeyMng%E7%B1%BB.htm
- Content checksum: `40736bd0eeee632c91cd19ff56cc8e145821b6eb4c8c90ad9e67e41dcbb2022c`

## HotKeyMng 类

热键管理类

构造函数： public HotKeyMng();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append( HotKey hotkey ) | int 成功返回 1, 失败返回 0( 对应的热键已经被其他功能占用返回 -1, 对应的功能已经存在热键返回 -2) | 添加热键 | hotkey ：热键 |
| Clear() | bool 成功 / 失败 true/false | 清除热键 | 无 |
| Dispose() | void | 销毁对象 | 无 |
| Get( ref HotKey hotkey ) | bool 成功 / 失败 true/false | 取热键 | hotkey ：热键 |
| GetCount() | int | 获取数量 | 无 |
| GetItem( int index, out HotKey hotkey ) | int | 获取某个项 | index ：索引值 hotkey ：热键 |
| Load( string filePath ) | bool 成功 / 失败 true/false | 从文件初始化，若 filePath 为空 , 则从系统默认位置读取 | filePath ：文件路径 |
| Remove( string group, string name ) | bool 成功 / 失败 true/false | 移除热键 | group ： name ：名称 |
| Save(string filePath) | bool 成功 / 失败 true/false | 保存到文件，若 filePath 为空 , 则保存到系统默认位置 | filePath ：文件路径 |
| Update( HotKey hotkey) | int 成功返回 1, 失败返回 0( 对应的热键已经被其他功能占用返回 -1) | 更新热键 | hotkey ：热键 |

## LayoutControl类

- Kind: `class`
- API name: `LayoutControl`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/1-LayoutControl%E7%B1%BB.htm
- Content checksum: `68f1109be7b8921d1c2d903d10b859e4624bc00dd1310c3ec7b512e03cc758d8`

## LayoutControl 类

版面视图控件

构造函数： public LayoutControl();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ActiveLayout | Layout | 可读写，获取 / 设置当前激活的版面 |
| ActiveTool | GISBasTool | 只读，当前激活工具 |
| Cursor | Cursor | 可读写，重写 . |
| Display | Display | 只读，获取显示对象 |
| DispRect | Rect | 可读写，设置 / 获取显示范围 |
| DispScale | double | 可读写，设置 / 获取地图显示比属性 |
| EditHistory | EditHistory | 只读，获取历史管理 ( 用于撤销与重做 ) |
| ElementSelected | bool | 可读写，版面元素选择 |
| LayoutViewPort | LayoutViewPort | 只读，获取版面视口对象 |
| MapRefreshMode | LayoutViewRefreshMode | 可读写，刷新模式 |
| OrigPos | Dot | 可读写，获取 / 设置当前显示左下角坐标 , 逻辑坐标 |
| ShowContextMenu | bool | 可读写，是否显示右键菜单 |
| ShowRuler | bool | 可读写，网格线显示属性 |
| ShowScrollBar | bool | 可读写，滚动条显示属性 |
| Transformation | Transformation | 只读，获取坐标转换对象 |
| ViewHeight | int | 只读，得到视图的高度 |
| ViewWidth | int | 只读，得到视图的宽度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| BindDlgItem( IntPtr hWnd, uint resid ) | 无 | 绑定窗口项 | hWnd ：要绑定窗口的指针 resid ：窗口中的子项的编号 |
| BindWindow( IntPtr hWnd ) | 无 | 绑定窗口 | hWnd ：绑定窗口的句柄 |
| JumpTo( Rect rect ) | 无 | 重载 . 窗口跳转 | rect ：跳转到的指定矩形框 Rect( 设备范围 ) |
| JumpTo( Dot dot ) | 无 | 重载 . 窗口跳转 | dot ：跳转到的指定点 Dot( 设备坐标 ) |
| Move() | 无 | 移动窗口 | 无 |
| OnShowNextWnd() | 无 | 显示下一级窗口 | 无 |
| OnShowPreWnd() | 无 | 显示上一级窗口 | 无 |
| Refresh() | 无 | 重写 . 更新窗口 | 无 |
| RefreshElement( LayoutElement le, bool drawData ) | 无 | 绘制单个版面元素 | le ：要绘制的元素 drawData ：是否重新绘制数据 , 针对 mapelement 绘制慢 , 专门提供 , 只有在元素大小改变的情况下才传 true |
| Restore() | 无 | 复位窗口 | 无 |
| SetBasTool( GISBasTool basTool ) | 无 | 设置当前编辑工具 | basTool |
| UnbindWindow() | 无 | 解除绑定 | 无 |
| ZoomIn() | 无 | 地图放大 | 无 |
| ZoomOut() | 无 | 地图缩小 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event LayoutControl.BasToolChangedEventHandle BasToolChanged | 交互工具改变时响应事件 | NewTool ：新的交互工具 OldTool ：旧的交互工具 |
| public new event KeyEventHandler KeyDown | 键盘按下事件 | Alt ：该值指示是否曾按下 Alt 键 Control ：该值指示是否曾按下 Ctrl 键 Handled ：事件句柄 KeyCode ：键盘代码 KeyData ：键数据 KeyValue ：键盘值 Modifiers ：修饰符标志，这些标志指示按下的 Ctrl 、 Shift 和 Alt 键的组合 Shift ：该值指示是否曾按下 Shift 键 SuppressKeyPress ：该值指示键事件是否应传递到基础控件 |
| public new event KeyEventHandler KeyUp | 键盘松开事件 | Alt ：该值指示是否曾按下 Alt 键 Control ：该值指示是否曾按下 Ctrl 键 Handled ：事件句柄 KeyCode ：键盘代码 KeyData ：键数据 KeyValue ：键盘值 Modifiers ：修饰符标志，这些标志指示按下的 Ctrl 、 Shift 和 Alt 键的组合 Shift ：该值指示是否曾按下 Shift 键 SuppressKeyPress ：该值指示键事件是否应传递到基础控件 |
| public new event MouseEventHandler MouseDoubleClick | 鼠标双击事件 | Button ：曾按下的是哪个鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标双击事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public new event MouseEventHandler MouseDown | 鼠标按下事件 | Button ：曾按下的是哪个鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标左键按下事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public new event MouseEventHandler MouseMove | 鼠标移动事件 | Button ：触发的鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标移动事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public new event MouseEventHandler MouseUp | 鼠标松开事件 | Button ：触发的鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标松开事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public event LayoutControl.LayoutViewPostRefreshEventHandle PostRefresh | 版面视图刷新之后响应 | 无 |
| public event LayoutControl.LayoutViewPreRefreshEventHandle PreRefresh | 版面视图刷新之前响应 | 无 |
| public event LayoutControl.RefreshStateBarDisplayScaleEventHandle RefreshStateBarDisplayScale | 地图显示比改变时响应 | 无 |
| public event LayoutControl.RefreshStateBarPositionDotEventHandle RefreshStateBarPositionDot | 状态栏显示坐标改变时响应 | 无 |
| public event LayoutControl.EditHistoryHandle Undone | 撤销事件，当执行了 EditHistory.Undo 后触发该事件 | 无 |

## MapControl类

- Kind: `class`
- API name: `MapControl`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/1-MapControl%E7%B1%BB.htm
- Content checksum: `5581be893ee9d01d1aab0fe0f01fce3164540d65310b021cf365c9d0137d1d5d`

## MapControl 类

地图视图控件

构造函数： public MapControl();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ActiveMap | Map | 可读写，获取 / 设置当前激活的地图 |
| ActiveTool | GISBasTool | 只读，当前激活工具 |
| AllowRamble | bool | 可读写，获取 / 设置是否允许漫游 |
| BackColor | Color | 可读写，重写，背景色 |
| BackImage | string | 可读写，背景图片名称 |
| BigCrossCursor | bool | 可读写，是否使用大十字光标 |
| Cursor | Cursor | 可读写，重写 . |
| Display | Display | 只读，获取显示对象 |
| DisplayHint | DisplayHint | 可读写，设置 / 获取显示质量 |
| DispRect | Rect | 可读写，设置 / 获取显示范围（地图坐标） |
| DispScale | double | 可读写，设置 / 获取地图显示比属性 |
| EdgePanEnabled | bool | 可读写，设置 / 获取地图控件的自动滚屏功能的开关状态 |
| EdgePanPercent | double | 可读写，设置 / 获取自动滚屏的比例 |
| EditHistory | EditHistory | 只读，获取历史管理 ( 用于撤销与重做 ) |
| EnableDefaultDraw | bool | 可读写，设置在撤销和重做完成后是否自动绘制所操作图元 |
| EnableHover | bool | 可读写 |
| EnableLegendBoard | bool | 可读写，设置是否启用图例版 |
| GisEnvironment | GisEnvironment | 只读，视图配置项对象 |
| HotKeyManage | HotKeyMng | 只读 |
| IsWndToolOper | bool | 只读，获取窗口工具当前是否为工作状态 |
| LegendBoardType | GeomType | 可读写，设置当前激活图例版的图例版类型 |
| MapRefreshMode | ViewRefreshMode | 可读写，刷新模式 |
| MouseWheelZoom | bool | 可读写，设置是否支持鼠标滚轮缩放 |
| OldTool | GISBasTool | 只读，非激活工具 |
| OrigPos | Dot | 可读写，获取 / 设置当前显示左下角坐标 , 逻辑坐标 |
| RambleStep | int | 可读写，获取 / 设置漫游速度 ,1: 慢 2: 中 3: 快 |
| ShowContextMenu | bool | 可读写，是否显示右键菜单 |
| ShowRuler | bool | 可读写，网格线显示属性 |
| ShowScrollBar | bool | 可读写，滚动条显示属性 |
| SketchList | GisSketchList | 只读，获取草图 |
| Transformation | Transformation | 只读，获取坐标转换对象 |
| ViewHeight | int | 只读，得到视图的高度 |
| ViewWidth | int | 只读，得到视图的宽度 |
| ZoomScale | double | 可读写，获取 / 设置点击缩放倍数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| BindDlgItem( IntPtr hWnd, uint resid ) | 无 | 绑定窗口项 | hWnd ：要绑定窗口的指针 resid ：窗口中的子项的编号 |
| BindWindow( IntPtr hWnd ) | 无 | 绑定窗口 | hWnd ：绑定窗口的句柄 |
| ClearFocusData( FocusDataType type ) | 无 | 清除闪烁 / 高亮数据 ( 通过 PushFocusData 函数添加的数据 ) | type ： |
| ClearFocusData() | 无 | 清除所有闪烁数据 ( 通过 PushFocusData 函数添加的数据 ) | 无 |
| CrossLocationData( Dot crossDot, int clr, double penWid ) | 无 | 重载 . 十字定位 | crossDot ：定位点 ( 设备坐标 ) clr ：颜色号 penWid ：笔宽 ( 毫米 ) |
| CrossLocationData( Dot crossDot ) | 无 | 重载 . 十字定位 | crossDot ：定位点 ( 设备坐标 ) |
| CrossLocationData( MapLayer layer, long oid, int clr, double penWid ) | 无 | 重载 . 十字定位 | layer ：图层 oid ： oid clr ：颜色号 penWid ：笔宽 ( 毫米 ) |
| CrossLocationData( MapLayer layer, long oid ) | 无 | 重载 . 十字定位 | layer ：图层 oid ： oid |
| EndFlash( bool clearFocusData ) | 无 | 重载 . 停止闪烁 | clearFocusData 是否清空所有闪烁类型数据 |
| EndFlash() | 无 | 重载 . 停止闪烁并清空所有闪烁类型数据 | 无 |
| FlashSelectSet( FocusDataType type ) | 无 | 重载 . 闪烁 / 高亮选择集 | type ：闪烁高亮类型 |
| FlashSelectSet() | 无 | 重载 . 闪烁选择集 | 无 |
| FlashSelectSet( int elapseTime, int firstClr, int secondClr, FocusDataType type ) | 无 | 重载 . 闪烁 / 高亮选择集 | elapseTime ：闪烁的时间间隔 firstClr ：第一次闪烁颜色 secondClr ：第二次闪烁颜色 type ：闪烁高亮类型 |
| FlashSelectSet( int elapseTime, int firstClr, int secondClr ) | 无 | 重载 . 闪烁选择集 | elapseTime ：闪烁的时间间隔 firstClr ：第一次闪烁颜色 secondClr ：第二次闪烁颜色 |
| GetMapIntrinsicScale() | double 成 功地图的固有比例尺 | 获得地图的固有比例尺 | 无 |
| GetMapScale() | double 成 功当前的地图比例尺 | 获取当前的地图比例尺 | 无 |
| GetMaxFlashNum( bool isLocalData, out int flashNum ) | double 获取成功返回true，获取失败返回false | 获取闪烁阈值 | isLocalData ： true 为本地数据源类型数据 ;false 为网络数据源类型数据 flashNum ：闪烁阈值 |
| HoldOnFlash() | 无 | 继续闪烁 | 无 |
| JumpTo( Rect rect ) | 无 | 重载 . 窗口跳转 | rect ：跳转到的指定矩形框 Rect( 设备范围 ) |
| JumpTo( Dot dot ) | 无 | 重载 . 窗口跳转 | dot ：跳转到的指定点 Dot( 设备坐标 ) |
| Move() | 无 | 移动窗口 | 无 |
| OnShowNextWnd() | 无 | 显示下一级窗口 | 无 |
| OnShowPreWnd() | 无 | 显示上一级窗口 | 无 |
| PauseFlash() | 无 | 暂停闪烁 | 无 |
| PushFocusData( IGeometry geom, GeomInfo info, Guid slibguid, FocusDataType type ) | 无 | 重载 . 指定数据闪烁 / 高亮 | geom ：数据类型 info ：数据信息 slibguid ：闪烁数据的 Guid type ：闪烁高亮类型 |
| PushFocusData( IGeometry geom, GeomInfo info, Guid slibguid ) | 无 | 重载 . 指定数据闪烁 | geom ：数据类型 info ：数据信息 slibguid ：闪烁数据的 Guid |
| PushFocusData( MapLayer layer, long oid, FocusDataType type ) | bool 成 功返回 true ，失败返回 false | 重载 . 添加多个闪烁 / 高亮数据 | layer ：闪烁数据的图层 MapLayer oid ：闪烁数据在图层中的 OID type ：闪烁高亮类型 |
| PushFocusData( MapLayer layer, long oid ) | bool 成 功返回 true ，失败返回 false | 重载 . 添加多个闪烁数据 | layer ：闪烁数据的图层 MapLayer oid ：闪烁数据在图层中的 OID |
| Refresh() | 无 | 重写 . 更新窗口 | 无 |
| Restore() | 无 | 复位窗口 | 无 |
| SetBasTool( GISBasTool basTool ) | 无 | 设置当前编辑工具 | basTool |
| SetFlashCount( int count ) | bool 成 功返回 true ，失败返回 false | 指定闪烁次数 | count ：闪烁次数 (count 小于等于零表示不停的闪烁 ) |
| SetMapScale( double scale, bool isRefresh ) | bool 成 功返回 true ，失败返回 false | 重载 . 设置当前的地图比例尺 ( 视图保持中心不变 , 缩放到 scale 比例尺 ) | scale ：比例尺的分母（如 1/1 万中的 1 万） isRefresh ：是否刷新 |
| SetMapScale( double scale ) | bool 成 功返回 true ，失败返回 false | 重载 . 设置当前的地图比例尺 ( 视图保持中心不变 , 缩放到 scale 比例尺 ,isRefresh 默认为： true) | scale ：比例尺的分母（如 1/1 万中的 1 万） |
| SetMaxFlashNum( bool isLocalData, int flashNum ) | bool 设置成 功返回 true ，设置失败返回 false | 设置闪烁阈值 | isLocalData ： true: 本地数据源类型数据 ;false: 网络数据源类型数据 flashNum ：闪烁阈值 |
| StartFlash( MapLayer layer, long oid, int elapseTime, int firstClr, int secondClr ) | uint | 重载 . 单个用户数据的闪烁 ( 示范调用 : StartFlash --> EndFlash) | layer ：数据所在的图层 MapLayer oid ：闪烁数据在图层中的 OID elapseTime ：闪烁的时间间隔 firstClr ：第一次闪烁颜色 secondClr ：第二次闪烁颜色 |
| StartFlash() |  | 重载 . 开始闪烁 ( 将闪烁用户通过 PushFocusData 的元素 ,ElapseTime 为 400 毫秒 ,FirstClr 为 5,SecondClr 为 6, 不闪烁地图选择集 ) | 无 |
| StartFlash( int elapseTime, int firstClr, int secondClr, int highClr ) |  | 重载 . 开始闪烁 / 高亮 ( 将闪烁用户通过 PushFocusData 的元素 ) | elapseTime ：闪烁间隔时间 firstClr ：第一次闪烁颜色编号 secondClr ：第二次闪烁颜色编号 highClr ： |
| StartFlash( int elapseTime, int firstClr, int secondClr ) |  | 重载 . 开始闪烁 ( 将闪烁用户通过 PushFocusData 的元素 ) | elapseTime ：闪烁间隔时间 firstClr ：第一次闪烁颜色编号 secondClr ：第二次闪烁颜色编号 |
| TryRefresh() | int 成功返回大于零，小于等于零试图刷新失败 | 试图刷新窗口 | 无 |
| UnbindWindow() | 无 | 解除绑定 | 无 |
| ZoomImageLayer( ImageLayer imageLayer, int zoom, Dot centerDot ) | Int32 成功返回大于0，失败返回小于等于0 | 缩放图片图层到指定级别 | imageLayer ：图片图层 zoom ：放级 centerDot ：视图中点 |
| ZoomIn() | 无 | 地图放大 | 无 |
| ZoomOut() | 无 | 地图缩小 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event MapControl.ActiveMapChangedEventHandle ActiveMapChanged | 当前激活地图改变时响应事件 | 无 |
| public event MapControl.BasToolChangedEventHandle BasToolChanged | 交互工具改变时响应事件 | NewTool ：新的交互工具 OldTool ：旧的交互工具 |
| public event MapControl.BeginDrawingEventHandle BeginDrawing | 数据视图鼠标绘制之前响应事件 | 无 |
| public new event EventHandler Click | 单击事件 | 无 |
| public event MapControl.DataViewGetBoundEventHandle DataViewGetBound | 复位时获取自定义显示范围 | 无 |
| public event MapControl.DoingWheelEventHandle DoingWheel | 鼠标滚轮缩放地图，地图刷新之前响应 | 无 |
| public new event EventHandler DoubleClick | 双击事件 | 无 |
| public event MapControl.EndDrawEventHandle EndDraw | 结束绘制时响应事件 | 无 |
| public event MapControl.FinishDrawingEventHandle FinishDrawing | 数据视图鼠标绘制之后响应事件 | 无 |
| public event MapControl.GeometrySelectEventHandle GeometrySelect | 鼠标点击图层进行属性联动时响应事件 | OID ：对象 ID SelectLayer ：选择图层 |
| public new event KeyEventHandler KeyDown | 键盘按下事件 | Alt ：该值指示是否曾按下 Alt 键 Control ：该值指示是否曾按下 Ctrl 键 Handled ：事件句柄 KeyCode ：键盘代码 KeyData ：键数据 KeyValue ：键盘值 Modifiers ：修饰符标志，这些标志指示按下的 Ctrl 、 Shift 和 Alt 键的组合 Shift ：该值指示是否曾按下 Shift 键 SuppressKeyPress ：该值指示键事件是否应传递到基础控件 |
| public new event KeyEventHandler KeyUp | 键盘松开事件 | Alt ：该值指示是否曾按下 Alt 键 Control ：该值指示是否曾按下 Ctrl 键 Handled ：事件句柄 KeyCode ：键盘代码 KeyData ：键数据 KeyValue ：键盘值 Modifiers ：修饰符标志，这些标志指示按下的 Ctrl 、 Shift 和 Alt 键的组合 Shift ：该值指示是否曾按下 Shift 键 SuppressKeyPress ：该值指示键事件是否应传递到基础控件 |
| public new event EventHandler MouseCaptureChanged | 鼠标焦点变更事件 | 无 |
| public new event EventHandler MouseClick | 鼠标单击事件 | 无 |
| public new event MouseEventHandler MouseDoubleClick | 鼠标双击事件 | Button ：曾按下的是哪个鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标双击事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public new event MouseEventHandler MouseDown | 鼠标按下事件 | Button ：曾按下的是哪个鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标左键按下事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public new event MouseEventHandler MouseMove | 鼠标移动事件 | Button ：触发的鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标移动事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public new event MouseEventHandler MouseUp | 鼠标松开事件 | Button ：触发的鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标松开事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public new event MouseEventHandler MouseWheel | 鼠标滚轮事件 | Button ：触发的鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标滚动事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public event MapControl.PostMoveMapEventHandle PostMoveMap | 鼠标移动地图，地图刷新之后响应 | 无 |
| public event MapControl.PostRefreshEventHandle PostRefresh | 数据视图刷新之后响应 | 无 |
| public event MapControl.PostZoomInMapEventHandle PostZoomInMap | 鼠标放大地图，地图刷新之后响应 | 无 |
| public event MapControl.PostZoomOutMapEventHandle PostZoomOutMap | 鼠标缩小地图，地图刷新之后响应 | 无 |
| public event MapControl.PreDrawLableEventHandle PreDrawLable | 绘制动态注记时响应 | 无 |
| public event MapControl.PreDrawthemeEventHandle PreDrawtheme | 绘制专题图时响应 | 无 |
| public event MapControl.PreFinishWheelEventHandle PreFinishWheel | 鼠标滚轮缩放地图，地图刷新之后响应 | 无 |
| public event MapControl.PreMoveMapEventHandle PreMoveMap | 鼠标移动地图，地图刷新之前响应 | 无 |
| public event MapControl.PreRefreshEventHandle PreRefresh | 数据视图刷新之前响应 | 无 |
| public event MapControl.PreZoomInMapEventHandle PreZoomInMap | 鼠标放大地图，地图刷新之前响应 | 无 |
| public event MapControl.PreZoomOutMapEventHandle PreZoomOutMap | 鼠标缩小地图，地图刷新之前响应 | 无 |
| public event MapControl.ProgressChangedHandle ProgressChanged | 绘制进度发生改变时响应 | 无 |
| public event MapControl.EditHistoryHandle Redone | 重做事件，当执行了 EditHistory.Redo 后触发该事件 | 无 |
| public event MapControl.RefreshStateBarDisplayScaleEventHandle RefreshStateBarDisplayScale | 地图显示比改变时响应 | DisplayScale ：显示比例 |
| public event MapControl.RefreshStateBarPositionDotEventHandle RefreshStateBarPositionDot | 状态栏显示坐标改变时响应 | 无 |
| public new event EventHandler Scroll | 滚动事件 | 无 |
| public event MapControl.EditHistoryHandle Undone | 撤销事件，当执行了 EditHistory.Undo 后触发该事件 | 无 |

## PaperInfo类

- Kind: `class`
- API name: `PaperInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/1-PaperInfo%E7%B1%BB.htm
- Content checksum: `649af6c7b4b9303864e4c718052700231e870f782b75e0a88965b6712d485e83`

## PaperInfo 类

纸张信息类

构造函数： public PaperInfo();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Edge | Rect | 边距 |
| Height | double | 高度 |
| Orientation | PaperOrientation | 竖版 true/ 横版 false |
| Width | double | 宽度 |

## PreviewControl类

- Kind: `class`
- API name: `PreviewControl`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/1-PreviewControl%E7%B1%BB.htm
- Content checksum: `141d183ea31dc482a4713cc847565cf734f16a1319d19b63b42835e66c217604`

## PreviewControl 类

打印预览视图

构造函数： public PreviewControl();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Document | Document | 可读写，设置 / 获取文档 |
| Map | Map | 可读写，设置 / 获取地图 |
| Transformation | Transformation | 只读，获取坐标转换对象 |
| ViewHandle | IntPtr | 只读，获取控件视图句柄 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clear() | bool 成 功返回 true ，失败返回 false | 清空 | 无 |
| GetMapOutPutRect() | Rectangle 成 功返回地图范围 | 获取地图输出范围 | 无 |
| GetPaperInfo() | PaperInfo 成 功返回纸张信息对象 | 获取纸张信息 | 无 |
| GetViewParam() | PreviewInfo 成 功返回视图对象 | 获取视图信息 | 无 |
| Refresh() | 无 | 重写 . 刷新 | 无 |
| Relayout( bool bRefresh ) | 无 | 重新布局 | bRefresh ： |
| SetMapOutPutRect( Rectangle rect ) | 无 | 设置地图输出范围 | rect ：地图输出范围 |
| SetPaperInfo( PaperInfo pInfo ) | 无 | 重载 . 设置纸张信息 | pInfo ：纸张信息对象 |
| SetPaperInfo( Printer ptr ) | 无 | 重载 . 设置纸张信息 | ptr ：打印机对象 |
| SetViewParam( PreviewInfo viewInfo ) | 无 | 设置视图信息 | viewInfo ：预览视图信息类 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public new event MouseEventHandler MouseDown | 鼠标按下事件 | Button ：曾按下的是哪个鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标左键按下事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public new event MouseEventHandler MouseMove | 鼠标移动事件 | Button ：触发的鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标移动事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public new event MouseEventHandler MouseUp | 鼠标松开事件 | Button ：触发的鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标松开事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public new event MouseEventHandler MouseWheel | 鼠标滚轮事件 | Button ：触发的鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标滚动事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |

## RefreshDisplayScaleEventArgs类

- Kind: `class`
- API name: `RefreshDisplayScaleEventArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/1-RefreshDisplayScaleEventArgs%E7%B1%BB.htm
- Content checksum: `13cee1bea79aaa0e5dae04e76ade13664db0dd763d160037e149861cc5aa421d`

## RefreshDisplayScaleEventArgs 类

刷新显示比例事件

构造函数： public RefreshDisplayScaleEventArgs();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DisplayScale | double | 只读，显示比例 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SketchTool类

- Kind: `class`
- API name: `SketchTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/1-SketchTool%E7%B1%BB.htm
- Content checksum: `4c63108ecb2b3f59f10a4808a68810cad81723f1ee49fa4755602a75a5863d4a`

## SketchTool 类

草图视图控件

| 父类 | 描述 |
| --- | --- |
| GISBasTool | GIS 工具类基类 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SketchList | GisSketchList | 只读，获取草图对象 |
| SubType | int | 只读，子类型 ( 从 MapGIS.GISControl.GISBasTool 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | 无 |
| Move( int x, int y ) | bool 成 功返回 true ，失败返回 false | 移动 | x ：移动点的 X 坐标 y ：移动点的 Y 坐标 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘按下 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标按下 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标弹起 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| Rotate( int x, int y, double angle ) | bool 成 功返回 true ，失败返回 false | 旋转 | x ：旋转中心点的 X 坐标 y ：旋转中心点的 Y 坐标 angle ：旋转的角度 |
| Zoom( double scale ) | bool 成 功返回 true ，失败返回 false | 缩放 | scale ：缩放比例 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event MapGIS.GeoMap.ToolEventHandler Active | 激活事件 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | 无 |
| public event MapGIS.GeoMap.ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | 无 |
| public event MapGIS.GeoMap.ToolEventHandler Finish | 完成事件 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | 无 |
| public event MapGIS.GeoMap.ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | 无 |
| public event MapGIS.GeoMap.ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | 无 |
| public event MapGIS.GeoMap.ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.GISControl.GISBasTool 继承 ) | 无 |

## SnapTool类

- Kind: `class`
- API name: `SnapTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/1-SnapTool%E7%B1%BB.htm
- Content checksum: `800a73c3f81fb200c15dd1c2c1e8255a85908126eb3bf9360250a3d8d5ddbc7c`

## SnapTool 类

捕捉辅助工具，主要用于辅助 GISBasTool 在内部实现自动捕捉功能及效果

构造函数： public SnapTool(MapControl control,GisSketchList sketchlist);

| 参数 | 描述 |
| --- | --- |
| control | 地图视图控件 |
| sketchlist | 草图对象 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘按下 | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e, out List<SelectSetItem> snapInfo ) | Dot 成 功返回鼠标按下的点 | 鼠标按下 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 snapInfo ： |
| OnMouseDown( object sender, MouseEventArgs e ) | Dot 成 功返回鼠标按下的点 | 鼠标按下 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标弹起 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| PostRefresh() | 无 | 刷新 | 无 |
| ResetState() | 无 | 该方法主要用于在 OnMouseMove 不再调用时重置捕捉信息（即未捕捉到并清除捕捉到得点）以及重新缓存光标 | 无 |
| TurnRefresh() | 无 | 该方法主要用于在 PostRefresh 刷新后无法再继续将绘制的异或图形抹去（主要用于抹掉异或图形） | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event SnapEventHandler Snapted | OnMouseMove 时的捕获事件 | Handle ( 从 MapGIS.GeoMap.GISEventArgs 继承 ) ：非托管指针 Layer ：捕获的文档图层 NodeIndex ：节点索引 OID ：要素 OID SnapDot ：捕获点 SnapType ：捕获类型 |

## AttControl.AttEndEditEventHandler委托

- Kind: `delegate`
- API name: `AttControl.AttEndEditEventHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-AttControl.AttEndEditEventHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `da01af5eb426c1679cd800b1bbbfd419270794124e513c4430617cbb18bc6fd7`

## AttControl.AttEndEditEventHandler 委托

属性视图控件的结束属性编辑事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate AttEndEditEventHandler( object sender, AttCommEventArgs e ) | void | 属性视图控件的结束属性编辑事件委托 | sender ：源事件 e ：属性视图事件参数 |

## AttControl.AttLBtDownEventHandler委托

- Kind: `delegate`
- API name: `AttControl.AttLBtDownEventHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-AttControl.AttLBtDownEventHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `f3c3026d4420b7dcd5f1c2ebea605dbac923090d43e944093d625173e34ddc8e`

## AttControl.AttLBtDownEventHandler 委托

属性视图控件的鼠标左键按下事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate AttLBtDownEventHandler( object sender, AttCommEventArgs e ) | void | 属性视图控件的鼠标左键按下事件委托 | sender ：源事件 e ：属性视图事件参数 |

## AttControl.AttLBtUpEventHandler委托

- Kind: `delegate`
- API name: `AttControl.AttLBtUpEventHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-AttControl.AttLBtUpEventHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `a8f0823ae3615ba31c1ccd5ab1cf9b6c50da070c63687ce9061cd40fa6d08712`

## AttControl.AttLBtUpEventHandler 委托

属性视图控件的鼠标左键松开事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate AttLBtUpEventHandler( object sender, AttCommEventArgs e ) | void | 属性视图控件的鼠标左键松开事件委托 | sender ：源事件 e ：属性视图事件参数 |

## AttControl.AttLDbClickEventHandler委托

- Kind: `delegate`
- API name: `AttControl.AttLDbClickEventHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-AttControl.AttLDbClickEventHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `b0b2ce50bbdc62a5f582c9a8a7cd62ccbadfd859406134d107dfb4b4c77accf3`

## AttControl.AttLDbClickEventHandler 委托

属性视图控件的鼠标左键双击事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate AttLDbClickEventHandler( object sender, AttCommEventArgs e ) | void | 属性视图控件的鼠标左键双击事件委托 | sender ：源事件 e ：属性视图事件参数 |

## AttControl.AttMouseMoveEventHandler委托

- Kind: `delegate`
- API name: `AttControl.AttMouseMoveEventHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-AttControl.AttMouseMoveEventHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `48a9338a21172b177de022a46d907e9bbba65b7078676a0f7c537e843e5a6f0f`

## AttControl.AttMouseMoveEventHandler 委托

属性视图控件的鼠标移动事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate AttMouseMoveEventHandler( object sender, AttCommEventArgs e ) | void | 属性视图控件的鼠标移动事件委托 | sender ：源事件 e ：属性视图事件参数 |

## AttControl.AttRBtDownEventHandler委托

- Kind: `delegate`
- API name: `AttControl.AttRBtDownEventHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-AttControl.AttRBtDownEventHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `c67f8b31f1b42f356d77d3ea677ff2ed7b6542f66de616bf8e573a65db3893ea`

## AttControl.AttRBtDownEventHandler 委托

属性视图控件的鼠标右键按下事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate AttRBtDownEventHandler( object sender, AttCommEventArgs e ) | void | 属性视图控件的鼠标右键按下事件委托 | sender ：源事件 e ：属性视图事件参数 |

## AttControl.AttRBtUpEventHandler委托

- Kind: `delegate`
- API name: `AttControl.AttRBtUpEventHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-AttControl.AttRBtUpEventHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `cd0ddfd43171defb574b825abb8046aa24fde45cdca79b2f6a7c4620e57dcd3f`

## AttControl.AttRBtUpEventHandler 委托

属性视图控件的鼠标右键松开事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate AttRBtUpEventHandler( object sender, AttCommEventArgs e ) | void | 属性视图控件的鼠标右键松开事件委托 | sender ：源事件 e ：属性视图事件参数 |

## AttControl.AttSelRowChangedEventHandler委托

- Kind: `delegate`
- API name: `AttControl.AttSelRowChangedEventHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-AttControl.AttSelRowChangedEventHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `147a9c6cde964ddcd8756c9f031acea9ca495999d0941fadb3b35db8da84be0c`

## AttControl.AttSelRowChangedEventHandler 委托

属性视图控件的选择行发生变化事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate AttSelRowChangedEventHandler( object sender, AttSelRowEventArgs e ) | void | 属性视图控件的选择行发生变化事件委托 | sender ：源事件 e ：属性视图选择行改变事件参数 |

## LayoutControl.BasToolChangedEventHandle委托

- Kind: `delegate`
- API name: `LayoutControl.BasToolChangedEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-LayoutControl.BasToolChangedEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `4e2e2abb7e2fdea9e9f01dfa7cc6c6ca523d932580e8272cb9e43a6a23241fa6`

## LayoutControl.BasToolChangedEventHandle 委托

版面视图控件的交互工具发生改变时的事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate BasToolChangedEventHandle( object sender, BasToolChangedEventArgs e ) | void | 版面视图控件的交互工具发生改变时的事件委托 | sender ：源事件 e ：交互工具发生改变时事件参数 |

## LayoutControl.EditHistoryHandle委托

- Kind: `delegate`
- API name: `LayoutControl.EditHistoryHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-LayoutControl.EditHistoryHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `ba6023381e9a173da1319bcf5d46db8cc7b6527ab2b2fce84705e9d3de5edef6`

## LayoutControl.EditHistoryHandle 委托

版面视图控件的编辑历史事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate EditHistoryHandle( object sender, HistoryEventArgs e ) | void | 版面视图控件的编辑历史事件委托 | sender ：源事件 e ：编辑历史事件参数 |

## LayoutControl.LayoutViewPostRefreshEventHandle委托

- Kind: `delegate`
- API name: `LayoutControl.LayoutViewPostRefreshEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-LayoutControl.LayoutViewPostRefreshEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `ba251c435edf92764f7e47fda2a52eb9a574b62b6375e08ac5b6b319b236c871`

## LayoutControl.LayoutViewPostRefreshEventHandle 委托

版面视图控件的版面视图刷新之后响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate LayoutViewPostRefreshEventHandle( object sender, EventArgs e ) | void | 版面视图控件的版面视图刷新之后响应事件委托 | sender ：源事件 e ：事件参数 |

## LayoutControl.LayoutViewPreRefreshEventHandle委托

- Kind: `delegate`
- API name: `LayoutControl.LayoutViewPreRefreshEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-LayoutControl.LayoutViewPreRefreshEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `b919f5ed1d3095dd3ee68141ddb7f7aff64b99580c91e5249c8ef21feac5e6d4`

## LayoutControl.LayoutViewPreRefreshEventHandle 委托

版面视图控件的版面视图刷新之前响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate LayoutViewPreRefreshEventHandle( object sender, EventArgs e ) | void | 版面视图控件的版面视图刷新之前响应事件委托 | sender ：源事件 e ：事件参数 |

## LayoutControl.RefreshStateBarDisplayScaleEventHandle委托

- Kind: `delegate`
- API name: `LayoutControl.RefreshStateBarDisplayScaleEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-LayoutControl.RefreshStateBarDisplayScaleEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `52c6d7a631f160a11861e10b4831fbc053820bbfb7b96d8b3d19244675bb7113`

## LayoutControl.RefreshStateBarDisplayScaleEventHandle 委托

版面视图控件的地图显示比改变时响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate RefreshStateBarDisplayScaleEventHandle( object sender, EventArgs e ) | void | 版面视图控件的地图显示比改变时响应事件委托 | sender ：源事件 e ：事件参数 |

## LayoutControl.RefreshStateBarPositionDotEventHandle委托

- Kind: `delegate`
- API name: `LayoutControl.RefreshStateBarPositionDotEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-LayoutControl.RefreshStateBarPositionDotEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `48d59e54f13f681323df44d7b949a912a5bf6064ca64e35f6c63b01e2bfd9278`

## LayoutControl.RefreshStateBarPositionDotEventHandle 委托

版面视图控件的状态栏显示坐标改变时响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate RefreshStateBarPositionDotEventHandle( object sender, EventArgs e ) | void | 版面视图控件的状态栏显示坐标改变时响应事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.ActiveMapChangedEventHandle委托

- Kind: `delegate`
- API name: `MapControl.ActiveMapChangedEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.ActiveMapChangedEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `52479499eb3c43e14c4e7f0e5d60c65def280636dc35c1ac46ef567b90462e2c`

## MapControl.ActiveMapChangedEventHandle 委托

地图视图控件的当前激活地图改变时响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate ActiveMapChangedEventHandle( object sender, EventArgs e ) | void | 地图视图控件的当前激活地图改变时响应事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.BasToolChangedEventHandle委托

- Kind: `delegate`
- API name: `MapControl.BasToolChangedEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.BasToolChangedEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `5c5dd4493cf887756e3e673e53d68178263fe1b7bb1b70d0c6eef092bb38b67f`

## MapControl.BasToolChangedEventHandle 委托

地图视图控件的交互工具发生改变时响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate BasToolChangedEventHandle( object sender, BasToolChangedEventArgs e ) | void | 地图视图控件的交互工具发生改变时响应事件委托 | sender ：源事件 e ：交互工具发生改变时事件参数 |

## MapControl.BeginDrawingEventHandle委托

- Kind: `delegate`
- API name: `MapControl.BeginDrawingEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.BeginDrawingEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `4595cfdf8cf386e286804c5d8f9e2e8de8b8258e04ed37a0d2a0731cd9630c03`

## MapControl.BeginDrawingEventHandle 委托

地图视图控件的开始绘制事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate BeginDrawingEventHandle( object sender, EventArgs e ) | void | 地图视图控件的开始绘制事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.DataViewGetBoundEventHandle委托

- Kind: `delegate`
- API name: `MapControl.DataViewGetBoundEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.DataViewGetBoundEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `7a724a26c7d88ffdb5d531e0aa9638ff67bacb2af0458ed110db0cd7ae64d5c9`

## MapControl.DataViewGetBoundEventHandle 委托

地图视图控件的复位时获取自定义显示范围事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate DataViewGetBoundEventHandle( object sender, EventArgs e ) | void | 地图视图控件的复位时获取自定义显示范围事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.DoingWheelEventHandle委托

- Kind: `delegate`
- API name: `MapControl.DoingWheelEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.DoingWheelEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `9b80708033d4f783a06fc7c303becd56621c9cc2776995583b5fd609e2a7c97e`

# MapControl.DoingWheelEventHandle 委托

地图视图控件的鼠标滚轮缩放地图其地图刷新之前响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate DoingWheelEventHandle( object sender, EventArgs e ) | void | 地图视图控件的鼠标滚轮缩放地图其地图刷新之前响应事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.EditHistoryHandle委托

- Kind: `delegate`
- API name: `MapControl.EditHistoryHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.EditHistoryHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `c69c1249cffa7e5bd7a23b0343c6b1564210af516599d43e2f25828d76bef9d2`

## MapControl.EditHistoryHandle 委托

地图视图控件的编辑历史事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate EditHistoryHandle( object sender, HistoryEventArgs e ) | void | 地图视图控件的编辑历史事件委托 | sender ：源事件 e ：编辑历史事件参数 |

## MapControl.EndDrawEventHandle委托

- Kind: `delegate`
- API name: `MapControl.EndDrawEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.EndDrawEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `7825dd05b28f094def23172328eabc5938f18bb8cdda8c43f285681c90b3c88b`

## MapControl.EndDrawEventHandle 委托

地图视图控件的结束绘制时响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate EndDrawEventHandle( object sender, EventArgs e ) | void | 地图视图控件的结束绘制时响应事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.FinishDrawingEventHandle委托

- Kind: `delegate`
- API name: `MapControl.FinishDrawingEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.FinishDrawingEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `304ac51374c6150882e5508959587c2cd80b99821988862a18b708c3ff36df1d`

## MapControl.FinishDrawingEventHandle 委托

地图视图控件的鼠标绘制之后响应事件

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate FinishDrawingEventHandle( object sender, EventArgs e ) | void | 地图视图控件的鼠标绘制之后响应事件 | sender ：源事件 e ：事件参数 |

## MapControl.GeometrySelectEventHandle委托

- Kind: `delegate`
- API name: `MapControl.GeometrySelectEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.GeometrySelectEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `e7f7d10413c94c6709e5c2788a99b1396d61e403d20c978d1f0ec0485dc5ad95`

## MapControl.GeometrySelectEventHandle 委托

地图视图控件的鼠标点击图层进行属性联动时响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate GeometrySelectEventHandle( object sender, GeometrySelectEventArgs e ) | void | 地图视图控件的鼠标点击图层进行属性联动时响应事件委托 | sender ：源事件 e ：选择图元发生改变时事件参数 |

## MapControl.PostMoveMapEventHandle委托

- Kind: `delegate`
- API name: `MapControl.PostMoveMapEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.PostMoveMapEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `c15727584ef89ead2588a0b13feb9fecc6a78aeef4a0d9bc705ff222bf0bdedb`

## MapControl.PostMoveMapEventHandle 委托

地图视图控件的鼠标移动地图其地图刷新之后响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate PostMoveMapEventHandle( object sender, EventArgs e ) | void | 地图视图控件的鼠标移动地图其地图刷新之后响应事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.PostRefreshEventHandle委托

- Kind: `delegate`
- API name: `MapControl.PostRefreshEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.PostRefreshEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `108d07594156e6e06a0e24f933b8aae9ff0a14612cf70cf9bf6528c59920e717`

## MapControl.PostRefreshEventHandle 委托

地图视图控件的数据视图刷新之后响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate void PostRefreshEventHandle( object sender, EventArgs e ) |  | 地图视图控件的数据视图刷新之后响应事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.PostZoomInMapEventHandle委托

- Kind: `delegate`
- API name: `MapControl.PostZoomInMapEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.PostZoomInMapEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `e2acec09cbfe0d3ab62fc2444f7a7fed51c93e4d75cffbc1ad35389f1f5fa299`

## MapControl.PostZoomInMapEventHandle 委托

地图视图控件的鼠标放大地图其地图刷新之后响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate PostZoomInMapEventHandle( object sender, EventArgs e ) | void | 地图视图控件的鼠标放大地图其地图刷新之后响应事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.PostZoomOutMapEventHandle委托

- Kind: `delegate`
- API name: `MapControl.PostZoomOutMapEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.PostZoomOutMapEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `f8869f130ce1e12a93a17eddd71f23a46ea61ef15f84b147e95ae64f25af5476`

## MapControl.PostZoomOutMapEventHandle 委托

地图视图控件的鼠标缩小地图其地图刷新之后响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate PostZoomOutMapEventHandle( object sender, EventArgs e ) | void | 地图视图控件的鼠标缩小地图其地图刷新之后响应事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.PreDrawLableEventHandle委托

- Kind: `delegate`
- API name: `MapControl.PreDrawLableEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.PreDrawLableEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `c766556bfae659346ff3c9e45a37c0f9724974514c9b2878aba7fced419456cd`

## MapControl.PreDrawLableEventHandle 委托

地图视图控件的绘制动态注记时响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate PreDrawLableEventHandle( object sender, EventArgs e ) | void | 地图视图控件的绘制动态注记时响应事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.PreDrawthemeEventHandle委托

- Kind: `delegate`
- API name: `MapControl.PreDrawthemeEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.PreDrawthemeEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `e0a4beb3bb046f62d0e449a15fdfd2c55de4be299eb3e3ad89550cd3e79039c4`

## MapControl.PreDrawthemeEventHandle 委托

地图视图控件的绘制专题图时响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate PreDrawthemeEventHandle( object sender, EventArgs e ) | void | 地图视图控件的绘制专题图时响应事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.PreFinishWheelEventHandle委托

- Kind: `delegate`
- API name: `MapControl.PreFinishWheelEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.PreFinishWheelEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `294280a58ac3089863b9e96dda6da716a91b3b9bb0efc732da97eb05e4b44b9a`

## MapControl.PreFinishWheelEventHandle 委托

地图视图控件的鼠标滚轮缩放地图其地图刷新之后响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate PreFinishWheelEventHandle( object sender, EventArgs e ) | void | 地图视图控件的鼠标滚轮缩放地图其地图刷新之后响应事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.PreMoveMapEventHandle委托

- Kind: `delegate`
- API name: `MapControl.PreMoveMapEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.PreMoveMapEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `f00da91ffd6f585a3afcee9d7b79c774a2040e6768d540be3d237aaacc37c12e`

## MapControl.PreMoveMapEventHandle 委托

地图视图控件的鼠标移动地图其地图刷新之前响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate PreMoveMapEventHandle( object sender, EventArgs e ) | void | 地图视图控件的鼠标移动地图其地图刷新之前响应事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.PreRefreshEventHandle委托

- Kind: `delegate`
- API name: `MapControl.PreRefreshEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.PreRefreshEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `8de15deaac0b11991efa607f30f45e03ff68befbf22feb4a0daf5ca23a7c1a8b`

## MapControl.PreRefreshEventHandle 委托

地图视图控件的数据视图刷新之前响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate PreRefreshEventHandle( object sender, EventArgs e ) | void | 地图视图控件的数据视图刷新之前响应事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.PreZoomInMapEventHandle委托

- Kind: `delegate`
- API name: `MapControl.PreZoomInMapEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.PreZoomInMapEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `8af9578b6db791f50a463cfafecd43ed52b63a6e397661c3ca2e0e4f328d247e`

## MapControl.PreZoomInMapEventHandle 委托

地图视图控件的鼠标放大地图其地图刷新之前响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate PreZoomInMapEventHandle( object sender, EventArgs e ) | void | 地图视图控件的鼠标放大地图其地图刷新之前响应事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.PreZoomOutMapEventHandle委托

- Kind: `delegate`
- API name: `MapControl.PreZoomOutMapEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.PreZoomOutMapEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `482e06380e7bec9434a222cbf637bf2c0e6a0848b2819430acf5c95ec1e62263`

## MapControl.PreZoomOutMapEventHandle 委托

地图视图控件的鼠标缩小地图其地图刷新之前响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate PreZoomOutMapEventHandle( object sender, EventArgs e ) | void | 地图视图控件的鼠标缩小地图其地图刷新之前响应事件委托 | sender ：源事件 e ：事件参数 |

## MapControl.ProgressChangedHandle委托

- Kind: `delegate`
- API name: `MapControl.ProgressChangedHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.ProgressChangedHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `3bb90f6a9ff50c250276de9178c924ba538567560b80d067e3f6acfadc5af14c`

## MapControl.ProgressChangedHandle 委托

地图视图控件的绘制进度发生改变时响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate ProgressChangedHandle( object sender, uint percent ) | void | 地图视图控件的绘制进度发生改变时响应事件委托 | sender ：源事件 percent ：进度 |

## MapControl.RefreshStateBarDisplayScaleEventHandle委托

- Kind: `delegate`
- API name: `MapControl.RefreshStateBarDisplayScaleEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.RefreshStateBarDisplayScaleEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `3dd9f74831ea33e7bb5b4e6e89b07ef76ce6031c68d4f5be0f2ec359ef7ac208`

## MapControl.RefreshStateBarDisplayScaleEventHandle 委托

地图视图控件的地图显示比改变时响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate RefreshStateBarDisplayScaleEventHandle( object sender, RefreshDisplayScaleEventArgs e ) | void | 地图视图控件的地图显示比改变时响应事件委托 | sender ：源事件 e ：刷新显示比例事件参数 |

## MapControl.RefreshStateBarPositionDotEventHandle委托

- Kind: `delegate`
- API name: `MapControl.RefreshStateBarPositionDotEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/3-MapControl.RefreshStateBarPositionDotEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `c033fffa00556826e46f6c3676fc38979a5220591ea6b3d7e797cea9044b94a7`

## MapControl.RefreshStateBarPositionDotEventHandle 委托

地图视图控件的状态栏显示坐标改变时响应事件委托

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate RefreshStateBarPositionDotEventHandle( object sender, EventArgs e ) | void | 地图视图控件的状态栏显示坐标改变时响应事件委托 | sender ：源事件 e ：事件参数 |

## FocusDataType枚举

- Kind: `enum`
- API name: `FocusDataType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/4-FocusDataType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `8de80d5af581c6bced7f0adc7da960a7bb1d9a30e1018d51c92d33f77a5f1cfc`

## FocusDataType 枚举

闪烁高亮类型

### 成员

| 成员 | 说明 |
| --- | --- |
| All | 全部 |
| Flash | 闪烁 |
| HighLight | 高亮 |

## LayoutViewRefreshMode枚举

- Kind: `enum`
- API name: `LayoutViewRefreshMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/4-LayoutViewRefreshMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `e37bfff6b020d791fae19002b0df7ed2b18e77d8dd21f0efd91194934b2bc638`

## LayoutViewRefreshMode 枚举

版面视图刷新模式

### 成员

| 成员 | 说明 |
| --- | --- |
| modeGeneral | 常规刷新 ( 移动结束后刷新 ) |
| modeIntelligent | 智能刷新 ( 根据一次绘制的时间来决定是否实时刷新 ) |
| modeRealTime | 实时刷新 ( 边移动边刷新 ) |

## ViewRefreshMode枚举

- Kind: `enum`
- API name: `ViewRefreshMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/4-ViewRefreshMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `a5968e3c270dea5c2c756c72773dd0dc7d554af860375fa4b419e4db84cf48a3`

## ViewRefreshMode 枚举

视图刷新模式

### 成员

| 成员 | 说明 |
| --- | --- |
| modeGeneral | 常规刷新 ( 移动结束后刷新 ) |
| modeIntelligent | 智能刷新 ( 根据一次绘制的时间来决定是否实时刷新 ) |
| modeRealTime | 实时刷新 ( 边移动边刷新 ) |

## PreviewInfo结构体

- Kind: `struct`
- API name: `PreviewInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/09-MapGIS.GISControl/MapGIS.GISControl/5-PreviewInfo%E7%BB%93%E6%9E%84%E4%BD%93.htm
- Content checksum: `03851db6f790ed82e6f5fb6e9662e17762decdf3a94ebb2a930c705f46d76852`

## PreviewInfo 结构体

预览视图信息类

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| FrameMargin | int | 纸张和窗口边框之间的距离 |
| HPageNum | int | 视窗水平显示的纸张数 |
| PageMargin | int | 纸张与纸张之间的距离 |
| ShadowWidth | int | 纸张的阴影宽度 |
| ShowPageNo | bool | 是否显示页数 |
| VPageNum | int | 视窗垂直显示的纸张数 |
