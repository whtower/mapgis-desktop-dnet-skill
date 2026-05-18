# MapGIS 插件开发指南

## 入口判断

插件类开发优先检索 `MapGIS.PluginEngine`。命令按钮、菜单、状态栏、Ribbon、DockWindow、动态菜单都在这一程序集下；工作空间树扩展相关接口在 `MapGIS.WorkSpaceEngine`。

常用检索：

```bash
python3 scripts/search_api.py ICommand --kind interface --show
python3 scripts/search_api.py IPlugin --kind interface --show
python3 scripts/search_api.py IApplication --kind interface --show
python3 scripts/search_api.py WorkSpaceEngine --kind interface
```

## 命令插件

实现按钮命令时，先查 `ICommand`。离线索引中该接口位于 `MapGIS.PluginEngine`，关键成员包括 `Bitmap`、`Caption`、`Category`、`Checked`、`Enabled`、`Message`、`Name`、`Tooltip`、`OnClick()`、`OnCreate(IApplication app)`。

开发步骤：

1. 在 `OnCreate(IApplication app)` 保存宿主对象引用。
2. 在 `Caption`、`Category`、`Tooltip`、`Bitmap` 提供 UI 展示信息。
3. 在 `Enabled` 和 `Checked` 中根据当前文档、地图或选择状态返回状态。
4. 在 `OnClick()` 中执行命令逻辑；需要地图、目录、状态栏或进度时，继续查 `IApplication` 相关接口。

## 插件宿主与 UI 容器

`MapGIS.PluginEngine` 中的接口名称可以快速判断职责：

- `IApplication`：框架宿主对象入口。
- `IPlugin`：插件基接口。
- `IBar`、`IToolBar`、`IMenuBar`：工具条和菜单容器。
- `IRibbonPage`、`IRibbonPageGroup`、`IRibbonPageCategory`：Ribbon 页面组织。
- `IDockWindow`：停靠窗口。
- `IContentsView`、`IMapContentsView`、`ILayoutContentsView`、`ISceneContentsView`：内容视图。
- `IProgress`、`IStatusBar`、`IStatic`：进度和状态栏。
- `IPermissionManager`、`IStatesManager`、`IAppLogManager`：权限、状态和日志。

## 工作空间扩展

工作空间右键菜单、节点样式和子项扩展先查 `MapGIS.WorkSpaceEngine`：

```bash
python3 scripts/search_api.py IWorkSpace --kind interface --show
python3 scripts/search_api.py IMenuItem --kind interface --show
python3 scripts/search_api.py IPopMenu --kind interface --show
```

常见接口包括 `IWorkSpace`、`IMenuExtander`、`IMenuItem`、`ISingleMenuItem`、`IMultiMenuItem`、`IPopMenu`、`ISinglePopMenu`、`IMultiPopMenu`、`INodeStyle`、`ISubItem`。

## 回答要求

给用户插件方案时，必须说明接口所属命名空间和程序集。涉及方法签名时，从 `references/api/12-MapGIS.PluginEngine/MapGIS.PluginEngine.md` 或检索输出确认，不要只写伪接口。
