# UI 控件与排错指南

## UI 控件入口

通用 MapGIS 桌面 UI 控件查 `MapGIS.UI.Controls`；桌面新版/工具化控件查 `MapGIS.Desktop.UI.Controls`。

常用检索：

```bash
python3 scripts/search_api.py WorkSpaceTree --kind class --show
python3 scripts/search_api.py GDBOpenFileDialog --kind class --show
python3 scripts/search_api.py ColorSelectComboBox --kind class
python3 scripts/search_api.py SelectSpatialReference --kind class --show
```

## 常用 UI 组件

- 工作空间树：`MapWorkSpaceTree`、`WorkSpaceTree` 及其事件委托。
- 数据源和文件选择：`GDBOpenFileDialog`、`GDBSaveFileDialog`、`GDBSelectFolderDialog`、`OpenTableFileDialog`、`TableFileDialog`。
- 空间参考选择：`SReferenceManager`、`SelectSReference`、`SetSReference`、`SelectSpatialReference`、`SetSpatialReference`。
- 样式和颜色：`ColorSelectComboBox`、`ColorSelectForm`、`ColorsTableComboBox`、`SystemLibSelectForm`、`StyleLibSelectorForm`。
- 图层属性页：`LayerProperty`、`RasterPropertyInterface`、`Layer3DPropertyInterface`、`DocumentPropertyInterface`。

## 排错流程

1. 先确认 API 属于哪个程序集和命名空间，不同模块有同名或近似名类型。
2. 用 `search_api.py <类型名> --show` 查成员，避免把属性写成方法或把只读属性当成可写。
3. 对重载方法，必须打开 `reference_path` 查看完整参数说明。
4. 对枚举值，查对应 enum 页面，禁止凭英文直觉猜枚举成员。
5. 对坐标、长度、范围、比例尺，确认参数是设备坐标、地图坐标还是空间参考坐标。
6. 对插件 UI 状态，确认宿主对象、当前地图、当前文档和选择集是否为空。

## 文档刷新

官网有变更时运行：

```bash
python3 scripts/build_reference.py --source http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html --out references
python3 scripts/validate_skill.py
```

如果抓取失败，先看 `references/fetch-errors.txt`。如果只有少量页面失败，不要手工补签名；修复抓取脚本后重新生成。
