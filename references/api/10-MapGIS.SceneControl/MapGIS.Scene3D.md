# MapGIS.Scene3D

- Assembly: `10-MapGIS.SceneControl`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.Scene3D命名空间

- Kind: `namespace`
- API name: `MapGIS.Scene3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/0-MapGIS.Scene3D%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `90e4e448d07c06ccdd8a6e95ae407910983791b826dae929f7bc9a2f8975e8ab`

# MapGIS.Scene3D 命名空间

三维场景编辑与分析，包括面积量测、三维标注管理、模型编辑工具等。

| 类 | 说明 |
| --- | --- |
| AnimationAnalyse | 动画展示 |
| AnimationParam | 动画参数 |
| AnimeModelParam | 动画模型参数 |
| AnimeMoveParam | 动画模型移动参数 |
| AreaMeasureTool | 面积量测工具 |
| BaseLabelParam | 标签参数基类 |
| BasTool | 三维工具基类 |
| BiasFilmInfos | 单体化的要素信息类 |
| BombInfo | 爆炸效果信息类 |
| BombTool | 爆炸效果工具 |
| BuildingFilterCfg | 模型过滤配置 |
| CacheConfigParam | 保存缓存参数信息记录 |
| CameraParam | 相机参数 |
| CutEffectManager | 剖切管理类 |
| CutEffectParam | 剖切参数信息 |
| CutFillAnalyzeInfo | 填挖方分析信息类 |
| Display3D | 简单的绘制类，绘制依赖于地形的几个样式 |
| DrawBoundLine | 图层属性信息记录基类 |
| DrawTool | 绘制工具 |
| DrawToolEventArgs | 绘制工具事件参数类 |
| DynamicViewShedAnalyzeInfo | 动态可视域分析信息类 |
| EditInfoParam | 编辑工具参数 |
| EditToolInfo | 编辑工具信息 |
| FloodAnalyzeInfo | 洪水淹没分析信息类 |
| GenCacheParam | 生成缓存参数信息记录 |
| GenOSGBCacheParam | OSGB 数据生成缓存参数信息记录 |
| Graphics3D | 图形绘制类，可在三维场景里绘制模型、注记等 |
| GrassEffectsManager | 动态草效果 |
| GTDAtomOperData | 编辑操作的原子数据类 |
| History3DEventArgs | 场景历史记录事件参数 |
| HistoryOperat | 场景历史操作 |
| JumpedEventArgs | 场景跳转事件参数 |
| Label3DManager | 三维标注管理对象 |
| LabelBubbleParam | LabelBubble 标签参数类 |
| LabelIconParam | LabelIcon 标签参数类 |
| LabelImgParam | LabelImg 标签参数类 |
| LabelTextParam | 文本标签参数类 |
| LabelToolTipParam | LabelToolTip 标签参数类 |
| LengthMeasureTool | 距离量测工具 |
| LightEditTool | 灯光编辑工具 |
| LightInfo | 灯光信息类 |
| LinLengthInfo | 线长度信息类 |
| LODParam | LOD 参数信息记录 |
| ModelEditTool | 模型编辑工具 |
| ModelInfo | 模型信息类 |
| MoveEditTool | 模型移动工具 |
| OutPut | 视频录制工具，实现场景录制视频并导出，或将场景内容导出为一张位图 |
| Pick3DEventArgs | 拾取工具事件参数类 |
| PickTool | 拾取工具 |
| PointQueryInfo | 点查询信息类 |
| PolygonProjector | 区投影（用于单体化、地形开挖以及压平分析） |
| PreesureGeometry | 压力数据参数类 |
| PressureAnalyse | 压力分析 |
| PressureValues | 压力值参数类 |
| Render3DNode | 三维渲染设置 |
| Result3DItem | 三维结果集元素 |
| Result3DSet | 三维结果集对象 |
| RotateEditTool | 模型旋转工具 |
| ScaleEditTool | 模型缩放工具 |
| SceneControl | 三维场景显示控件 |
| SceneProjector | 场景投影 |
| SceneProjManager | 场景投影管理 |
| ScreenDrawImageTool | 屏幕贴图工具 |
| Select3DEventArgs | 三维选择事件参数类 |
| SelectTool | 选择工具 |
| ShadowRateAnalyseTool | 阴影率分析工具 |
| ShadowRateAnalyseToolFactory | 阴影率分析工具 |
| SrchLightInfo | 探照灯光信息类 |
| SunLightInfo | 日照分析信息类 |
| SunLightTool | 日照分析工具 |
| SurfaceAreaInfo | 地表面积信息类 |
| TerrainAnalyzeArgs | 地形分析事件参数类 |
| TerrainAnalyzeInfo | 地形分析参数基类 |
| TerrainAnalyzeTool | 地形分析工具 |
| TerrainCutInfo | 地形剖切信息类 |
| TerrainCutTool | 地形剖切工具 |
| TurnInfo | 模型转动参数 |
| TurnTool | 模型转动工具 |
| ViewShedAnalyzeInfo | 可视域分析信息类 |
| ViewShedManage | 可视域分析 |
| ViewShedParam | 可视域参数类 |
| VisibleInfo | 可视信息类 |
| WaterEffects | 水面效果 |
| WaterEffectsManager | 水面效果管理类 |

| 委托 | 说明 |
| --- | --- |
| AnimationAnalyse.NotifyMessage | 动画位置通知 |
| DrawTool.DrawEndHandler | 绘制结束事件的处理方法类 |
| HistoryOperate.Event3DHand | 历史操作的场景事件处理方法类 |
| LightEditTool.SelectHandler | 灯光编辑工具的选择事件处理方法类 |
| MoveEditTool.KeyQHandler | 模型移动工具的键盘 Q 事件处理方法类 |
| MoveEditTool.MoveEditHandler | 模型移动工具的移动编辑事件处理方法类 |
| MoveEditTool.PNTSelectHandler | 模型移动工具的点选事件处理方法类 |
| PickTool.PickHandler | 拾取工具的拾取事件处理方法类 |
| RotateEditTool.KeyQHandler | 模型旋转工具的键盘 Q 事件处理方法类 |
| RotateEditTool.PNTSelectHandler | 模型旋转工具的点选事件处理方法类 |
| RotateEditTool.RotateEditHandler | 模型旋转工具的旋转编辑事件处理方法类 |
| ScaleEditTool.KeyQHandler | 模型缩放工具的键盘 Q 事件处理方法类 |
| ScaleEditTool.PNTSelectHandler | 模型缩放工具的点选事件处理方法类 |
| ScaleEditTool.ScaleEditHandler | 模型缩放工具的缩放编辑事件处理方法类 |
| SceneControl.ProgressChangedHandle | 场景控件的进度变化事件处理方法类 |
| SceneControl.SceneJumpEventHandle | 场景控件的场景跳转事件处理方法类 |
| SceneProjector.UpdateNotifyCallBack | 场景投影的更新通知事件处理方法类 |
| SelectTool.SelectHandler | 选择工具的选择事件处理方法类 |
| TerrainAnalyzeTool.AnalyzeHandler | 地形分析工具的分析事件处理方法类 |

| 枚举 | 说明 |
| --- | --- |
| AreaMeasureType | 表面积测量方式 |
| AxisDirection | 轴向枚举 |
| BombType | 爆炸方式枚举 |
| CacheNodeType | 生成缓存的数据分块划分方式 |
| CustomDisplayType | 自定义显示类型 |
| DrawType | 绘制类型 |
| ElevationType | 显示类型 |
| InteractionType | 交互类型 |
| LabelType | 标注类型 |
| LayerFormType | 图层参数类型 |
| LayerOperType | 图层操作类型 |
| LengthMeasureType | 距离量测工具测量方式 |
| LineStyle | 线类型 |
| LodType | LOD 类型 |
| LookStateType | 可视状态类型 |
| ModelOperType | 模型操作类型 |
| ProjectorTexType | 多媒体类型 |
| QualityType | 显示质量类型 |
| SelectType | 交互编辑工具选择方式 |
| SWSideType | 剖切参数类型 |
| TerrainAnalyzeType | 地形分析类型枚举 |
| TrackCartoonType | 轨迹动画类型 |
| TurnType | 模型转动类型 |

## AnimationAnalyse类

- Kind: `class`
- API name: `AnimationAnalyse`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-AnimationAnalyse%E7%B1%BB.htm
- Content checksum: `2ae2650d95bf66cc0b8176df051edab8123238167f642827b30367988de53caf`

## AnimationAnalyse 类

动画展示

构造函数： public AnimationAnalyse();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddAnimation( AnimationParam animationParam ) | string 成功返回动画名 | 添加轨迹动画 | animationParam ：动画参数 |
| AddOneFramePostion( string anim, Dot3D position ) | bool 成功返回 true ，失败返回 false | 添加一条单帧记录 | anim: 动画名 position: 位置参数 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetAnimationBoneAnims( string anim, ref List<string> BoneNameList ) | 无 | 获取当前动画模型的所有骨骼动画 | anim: 原动画名 BoneNameList: 【输出】所有骨骼动画 |
| GetAnimationParamByname( string animationName ) | AnimationParam 成功返回动画参数类 | 获取轨迹动画参数 | animationName ：动画名 |
| LoadAnimationsFromAcx( string filePath, ref Dictionary<string, AnimationParam > mapAnition ) | int 成功返回 1 ，失败返回 0 | 从 acx 配置文件加载动画 | filePath ：文件路径 mapAnition ：动画参数组列表 |
| PauseAnimation( string animName ) | bool 成功返回 true ，失败返回 false | 暂停动画 | animName ：动画名 |
| PlayAnimation( string animName ) | bool 成功返回 true ，失败返回 false | 开始动画 | animName ：动画名 |
| RemoveAnimation( string animationName ) | bool 成功返回 true ，失败返回 false | 移除动画 | animationName ：动画名 |
| SaveAnimationsToAcx( string filePath ) | int 成功返回 1 ，失败返回 0 | 保存动画 acx 配置文件 | filePath ：文件路径 |
| SetAnimationBoneAnim( string anim, string BoneName ) | bool 成功返回 true ，失败返回 false | 设置模型的骨骼动画 | anim: 原动画名 BoneName: 骨骼动画名称 |
| SetAnimationLoop( string animName, bool isLoop ) | bool 成功返回 true ，失败返回 false | 设置动画是否循环播放 | animName ：动画名 isLoop ：是否循环播放 |
| SetAnimViewState( string animName, float pitchAngel, float zAngle ) | bool 成功返回 true ，失败返回 false | 设置第一人称视角状态 | animName ：动画名 pitchAngel ：俯仰角小于为向下看，大于 0 为向上看 zAngle ：偏离轨迹路径的方向大于 0 为顺时针，小于 0 为逆时针 |
| SetNotifyMessageCallBack( string animName, NotifyMessage notifyFunction ) | bool 成功返回 true ，失败返回 false | 通知动画位置事件 （ 10.3.2.2 新增） 说明：动画漫游增加可根据名称设置是否发送位置消息 | animName: 动画名称 notifyFunction ：通知信息 |
| StopAnimation( string animName ) | bool 成功返回 true ，失败返回 false | 停止动画 | animName ：动画名 |
| UpdateAnimationHeight( string animName, float height ) | bool 成功返回 true ，失败返回 false | 更新动画模型的高度 | animName ：动画 height ：模型高度 |
| UpdateAnimationName( string anim, string destname ) | bool 成功返回 true ，失败返回 false | 更新指定动画的名称 | anim: 原动画名 destname: 更新后的动画名称 |
| UpdateAnimationScale( string animName, Dot3D scale ) | bool 成功返回 true ，失败返回 false | 更新动画模型的比例 | animName ：动画 scale ：比例参数 |
| UpdateAnimationSpeed( string animName, float speend ) | bool 成功返回 true ，失败返回 false | 更新动画速度 | animName ：动画名 speend ：动画速度 |
| UpdateAnimationTurnSpeed( string animName, float turnSpeend ) | bool 成功返回 true ，失败返回 false | 更新动画转弯速度 | animName ：动画名 turnSpeend ：转弯速度 |
| UpdateAnimationTrackPositions( string anim, Dots3D line ) | bool 成功返回 true ，失败返回 false | 更新指定动画的路径 | anim: 原动画名 line: 新的路径线 |
| UpdateAnimationTurnSpeed( string animName, float turnSpeend ) | bool 成功返回 true ，失败返回 false | 更新动画转弯速度 | animName: 动画名 turnSpeend: 转弯速度 |
| UpdateModel( string animName, string modelName ) | bool 成功返回 true ，失败返回 false | 更新模型 | animName ：动画名 modelName ：模型 |
| UpdateModelHead( string animName, Dot3D head, Dot3D faceDir ) | bool 成功返回 true ，失败返回 false | 更新模型方向 | animName: 模型名称 head: 模型头朝向 faceDir: 面朝向 |

## AnimationParam类

- Kind: `class`
- API name: `AnimationParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-AnimationParam%E7%B1%BB.htm
- Content checksum: `133343ba25ce5f58afb6a79fff1a3748a71ac6fae4b0d11fda847457c9af3d3c`

## AnimationParam 类

动画 参数

构造函数： public AnimationParam(

Dots3D points,

AnimeMoveParam Movement,

AnimeModelParam Model,

TrackCartoonType Type

);

| 参数 | 描述 |
| --- | --- |
| points | 点序列 |
| Movement | 模型移动参数 |
| Model | 模型参数 |
| Type | 轨迹类型 |

构造函数： public AnimationParam();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CartoonType | TrackCartoonType | 可读写，轨迹类型 |
| ModelParam | AnimeModelParam | 可读写，模型参数 |
| MovementParam | AnimeMoveParam | 可读写，移动参数 |
| Name | string | 可读写，参数名称 |
| Points | Dots3D | 可读写，点序列 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## AnimeModelParam类

- Kind: `class`
- API name: `AnimeModelParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-AnimeModelParam%E7%B1%BB.htm
- Content checksum: `2df67b529699b05134bc2025ac5ffb0d2b7d2da4b1cff2de5e200b5d727bf075`

## AnimeModelParam 类

动画模型参数

构造函数： public AnimeModelParam();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| ModeFaceDir | Dot3D | 模型脸朝向 |
| ModeHeadDir | Dot3D | 模型头朝向 |
| ModelHeight | float | 模型高 |
| ModelName | string | 模型名称 |
| Scale | Dot3D | 显示比 |

## AnimeMoveParam类

- Kind: `class`
- API name: `AnimeMoveParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-AnimeMoveParam%E7%B1%BB.htm
- Content checksum: `b2983eac8cdc7d6f4ba316fa5b9e54df8e9ac15a6ea357cd7c05f527aba13898`

## AnimeMoveParam 类

动画模型移动参数

构造函数： public AnimeMoveParam();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Isloop | bool | 动画是否循环 |
| Speed | float | 速度 |
| TimeLength | float | 时长 |
| TurnSpeed | float | 转速 |

## AreaMeasureTool类

- Kind: `class`
- API name: `AreaMeasureTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-AreaMeasureTool%E7%B1%BB.htm
- Content checksum: `1065aa30013f4f74948e80bb21c2867270547896c6574a15057e67a93e3431e9`

## AreaMeasureTool 类

面积测量工具

| 父类 | 描述 |
| --- | --- |
| BasTool | 三维工具基类 |

构造函数： public AreaMeasureTool(SceneControl control);

| 参数 | 描述 |
| --- | --- |
| control | 场景视图控件 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读，子类型 ( 从 MapGIS.Scene3D.BasTool 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放处理 ( 从 MapGIS.Scene3D.BasTool 继承 ) | bFree ：是否自动释放 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| GetMeasureInfo() | SurfaceAreaInfo 成功返回 地表面积信息对 象 | 获取 地表面积信息对象 | 无 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.Scene3D.BasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标弹起 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| SetMeasureType ( AreaMeasureType type, int color ) | 无 | 设置量测方式 | type ：面积量测类型面积量测方式 color ：交互显示的颜色，面积量测里面量测区的颜色。为 MAPGIS 颜色值面积量测交互里面量测区的颜色，为 MAPGIS 颜色值 |
| Start() | 无 | 重写 . 开始 示例：请参考 SetMeasureType 方法 | 无 |
| Stop() | 无 | 重写 . 停止 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Finish | 完成事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |

### 示例

#### SetMeasureType 方法示例

该示例为实现交互式面积量测功能，运行该示例需在 Form 窗体中添加场景显示控件 SceneControl ；

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoDataBase.GeoRaster; using MapGIS.Scene3D; // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建栅格数据集对象 RasterDataSet rasSet = new RasterDataSet(); // 打开栅格数据集 bool t = rasSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_ReadOnly); if (t) { // 创建地形图层对象 TerrainLayer terrainLayer = new TerrainLayer(); // 关联数据 terrainLayer.URL = rasSet.URL; terrainLayer.Name = rasSet.ClsName; terrainLayer.ConnectData(); // 添加地形图层到场景中 scene.Append(terrainLayer); scene.ActiveLayer = terrainLayer; // 创建面积量测工具 AreaMeasureTool tool = new AreaMeasureTool( this .sceneCtrl); this .sceneCtrl.SetActiveTool(tool); // 量测方式为圆形量测 tool.SetMeasureType(AreaMeasureType.Circle_Area, 6); tool.Start(); } else { MessageBox.Show( " 打开失败！ " ); } rasSet.Close(); |  |

## BaseLabelParam类

- Kind: `class`
- API name: `BaseLabelParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-BaseLabelParam%E7%B1%BB.htm
- Content checksum: `cd5783d56204b4e195f76fd3b4f48695718c8c3d326938c182ce7f5ef75a96c8`

## BaseLabelParam 类

标签参数基类

构造函数： public BaseLabelParam();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EnableDepthCheck | bool | 是否深度检查 |
| ExtendAttitude | string | 扩展属性 |
| FarDist | double | 远裁剪距离 |
| NearDist | double | 近裁剪距离 |
| Position | Dot3D | 位置 |
| Type | LabelType | 标注类型 |

## BasTool类

- Kind: `class`
- API name: `BasTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-BasTool%E7%B1%BB.htm
- Content checksum: `0eb94074a5592ea30869b6f215d6bf9ec62e14369e07ff2844f97c990f5c2198`

## BasTool 类

三维工具基类

构造函数： public BasTool() ；

构造函数： public BasTool(SceneControl control) ；

| 参数 | 描述 |
| --- | --- |
| control | 场景视图控件 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读，子类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放处理 | bFree ：是否自动释放 |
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
| Start() | 无 | 开始 | 无 |
| Stop() | 无 | 停止 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Cancel | 取消事件 | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Finish | 完成事件 | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Unactive | 关闭激活事件 | Geom ：几何类型 SubType ：子类型 |

## BiasFilmInfos类

- Kind: `class`
- API name: `BiasFilmInfos`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-BiasFilmInfos%E7%B1%BB.htm
- Content checksum: `59166f793a6694bb3406c270194f3e4c182cdfa3f494ed5bf68c91f000dea0d3`

## BiasFilmInfos 类

记录需要单体化的要素区信息和属性信息

构造函数： public BiasFilmInfos() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| geoPolygon | GeoPolygon | 可读写，单体化要素的几何多边形对象 |
| regInfo | RegInfo | 可读写，单体化要素的区图形参数对象 |

## BombInfo类

- Kind: `class`
- API name: `BombInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-BombInfo%E7%B1%BB.htm
- Content checksum: `01ce23c4d6fe88bc82f154a2e9f7cc25523c8625c7c921d10e15f2510b4f589d`

## BombInfo 类

爆炸效果信息类

构造函数： public BombInfo() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AxisType | AxisDirection | 可读写，轴向， 1=x 轴 ;2=y 轴 ;3=z 轴 ;-1=x 轴反向 ;-2=y 轴反向 ;-3=z 轴反向，当爆炸方式为轴向时有效 ; |
| BombFrameNum | int | 可读写，爆炸帧数 |
| CurBombStyle | BombType | 可读写，爆炸方式， 0= 任意爆炸 ;1= 整体爆炸 ;2= 沿轴向爆炸 ; |
| ExpDis | float | 可读写，爆炸距离 |
| RadioScale | float | 可读写，爆炸范围比例 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## BombTool类

- Kind: `class`
- API name: `BombTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-BombTool%E7%B1%BB.htm
- Content checksum: `be95cbf9936779fd821b45343db978d05061e8221ac4c549f1b2ea185305ffbd`

## BombTool 类

爆炸效果工具

| 父类 | 描述 |
| --- | --- |
| BasTool | 三维工具基类 |

构造函数： public BombTool(SceneControl control) ；

| 参数 | 描述 |
| --- | --- |
| control | 场景视图控件 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读，子类型 ( 从 MapGIS.Scene3D.BasTool 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放处理 ( 从 MapGIS.Scene3D.BasTool 继承 ) | bFree ：是否自动释放 |
| BombDistance( double distance ) | 无 | 爆炸的距离，可调整距离实时看到效果 | distance ：爆炸的距离 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.Scene3D.BasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标弹起 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| SetBombInfo ( BombInfo param ) | 无 | 爆炸参数设置，设置爆炸演示的参数 | param ：需要设置的爆炸参数 |
| Start( bool isAllScene ) | 无 | 重载 . 爆炸 示例：请参考 SetBombInfo 方法 | isAllScene ：是否全部爆炸， true 为整个场景爆炸； flase 为当前活动图层爆炸 |
| Start() | 无 | 重载 . 开始 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| Stop () | 无 | 重写 . 爆炸模型复位 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Finish | 完成事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |

### 示例

#### BombTool 类示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; private void 开始爆炸 ToolStripMenuItem_Click( object sender, EventArgs e) { bombTool = new BombTool( this .sceneCtrl); BombInfo bombInfo = new BombInfo(); // 设置爆炸参数 bombInfo.AxisType = AxisDirection.Axis_Z; // 根据 Z 轴爆炸 bombInfo.CurBombStyle = BombType.Axial_Bomb; // 沿轴向爆炸 bombInfo.ExpDis = 200; // 爆炸距离 bombInfo.BombFrameNum = 30; // 爆炸帧数 bombInfo.RadioScale = 0.75f; // 爆炸范围比例 bombTool.SetBombInfo(bombInfo); // 开始爆炸 bombTool.Start( true ); return ; } |  |

备注： 此示例介绍了 BombTool 类的的构造函数 bombTool = new BombTool( this .sceneCtrl) 的使用。

#### SetBombInfo 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoDataBase; // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建简单要素类对象 SFeatureCls sfcls = new SFeatureCls(); // 打开简单要素类（模型） bool t = sfcls.Open( @"gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 模型 " ); if (t) { ModelLayer modelLayer = new ModelLayer(); // 关联数据 modelLayer.URL = sfcls.URL; modelLayer.Name = sfcls.ClsName; modelLayer.ConnectData(); // 添加模型图层到场景中 scene.Append(modelLayer); scene.ActiveLayer = modelLayer; BombTool bobtool = new BombTool( this .sceneCtrl); BombInfo bombInfo = new BombInfo(); // 爆炸方式， 0= 任意爆炸 ;1= 整体爆炸 ;2= 沿轴向爆炸 ; bombInfo.CurBombStyle = BombType.Random_Bomb; // 爆炸帧数 bombInfo.BombFrameNum = 20; // 爆炸范围比例 bombInfo.RadioScale = 2; bombInfo.ExpDis = 200; // 设置爆炸信息 bobtool.SetBombInfo(bombInfo); this .sceneCtrl.SetActiveTool(bobtool); // 开始爆炸 ( 该方法要传 true ，才能开始爆炸分析 ) bobtool.Start( true ); this .sceneCtrl.Refresh(); } sfcls.Close(); |  |

备注： 运行该示例，需在 Form 窗体中添加场景显示控件 SceneControl 。此示例介绍了 BombTool 类的 SetBombInfo 方法的使用 bombTool.SetBombInfo(bombInfo) 设置爆炸信息。

#### Stop 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; BombTool bobtool = new BombTool( this .sceneCtrl); this .sceneCtrl.SetActiveTool(bobtool); // 复位模型 bobtool.Stop(); this .sceneCtrl.Refresh(); |  |

备注： 运行该示例，需在 Form 窗体中添加场景显示控件 SceneControl 。

## BuildingFilterCfg类

- Kind: `class`
- API name: `BuildingFilterCfg`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-BuildingFilterCfg%E7%B1%BB.htm
- Content checksum: `38e62556bed5170981876dc659dccf2f6121c6eeeb4bad6f57136aaee411ad3b`

## BuildingFilterCfg 类

模型过滤配置

构造函数： public BuildingFilterCfg() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| FilterMaxArea | float | 可读写，过滤不超过此面积的模型，按 LOD 进行过滤 > 0 则开启 |
| FilterMaxHThickNess | float | 可读写，过滤不超过此厚度的模型，按 LOD 进行过滤 , >0 则开启 |
| FilterMaxVol | float | 可读写，过滤不超过此体积的模型，按 LOD 进行过滤 >0 则开启 |
| FilterMaxWorldHeight | float | 可读写，过滤不超过此厚度的模型，按 LOD 进行过滤 >0 则开启 |
| FilterSubModel | bool | 可读写，过滤二级模型 |
| HorizontalPlaneZ | float | 可读写，水平面位置，高程值 默认是 0 ，数据整体范围的最小 Z 值 |
| MaxTextureSize | int | 可读写，限制的最大纹理尺寸 |
| MaxWolrdZ | float | 可读写，最高的高程 数据整体范围的最大 Z 值 |
| ReduceTopData | bool | 可读写，减少顶层数据量，去掉法向量、纹理坐标等数据 |
| UnFilterbuildingThicknessPlane | float | 可读写，不过滤的厚度不超过的值，主要处理地面、公路等 |
| UnFilterbuildingWorldHeight | float | 可读写，不过滤的模型的绝对高度不超过的值，处理地面 等 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## CacheConfigParam类

- Kind: `class`
- API name: `CacheConfigParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-CacheConfigParam%E7%B1%BB.htm
- Content checksum: `1fcfdee3d6f73e4a8bdb26854b5e9a772fdea2b208bfc26093c51bb8954af8dd`

## CacheConfigParam 类

保存缓存参数信息记录

构造函数： public CacheConfigParam() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| JsonInfoDic | Dictionary<int,Dictionary<string,string>> | 可读写，保存预计算结果 |
| LayerName | string | 可读写，设置图层名 |
| ModelCacheParam | GenCacheParam | 可读写，保存模型层参数 |
| OSGBCacheParam | GenOSGBCacheParam | 可读写，保存倾斜摄影图层参数 |
| StrGUID | string | 可读写，设置图层 guid |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## CameraParam类

- Kind: `class`
- API name: `CameraParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-CameraParam%E7%B1%BB.htm
- Content checksum: `c73d85ed50a62ce1021a6aced5ab6c8e017c765f23182aff72788d5e64dbd6b7`

## CameraParam 类

相机参数

构造函数： public CameraParam() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Center | Dot3D | 可读写，中心点 |
| Height | double | 可读写，高度 |
| ViewPos | Dot3D | 可读写，目标点 |
| Width | double | 可读写，宽度 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## CutEffectManager类

- Kind: `class`
- API name: `CutEffectManager`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-CutEffectManager%E7%B1%BB.htm
- Content checksum: `98667bc45db6c6914641cb366d3aaf427245bdef8c4d6d38c7a7c85590f81d9c`

## CutEffectManager 类

剖切管理类

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| RemoveAll() | bool 成功返回 true ，失败返回 false | 移除所有的剖面剖切效果 | 无 |
| RemoveEffect( int scene, int layerIndex ) | bool 成功返回 true ，失败返回 false | 移除剖面剖切效果 | scene: 场景 layerIndex: 图层号 |
| SectionCutEffect( int scene, int layerIndex, CutEffectParam param ) | bool 成功返回 true ，失败返回 false | 响应剖面剖切效果 | scene: 场景 layerIndex: 图层号 param: 剖切参数 |

## CutEffectParam类

- Kind: `class`
- API name: `CutEffectParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-CutEffectParam%E7%B1%BB.htm
- Content checksum: `89fcd62589bb0953c3a934e992422bf44d78491fc77a2abd43a333471958128b`

## CutEffectParam 类

剖切参数

构造函数： public CutEffectParam() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CameraDistance | double | 可读写，相机距离切割面距离 |
| CameraTrack | bool | 可读写，相机是否跟随切割面移动 |
| CutPlane | GeoAnySurface | 只读， 剖面 |
| Fill | bool | 可读写，是否填充被切割的物体 |
| MaxRect | Rect3D | 可读写，最大范围 |
| ShowSide | SWSideType | 可读写，剖切参数 |
| UseRect | bool | 可读写，是否自定义范围 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## CutFillAnalyzeInfo类

- Kind: `class`
- API name: `CutFillAnalyzeInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-CutFillAnalyzeInfo%E7%B1%BB.htm
- Content checksum: `1890f69d7415e99f3a4038a985a3e7d34ad563379d634c7691f234041faacc1a`

## CutFillAnalyzeInfo 类

填挖方分析信息类

| 父类 | 描述 |
| --- | --- |
| TerrainAnalyzeInfo | 地形分析参数基类 |

构造函数： public CutFillAnalyzeInfo() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnalyzeType | TerrainAnalyzeType | 可读写，类型 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| CutClr | int | 可读写，挖的颜色 |
| CutVolume | double | 可读写，挖出体积 |
| DataType | int | 可读写，数据模式控制，交互拾取和用户输入两种。 0 ：交互拾取模式； 1: 用户输入模式。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| DotsList | Dots3D | 可读写，点列表 动态可视域分析、地形剖切、距离量算、面积量算多边形方式时作为点列表。 点序列是否封闭以各个分析功能需要为准。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| EndDot | Dot3D | 可读写，终点 洪山淹没分析、坡度分析、坡向分析、填挖方分析、可视域分析时作为分析区域的终点 ; 面积量算时圆形方式下作为圆上一点 ; 两点通视性判断时作为终点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| FillClr | int | 可读写，填的颜色 |
| FillVolume | double | 可读写，填充体积 |
| Height | double | 可读写，当前高程 |
| MaxHgh | double | 可读写，高程最大值 |
| MinHgh | double | 可读写，高程最小值 |
| NoCutFillClr | int | 可读写，不填不挖的颜色 |
| ObserveDot | Dot3D | 可读写，观察点 洪山淹没分析、可视域分析时作为观察点 ; 单点地形参数查询时作为单点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| StartDot | Dot3D | 可读写，起点 洪山淹没分析、坡度分析、坡向分析、填挖方分析、可视域分析时作为分析区域的起点 ; 面积量算时圆形方式下作为圆心点 ; 两点通视性判断时作为起点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| StartReg | int | 可读写，开始选择区范围 |
| SurfaceArea | double | 可读写，表面积 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) | 无 |

### 示例

#### AnalyzeType 属性示例

本示例为用户输入模式的可视域分析功能，成功运行该示例，需在 Form 窗体中添加场景显示控件 SceneControl ；

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Scene3D; using MapGIS.GeoDataBase.GeoRaster; // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建栅格数据集对象 RasterDataSet rasSet = new RasterDataSet(); // 打开栅格数据集 bool t = rasSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_ReadOnly); if (t) { // 创建地形图层对象 TerrainLayer terrainLayer = new TerrainLayer(); // 关联数据 terrainLayer.URL = rasSet.URL; terrainLayer.Name = rasSet.ClsName; terrainLayer.ConnectData(); // 添加地形图层到场景中 scene.Append(terrainLayer); scene.ActiveLayer = terrainLayer; // 创建地形分析工具 TerrainAnalyzeTool terrainAnalyzeTool = new TerrainAnalyzeTool( this .sceneCtrl); // 创建地形分析信息 TerrainAnalyzeInfo terrainInfo = new TerrainAnalyzeInfo(); // 设置分析模式为可视域分析 terrainInfo.AnalyzeType = TerrainAnalyzeType.ViewShed_Analyze; ViewShedAnalyzeInfo viewInfo = new ViewShedAnalyzeInfo(); // 数据模式控制，交互拾取和用户输入两种。 0 ：交互拾取模式； 1: 用户输入模式 terrainInfo.DataType = 1; // 设置观察方式、观察点、分析区域 Dot3D startdot = new Dot3D(570651.44, 4749119.50, 261.61); Dot3D ObserveDot = new Dot3D(570651.44, 4749119.50, 261.61); Dot3D enddot = new Dot3D(575740.31, 4752836, 330.57); // 设置观察点 viewInfo.ObserveDot = ObserveDot; // 设置可视域分析区的起始点 viewInfo.StartDot = startdot; // 设置可视域分析区的结束点 viewInfo.EndDot = enddot; viewInfo.Alpha = 0.5; viewInfo.DataType = 1; viewInfo.ViewClr = 2; viewInfo.ShedClr = 5; viewInfo.Height = 261.61; // 设置地形分析信息 terrainAnalyzeTool.SetAnalyzeInfo(viewInfo); // 开始分析 terrainAnalyzeTool.Start(); terrainAnalyzeTool.UpdateData(); } else { MessageBox.Show( " 打开失败！ " ); } rasSet.Close(); |  |

#### CutFillAnalyzeInfo 类示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Scene3D; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoDataBase.GeoRaster; // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建栅格数据集对象 RasterDataSet rasSet = new RasterDataSet(); // 打开栅格数据集 bool t = rasSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_ReadOnly); if (t) { // 创建地形图层对象 TerrainLayer terrainLayer = new TerrainLayer(); // 关联数据 terrainLayer.URL = rasSet.URL; terrainLayer.Name = rasSet.ClsName; terrainLayer.ConnectData(); // 添加地形图层到场景中 scene.Append(terrainLayer); scene.ActiveLayer = terrainLayer; // 创建地形分析工具 TerrainAnalyzeTool terrainAnalyzeTool = new TerrainAnalyzeTool( this .sceneCtrl); // 创建填挖方分析信息 CutFillAnalyzeInfo cutAnalyInfo = new CutFillAnalyzeInfo(); // 设置分析模式为填挖方计算 cutAnalyInfo.AnalyzeType = TerrainAnalyzeType.CutFill_Analyze; // 数据模式控制，交互拾取和用户输入两种。 0 ：交互拾取模式； 1: 用户输入式。 cutAnalyInfo.DataType = 1; cutAnalyInfo.Height = 200; // 设置填挖方分析区域 Dot3D startdot = new Dot3D(570651.44, 4749119.50, 261.61); Dot3D enddot = new Dot3D(575740.31, 4752836, 330.57); // 设置分析区的起始点 cutAnalyInfo.StartDot = startdot; // 设置分析区的结束点 cutAnalyInfo.EndDot = enddot; // 设置挖的颜色 cutAnalyInfo.CutClr = 2; // 设置填的颜色 cutAnalyInfo.FillClr = 6; // 设置不填不挖的颜色 cutAnalyInfo.NoCutFillClr = 3; // 设置地形分析信息 terrainAnalyzeTool.SetAnalyzeInfo(cutAnalyInfo); this .sceneCtrl.SetActiveTool(terrainAnalyzeTool); // 开始分析 terrainAnalyzeTool.Start(); } else { MessageBox.Show( " 打开失败！ " ); } rasSet.Close(); |  |

## Display3D类

- Kind: `class`
- API name: `Display3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-Display3D%E7%B1%BB.htm
- Content checksum: `566197d6b61571e9db03a9ea39fc24f9dfc2fa88711b18712123dab14c117794`

## Display3D 类

简单的绘制类，绘制依赖于地形的几个样式

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| DrawArrow( string name, Dot startDot, Dot endDot, int bdClr, int fillClr, float transparent, float linWid, int linStyle ) | bool 成功返回 true ，失败返回 false | 根据传入的二维点序列绘制箭头 | Name ：元素的唯一标识名 startDot ：箭头起始位置 endDot ：箭头结束位置 bdClr ：边框颜色 fillClr ：填充颜色 transparent ：透明度 linWid ：边框线宽 linStyle ：边框的线类型 , 实线 0, 折线 1, 点线 2, 折线点 3,4 |
| DrawEllipse( string name, Rect rc, int bdClr, int fillClr, float transparent, float linWid, int linStyle ) | bool 成功返回 true ，失败返回 false | 根据传入的二维点序列绘制椭圆 | name ：元素的唯一标识名 rc ：需要绘制的椭圆的内接矩形 bdClr ：边框颜色 fillClr ：填充颜色 transparent ：透明度 linWid ：边框线宽 linStyle ：边框的线类型 , 实线 0, 折线 1, 点线 2, 折线点 3,4 |
| DrawLine( string name, Dots dots, int bdClr, float transparent, float linWid, int linStyle ) | bool 成功返回 true ，失败返回 false | 根据传入的二维点序列绘制线，线依赖于地形 | name ：元素的唯一标识名，绘制的线的名称，最好唯一，用来标识绘制的线 dots ：绘制线需要的二维点序列绘制的点集 bdClr ：线的颜色 transparent ：透明度，区间为 0 到 1 linWid ：线宽 linStyle ：线类型 , 实线 0, 折线 1, 点线 2, 折线点 3,4 |
| DrawRect( string name, Rect rc, int bdClr, int fillClr, float transparent, float linWid, int linStyle ) | bool 成功返回 true ，失败返回 false | 根据传入的二维点序列绘制矩形 | name ：元素的唯一标识名 rc ：需要绘制的矩形 bdClr ：边框颜色 fillClr ：填充颜色 transparent ：透明度 linWid ：边框线宽 linStyle ：边框的线类型 , 实线 0, 折线 1, 点线 2, 折线点 3,4 |
| DrawReg( string name, Dots dots, int bdClr, int fillClr, float transparent, float linWid, int linStyle ) | bool 成功返回 true ，失败返回 false | 根据传入的二维点序列绘制多边形 | name ：元素的唯一标识名 dots ：绘制多边形需要的二维点序列 bdClr ：边框颜色 fillClr ：填充颜色 transparent ：透明度 linWid ：边框线宽 linStyle ：边框的线类型 , 实线 0, 折线 1, 点线 2, 折线点 3,4 |
| DrawReg2( string name, Dots dots, List<int> neList, int bdClr, int fillClr, float transparent, float linWid, int linStyle ) | bool 成功返回 true ，失败返回 false | 根据传入的二维点序列绘制多圈多边形 | name ：元素的唯一标识名 dots ：绘制多边形需要的二维点序列 neList ：多边形每一圈的点数目数组 bdClr ：边框颜色 fillClr ：填充颜色 transparent ：透明度 linWid ：边框线宽 linStyle ：边框的线类型 , 实线 0, 折线 1, 点线 2, 折线点 3,4 |
| Pick( double x, double y ) | string 成功返回元素名称 | 根据屏幕坐标拾取绘制的二维元素，拾取到返回该元素名称。注意坐标值是地理坐标而不是屏幕坐标。 | x ：地理 x 坐标 y ：地理 y 坐标 |
| Remove( string name ) | bool 成功返回 true ，失败返回 false | 移除绘制的元素 | name ：元素的唯一标识名 |
| RemoveAll() | bool 成功返回 true ，失败返回 false | 移除绘制的全部元素 | 无 |

## DrawBoundLine类

- Kind: `class`
- API name: `DrawBoundLine`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-DrawBoundLine%E7%B1%BB.htm
- Content checksum: `11f69412eb6dc8640c903aa4b02627d9e97fdb2627e9b71bdff9ff9b5652ee8f`

## DrawBoundLine 类

绘制包围 坐标 网格线

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetDrawGridFlag( ref bool bDrawXOY, ref bool bDrawXOZ, ref bool bDrawYOZ ) | 无 | 获取网格绘制方向 | bDrawXOY ：【输出】 true 为平行 XOY 平面方向绘制 bDrawXOZ ：【输出】 true 为平行 XOZ 平面方向绘制 bDrawYOZ ：【输出】 true 为平行 YOZ 平面方向绘制 |
| GetDrawLabelFlag() | bool 返回 true 为绘制，返回 false 为不绘制 | 获取是否绘制文字标注 | 无 |
| GetDrawLineFlag() | bool 返回 true 为绘制，返回 false 为未绘制或者获取失败 | 获取是否绘制坐标轴 | 无 |
| GetFontInfo( ref uint fontColor, ref float fontSize ) | 无 | 获取字体信息 | fontColor ：【输出】字体颜色 fontSize ：【输出】字体大小 |
| GetGridDecDigit( ref int lDecDigit ) | 无 | 获取网格数 | lDecDigit ：【输出】网格数 |
| GetGridsColor( ref uint gridLinesColor ) | 无 | 获取网格颜色 | gridLinesColor ：【输出】网格线颜色 |
| GetLinesColor( ref uint LinesColor ) | 无 | 获取线颜色 | LinesColor ：【输出】线颜色 |
| GetScale( ref Dot3D scale ) | 无 | 获取比例 | scale ：【输出】比例 |
| GetXYZLineFlag( ref bool bDrawXLine, ref bool bDrawYLine, ref bool bDrawZLine ) | 无 | 获取 xyz 方向是否绘制坐标轴 | bDrawXLine ：【输出】 x 方向 bDrawYLine ：【输出】 y 方向 bDrawZLine ：【输出】 z 方向 |
| IsVisible() | bool 返回 true 为可见，返回 false 为不可见 | 获取是否可见 | 无 |
| SetBoundMinMax( Dot3D minDot, Dot3D maxDot ) | 无 | 设置包围盒的最值 | minDot ：最小值 maxDot ：最大值 |
| SetDrawGridFlag( bool bDrawXOY, bool bDrawXOZ, bool bDrawYOZ ) | 无 | 设置网格绘制方向 | bDrawXOY ： true 为平行 XOY 平面方向绘制 bDrawXOZ ： true 为平行 XOZ 平面方向绘制 bDrawYOZ ： true 为平行 YOZ 平面方向绘制 |
| SetDrawLabelFlag( bool bDrawLabe ) | 无 | 设置是否绘制文字标注 | bDrawLabe ： true 为绘制， false 为不绘制 |
| SetDrawLineFlag( bool bDrawLine ) | 无 | 设置是否绘制坐标轴 | bDrawLine ：是否绘制 |
| SetFontInfo( string fontName, uint fontColor, float fontSize ) | 无 | 设置字体信息 | fontName ：字体名称 fontColor ：字体颜色 fontSize ：字体大小 |
| SetGridDecDigit( int lDecDigit ) | 无 | 设置网格数 | lDecDigit ：网格数 |
| SetGridsColor( uint gridLinesColor ) | 无 | 设置网格线颜色 | gridLinesColor ：网格线颜色 |
| SetLinesColor( uint LinesColor ) | 无 | 设置线颜色 | LinesColor ：线颜色 |
| SetName( string name ) | 无 | 设置名称 | name ：名称 |
| SetScale( Dot3D scale ) | 无 | 设置比例 | scale ：比例 |
| SetVisible( bool visible ) | 无 | 设置是否可见 | visible ：是否可见 |
| SetXYZLineFlag( bool bDrawXLine, bool bDrawYLine, bool bDrawZLine ) | 无 | 设置 xyz 方向是否绘制坐标轴 | bDrawXLine ： x 方向是否绘制坐标轴 bDrawYLine ： y 方向是否绘制坐标轴 bDrawZLine ： z 方向是否绘制坐标轴 |
| StartDrawBoundLine() | bool 成功返回 true ，失败返回 false | 设置参数后绘制包围坐标网格 | 无 |

## DrawToolEventArgs类

- Kind: `class`
- API name: `DrawToolEventArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-DrawToolEventArgs%E7%B1%BB.htm
- Content checksum: `4c0225da1911aa35dc0b8d6f104fe5bc4eed674630753ec98aa5c226235e4276`

## DrawToolEventArgs 类

绘制工具事件参数类

构造函数： public DrawToolEventArgs(

bool success,

DrawType drawType,

List<string> listNames,

List<Dot> listDots

);

| 参数 | 描述 |
| --- | --- |
| success | 是否绘制成功 |
| drawType | 绘制类型 |
| listNames | 元素名称 |
| listDots | 绘制的坐标点列表 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DrawDots | List< Dot > | 只读，绘制的坐标点列表 |
| DrawGeoType | DrawType | 只读，绘制类型 |
| ElementName | List<string> | 只读，元素名称 |
| IsSuccess | bool | 只读，是否成功 |

## DrawTool类

- Kind: `class`
- API name: `DrawTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-DrawTool%E7%B1%BB.htm
- Content checksum: `d8f659a74f6b92e4b252bf9d963dd266f3035ad0c6f483e0a74c8dc996310a49`

## DrawTool 类

绘制 工具

| 父类 | 描述 |
| --- | --- |
| BasTool | 三维工具基类 |

构造函数： public DrawTool(SceneControl control) ；

| 参数 | 描述 |
| --- | --- |
| control | 场景视图控件 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读，子类型 ( 从 MapGIS.Scene3D.BasTool 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放设置 ( 从 MapGIS.Scene3D.BasTool 继承 ) | bFree ：是否自动释放 |
| Clear() | int 成功返回1，失败返回0 | 移除全部元素 | 无 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.Scene3D.BasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 重写 . 鼠标按下 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标弹起 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| Remove( string name ) | int 成功返回1，失败返回0 | 移除指定名称对应的元素或标注 | name ：元素或标注对应的名称 |
| RemoveAll() | int 成功返回1，失败返回0 | 移除全部的元素或标注 | 无 |
| RemoveAllLabel() | int 成功返回1，失败返回0 | 移除全部的标注 | 无 |
| RemoveElement( string name ) | int 成功返回1，失败返回0 | 移除指定名称的元素 | name ：元素对应的名称 |
| RemoveLabel( string labName ) | int 成功返回1，失败返回0 | 移除指定名称的标注 | labName ：标注对应的名称 |
| SetDrawAgs ( uint bdColor, uint fillColor, float opacity, float lineWidth, LineStyle lineType ) | int 成功返回1，失败返回0 | 设置绘图参数 | bdColor ：背景色 fillColor ：填充颜色 opacity ：透明度 lineWidth ：线宽 lineType ：线类型 |
| SetLabelImg( string imgName ) | 无 | 设置绘制标注时的纹理图片 | imgName ：纹理图片路径 |
| SetShapeType( DrawType drawType ) | 无 | 设置绘制类型 | drawType ：绘制类型 |
| Start() | 无 | 重写 . 开启 绘制 | 无 |
| Stop() | 无 | 重写 . 停止绘制工具 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event DrawTool.DrawEndHandler DrawEnd | 绘制结束事件 | DrawDots ：绘制的坐标点列表 DrawGeoType ：绘制类型 ElementName ：元素名称 IsSuccess ：是否成功 |
| public event ToolEventHandler Finish | 完成事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |

### 示例

#### SetDrawAgs 方法示例

| C# |  |
| --- | --- |
| using MpaGIS.SceneControll; private void 画矩形 _Click( object sender, EventArgs e) { // 控制场景不会随着鼠标移动而移动 this .sc.EnableInputTool( false ); // 三维绘图工具 DrawTool m_drawTool = null ; // 初始化工具 m_drawTool = new DrawTool( this .sc); // 设置绘图参数 m_drawTool.SetDrawAgs(145, 123, 1.0f, 2f, LineStyle.LINE_STYLE_SOLID); // 设置图形类型 m_drawTool.SetShapeType(DrawType.DRAW_TYPE_RECTANGLE); // 矩形 // 启动绘制 m_drawTool.Start(); // 激活该工具 this .sc.SetActiveTool(m_drawTool); } |  |

## DynamicViewShedAnalyzeInfo类

- Kind: `class`
- API name: `DynamicViewShedAnalyzeInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-DynamicViewShedAnalyzeInfo%E7%B1%BB.htm
- Content checksum: `841b7f599304a1a998352ae8194ceff77db2d8b9d20cf32938fbf849b51931ae`

## DynamicViewShedAnalyzeInfo 类

动态可 视域 分析信息类

| 父类 | 描述 |
| --- | --- |
| ViewShedAnalyzeInfo | 可视域分析类 |

构造函数： public DynamicViewShedAnalyzeInfo() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Alpha | double | 可读写，透明度 (0-1.0 之间有效 ) ( 从 MapGIS.Scene3D.ViewShedAnalyzeInfo 继承 ) |
| AnalyzeType | TerrainAnalyzeType | 可读写，类型 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| AngleOfView | double | 可读写，视角 |
| DataType | int | 可读写，数据模式控制，交互拾取和用户输入两种。 0 ：交互拾取模式； 1: 用户输入模式。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| DotsList | Dots3D | 可读写，点列表 动态可视域分析、地形剖切、距离量算、面积量算多边形方式时作为点列表。 点序列是否封闭以各个分析功能需要为准。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| EndDot | Dot3D | 可读写，终点 洪山淹没分析、坡度分析、坡向分析、填挖方分析、可视域分析时作为分析区域的终点 ; 面积量算时圆形方式下作为圆上一点 ; 两点通视性判断时作为终点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| Height | double | 可读写，观察点高程 ( 从 MapGIS.Scene3D.ViewShedAnalyzeInfo 继承 ) 示例：请参考 Alpha 属性示例 |
| ObserveDot | Dot3D | 可读写，观察点 洪山淹没分析、可视域分析时作为观察点 ; 单点地形参数查询时作为单点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| SegmentNum | int | 可读写，分段数 |
| ShedClr | int | 可读写，非可视域颜色 ( 从 MapGIS.Scene3D.ViewShedAnalyzeInfo 继承 ) 示例：请参考 Alpha 属性示例 |
| ShowAnalyze | int | 可读写，开始动态可视域分析演示 |
| SightDistance | double | 可读写，视距 |
| Speed | double | 可读写，演示速度 |
| StartDot | Dot3D | 可读写，起点 洪山淹没分析、坡度分析、坡向分析、填挖方分析、可视域分析时作为分析区域的起点 ; 面积量算时圆形方式下作为圆心点 ; 两点通视性判断时作为起点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| StartPos | int | 可读写，开始选择起点 ( 从 MapGIS.Scene3D.ViewShedAnalyzeInfo 继承 ) |
| StartReg | int | 可读写，开始选择淹没区 ( 从 MapGIS.Scene3D.ViewShedAnalyzeInfo 继承 ) |
| ViewClr | int | 可读写，可视域颜色 ( 从 MapGIS.Scene3D.ViewShedAnalyzeInfo 继承 ) 示例：请参考 Alpha 属性示例 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) | 无 |

### 示例

#### Alpha 属性示例

本示例为用户输入模式的可视域分析功能，成功运行该示例，需在 Form 窗体中添加场景显示控件 SceneControl 。

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Scene3D; using MapGIS.GeoDataBase.GeoRaster; // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建栅格数据集对象 RasterDataSet rasSet = new RasterDataSet(); // 打开栅格数据集 bool t = rasSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_ReadOnly); if (t) { // 创建地形图层对象 TerrainLayer terrainLayer = new TerrainLayer(); // 关联数据 terrainLayer.URL = rasSet.URL; terrainLayer.Name = rasSet.ClsName; terrainLayer.ConnectData(); // 添加地形图层到场景中 scene.Append(terrainLayer); scene.ActiveLayer = terrainLayer; // 创建地形分析工具 TerrainAnalyzeTool terrainAnalyzeTool = new TerrainAnalyzeTool( this .sceneCtrl); // 创建地形分析信息 TerrainAnalyzeInfo terrainInfo = new TerrainAnalyzeInfo(); // 设置分析模式为可视域分析 terrainInfo.AnalyzeType = TerrainAnalyzeType.ViewShed_Analyze; ViewShedAnalyzeInfo viewInfo = new ViewShedAnalyzeInfo(); // 数据模式控制，交互拾取和用户输入两种。 0 ：交互拾取模式； 1: 用户输入模式 terrainInfo.DataType = 1; // 设置观察方式、观察点、分析区域 Dot3D startdot = new Dot3D(570651.44, 4749119.50, 261.61); Dot3D ObserveDot = new Dot3D(570651.44, 4749119.50, 261.61); Dot3D enddot = new Dot3D(575740.31, 4752836, 330.57); // 设置观察点 viewInfo.ObserveDot = ObserveDot; // 设置可视域分析区的起始点 viewInfo.StartDot = startdot; // 设置可视域分析区的结束点 viewInfo.EndDot = enddot; viewInfo.Alpha = 0.5; viewInfo.DataType = 1; viewInfo.ViewClr = 2; viewInfo.ShedClr = 5; viewInfo.Height = 261.61; // 设置地形分析信息 terrainAnalyzeTool.SetAnalyzeInfo(viewInfo); // 开始分析 terrainAnalyzeTool.Start(); terrainAnalyzeTool.UpdateData(); } else { MessageBox.Show( " 打开失败！ " ); } rasSet.Close(); |  |

#### AnalyzeType 属性示例

本示例为用户输入模式的可视域分析功能，成功运行该示例，需在 Form 窗体中添加场景显示控件 SceneControl 。

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Scene3D; using MapGIS.GeoDataBase.GeoRaster; // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建栅格数据集对象 RasterDataSet rasSet = new RasterDataSet(); // 打开栅格数据集 bool t = rasSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_ReadOnly); if (t) { // 创建地形图层对象 TerrainLayer terrainLayer = new TerrainLayer(); // 关联数据 terrainLayer.URL = rasSet.URL; terrainLayer.Name = rasSet.ClsName; terrainLayer.ConnectData(); // 添加地形图层到场景中 scene.Append(terrainLayer); scene.ActiveLayer = terrainLayer; // 创建地形分析工具 TerrainAnalyzeTool terrainAnalyzeTool = new TerrainAnalyzeTool( this .sceneCtrl); // 创建地形分析信息 TerrainAnalyzeInfo terrainInfo = new TerrainAnalyzeInfo(); // 设置分析模式为可视域分析 terrainInfo.AnalyzeType = TerrainAnalyzeType.ViewShed_Analyze; ViewShedAnalyzeInfo viewInfo = new ViewShedAnalyzeInfo(); // 数据模式控制，交互拾取和用户输入两种。 0 ：交互拾取模式； 1: 用户输入模式 terrainInfo.DataType = 1; // 设置观察方式、观察点、分析区域 Dot3D startdot = new Dot3D(570651.44, 4749119.50, 261.61); Dot3D ObserveDot = new Dot3D(570651.44, 4749119.50, 261.61); Dot3D enddot = new Dot3D(575740.31, 4752836, 330.57); // 设置观察点 viewInfo.ObserveDot = ObserveDot; // 设置可视域分析区的起始点 viewInfo.StartDot = startdot; // 设置可视域分析区的结束点 viewInfo.EndDot = enddot; viewInfo.Alpha = 0.5; viewInfo.DataType = 1; viewInfo.ViewClr = 2; viewInfo.ShedClr = 5; viewInfo.Height = 261.61; // 设置地形分析信息 terrainAnalyzeTool.SetAnalyzeInfo(viewInfo); // 开始分析 terrainAnalyzeTool.Start(); terrainAnalyzeTool.UpdateData(); } else { MessageBox.Show( " 打开失败！ " ); } rasSet.Close(); |  |

## EditInfoParam类

- Kind: `class`
- API name: `EditInfoParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-EditInfoParam%E7%B1%BB.htm
- Content checksum: `897cdcfb6f9dc7d485419cb4d2c36b33b72f2858b258e3003aefc2c9ff7f8770`

## EditInfoParam 类

编辑 工具 参数

构造函数： public EditInfoParam() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Pos | Dot3D | 可读写，位置点 |
| QuickSet | bool | 可读写，是否快速设置 |
| SelectRange | TurnType | 可读写，选择模型转动模式 |
| SelType | SelectType | 可读写，选择类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## EditToolInfo类

- Kind: `class`
- API name: `EditToolInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-EditToolInfo%E7%B1%BB.htm
- Content checksum: `3d5e69e222d7305231e4a8e8950c33e9904cd86361d288d41482a4d991d57faf`

## EditToolInfo 类

编辑工具信息

构造函数： public EditToolInfo() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CenterDot | Dot3D | 可读写， 中心点 |
| Dot | Dot3D | 可读写， 点坐标 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## FloodAnalyzeInfo类

- Kind: `class`
- API name: `FloodAnalyzeInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-FloodAnalyzeInfo%E7%B1%BB.htm
- Content checksum: `ce7063a6087bb8139cd6617a030153767ba3ae8b4a4697cf06f2218afe9789d5`

## FloodAnalyzeInfo 类

洪水淹没分析信息类

| 父类 | 描述 |
| --- | --- |
| TerrainAnalyzeInfo | 地形分析参数基类 |

构造函数： public FloodAnalyzeInfo() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Alpha | double | 可读写，透明度 (0-1.0 之间有效 ) |
| AnalyzeType | TerrainAnalyzeType | 可读写，类型 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| Connectivity | int | 可读写，连通性标识 |
| DataType | int | 可读写，数据模式控制，交互拾取和用户输入两种。 0 ：交互拾取模式； 1: 用户输入模式。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| DotsList | Dots3D | 可读写，点列表 动态可视域分析、地形剖切、距离量算、面积量算多边形方式时作为点列表。 点序列是否封闭以各个分析功能需要为准。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| EndDot | Dot3D | 可读写，终点 洪山淹没分析、坡度分析、坡向分析、填挖方分析、可视域分析时作为分析区域的终点 ; 面积量算时圆形方式下作为圆上一点 ; 两点通视性判断时作为终点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| FloodCol | int | 可读写，淹没区域颜色 示例：请参考 TerrainAnalyzeTool 类的 SetAnalyzeInfo 方法示例 |
| Height | double | 可读写，当前高程 示例：请参考 TerrainAnalyzeTool 类的 SetAnalyzeInfo 方法示例 |
| MaxHgh | double | 可读写，高程最大值 示例：请参考 TerrainAnalyzeTool 类的 SetAnalyzeInfo 方法示例 |
| MergeArea | double | 可读写，淹没面积 |
| MinHgh | double | 可读写，高程最小值 示例：请参考 TerrainAnalyzeTool 类的 SetAnalyzeInfo 方法示例 |
| NoMergeArea | double | 可读写，未淹没面积 |
| ObserveDot | Dot3D | 可读写，观察点 洪山淹没分析、可视域分析时作为观察点 ; 单点地形参数查询时作为单点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| RegZoom | double | 可读写，淹没区域扩大倍数 示例：请参考 TerrainAnalyzeTool 类的 SetAnalyzeInfo 方法示例 |
| ShowBillBoard | int | 可读写，显示标注标识 |
| StartDot | Dot3D | 可读写，起点 洪山淹没分析、坡度分析、坡向分析、填挖方分析、可视域分析时作为分析区域的起点 ; 面积量算时圆形方式下作为圆心点 ; 两点通视性判断时作为起点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| StartPos | int | 可读写，开始选择起点 示例：请参考 TerrainAnalyzeTool 类的 SetAnalyzeInfo 方法示例 |
| StartReg | int | 可读写，开始选择淹没区 |
| SurfaceArea | double | 可读写，总面积 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) | 无 |

## GenCacheParam类

- Kind: `class`
- API name: `GenCacheParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-GenCacheParam%E7%B1%BB.htm
- Content checksum: `472bb47a657b212b75b0c48ca472b33cdba113d8c7aada9e6f46f8dc957e9f9f`

## GenCacheParam 类

生成缓存参数信息记录

构造函数： public GenCacheParam() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CacheNode | CacheNodeType | 可读写，生成缓存 数据分块划分方式 |
| Center | Dot3D | 可读写，设置中心点 |
| FilterBuildingCfg | BuildingFilterCfg | 可读写，构建景观模型缓存时，进行进行分层过滤的参数配置 |
| IsCompress | bool | 可读写，是否对数据进行压缩 |
| ISKDTree | bool | 可读写，是否以 KDTree 方式分块 |
| IsRecalculateNormal | bool | 可读写，是否重算模型法向 |
| IsTextureAtlas | bool | 可读写，是否将纹理合并到一个纹理 |
| IsTranslucence | bool | 可读写，是否启用半透明设置 |
| IsUsingDraco | bool | 可读写，是否使用 draco 压缩 |
| JsonBuffer | string | 可读写，设置 Json 字符串 |
| LodCount | int | 可读写， LOD 级数 |
| Offset | Dot3D | 可读写，设置偏移位置 |
| ReduceGeo | bool | 可读写，是否化简几何 |
| ReduceTex | bool | 可读写，是否压缩纹理 |
| RegionMByte | float | 可读写，单个 Region 所占的存储空间 单位兆（ M ） |
| RegionType | int | 可读写， Region 类型 （ 0:static 4:Instance ） |
| StartLevel | int | 可读写，设置起始级别 |
| TreeDepth | int | 可读写，树的深度值，深度太大会减少数据的融合量，出现多的碎片文件，深度太小会导致文件太大不易于客户端下载，一般值在 3 4 5 6 7 8 |
| UniteFeatureNum | int | 可读写，要素合并量 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddLodParam( LODParam lodParam ) | int 返回当前 lod 级数 (0 表示第 0 级 ,1 表示第 1 级，以此类推 ) ，如果 lodParam 传入参数或对象为空则返回 -1 | 添加 Lod 参数表 | lodParam ： LOD 参数信息记录 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetLodParam( int index, ref LODParam param ) | bool 成功返回 true ，失败返回 false | 获取指定级别的 lod 参数 | index ： lod 级数 param ：【输出】对应 lod 级数的参数表 |
| GetLodParamSize() | int 成功返回参数列表的大小 | 获取参数列表的大小 | 无 |
| RemoveAllLodParam() | 无 | 移除所有 Lod 参数 | 无 |
| RemoveParam( int index ) | bool 成功返回 true ，失败返回 false | 删除指定级数的 lod 参数 | index ： lod 级数 |
| UpdateLodParam( int index, ref LODParam param ) | bool 成功返回 true ，失败返回 false | 更新指定级别的 lod 参数 | index ： lod 级数 param ：【输出】对应 lod 级数的参数表 |

## GenOSGBCacheParam类

- Kind: `class`
- API name: `GenOSGBCacheParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-GenOSGBCacheParam%E7%B1%BB.htm
- Content checksum: `df6a58949101d4fcdc66db314ef8b680d019ab67fd9560a14cb064c9756674a5`

## GenOSGBCacheParam 类

OSGB 数据生成缓存参数信息记录

构造函数： public GenOSGBCacheParam() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Center | Dot3D | 可读写， 设置中心点 |
| Coordinate | CoordinateSystem | 可读写，坐标系 |
| GridColumn | int | 可读写，网格行数，一般默认为 2 |
| GridRow | int | 可读写，网格列数，一般默认为 2 |
| IsConvrt2Region | bool | 可读写，是否生成 region 缓存 |
| IsGenTopLod | bool | 可读写，是否向上生成级别 |
| IsGeoReduce | bool | 可读写， 是否使用几何压缩 |
| IsMergeData | bool | 可读写，是否数据合并 |
| IsReduceLastLevel | bool | 可读写， 确保最后一级倾斜数据化简 |
| IsTextureReduce | bool | 可读写，是否使用纹理压缩 |
| IsUsingDraco | bool | 可读写，是否使用 draco 压缩 |
| Offset | Dot3D | 可读写，设置偏移位置 |
| Scale | Dot3D | 可读写， 缩放比 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddLodParam( LODParam lodParam ) | int 返回当前 lod 级数 (0 表示第 0 级 ,1 表示第 1 级，以此类推 ) ，如果 lodParam 传入参数或对象为空则返回 -1 | 添加 Lod 参数表 | lodParam ： Lod 参数表 |
| GetLodParam( int index, ref LODParam param ) | bool 成功返回 true ，失败返回 false | 获取指定级别的 lod 参数 | index: lod 级数 param: 【输出】对应 lod 级数的参数表 |
| GetLodParamSize() | int | 获取参数列表大小 | 无 |
| RemoveAllLodParam() | 无 | 移除所有 Lod 参数 | 无 |
| RemoveParam( int index ) | bool 成功返回 true ，失败返回 false | 删除指定级数的 lod 参数 | index: lod 级数 |
| UpdateLodParam( int index, ref LODParam param ) | bool 成功返回 true ，失败返回 false | 更新指定级别的 lod 参数 | index: lod 级数 param: 【输出】对应 lod 级数的参数表 |

## Graphics3D类

- Kind: `class`
- API name: `Graphics3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-Graphics3D%E7%B1%BB.htm
- Content checksum: `ce4a5e1cc220a880dd9ebd8bca9648323a097b0bad7fdcbae608cad51fe4eb9e`

## Graphics3D 类

图形绘制类，可在三维场景里绘制模型、注记等

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append( Guid symlibGUID, Symbol3D symbol, int index ) | uint 成功返回值大于 0 ，为该符号在图形层的索引值；失败返回 0 | 重载 . 显示符号库单个符号 | symlibGUID ：符号库 GUID symbol ：三维符号 index ：符号子项索引号 |
| Append( LabelSet labelset ) | uint 成功返回值大于 0 ，为该标注集合在图形层的索引号；失败返回 0 | 重载 . 在显示图层上面绘制三维标注集，用一个索引号管理该集合里面的所有标注 | labelset ：需要绘制的标注的集合 |
| Append( Label label ) | uint 成功返回值大于 0 ，为该标注的索引号；失败返回 0 | 重载 . 在显示图层上面绘制一个三维标注 | label ：需要绘制的三维标注 |
| Append( ModelSet modelset ) | uint 成功返回值大于 0 ，为该 modelset 的索引号；失败返回 0 | 重载 . 在图形层绘制一组具有相同特征的模型，用一个索引值管理全部模型 | modelset ：需要绘制的模型集合 |
| Append( IGeometry geom, int color ) | uint 成功返回值大于 0 ，为该几何的索引号；失败返回 0 | 重载 . 在图形层绘制简单三维几何体（点、线、三角形），此处的绘制除了内部实现机制不同，几何对象的图形参数都没有使用 | geom ：几何对象 color ：绘制颜色（ MapGis 颜色） |
| Append( Model model ) | uint 成功返回值大于 0 ，为该模型的索引值；失败返回 0 | 重载 . 在图形层绘制一个模型 | model ：需要绘制的模型指针 |
| Dispose() | 无 | 销毁对象 | 无 |
| FlashMdl( uint index, bool isShow ) | bool 成功返回 true ，失败返回 false | 根据索引值设置该值对应实体是否闪烁 | index ：需要进行设置的实体的索引值 isShow ： true 为 进行闪烁， flase 为停止闪烁 |
| GetIDList() | List<uint> 成功返回 ID 列表 | 获取图形层里面所有实体的 ID 列表 | 无 |
| HALFDispMdl( uint index, bool isShow ) | bool 成功返回 true ，失败返回 false | 根据索引值设置模型的暗亮显示，只对单个的模型有效，对于 modelset 只对里面第一个模型有效，对于注记无效 | index ：需要进行高亮显示的模型的索引值 isShow ： true 为暗亮显示， false 为停止暗亮显示 |
| HightDispMdl( uint index, bool isShow, string materialName ) | bool 成功返回 true ，失败返回 false | 根据索引值设置模型的高亮显示，只对单个的模型有效，对于 modelset 只对里面第一个模型有效，对于注记无效 | index ：需要进行高亮显示的模型的索引值 isShow ： true 为高亮显示， false 为停止高亮显示 materialName ：自定义的高亮显示材质名称，如果不需要进行自定义则传 null |
| Remove( uint entity ) | bool 成功返回 true ，失败返回 false | 根据索引值，在图形层删除绘制的模型或者注记等实体 | entity ：需要删除的实体的索引值 |
| RemoveAll() | bool 成功返回 true ，失败返回 false | 清空图形层的所有显示内容 | 无 |
| SetPosition( uint index, Dot3D position ) | bool 成功返回 true ，失败返回 false | 根据索引值设置该值对应实体的位置 | index ：需要进行设置的实体的索引值 position ：位置 |
| SetRotate( uint index, Dot3D axis, float angle ) | bool 成功返回 true ，失败返回 false | 根据索引值设置该值对应实体的旋转角度 | index ：需要进行设置的实体的索引值 axis ：实体旋转的轴向 angle ：旋转的角度 |
| SetScale( uint index, Dot3D scale3D ) | bool 成功返回 true ，失败返回 false | 根据索引值设置该值对应实体的缩放比 | index ：需要进行设置的实体的索引值 scale3D ：缩放的比例 |
| SetVisible( uint index, bool visible ) | bool 成功返回 true ，失败返回 false | 根据索引值设置该值对应的实体是否可见 | index ：需要进行设置的实体的索引值 visible ： true 为可见， flase 为不可见 |

## GrassEffectsManager类

- Kind: `class`
- API name: `GrassEffectsManager`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-GrassEffectsManager%E7%B1%BB.htm
- Content checksum: `b01412be5f8295f92e65d5b353de56900a073e0007dce4034ad1e349dd045b5c`

## GrassEffectsManager 类

动态草 效果

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CalcGrassArea( int x, int y ) | 无 | 根据传入的屏幕坐标和覆盖长度计算草的覆盖范围 | x: 屏幕坐标 X y: 屏幕坐标 Y |
| Clear() | 无 | 清除覆盖面节点 | 无 |
| CreateGrassEffect( string strName, Dot dot ) | bool 成功返回 true ，失败返回 false | 根据参数创建草元素 | strName: 名称 dot: 屏幕点坐标 |
| DestoryGrassEffect( string strName ) | 无 | 根据名称删除草图层 | strName: 名称 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetCenterPos( string strName, ref Dot3D pos ) | 无 | 获取中心点坐标 | strName: 名称 pos: 【输出】坐标 |
| GetDenisity( string strName ) | float 返回密度参数 | 根据名称获取草的密度 | strName: 名称 |
| GetGrassEffect( out List<string> nameList ) | bool 成功返回 true ，失败返回 false | 获取动态草元素名称合集 | nameList: 【输出】名称合集 |
| GetMatName( string strName ) | string 返回材质名称 | 根据草图层名称获取材质名称 | strName: 图层名称 |
| GetSize( string strName ) | int 返回覆盖长度参数 | 根据名称获取草的密度 | strName: 名称 |
| LoadFromGcx( string strPath ) | bool 成功返回 true ，失败返回 false | 从配置文件加载动态草元素效果 | strPath: 配置文件路径 |
| SaveToGcx( string strPath ) | bool 成功返回 true ，失败返回 false | 保存动态草效果到配置文件 | strPath: 配置文件路径 |
| SetDenisity( string strName, float fDenisity ) | 无 | 根据名称设置草的密度 | strName: 名称 fDenisity: 密度 |
| SetMatName( string strName, string strMatName ) | 无 | 根据草图层名称设置草的材质名称 | strName: 图层名称 strMatName: 材质名称 |
| SetSize( string strName, int nSize ) | 无 | 设置草的覆盖长度 | strName: 名称 nSize: 覆盖的长度 |
| SetVisible( string strName, bool bVisible ) | 无 | 根据名称设置草模型可见性 | strName: 名称 bVisible: 是否可见 |
| UpadataGrassEffect( string strName, float density, int nSize ) | 无 | 更新动态草效果 | strName: 名称 density: 密度因子 nSize: 范围大小 |

## GTDAtomOperData类

- Kind: `class`
- API name: `GTDAtomOperData`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-GTDAtomOperData%E7%B1%BB.htm
- Content checksum: `14df37a2b6cddcd93d8f01ecf46dd5f317fea834388490d7d2ef97b6c548e3d3`

## GTDAtomOperData 类

编辑操作的原子数据类

构造函数： public GTDAtomOperData() ；

构造函数： public GTDAtomOperData(Scene scene) ；

| 参数 | 描述 |
| --- | --- |
| scene | 三维场景 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DataType | int | 只写，数据类型（线 、面、体 ） |
| OperType | OperationType | 可读写，操作类型，增加、删除、修改、未知 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| SetDataType( long datatype ) | 无 | 设置数据类型，线、面、体 | dataType: 数据类型，线、面、体（ GeometryType ） |
| SetHistoryHandle( EditHistory History ) | 无 | 设置历史记录对象 | History: 历史记录对象 |
| SetOperCode( OperationType operType ) | 无 | 设置操作类型，添加、删除、修改 | operType: 增加、删除、修改的操作类型编码（ OperationType ） |
| SetOperData( Render3DNode SceneNode, bool bParse ) | long 成功返回1，失败返回0 | 重载 . 根据三维场景里面的节点处理数据 | SceneNode: 三维场景中当前改变的数据的节点 bParse: 是否解析，默认的解析 |
| SetOperData( SFeatureCls sfcls, long oid, bool bParse ) | long 成功返回1，失败返回0 | 重载 . 设置简单要素类进行处理 | sfcls: 处理的简单要素类 oid: 处理的 oid bParse: 是否解析，默认的解析 |

## History3DEventArgs类

- Kind: `class`
- API name: `History3DEventArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-History3DEventArgs%E7%B1%BB.htm
- Content checksum: `aa6c947d63c2f6d4cbe4bccaba7e584fe05314b5352a7fad747d0041e0a95417`

## History3DEventArgs 类

场景历史记录事件参数

构造函数： public History3DEventArgs(

G3DLayer layer,

long oid,

int operType,

int dataOper,

int datatype

) ；

| 参数 | 描述 |
| --- | --- |
| layer | 图层 |
| oid | 要素 OID |
| operType | 操作类型 |
| dataOper | 数据处理的操作类型 |
| datatype | 数据类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetDataOper() | int 成功返回数据处理的操作类型 | 获取数据处理的操作类型 | 无 |
| GetDataType() | int 成功返回数据类型 | 返回当前操作的数据类型 | 无 |
| GetLayer() | G3DLayer 成功返回图层对象 | 返回当前处理的图层 | 无 |
| GetOID() | long 成功返回要素 OID | 返回当前处理的要素 OID | 无 |
| GetOperType() | OperationType 成功返回操作类型 | 返回当前的操作类型 | 无 |

## HistoryOperat类

- Kind: `class`
- API name: `HistoryOperat`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-HistoryOperat%E7%B1%BB.htm
- Content checksum: `e7ed4bd569d6a0cfdf0cdf2e3d30685beb5ed3a9fdeecccf2b753f62c1375a68`

## HistoryOperat 类

场景历史操作类

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AppendOperData( AtomOperData data ) | int 成功返回大于等于 1 ，失败返回小于等于 0 | 添加操作数据（原子操作类） | data ：原子操作类对象 |
| AppendOperData( Scene scene, Render3DNode node, GeometryType datatype, OperationType opertype ) | int 成功返回大于等于 1 ，失败返回小于等于 0 | 添加操作数据（三维场景中的节点） | scene ：当前场景 node ：三维场景节点 datatype ：几何对象类型 opertype ：操作类型 |
| AppendOperData( SFeatureCls sfcls, int oid, OperationType opertype) | int 成功返回大于等于 1 ，失败返回小于等于 0 | 添加操作数据（简单要素类中的要素） | sfcls ：简单要素类 oid ：要素 OID opertype ：操作类型 |
| CanRedo() | bool | 可以重做 | 无 |
| CanUndo() | bool | 可以撤销 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| End() | 无 | 结束 | 无 |
| GetInstance( SceneControl control ) | HistoryOperate 成功返回三维历史操作类对象 | 获取历史操作类对象 | control ：当前三维场景控件 |
| ReDo() | 无 |  | 无 |
| RemoveAll() | 无 | 移除所有 | 无 |
| Start( string name ) | 无 | 开始 | name ：名称 |
| UnDo() | 无 | 撤销 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event Event3DHand AfterRedoUndoEvent3D | 恢复 撤销 后事件 | 无 |
| public event Event3DHand EndOneActionEvent3D | 一个动作结束事件 | 无 |
| public event Event3DHand EndRedoUndoEvent3D | 结束恢复撤销事件 | 无 |

## JumpedEventArgs类

- Kind: `class`
- API name: `JumpedEventArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-JumpedEventArgs%E7%B1%BB.htm
- Content checksum: `aa9b45b7608af89a624540729521d927451659e89f7474fe78461683b9f28998`

## JumpedEventArgs 类

场景跳转 事件 参数类

构造函数： public JumpedEventArgs(Rect rc) ；

| 参数 | 描述 |
| --- | --- |
| rc | 跳转范围 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| rc | Rect | 只读，跳转范围 |

## Label3DManager类

- Kind: `class`
- API name: `Label3DManager`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-Label3DManager%E7%B1%BB.htm
- Content checksum: `ddd4f676da014c4741d1eeb5a262717ae13c61a198b7d6b87f87646bac6708d5`

## Label3DManager 类

三维标注 管理 对象

构造函数： public Label3DManager() ；

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddBubble ( string text, Dot3D pos, string fontname, float fontsize, uint fontColor, bool bStandOut, float opacity, uint bgColor, uint bdColor, float width, float height, float scale, ElevationType elevationType, string extAtt ) | string 成功返回气泡名称 | 添加气泡标注 | text ：气泡内容 pos ：气泡位置 fontname ：字体名称 fontsize ：字体大小 fontColor ：字颜色号 bStandOut ：是否超出 opacity ：透明度 bgColor ：背景颜色号 bdColor ：边框颜色号 width ：气泡宽 height ：气泡高 scale ：缩放比例 elevationType ：显示类型 extAtt ：其他属性 |
| AddLabel( BaseLabelParam labelParam ) | string 成功返回标签名称 | 添加标签 | labelParam: 标签参数 |
| AddLabelIcon( string text, Dot3D pos, string fontname, float fontsize, uint fontcolor, bool bStandOut, string iconPath, float iconScale, double farDist, double nearDist, ElevationType elevationType, LabelOriginType labelType, string extAtt ) | string 成功返回名称 | 添加文本以及图标标注 | text ：文本内容 pos ：标注位置 fontname ：字体名称 fontsize ：字体大小 fontcolor ：字颜色号 bStandOut ：是否突出 iconPath ：图片路径 iconScale ：图片缩放比 farDist ：远切面 nearDist ：近切面 elevationType ：显示类型 labelType ：标注类型 extAtt ：其他属性 |
| AddLabelImage( Dot3D pos, string imgPath, float scale, double farDist, double nearDist, ElevationType elevationType, string extAtt ) | string 成功返回名称 | 添加图片标注 | pos ：位置 imgPath ：图片路径 scale ：缩放比 farDist ：远切面 nearDist ：近切面 elevationType ：显示类型 extAtt ：其他属性 |
| AddLabelText ( string text, Dot3D pos, string fontname, float fontsize, uint fontcolor, bool bStandOut, double farDist, double nearDist, ElevationType elevationType, string extAtt ) | string 成功返回名称 | 添加文本（过时请使用新方法 AddLabel ） | text ：文本内容 pos ：位置 fontname ：字体名称 fontsize ：字体大小 fontcolor ：子颜色号 uint colorRef = blue << 16 | green << 8 | red; bStandOut ：是否突出 farDist ：远切面 nearDist ：近切面 elevationType ：显示类型 extAtt ：其他属性 |
| AddToolTip ( Dot3D pos, uint bdColor, float width, float height, ElevationType elevationType, string extAtt ) | string 成功返回名称 | 添加 ToolTip 标注 | pos ：位置 bdColor ：背景颜色 颜色设置 //uint colorRef = al<< 24 |blue<< 16 | gree<< 8 |n red; width ：宽 height ：高 elevationType ：显示类型 extAtt ：其他属性 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetLabelNameList() | List<string> 返回标签列表 | 获取当前标签列表（名字） | 无 |
| GetLabelParam( string labelName ) | BaseLabelParam 返回标签参数 | 获取标签参数 | labelName: 标签名称 |
| GetLabelPos( string name, ref Dot3D pos ) | 无 | 获取注记的显示位置 | name ：注记的唯一标识名 pos ：【输出】获取出的注记的位置，没有获取成功返回 (0,0,0) |
| GetLabelType( string labelName ) | LabelType 返回标签类型 | 获取指定标签的标签类型 | labelName: 标签名 |
| Load( string xmlFile ) | 无 | 从 XML 文件导入标注 | xmlFile ： xml 文件路径 |
| Pick( int x, int y ) | string 成功返回标注名称 | 根据屏幕坐标点拾取注记 | x ： x 坐标 y ： y 坐标 |
| RemoveLabel( string name ) | 无 | 移除文本 / 图标标注 | name ：标注名称 |
| RemoveLabelAll () | 无 | 移除所有文本 / 图标标注 | 无 |
| Save( string xmlFile ) | 无 | 保存标注到 XML 文件 | xmlFile ： xml 文件路径 |
| SetActiveView( SceneControl control ) | 无 | 激活场景视图控件 示例：请参考 AddBubble 方法 | control ：场景视图控件 |
| setDepthCheckEnabled( bool bDepthCheck ) | 无 | 设置注记的深度检测（目前只有 AddLabelImage 可自定义） | bDepthCheck ：是否深度检测 |
| SetLabelVisible( string name, bool visible ) | 无 | 设置注记可见性 | name ：注记的唯一标识名 visible ： true 为可见， false 为不可见 |
| UpdateLabelImg( string name, string imgPath, Dot scale ) | 无 | 更新注记的显示图片，只针对带图片显示的注记有效 | name ：注记的唯一标识名 imgPath ：更新后的注记显示图片 scale ：比例 |
| UpdateLabelParam( String labelName, BaseLabelParam labelParam ) | bool 成功返回 true ，失败返回 false | 获取标签参数 | labelName: 标签名称 labelParam: 标签参数 |
| UpdateLabelPos( string name, Dot3D pos ) | 无 | 更新标注位置 | name ：标注名称 pos ：更新的位置 |
| UpdateLabelText( string name, string text, string fontname, float fontsize, uint fontCOlor ) | 无 | 更新标注文字 | name ：标注名称 text ：标注文字 fontname ：字体名称 fontsize ：字体大小 fontCOlor ：字体颜色 |

### 示例

#### AddBubble 方法示例

本示例为在场景中添加气泡标准，成功运行该示例需在 Form 中添加 SceneControl 控件。

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Scene3D; using MapGIS.GeoObjects.Geometry; Scene scene = new Scene(); // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建栅格数据集对象 RasterDataSet rasSet = new RasterDataSet(); // 打开栅格数据集 bool t = rasSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_ReadOnly); if (t) { // 创建地形图层对象 TerrainLayer terrainLayer = new TerrainLayer(); // 关联数据 terrainLayer.URL = rasSet.URL; terrainLayer.Name = rasSet.ClsName; terrainLayer.ConnectData(); terrainLayer.State = LayerState.Active; // 添加地形图层到场景中 scene.Append(terrainLayer); // 显示类型，默认设置为 相对于地表 ElevationType elevationType = ElevationType.Relative; // 通过场景获取标注的管理对象 Label3DManager iconLabel = this .sceneCtrl.GetLabelMgr(); // 添加标注的位置 Dot3D pos = new Dot3D(572237.75, 4751328.50, 484.18); // 添加气泡标注 ( 气泡里的文本，标注坐标，字体，字号，标注里文本的颜色，是否超出，透明度，背景颜色号，边框颜色号，气泡宽，气泡高，缩放比例，显示类型 ) string labelResultName = iconLabel.AddBubble( " 气泡标注的文本 " , pos, " 宋体 " , 20, 4278190080, true , 0, 4278255360, 4278190335, 50, 50, 1, elevationType, "" ); } rasSet.Close(); |  |

#### AddLabelText 方法示例

本示例为在场景中添加文本标注，成功运行本示例需在 Form 中添加 SceneControl 控件。

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoDataBase.GeoRaster; Scene scene = new Scene(); // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建栅格数据集对象 RasterDataSet rasSet = new RasterDataSet(); // 打开栅格数据集 bool t = rasSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_ReadOnly); if (t) { // 创建地形图层对象 TerrainLayer terrainLayer = new TerrainLayer(); // 关联数据 terrainLayer.URL = rasSet.URL; terrainLayer.Name = rasSet.ClsName; terrainLayer.ConnectData(); terrainLayer.State = LayerState.Active; // 添加地形图层到场景中 scene.Append(terrainLayer); // 显示类型，默认设置为 相对于地表 ElevationType elevationType = ElevationType.Relative; // 获取标注操作接口 Label3DManager textLabel = this .sceneCtrl.GetLabelMgr(); Dot3D pos = new Dot3D(572237.75, 4751328.50,484.18); // 添加文字标注 string labelResultName = textLabel.AddLabelText( " 文字标注 " , pos, " 宋体 " ,20, 4278255360, true , 900000000.0, 1.0, elevationType, "" ); } rasSet .Close (); |  |

#### AddToolTip 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoObjects.Geometry; Scene scene = new Scene(); // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建栅格数据集对象 RasterDataSet rasSet = new RasterDataSet(); // 打开栅格数据集 bool t = rasSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_ReadOnly); if (t) { // 创建地形图层对象 TerrainLayer terrainLayer = new TerrainLayer(); // 关联数据 terrainLayer.URL = rasSet.URL; terrainLayer.Name = rasSet.ClsName; terrainLayer.ConnectData(); terrainLayer.State = LayerState.Active; // 添加地形图层到场景中 scene.Append(terrainLayer); // 显示类型，默认设置为 相对于地表 ElevationType elevationType = ElevationType.Relative; // 通过场景获取标注的管理对象 Label3DManager toolTipLabel = this .sceneCtrl.GetLabelMgr(); // 添加标注的位置 Dot3D pos = new Dot3D(572237.75, 4751328.50, 484.18); // 添加标注（标注位置，颜色，标注宽，标注高，显示类型） string labelResultName = toolTipLabel.AddToolTip(pos, 4278190335, 50, 100, elevationType, "" ); } rasSet.Close(); |  |

#### RemoveLabelAll 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; Label3DManager toolTipLabel = this .sceneCtrl.GetLabelMgr(); toolTipLabel.RemoveLabelAll(); |  |

## LabelBubbleParam类

- Kind: `class`
- API name: `LabelBubbleParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-LabelBubbleParam%E7%B1%BB.htm
- Content checksum: `19acdb11ed93f677ce4830a755b92730f27170ae8ddcb8bf78f627d3d4964a33`

## LabelBubbleParam 类

LabelBubble 标签参数类

构造函数： public LabelBubbleParam();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| BdColor | uint | 边框颜色 |
| BgColor | uint | 背景色 |
| LabelElevationType | ElevationType | 显示类型 |
| Opacity | float | 透明度 |
| XScale | float | X 缩放比例 |
| YScale | float | Y 缩放比例 |

## LabelIconParam类

- Kind: `class`
- API name: `LabelIconParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-LabelIconParam%E7%B1%BB.htm
- Content checksum: `5897d2ebd264e4fd59b9f72cbdaea13bab5f781bccd77fae86bd5fea215bde8c`

## LabelIconParam 类

LabelIcon 标签参数类

构造函数： public LabelIconParam();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| IconPath | string | 图标路径 |
| IconXScale | float | 图标 X 缩放比例 |
| IconYScale | float | 图标 Y 缩放比例 |
| OriginType | LabelOriginType | 标注的相对原点位置 |

## LabelImgParam类

- Kind: `class`
- API name: `LabelImgParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-LabelImgParam%E7%B1%BB.htm
- Content checksum: `d7e917972ccd088f680d47ba33c192b4a61d0b58cbffb571d084e8d83e83d480`

## LabelImgParam 类

LabelImg 标签参数类

构造函数： public LabelImgParam();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| ImgPath | string | 图片路径 |
| LabelElevationType | ElevationType | 显示类型 |
| XScale | float | X 缩放比例 |
| YScale | float | Y 缩放比例 |

## LabelTextParam类

- Kind: `class`
- API name: `LabelTextParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-LabelTextParam%E7%B1%BB.htm
- Content checksum: `97d18ae6a0adcd2607d6964976daa7cee4f87cbd2f869faf4477ec39f7c18f0e`

## LabelTextParam 类

文本标签参数类

构造函数： public LabelTextParam();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| BdColor | uint | 边框颜色 |
| FontColor | uint | 字体颜色 |
| FontName | string | 字体名称 |
| FontSize | float | 字体大小 |
| IsStandOut | bool | 是否突出 |
| LabelElevationType | ElevationType | 显示类型 |
| Text | string | 字体内容 |

## LabelToolTipParam类

- Kind: `class`
- API name: `LabelToolTipParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-LabelToolTipParam%E7%B1%BB.htm
- Content checksum: `d021c8ed7657f80ec038da60af2e559c2b8d502e7204d03e9ceacafc961da0ac`

## LabelToolTipParam 类

LabelToolTip 标签参数类

构造函数： public LabelToolTipParam();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| BdColor | uint | 边框颜色 |
| Height | float | 高度 |
| LabelElevationType | ElevationType | 显示类型 |
| Width | float | 宽度 |

## LengthMeasureTool类

- Kind: `class`
- API name: `LengthMeasureTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-LengthMeasureTool%E7%B1%BB.htm
- Content checksum: `b8aac42019df77ba729a92170f7a5a07f4c87756c2e1ed2879b2b8c9d016f7c3`

## LengthMeasureTool 类

距离量测 工具

| 父类 | 描述 |
| --- | --- |
| BasTool | 三维工具基类 |

构造函数： public LengthMeasureTool(SceneControl control);

| 参数 | 描述 |
| --- | --- |
| control | 场景视图控件 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读，子类型 ( 从 MapGIS.Scene3D.BasTool 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放设置 ( 从 MapGIS.Scene3D.BasTool 继承 ) | bFree ：是否自动释放 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| GetMeasureInfo() | LinLengthInfo 成功返回线长度信息 对 象 | 获取距离 测量信息对象 | 无 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.Scene3D.BasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标弹起 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| SetMeasureType ( LengthMeasureType type, int color ) | 无 | 设置量测方式 | type ：距离量测类型距离量测方式 color ：交互显示的颜色，距离量测里面量测线的颜色。为 MAPGIS 颜色值距离量测交互里面量测线的颜色，为 MAPGIS 颜色值 |
| Start() | 无 | 重写 . 开始 示例：请参考 SetMeasureType 方法 | 无 |
| Stop() | 无 | 重写 . 停止 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Finish | 完成事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |

### 示例

#### SetMeasureType 方法示例

该示例为交互式地形表面距离量测功能，运行该示例，需在 Form 窗体中添加场景显示控件 SceneControl 。

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoDataBase.GeoRaster; using MapGIS.Scene3D; // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建栅格数据集对象 RasterDataSet rasSet = new RasterDataSet(); // 打开栅格数据集 bool t = rasSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_ReadOnly); if (t) { // 创建地形图层对象 TerrainLayer terrainLayer = new TerrainLayer(); // 关联数据 terrainLayer.URL = rasSet.URL; terrainLayer.Name = rasSet.ClsName; terrainLayer.ConnectData(); // 添加地形图层到场景中 scene.Append(terrainLayer); scene.ActiveLayer = terrainLayer; // 创建距离量测工具 LengthMeasureTool tool = new LengthMeasureTool( this .sceneCtrl); this .sceneCtrl.SetActiveTool(tool); // 量测方式为直接距离 tool.SetMeasureType(0, 6); tool.Start(); } else { MessageBox.Show( " 打开失败！ " ); } rasSet.Close(); |  |

## LightEditTool类

- Kind: `class`
- API name: `LightEditTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-LightEditTool%E7%B1%BB.htm
- Content checksum: `5ad1537ec82096965dca5959c706ddece1e27301a372ce5a76214b43fe2dbedf`

## LightEditTool 类

灯光编辑工具

| 父类 | 描述 |
| --- | --- |
| BasTool | 三维工具基类 |

构造函数： public LightEditTool(SceneControl control);

| 参数 | 描述 |
| --- | --- |
| control | 当前场景视图控件 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读，子类型 ( 从 MapGIS.Scene3D.BasTool 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AttachSeachlight() | 无 | 关联灯光 | 无 |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放设置 ( 从 MapGIS.Scene3D.BasTool 继承 ) | bFree ：是否自动释放 |
| CreatDirLight() | 无 | 创建方向光 | 无 |
| CreatPntLight() | 无 | 创建点光源 | 无 |
| CreatSeachlight() | 无 | 创建探照灯 | 无 |
| CreatSpotLight() | 无 | 创建聚光灯 | 无 |
| DeleteLight() | 无 | 删除光源 | 无 |
| DetachSeachlight( string str ) | 无 | 取消关联灯光 | str: 取消关联的灯光的名字 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| GetAllSeachLight( ref List<string> listname ) | 无 | 获得所有探照灯 | listname: 【输出】获取当前所有探照灯的名字 |
| GetLightInfo( out LightInfo info ) | 无 | 获取灯光参数 | info: 【输出】灯光信息 |
| GetSeachLightData( string strName, out SrchLightInfo info ) | 无 | 获取探照灯数据 | strName: 灯光的名字 info: 【输出】探照灯相对于主相机的信息（其中位置与方向皆为相对的） |
| LoadLight() | 无 | 加载灯光方案 | 无 |
| NoneSelect() | 无 | 清除焦点 | 无 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.Scene3D.BasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 重写 . 鼠标弹起 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| RestoreLight() | 无 | 重置灯光 | 无 |
| RotateLight() | 无 | 旋转光源 | 无 |
| SaveLight() | 无 | 保存灯光方案 | 无 |
| SetLightInfo( LightInfo info ) | 无 | 设置灯光参数 | info: 灯光信息 |
| SetSeachLightData( SrchLightInfo info ) | 无 | 设置探照灯数据 | info: 探照灯相对于主相机的信息（其中位置与方向皆为相对的） |
| Start() | 无 | 重写 . 开始灯光编辑 | 无 |
| Stop() | 无 | 重写 . 停止灯光编辑 | 无 |
| TranslateLight() | 无 | 移动光源 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Finish | 完成事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event SelectHandler Selected | 查询选择事件 | 无 |
| public event ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |

## LightInfo类

- Kind: `class`
- API name: `LightInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-LightInfo%E7%B1%BB.htm
- Content checksum: `10da479338f299839d26d52966dd563a9d93690d1368a62bfb1990ba4d3b80bf`

## LightInfo 类

灯光 信息

构造函数： public LightInfo() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Constant | double | 可读写，恒定因子 |
| Diffuse | uint | 可读写， 漫反射 |
| Dirction | Dot3D | 可读写， 方向 |
| Falloff | double | 可读写， 过度系数 |
| InnerAngle | double | 可读写，内圈张角 |
| IsActive | bool | 可读写，是否激活灯光 |
| Linear | double | 可读写，线性因子 |
| name | string | 可读写，名字 |
| OuterAngle | double | 可读写，外圈张角 |
| Position | Dot3D | 可读写，位置 |
| Quadric | double | 可读写，二次因子 |
| Range | double | 可读写，作用范围 |
| specularity | uint | 可读写，高光 |
| Type | LightType | 可读写，灯光类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## LinLengthInfo类

- Kind: `class`
- API name: `LinLengthInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-LinLengthInfo%E7%B1%BB.htm
- Content checksum: `5af8907bfad57aefe37dda8fafe2680fb5b80e10317fac0f0ee029af8e749d4d`

## LinLengthInfo 类

线长度 信息 （距离测量信息类）

构造函数： public LinLengthInfo() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DisList | List<double> | 可读写，两点间距离 |
| DotList | Dots3D | 可读写，点的集合 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## LODParam类

- Kind: `class`
- API name: `LODParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-LODParam%E7%B1%BB.htm
- Content checksum: `0aa95b722f218ccd3504df00fe88aee2b8fff9ee49ebf83074826667a2956cca`

## LODParam 类

LOD 参数信息记录

构造函数： public LODParam() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| GeoReduce | double | 可读写，当前级的数据在原始数据上的化简比，化简了原始数据的多少 |
| MinDistance | double | 可读写，显示当前级别时的最小视点距离，当视点距离小于这个值时会切换到比当前级大的一级 |
| TextureReduce | double | 当前级的纹理在原始纹理上的压缩比，压缩 100% 时，进行半透明处理 ( 没有纹理 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## ModelEditTool类

- Kind: `class`
- API name: `ModelEditTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-ModelEditTool%E7%B1%BB.htm
- Content checksum: `666f9f5a484b35ae58b174dc7034f575006e519548d51fa4ed9e76711d708586`

## ModelEditTool 类

模型编辑工具

| 父类 | 描述 |
| --- | --- |
| BasTool | 三维工具基类 |

构造函数： public ModelEditTool(SceneControl control);

| 参数 | 描述 |
| --- | --- |
| control | 场景视图控件 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读，子类型 ( 从 MapGIS.Scene3D.BasTool 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Apply() | 无 | 申请 | 无 |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放设置 ( 从 MapGIS.Scene3D.BasTool 继承 ) | bFree ：是否自动释放 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| GetMeasureInfo() | LinLengthInfo 成功返回线长度信息 对 象 | 获取距离 测量信息对象 | 无 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.Scene3D.BasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标弹起 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| Reset() | 无 | 重置 | 无 |
| SetModelEditInfo( AxisDirection moveType, AxisDirection rotType ) | 无 | 设置模型编辑参数 | moveType ：移动方向 rotType ：旋转方向 |
| Start() | 无 | 重写 . 开始 | 无 |
| Stop() | 无 | 重写 . 停止 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Finish | 完成事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |

## ModelInfo类

- Kind: `class`
- API name: `ModelInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-ModelInfo%E7%B1%BB.htm
- Content checksum: `9fc86c645798e83beada1be88850d8f034d13209bd9acb81479ac945f245691e`

## ModelInfo 类

模型 信息 类

构造函数： public ModelInfo( uint entityID, uint layIndex, uint modelID) ；

| 参数 | 描述 |
| --- | --- |
| entityID | 模型体 ID |
| layIndex | 图层索引号 |
| modelID | 模型 ID |

构造函数： public ModelInfo() ；

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| LayerIndex | int | 图层索引号 |
| ModelID | int | 模型 ID |
| SddEntity | int | 模型体 ID |

### 运算符

| 运算符 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| operator ==( ModelInfo geom ) | bool | 相等 | geom ：模型信息 |

## MoveEditTool类

- Kind: `class`
- API name: `MoveEditTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-MoveEditTool%E7%B1%BB.htm
- Content checksum: `012d1242986edd8f75f9cc5696f852b0889135b2e5a1367a67767f41cf4b8463`

## MoveEditTool 类

模型移动工具

| 父类 | 描述 |
| --- | --- |
| BasTool | 三维工具基类 |

构造函数： public MoveEditTool(SceneControl control);

| 参数 | 描述 |
| --- | --- |
| control | 当前场景视图控件 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读，子类型 ( 从 MapGIS.Scene3D.BasTool 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放设置 ( 从 MapGIS.Scene3D.BasTool 继承 ) | bFree ：是否自动释放 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| getEditInfo() | EditToolInfo 返回编辑工具信息 | 获取移动工具返回的信息 | 无 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.Scene3D.BasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 重写 . 键盘按下 | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 重写 . 鼠标按下 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 重写 . 鼠标弹起 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| SetEditParam( EditInfoParam infoParam ) | 无 | 编辑工具参数设置 | infoParam ：编辑工具参数信息 |
| setSelectType( SelectType type ) | 无 | 设置编辑工具选择模型的方式 | type: 选择模型的方式 ( 点选 or 框选 ) |
| Start() | 无 | 重写 . 启用模型移动工具 | 无 |
| Stop() | 无 | 重写 . 停止模型移动工具 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Finish | 完成事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event KeyQHandler KeyQ | 键盘 Q 事件 | 无 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event MoveEditHandler MoveEdited | 移动编辑完成事件 | 无 |
| public event PNTSelectHandler Selected | 点选择完成事件 | 无 |
| public event ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |

## OutPut类

- Kind: `class`
- API name: `OutPut`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-OutPut%E7%B1%BB.htm
- Content checksum: `eaf42307a2271ad1e524b2526d74ab8549dc801a063033444d7d618c0b814a5b`

## OutPut 类

视频 录制 工具，实现场景录制视频并导出，或者将场景内容导出为一张位图

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetViewHeight() | uint 成功返回大于 0 的视口高度值，无效返回 0 | 获取视口高度 | 无 |
| GetViewWidth() | uint 成功返回大于 0 的视口宽度值，无效返回 0 | 获取视口宽度 | 无 |
| OutImage( bool bView ) | int 返回值为 1- 成功； -1 获取设备失败； -2 创建文件失败； -3 内存不足 | 导出图像 | bView ：是否立即显示图像 |
| SetImageInfo( string path, uint width, uint height, short unit, short resoultionType, double dpi, bool isShowOverlay ) | bool 成功返回 true ，失败返回 false ( 设置的值不合理，要求在 1 到视口大小范围内 ) | 设置图像信息 | path ：图片的导出路径，需要加上扩展名 bmp width ：图像宽度 height ：图像高度 unit ：图像的单位 (PIXEL 0,INCH 1,CENT 2,MILL 3) resoultionType ： resoultionType 像素单位 ( 像素 / 英寸 0 、像素 / 厘米 1) dpi ：图像的像素 isShowOverlay ：是否显示 overlay |
| SetVideoInfo( string path, uint width, uint height, uint speed ) | bool 成功返回 true ，失败返回 false ( 设置的值不合理，要求在 1 到视口大小范围内 ) | 设置视频信息 | path ：视频保存路径，需要加上扩展名 avi width ：视频宽度 height ：视频高度 speed ：视频播放速率 |
| SetVideoInfo( string path, uint width, uint height, float speed, QualityType quality ) | bool 成功返回 true ，失败返回 false | 设置视频信息 | path: 视频保存路径，需要加上扩展名 avi 或者 mp4 width: 视频宽度 height: 视频高度 speed: 视频播放倍率 0-10 quality: 视频播放质量 , 高 =HighQuality ，中 =MiddleQuality ，低 =LowQuality |
| Start() | bool 成功返回 true ，失败返回 false | 开始 | 无 |
| Stop() | bool 成功返回 true ，失败返回 false | 停止 | 无 |

## Pick3DEventArgs类

- Kind: `class`
- API name: `Pick3DEventArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-Pick3DEventArgs%E7%B1%BB.htm
- Content checksum: `3f60839923ea8510f94994e42d20180b0be1ad8fb7afa1251537ceab98696750`

## Pick3DEventArgs 类

三维拾取工具事件参数类

构造函数： public Pick3DEventArgs( bool success, Point point, Result3DSet selset) ；

| 参数 | 描述 |
| --- | --- |
| success | 是否拾取成功 |
| point | 拾取点 |
| selset | 拾取到的结果集 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| IsSuccess | bool | 只读，是否拾取成功 |
| Point | Point | 只读，拾取点 |
| Sel3DSet | Result3DSet | 只读，拾取到的结果集 |

## PickTool类

- Kind: `class`
- API name: `PickTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-PickTool%E7%B1%BB.htm
- Content checksum: `3d5daf4c06308194fa27865d134d162302c7ca4e157360ed073f7a77984ec8d7`

## PickTool 类

模型拾取编辑工具

| 父类 | 描述 |
| --- | --- |
| BasTool | 三维工具基类 |

构造函数： public ModelEditTool(SceneControl control);

| 参数 | 描述 |
| --- | --- |
| control | 场景视图控件 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读，子类型 ( 从 MapGIS.Scene3D.BasTool 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放设置 ( 从 MapGIS.Scene3D.BasTool 继承 ) | bFree ：是否自动释放 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| GetPickTolerance() | uint 成功返回当前的拾取像素容差范围，以像素为单位 | 获取设置的像素容差半径 | 无 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.Scene3D.BasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 重写 . 鼠标按下 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 重写 . 鼠标弹起 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| SetPickTolerance( uint pixel ) | 无 | 设置拾取容差度 ( 拾取精度 ) ，只对点选拾取有效 | pixel ：需要设置的像素容差半径，以像素为单位 |
| Start() | 无 | 重写 . 开始 | 无 |
| StartPickUp( bool bSetMouseMovePickup ) | int 成功返回 1 ，失败返回 0 | 开始拉框拾取 | bSetMouseMovePickup ： true 为鼠标移动拾取； false 为拉框拾取 |
| Stop() | 无 | 重写 . 停止 | 无 |
| StopPickUp() | int 成功返回 1 ，失败返回 0 | 结束拉框拾取 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Finish | 完成事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event PickTool.PickHandler Picked | 拾取事件 | IsSuccess ：是否拾取成功 Point ：拾取点 Sel3DSet ：拾取到的结果集 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |

## PointQueryInfo类

- Kind: `class`
- API name: `PointQueryInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-PointQueryInfo%E7%B1%BB.htm
- Content checksum: `5fca62510721f7c6ed3c53e1156bb954860223b709d997ed46bd985f4ca88f8a`

## PointQueryInfo 类

点查询信息类

| 父类 | 描述 |
| --- | --- |
| TerrainAnalyzeInfo | 地形分析参数基类 |

构造函数： public PointQueryInfo() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnalyzeType | TerrainAnalyzeType | 可读写，类型 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| Aspect | double | 可读写，坡向 |
| DataType | int | 可读写，数据模式控制，交互拾取和用户输入两种。 0 ：交互拾取模式； 1: 用户输入模式。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| DotsList | Dots3D | 可读写，点列表 动态可视域分析、地形剖切、距离量算、面积量算多边形方式时作为点列表。 点序列是否封闭以各个分析功能需要为准。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| EndDot | Dot3D | 可读写，终点 洪山淹没分析、坡度分析、坡向分析、填挖方分析、可视域分析时作为分析区域的终点 ; 面积量算时圆形方式下作为圆上一点 ; 两点通视性判断时作为终点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| Height | double | 可读写，高程 |
| Lat | double | 可读写，纬度 |
| Lon | double | 可读写，经度 |
| ObserveDot | Dot3D | 可读写，观察点 洪山淹没分析、可视域分析时作为观察点 ; 单点地形参数查询时作为单点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| Slope | double | 可读写，坡度 |
| StartDot | Dot3D | 可读写，起点 洪山淹没分析、坡度分析、坡向分析、填挖方分析、可视域分析时作为分析区域的起点 ; 面积量算时圆形方式下作为圆心点 ; 两点通视性判断时作为起点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) | 无 |

## PolygonProjector类

- Kind: `class`
- API name: `PolygonProjector`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-PolygonProjector%E7%B1%BB.htm
- Content checksum: `3bd9cccf1b51fda77d20cfcbdb140a1496d0567b5916ccd6ed54bc131fed1529`

## PolygonProjector 类

区投影（用于单体化、地形开挖以及压平分析）

构造函数： public PolygonProjector(IntPtr handle,float sceneZmax);

| 参数 | 描述 |
| --- | --- |
| handle | 非托管对象指针 |
| sceneZmax | 场景 Z 的最大值 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Add( long nObjID, GeoPolygon polygon, RegInfo regInfo, int nType int nTransparent, int nSceneId, List<int> lstLayerIndex, float fSceneZval, float fBiasFilmHeightDiff, float fStartPointHeight ) | string 成功返回 单体化实例名称 | 重载 . 添加投影区域，分层单体化 | nObjID: 区要素 ID 此 ID 将作为分层单体化分析类对象的名字使用。手动在场景中绘制一个区域进行分析时，没有区要素，故没有 id ，此时传一个负值即可 polygon: 区 regInfo: 包含区对应的颜色号信息 nType: 1 利用区域投影做单体化 2 利用区域投影做地形镂空 nTransparent: 透明度 nSceneId: 场景 ID lstLayerIndex: 图层索引集合 fSceneZval: 预分层点高程 fBiasFilmHeightDiff: 层高 fStartPointHeight: 分层起点高程 |
| Add( long objID, GeoPolygon polygon, int type, int transparent, int sceneId, List<int> LayerIndex ) | string 成功返回单体化实例名称 | 重载 . 添加投影区域，单个要素进行分析时使用 | objID ：区要素 ID ，此 ID 将作为镂空分析类对象的名字使用。手动在场景中绘制一个区域进行分析时，没有区要素，故没有 id ，此时传一个负值即可 polygon ：区，需要将多个区的边界线取出来，放入这个参数里面，实现多区的投影 type ： 1 为利用区域投影做单体化， 2 为利用区域投影做地形镂空 transparent ：透明度，地形镂空（开挖时 transparent 传 0 ） sceneId ：场景 ID LayerIndex ：图层索引集合 |
| Add( RecordSet recordSet, int type, int transparent, int sceneId, List<int> LayerIndex ) | List<string> 成功返回名称集 | 重载 . 添加投影区域要素集合，添加多个要素进行分析时使用 | recordSet ：矢量区选择集 type ： 1 为利用区域投影做单体化， 2 为利用区域投影做地形镂空 transparent ：透明度，地形镂空（开挖时 transparent 传 0 ） sceneId ：场景 ID LayerIndex ：图层索引集合 |
| Add( SFeatureCls sFCls, QueryDef queryDef, int type, int transparent, int sceneId, List<int> LayerIndex, out Dictionary<int, GeoPolygon > dicOids ) | List<string> 成功返回名称集 | 重载 . 添加投影区域要素集合， | sFCls : 简单要素类 queryDef : 查询条件 type ： 1 为利用区域投影做单体化， 2 为利用区域投影做地形镂空 transparent: 透明度，地形镂空（开挖时 transparent 传 0 ） sceneId: 场景 ID LayerIndex: 图层索引集合 dicOids ：【输出】返回结果 |
| AddMulti( long objID, M GeoPolygon polygon, RegInfo regInfo, int type, int transparent, int sceneId, List<int> LayerIndex ) | string 成功返回 单体化实例名称 | 添加投影区域，单个要素进行分析时使用 | objID: 区要素 ID 此 ID 将作为镂空分析类对象的名字使用。手动在场景中绘制一个区域进行分析时，没有区要素，故没有 id ，此时传一个负值即可 polygon: 区 需要将多个区的边界线取出来，放入这个参数里面 实现多区的投影 type: 1 利用区域投影做单体化 2 利用区域投影做地形镂空 transparent: 透明度，地形镂空（开挖时 transparent 传 0 ） sceneId: 场景 ID LayerIndex: 图层索引集合 |
| AddPlanish( long objID, GeoPolygon polygon, float height ) | string 成功返回区域名称 | 添加压平分析区域 | objID ：区要素 ID ， 此 ID 将作为压平分析类对象的名字使用 polygon ：区要素 height ：需要压平至此高度 |
| AddVisibility( Dot3D dotSrc, Dot3D dotTar, ref ValueType isVisible ) | string 成功返回区域名称 | 添加可视域 | dotSrc ：源点 dotTar ：目标点 isVisible ：【输出】是否可见 |
| CreateSkyLine( Dot3D pos, double dAzimuthAngle, double dTiltAngle, float r, float g, float b, float a ) | string 成功返回实体名称 | 创建天际线 | pos ：天际线位置点 dAzimuthAngle ：方位角 dTiltAngle ：高度角 r ：红色分量 g ：蓝色分量 b ：蓝色分量 a ：透明度值 |
| CreateSkyLine() | string 成功返回实体名称 | 创建天际线 | 无 |
| Delete( string name ) | bool 成功返回 true ，失败返回 false | 重载 . 删除分析结果 | name ：名称 |
| Delete( RecordSet recordSet ) | bool 成功返回 true ，失败返回 false | 重载 . 删除投影区域集 在删除拉框选择出单体化时建议使用 | recordSet ：矢量选择集，该接口仅仅单体化使用 |
| DeleteAll() | bool 成功返回 true ，失败返回 false | 删除全部分析结果 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetBiasFlimInfos( SFeatureCls sFCls, QueryDef queryDef, out Dictionary<int, BiasFilmInfos > dicOids ) | 无 | 获取需要单体化的信息 | sFCls: 简单要素类 queryDef: 查询条件 dicOids: 【输出】返回结果 |
| GetCameraInfo( Dot3D pos, out double dAzimuthAngle, out double dTiltAngle ) | bool 成功返回 true ，失败返回 false | 获取相机信息 | pos ：位置点 dAzimuthAngle ：方位角 dTiltAngle ：高度角 |
| GetLastErrorCode() | long 返回 0 为无错误， -1 为当前系统的配置不支持脚本 (GPU 对脚本不支持，需升级显卡 ) | 获取添加分析的错误结果（ 10.3.1.5 新增） | 无 |

## PreesureGeometry类

- Kind: `class`
- API name: `PreesureGeometry`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-PreesureGeometry%E7%B1%BB.htm
- Content checksum: `781f695324815ad1a4ccb5f7526d291e83990d7d71efa39f82448d81903a26c5`

## PreesureGeometry 类

压力数据参数类

构造函数： public PreesureGeometry() ；

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| SetLine( GeoVarLine gvLine ) | 无 | 设置线的点集合 | gvLine ：线 |
| SetPoint( Dots3D points ) | 无 | 设置点 | points ：点集合 |

## PressureAnalyse类

- Kind: `class`
- API name: `PressureAnalyse`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-PressureAnalyse%E7%B1%BB.htm
- Content checksum: `7ea4d9939fbd04152dcd0f3716d328fa45dcecfb1f0b1cac55bb74161ce78e17`

## PressureAnalyse 类

压力 分析

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddPressureAnalyse( PreesureGeometry geoData, PressureValues pressureData ) | bool 成功返回 true ，失败返回 false | 添加一个分析单元 | geoData ：压力抽象成的几何表现 pressureData ：压力参数 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetCurrentFrameKey() | int 返回当前播放位置 | 获取当前播放位置 | 无 |
| GetMaxFrameKey() | int 返回最大的关键位置值，为 AddPressurePosition 提供参数 | 获取数据中最大关键位置 | 无 |
| PlayPressureAnalyse( bool bplay ) | bool 成功返回 true ，失败返回 false | 切换到是否跟随时间进行更新 | bplay ：是否自动播放 |
| RemoveAll() | 无 | 移除全部 | 无 |
| SetFrameKeySpan( float timeSpan ) | 无 | 设置没个关键压力点之间时间间隔 | timeSpan ：时间间隔 |
| SetPressureFrameKey( int pos ) | 无 | 设置到一个时刻，展现当前的压力现象 | pos ：查看的时刻，根据传入的压力量来决定 |

## PressureValues类

- Kind: `class`
- API name: `PressureValues`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-PressureValues%E7%B1%BB.htm
- Content checksum: `bf102cbf21334e38e696c993a69ef010b4010a611fa0022a5594e1f00872871c`

## PressureValues 类

压力 值参 数类

构造函数： public PressureValues() ；

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetAlarmPressure() | float 返回压力警告阀值 | 获取压力警告阀值 | 无 |
| GetLimitPressure() | float 返回限制级阀值 | 获取限制级阀值 | 无 |
| GetMaxPressure() | float 返回最大压力值 | 获取最大压力值 | 无 |
| GetMinPressure() | float 返回最小压力值 | 获取最小压力值 | 无 |
| GetPreesure( ref List<float> pressures ) | 无 | 获取压力值列表 | pressures ：【输出】压力值列表 |
| SetAlarmPressure( float param ) | 无 | 设置压力警告阀值 | param ：警告阀值 |
| SetLimitPressure( float param ) | 无 | 设置限制级阀值 | param ：限制级阀值 |
| SetPreesure( List<float> preesures ) | 无 | 设置线的点集合 | preesures ：压力值列表 |

## Render3DNode类

- Kind: `class`
- API name: `Render3DNode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-Render3DNode%E7%B1%BB.htm
- Content checksum: `be1933f19a1a56ae7d14a78cb43048a90fb83b64ad6f40de4175eaee43dcb70c`

## Render3DNode 类

三维场景节点

构造函数： public Render3DNode() ；

构造函数： public Render3DNode(IntPtr handle, bool bFree) ；

| 参数 | 描述 |
| --- | --- |
| handle | 非托管对象指针 |
| bFree | 是否自定义 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| DispSceneBox( bool bDisp ) | int 成功返回值大于 0 | 设置场景包围盒显示 | bDisp ： true 为显示场景包围盒， false 为停止显示包围盒 |
| FlashMdl( bool isShow ) | int 成功返回值大于 0 | 设置闪烁显示 | isShow ： true 为开始闪烁， false 为停止闪烁 |
| GetBoundingRadius() | float 成功返回包围盒半径 | 获取包围盒半径 | 无 |
| GetDispSceneBox() | bool 返回 true 为在显示包围盒，返回 false 为没有显示场景包围盒 | 获取是否显示了场景包围盒 | 无 |
| GetPosition() | Dot3D 成功返回获取出的节点位置 | 获取节点位置 | 无 |
| GetScale() | Dot3D 成功返回获取出的缩放比 | 获取缩放比 | 无 |
| GetTransparency() | short 成功返回获取出的透明度值 | 获取透明度 | 无 |
| GetVisible() | bool true 为可见， false 为不可见 | 获取是否可见 | 无 |
| HALFDispMdl( bool isShow ) | int 成功返回值大于 0 | 设置半透明显示 | isShow ： true 为开始半透明显示， false 为停止半透明显示 |
| HightDispMdl( bool isShow, string materialName ) | int 成功返回值大于 0 | 设置高亮显示 | isShow ： true 为开始高亮显示， false 为停止高亮显示 materialName ：高亮显示的材质名称 |
| HightDispMdlExt( bool isShow, uint color ) | int 成功返回值大于 0 | 自定义颜色，设置高亮显示 | isShow ： true 为开始高亮显示， false 为停止高亮显示 color ：颜色 ,32 位无符号数，从高位到低位每 8 位分别表示 ABGR |
| SetPosition( Dot3D position ) | int 成功返回值大于 0 | 设置节点位置 | position ：节点位置 |
| SetRotate( float angle, Dot3D axis ) | int 成功返回值大于 0 | 设置旋转 | angle ：旋转角度 axis ：旋转轴向 |
| SetScale( Dot3D scale3D ) | int 成功返回值大于 0 | 设置缩放比 | scale3D ：缩放比 |
| SetTransparency( short trans ) | int 成功返回值大于 0 | 设置透明度 | trans ：透明度值 |
| SetVisible( bool visible ) | bool 成功返回 true | 设置可见性 | visible ： true 表示可见 |

## Result3DItem类

- Kind: `class`
- API name: `Result3DItem`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-Result3DItem%E7%B1%BB.htm
- Content checksum: `3a56f36466e772a475d8bfacd945b570d9980712435bfeae8a54be2f1dd6c330`

## Result3DItem 类

三维结果集元素

构造函数： public Result3DItem() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| HasModel | bool | 只读，是否有模型 |
| Info | ModelInfo | 只读，模型信息 |
| LocalPos | Dot3D | 只读，原坐标点信息 |
| RenderNode | Render3DNode | 只读，三维场景节点 |
| WorldPos | Dot3D | 只读，地理坐标点信息 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## Result3DSet类

- Kind: `class`
- API name: `Result3DSet`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-Result3DSet%E7%B1%BB.htm
- Content checksum: `2b9c4328f970eed3e71aa9614658a685b90faf45357c9f6b7be435c243cf3a78`

## Result3DSet 类

三维 查询 结果集

构造函数： public Result3DSet() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Item (int index) | Result3DItem | 只读，指定结果项 |
| Num | int | 只读，数目 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## RotateEditTool类

- Kind: `class`
- API name: `RotateEditTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-RotateEditTool%E7%B1%BB.htm
- Content checksum: `7eb1ed6168c3fbfb4112326da11e2458d60b694f5ba1c34efe7e176a6457d259`

## RotateEditTool 类

模型旋转工具

| 父类 | 描述 |
| --- | --- |
| BasTool | 三维工具基类 |

构造函数： public RotateEditTool(SceneControl control);

| 参数 | 描述 |
| --- | --- |
| control | 当前场景视图控件 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读，子类型 ( 从 MapGIS.Scene3D.BasTool 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放设置 ( 从 MapGIS.Scene3D.BasTool 继承 ) | bFree ：是否自动释放 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| getEditInfo() | EditToolInfo 返回旋转工具信息 | 获取旋转工具返回的信息 | 无 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.Scene3D.BasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 重写 . 键盘按下 | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 重写 . 鼠标按下 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 重写 . 鼠标弹起 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| SetEditParam( EditInfoParam infoParam ) | 无 | 编辑工具参数设置 | infoParam ：编辑工具参数信息 |
| setSelectType( SelectType type ) | 无 | 设置编辑工具选择模型的方式 | type: 选择模型的方式 ( 点选 or 框选 ) |
| Start() | 无 | 重写 . 启用模型旋转工具 | 无 |
| Stop() | 无 | 重写 . 停止模型旋转工具 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Finish | 完成事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event KeyQHandler KeyQ | 键盘 Q 事件 | 无 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event RotateEditHandler RotateEdited | 旋转编辑完成事件 | 无 |
| public event PNTSelectHandler Selected | 点选查询完成事件 | 无 |
| public event ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |

## ScaleEditTool类

- Kind: `class`
- API name: `ScaleEditTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-ScaleEditTool%E7%B1%BB.htm
- Content checksum: `6e0a8206d5ac2e4a39fd423e7605e4c148905ac3573a347e009f4f1850ee68c9`

## ScaleEditTool 类

模型缩放工具

| 父类 | 描述 |
| --- | --- |
| BasTool | 三维工具基类 |

构造函数： public ScaleEditTool(SceneControl control);

| 参数 | 描述 |
| --- | --- |
| control | 当前场景视图控件 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读，子类型 ( 从 MapGIS.Scene3D.BasTool 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放设置 ( 从 MapGIS.Scene3D.BasTool 继承 ) | bFree ：是否自动释放 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| getEditInfo() | EditToolInfo 返回编辑工具信息 | 获取缩放工具返回的信息 | 无 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.Scene3D.BasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 重写 . 键盘按下 | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 重写 . 鼠标按下 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 重写 . 鼠标弹起 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| SetEditParam( EditInfoParam infoParam ) | 无 | 编辑工具参数设置 | infoParam ：编辑工具参数信息 |
| setSelectType( SelectType type ) | 无 | 设置编辑工具选择模型的方式 | type: 选择模型的方式 ( 点选 or 框选 ) |
| Start() | 无 | 重写 . 启用模型缩放工具 | 无 |
| Stop() | 无 | 重写 . 停止模型缩放工具 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Finish | 完成事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event KeyQHandler KeyQ | 键盘 Q 事件 | 无 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ScaleEditHandler ScaleEdited | 缩放编辑完成事件 | 无 |
| public event PNTSelectHandler Selected | 点选查询完成事件 | 无 |
| public event ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |

## SceneControl类

- Kind: `class`
- API name: `SceneControl`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-SceneControl%E7%B1%BB.htm
- Content checksum: `ec48f9388ee9711f4af5eb9dbc54f18c34c3b28e3e49b300a4936a5c40d85874`

## SceneControl 类

三维场景显示控件

构造函数： public SceneControl();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Cursor | Cursor | 可读写，重写 . 指针移过该控件时显示的光标 |
| EyesSpace | float | 可读写，立体显示视距 |
| FocalLength | float | 可读写，立体显示焦距 |
| Mode | SceneMode | 可读写，场景模式 |
| SceneView | IntPtr | 只读，场景视图 |
| Stereo | StereoMode | 可读写，立体显示模式 |
| ViewHandle | IntPtr | 只读，视图 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddWaterEffects( Dot3D pos, float width, float height ) | WaterEffects 返回水面效果对象 | 添加水面效果 | pos ：水面位置 width ：水面宽度 height ：水面高度 |
| Append( string path ) | uint 成功返回1，失败返回0 | 重载 . 添加显示对象，添加点云文件 | path ：点云文件路径 |
| Append( double elev, Rect range ) | uint 成功返回实体号 | 重载 . 添加显示对象，追加圈层 ( 基准平面 ) 或局部范围到三维场景视图 | elev ：级数 range ：范围 |
| Append ( Label label ) | uint 成功返回实体号 | 重载 . 添加显示对象，添加三维标注到三维场景视图 | label ：三维标注对象 |
| Append ( Model model ) | uint 成功返回实体号 | 重载 . 添加显示对象，添加三维几何到三维场景视图 | model ：三维几何对象 |
| Append( Guid symlibGUID, Symbol3D symbol, int index ) | uint 成功返回实体号 | 重载 . 添加显示对象，显示符号库单个符号 | symlibGUID ：符号库 GUID symbol ：三维符号 index ：符号子项索引号 |
| Append ( Scene scene ) | uint 成功返回实体号即场景的索引值，失败返回0 | 重载 . 添加显示对象，添加三维场景到三维场景视图，即向 SceneControl 控件里面添加场景 | scene ：场景对象需要向控件里面添加的场景 |
| Append( string meshFile, string materialScript ) | uint 成功返回实体号 | 重载 . 添加显示对象，添加图层到三维场景视图 | meshFile ： mesh 文件 materialScript ：材质脚本 |
| AppendAOverlay( string keyName, string filePath, int x, int y, float xScale, float yScale ) | 无 | 添加屏幕绘制对象 | keyName ：屏幕绘制对象标志关键字 filePath ：绘制图片文件路径 x ：添加到屏幕的 X 坐标位置 y ：添加到屏幕的 Y 坐标位置 xScale ： X 方向显示缩放比 yScale ： Y 方向显示缩放比 |
| AppendCovering( uint owner, Covering cov ) | uint 成功返回实体号 | 向一个表面追加一层皮肤 | owner ：宿主 cov ：叠加层对象 |
| AppendGMLByURL( string url, string dispName ) | string 成功返回图层名称 | 根据 url 添加 GML 图层显示 ( 点以注记显示 ) | url ： GML 数据 url 路径 dispName ：显示名称 |
| AppendGMLByXML( string xml, string dispName ) | string 成功返回图层名称 | 根据 xml 文本添加 GML 图层显示 ( 点以注记显示 ) | xml ： xml 文件 dispName ：显示名称 |
| AppendKMLByURL( string url, string dispName ) | string 成功返回图层名称 | 根据 url 添加 KML 图层显示 ( 点以注记显示 ) | url ： url 路径 dispName ：显示名称 |
| AppendKMLByXML( string xml, string dispName ) | string 成功返回图层名称 | 根据 xml 文本添加 KML 图层显示 ( 点以注记显示 ) | xml ： xml 文件 dispName ：显示名称 |
| static BuildM3DCacheIndex( Scene scene, int layerIndex, ref Dictionary<int,Dictionary<string,string>> infoSet ) | bool 成 功返回 true ，失败返回 false | 建立缓存索引，并返回建议参数列表 | scene: 场景 layerIndex: 图层索引号 infoSet: 建立的索引信息集合 |
| BuildM3DCacheIndex( Scene scene, int layerIndex, bool bThreeDime, ref Dictionary<int,Dictionary<string,string>> infoSet ) | bool 成 功返回 true ，失败返回 false | 建立缓存索引，并返回建议参数列表 | scene: 场景 layerIndex: 图层索引号 bThreeDime: 是否生成三维空间索引 infoSet: 建立的索引信息集合 |
| CalcLineLength( Dot3D begin, Dot3D end ) | double 成功返回线长度 | 计算线长度，平面模式为大地坐标系、球面模式为经纬度 | begin ：线起始坐标点 end ：线终点坐标 |
| CalcPolygonSurfaceArea( Dots3D pnts, ref double planeArea ) | double 成功返回多边形面积 | 计算球面 / 平面面积 , 平面模式为大地坐标系、球面模式为经纬度 | pnts ：多边形坐标序列 planeArea ：【输出】面积 |
| CalcSurfaceArea( double[] heightList, uint xPaneNum, uint yPaneNum, double minLon, double maxLon, double minLat, double maxLat, ref double planeArea ) | double 成功返回表面面积 | 计算表面面积 | heightList ：高程值序列 xPaneNum ：经度上的格点个数 yPaneNum ：纬度上的格点个数 minLon ：最小经度值 maxLon ：最大经度值 minLat ：最小纬度值 maxLat ：最大纬度值 planeArea ：【输出】投影面积 |
| CartesianToGeodetic( ref double x, ref double y, ref double z ) | 无 | 笛卡尔坐标到地理坐标转换 | x ：【输出】 X 坐标 y ：【输出】 Y 坐标 z ：【输出】 Z 坐标 |
| static ConvertOSGB2M3DCache( Scene scene, int index, string cachePath, GenOSGBCacheParam cacheParam ) | bool 成 功返回 true ，失败返回 false | 针对 OSGB 缓存图层生成对应的 m3d 缓存 | scene: 场景 index: 图层索引号 cacheParam: 缓存参数 |
| static ConvertOSGB2M3DCacheByMcx( string mcxPath, string m3dCachePath, GenOSGBCacheParam cacheParam ) | bool 成 功返回 true ，失败返回 false | 针对 OSGB 的 mcx 文件路径生成对应的 m3d 缓存 | scene: 场景 index: 图层索引号 cacheParam: 缓存参数 |
| CreateGraphics() | Graphics3D 成功返回显示图层 | 创建显示图层，可以在显示图层里面添加注记、模型等操作 | 无 |
| CreateSkyLine( Scene scene, string gdbUrl, out string clsUrl ) | bool 成 功返回 true ，失败返回 false | 创建天际线 | scene ：三维场景 gdbUrl ：数据库地址 clsUrl ：【输出】创建成功的要素类地址 |
| DeleteGraphics( Graphics3D graphics ) | bool 成 功返回 true ，失败返回 false | 在视图上面删除创建的显示图层 | graphics ：本视图创建的显示图层 |
| DeleteWaterEffects( WaterEffects waterEff ) | bool 成 功返回 true ，失败返回 false | 删除创建的水面效果 | waterEff ：需要删除的水面效果 |
| DrawScreenFrame( double left, double top, double right, double bottom ) | int 成功返回大于 0 ，失败返回小于等于 0 | 绘制屏幕边框 | left ：左侧 top ：顶部 right ：右侧 bottom ：底部 |
| DrawScreenRect( double left, double top, double right, double bottom, string imagepath ) | int 成功返回大于 0 ，失败返回小于等于 0 | 绘制屏幕贴图 | left ：左侧 top ：顶部 right ：右侧 bottom ：底部 imagepath ：图片路径 |
| EnableInputTool ( bool enable ) | 无 | 场景是否随鼠标移动而移动 | enable ： true 为是， false 为否 |
| ExecuteTool( string toolName, string funcName ) | 无 | 执行工具功能 | toolName ：工具名 funcName ：功能名 |
| ExitFullView() | 无 | 退出全景模式 | 无 |
| Gen3DDataCache( Scene scene, int index, LodType lodType, float lodPercent ) | bool 成 功返回 true ，失败返回 false | 针对分页显示图层生成对应的缓存 | scene ：场景 index ：图层序列号 lodType ：构建 LOD 的简化方式， 0 为只生成缓存 , 不创建 LOD ， 1 为顶点曲率减面， 2 为二次曲面减面 lodPercent ： LOD 简化百分比 |
| static Gen3DDataCache2( Scene scene, int index, GenCacheParam cacheParam ) | bool 成 功返回 true ，失败返回 false | 针对分页显示图层生成对应的缓存 | scene ：场景 index ：图层索引号 cacheParam ：缓存参数 |
| static Gen3DInstanceDataCache( Scene scene, int index, GenCacheParam cacheParam ) | bool 成 功返回 true ，失败返回 false | 针对分页显示图层生成对应的实例化缓存 | scene: 场景 index: 图层索引号 cacheParam: 缓存参数 |
| static GenM3DDataCache( Scene scene, int index, GenCacheParam cacheParam ) | bool 成 功返回 true ，失败返回 false | 针对分页显示图层生成对应的 m3d 缓存 | scene: 场景 index: 图层索引号 cacheParam: 缓存参数 |
| GeodeticToCartesian( ref double x, ref double y, ref double z ) | 无 | 地理坐标到笛卡尔坐标转换 | x ：【输出】 X 坐标 y ：【输出】 Y 坐标 z ：【输出】 Z 坐标 |
| GetActiveTool() | BasTool 返回工具对象 | 获取活动三维工具 | 无 |
| GetAnimationAnalyse() | AnimationAnalyse 返回动画分析类 | 获取动画分析 | 无 |
| GetAutoClip() | bool 是返回 true ，否返回 false | 获取是否设置了自动设置裁剪距离 | 无 |
| GetCamera( ref Camera camera ) | 无 | 获取场景相机属性 示例：参考 SetCamera 方法示例 | camera ：【输出】相机对象 |
| static GetCenterAndOffsetPoint( Scene scene, int layerIndex, string strPath, Dot3D center, Dot3D offset ) | bool 成 功返回 true ，失败返回 false | 获取偏移值和定位点 | scene: 场景 layerIndex: 图层索引号 strPath: 中心点记录的文件路径 |
| GetDisPlay3D() | Display3D 返回获取绘制依赖于地形的图形的操作接口Display3D对象 | 获取绘制依赖于地形的图形操作接口（创建绘制依赖与地形的图形） | 无 |
| GetDrawBoundLine() | DrawBoundLine 返回包围盒操作接口 | 获取包围盒操作接口 | 无 |
| GetEnableStereo() | bool 成 功返回 true ，失败返回 false | 获取立体显示模式 | 无 |
| GetEnvLight( ref EnvLight envlight ) | 无 | 获取场景环境光属性 示例：参考 SetEnvLight 方法示例 | envlight ：【输出】环境光对象 |
| GetFog( ref Fog fog ) | 无 | 获取场景雾属性 示例：参考 SetFog 方法示例 | fog ：【输出】雾对象 |
| getFPSState() | bool 是返回 true ，否返回 false | 获取当前是否显示帧率信息 | 无 |
| GetFsaa( ref Fsaa fsaa ) | 无 | 获取抗锯齿参数 | fsaa ：【输出】抗锯齿对象 |
| GetInertiaEnable() | bool 开启为true，关闭为false | 获取 freelook 模式下是否开启惯性 | 无 |
| GetInputMode() | InteractionType 返回交互模式 | 获取交互模式 | 无 |
| GetLabelMgr () | Label3DManager 返回标注操作接口 | 获取标注 | 无 |
| GetLight( ref Light light ) | 无 | 设置场景灯光属性 | light ：【输出】灯光对象 |
| GetLogVisible() | bool | 获取是否显示场景日志信息 | 无 |
| GetMouseOperationMode() | int 返回鼠标交互模式 | 获取鼠标交互模式 | 无 |
| GetMoveFoctor() | float 返回移动因子 | 获取移动速度（倍数） | 无 |
| GetOutPut() | OutPut 成功返回视频输出类 | 获取视频输出类 | 无 |
| GetRenderNode( Scene scene, uint layerIndex, uint geomID ) | Render3DNode 返回场景节点 | 获取场景节点 | scene ：场景对象 layerIndex ：图层索引号 geomID ：几何对象 ID |
| GetRotateFoctor() | float 返回旋转速度倍数 | 获取旋转速度 ( 倍数 ) | 无 |
| GetScene( uint sddIndex ) | Scene 返回场景对象 | 重载 . 获取场景 | sddIndex ： SDD 的序号 |
| GetScene( int index ) | Scene 返回场景对象 | 重载 . 获取场景 | index ：场景序号 |
| getSceneAdjustInfo( ref bool isUse, ref float hue, ref float saturation, ref float value, ref float contrast ) | int 成功返回大于 0 ，失败返回小于等于 0 | 获取当前场景颜色调整信息 | isUse: 【输出】是否使用 hue: 【输出】色调 saturation: 【输出】饱和度 value: 【输出】颜色值 contrast: 【输出】对比度 |
| GetSceneID( Scene scene ) | int 成功返回编号 | 获取三维场景在视图中的编号 | scene ： Scene 场景对象 |
| GetSceneNum() | int 成功返回场景个数 | 获取三维场景个数 | 无 |
| GetSeachLight( ref SeachLight light ) | 无 | 获取场景探照灯灯光属性 | light: 【输出】灯光对象 |
| GetSky ( ref Sky sky ) | 无 | 获得天空对象 | sky ：【输出】天空对象 |
| GetSphereToPlaneByHeight() | int 返回视点高度 | 获取从球面转换为平面的视点高度临界参数 | 无 |
| GetSphereToPlaneByScale() | int 返回比例尺 | 获取从球面转换为平面的比例尺临界参数 | 无 |
| getStatusBar() | bool 显示返回true，不显示返回false | 获取当前状态栏信息是否显示 | 无 |
| GetTerrainHeight( double x, double y ) | double 返回高程值 | 查询地形高程值 | x ： x 坐标 y ： y 坐标 |
| GetViewPos( ref double x, ref double y, ref double z, ref double heading, ref double tilt, ref double dist ) | 无 | 重载 . 取视图参数信息 | x ：【输出】 X 坐标 y ：【输出】 Y 坐标 z ：【输出】 Z 坐标 heading ：【输出】方位角 tilt ：【输出】高度角 dist ：【输出】距离交互中心距离 |
| GetViewPos( ref double x, ref double y, ref double dist, ref double heading, ref double tilt ) | 无 | 重载 . 取视图参数信息 | x ：【输出】 X 坐标 y ：【输出】 Y 坐标 dist ：【输出】视点距离 heading ：【输出】方位角 tilt ：【输出】高度角 |
| GetViewRect() | Rect 返回视图显示范围 | 获取视图显示范围 | 无 |
| GetWheelFoctor() | float 返回滚轮速度倍率 | 获取滚轮速度（倍数） | 无 |
| GetWorldPos( int x, int y ) | Dot3D 返回地理坐标点 | 获取地理坐标点信息 | x ： X 坐标 y ： Y 坐标 |
| IsUseSearchLight( bool isUse, uint diffuseColor, uint specColor ) | int 成功返回大于 0 ，失败返回小于等于 0 | 设置是否使用探照灯（相机照到哪里，哪里亮） | isUse ：是否使用 diffuseColor ：漫反射光因子 specColor ：镜面高光因子 |
| Jump( double x, double y, double z, double tarHead, double dist, double tarTilt ) | 无 | 设置视图参数信息 | x ： X 坐标 y ： Y 坐标 z ： Z 坐标 tarHead ：目标点的方位角 dist ：视点距离 tarTilt ：目标点的高度角 |
| Jump2( Scene scene, uint layerIndex, uint geomID ) | 无 | 跳转 | scene ：场景对象 layerIndex ：图层所引号 geomID ：对象 ID |
| static LoadCacheLayerParam( string strConfigPath, out LayerFormType nFormType, out Dictionary<string, CacheConfigParam > param ) | bool 成 功返回 true ，失败返回 false | 加载图层参数 | strConfigPath: 配置文件路径 nFormType: 图层类型 param: 图层参数表 |
| LpToWp( Dot3D dot, out int x, out int y ) | 无 | 地理坐标转屏幕坐标 | dot ：地理坐标 x ：【输出】屏幕坐标 X y ：【输出】屏幕坐标 Y |
| Refresh( Scene scene ) | bool 成 功返回 true ，失败返回 false | 重载 . 刷新，刷新场景 | scene ：需要刷新的场景对象 |
| Remove ( uint entity ) | bool 成 功返回 true ，失败返回 false | 删除一个实体，即根据场景 ID 移除对应场景 | entity ：实体号场景对应的唯一 ID |
| RemoveAll() | bool 成 功返回 true ，失败返回 false | 删除所有实体 | 无 |
| RemoveAOverlay( string keyName ) | 无 | 移除屏幕绘制对象 | keyName ：对象名称 |
| RemoveDots() | uint 成 功返回 1 ，失败返回 0 | 移除点云 | 无 |
| RemoveDrawSceen( int handle ) | bool 成 功返回 true ，失败返回 false | 移除屏幕绘制 | handle ：操作句柄 |
| RemoveKGMLByName( string name ) | 无 | 根据图层名称删除所有 KML/GML 显示内容 | name ：图层名 |
| Reset() | 无 | 复位 | 无 |
| static SaveCacheLayerParam( string strConfigPath, LayerFormType nFormType, Dictionary<string, CacheConfigParam > param ) | bool 成 功返回 true ，失败返回 false | 保存图层参数 | strConfigPath: 配置文件路径 nFormType: 图层类型 param: 图层参数表 |
| static SaveEnvParam() | 无 | 保存场景中相机、雾效、灯光等设置参数到配置文件中 | 无 |
| SectionCutEffect( Scene scene, int layerIndex, bool bOn, Dot3D dot1, Dot3D dot2, Dot3D dot3, Rect3D rect, int showSide ) | int 成功返回大于 0 ，失败返回小于等于 0 | 剖面剖切 | scene ：三维场景 layerIndex ：图层索引 bOn ：效果开关 dot1 ：平面点 1 dot2 ：平面点 2 dot3 ：平面点 3 rect ：剖切范围 showSide ：显示平面的左右边 |
| SetActiveTool( BasTool bastool ) | 无 | 设置活动三维工具 | bastool ：三维工具 |
| SetAutoClip( bool on ) | 无 | 是否进行自动设置裁剪距离 | on ：是否进行自动设置裁剪距离 |
| SetCamera ( Camera camera ) | 无 | 设置场景相机属性 | camera ：相机对象 |
| SetEnableStereo( bool enable ) | 无 | 设置立体显示模式 | enable ：立体显示模式 |
| SetEnvLight ( EnvLight envlight ) | 无 | 设置场景环境光属性 | envlight ：环境光对象 |
| SetFog( Fog fog ) | 无 | 设置场景雾属性 | fog ：雾对象 |
| setFPSState( bool on ) | 无 | 设置是否开启帧率信息显示 | on ：是否开启帧率信息显示 |
| SetFsaa( Fsaa fsaa ) | 无 | 设置抗锯齿参数 | fsaa ：抗锯齿对象 |
| SetFullView( double x, double y, double z, double dist, double heading, double tilt, double minHead, double maxHead, double minTilt, double maxTilt ) | 无 | 设置全景模式 | x ： X 坐标 y ： Y 坐标 z ： Z 坐标 dist ：视点距离 heading ：方位角 tilt ：高度角 minHead ：最小方位角 maxHead ：最大方位角 minTilt ：最小高度角 maxTilt ：最大高度角 |
| SetInertiaEnable( bool bEnable ) | int 成功返回1，失败返回0（view为空） | 设置 freelook 模式下是否开启惯性 | bEnable: true 为开启， false 为关闭 |
| SetInputMode( InteractionType interractType ) | 无 | 设置交互模式 | interractType ：交互模式类型 |
| SetLight( Light light ) | 无 | 设置场景灯光属性 | light ：灯光对象 |
| SetLogVisible( bool bLogVisible ) | 无 | 设置是否显示场景日志信息 | enable: 立体显示模式 |
| SetLookState( LookStateType type ) | 无 | 设置可视状态类型 | type ：可视状态类型 |
| SetMouseOperationMode( int operationMode ) | 无 | 设置鼠标交互模式（右键是否菜单） | operationMode ：鼠标交互模式 |
| SetMoveFoctor( float multiple ) | 无 | 设置移动速度（倍数） | multiple ：移动速度倍数 |
| SetRotateFoctor( float multiple ) | 无 | 设置旋转速度（倍数） | multiple ：旋转速度倍数 |
| setSceneAdjustInfo( bool isUse, float hue, float saturation, float value, float contrast ) | int 成功返回大于 0 ，失败返回小于等于 0 | 设置当前场景颜色调整信息 | isUse ：是否使用 hue ：色调 saturation ：饱和度 value ：颜色值 contrast ：对比度 |
| SetSeachLight( SeachLight light ) | 无 | 设置场景探照灯灯光属性 | light: 灯光对象 |
| SetSky ( Sky sky ) | 无 | 设置场景天空属性 | sky ：天空对象 |
| SetSphereToPlaneByHeight( int viewHeight ) | 无 | 设置从球面转换为平面的视点高度临界参数 | viewHeight: 视点高度 |
| SetSphereToPlaneByScale( int scale ) | 无 | 设置从球面转换为平面的比例尺临界参数 | scale: 比例尺 ( 如， 1 ： 2000 则传入 2000 即可 ) |
| setStatusBar( bool on ) | 无 | 是否显示状态栏 | on ：是否显示状态栏 |
| SetTerrainEndLoaded() | 无 | 结束地形加载 | 无 |
| SetViewPos( double x, double y, double z, double heading, double tilt, bool play, double dist ) | 无 | 重载 . 设置视图参数信息 | x ： X 坐标 y ： Y 坐标 z ： z 坐标 heading ：方位角 tilt ：高度角 play ：自动跳转 dist ：距离交互中心距离 |
| SetViewPos( double x, double y, double dist, double heading, double tilt, bool play ) | 无 | 重载 . 设置视图参数信息 | x ： X 坐标 y ： Y 坐标 dist ：视点距离 heading ：方位角 tilt ：高度角 play ：自动跳转 |
| SetViewRect ( Rect3D rc ) | 无 | 重载 . 设置视图显示范围 | rc ：三维范围 |
| SetViewRect ( Rect rc ) | 无 | 重载 . 设置视图显示范围 | rc ：二维范围 |
| SetWarpShadeEffectState( Scene scene, int layerIndex, bool bOn ) | int 成功返回1 失败返回0 | 设置卷帘效果开关 | scene ：指定场景 layerIndex ：图层索引 bOn ： false 为关闭， true 为打开 |
| SetWheelFoctor( float multiple ) | 无 | 设置滚轮速度（倍数） | multiple ：滚轮速度倍数 |
| ShowDebugGrid( bool bShow ) | 无 | 是否显示坐标轴 | bShow ：是否显示 |
| ShowGridNet( bool bShow ) | 无 | 是否显示坐标网格 | bShow ：是否显示 |
| ShowNavigateTool ( bool bShow ) | 无 | 是否显示导航工具栏 | bShow ：是否显示导航工具 , 是 / 否 ,true/false |
| ShowPlantUIState( bool bShow ) | 无 | 是否显示 UI 状态栏 | bShow ：是否显示 |
| StartCustomDisplay( Scene scene, Select3DSet set, CustomDisplayType type ) | bool 成 功返回 true ，失败返回 false | 重载 . 开始自定义显示操作 | scene ：场景 set ：查询结果集 type ：自定义显示类型 |
| StartCustomDisplay( Result3DSet set, CustomDisplayType type ) | bool 成 功返回 true ，失败返回 false | 重载 . 开始自定义显示操作 | set ：拾取结果集 type ：自定义显示类型 |
| StartCustomDisplay( Scene scene, uint layerIndex, uint[] geomIDs, CustomDisplayType type, int color ) | bool 成 功返回 true ，失败返回 false | 重载 . 开始自定义显示操作 | scene ：场景 layerIndex ：图层索引 geomIDs ：模型 ID type ：自定义显示类型 color ：颜色 |
| StartCustomDisplay( Scene scene, uint layerIndex, uint[] geomIDs, CustomDisplayType type ) | bool 成 功返回 true ，失败返回 false | 重载 . 开始自定义显示操作 | scene ：场景 layerIndex ：图层索引 geomIDs ：模型 ID type ：自定义显示类型 |
| StartTool( string toolName, string funcName ) | 无 | 启动三维交互工具 | toolName ：工具名称 funcName ：功能名称 |
| StopCustomDisplay() | bool 成 功返回 true ，失败返回 false | 重载 . 停止自定义显示操作 | 无 |
| StopCustomDisplay( Scene scene, uint layerIndex, uint[] geomIDs ) | bool 成 功返回 true ，失败返回 false | 重载 . 停止显示操作 | scene ：场景 layerIndex ：图层索引值 geomIDs ：模型 ID |
| StopTool() | 无 | 停止启动的三维交互工具 | 无 |
| UpdateScene ( Scene scene, uint layerIndex, PropertySet propSet ) | 无 | 重载 . 更新场景，根据图层索引号更新场景 | scene ：场景对象 layerIndex ：要更新的图层索引号 propSet ：属性更新 |
| UpdateScene( Scene scene, int layerIndex, uint modelID, ModelOperType type ) | bool 成 功返回 true ，失败返回 false | 重载 . 更新场景，场景图层中模型数据改变后调用 | scene ：场景对象 layerIndex ：图层序号 modelID ：模型 ID type ：模型操作类型 |
| UpdateScene ( Scene scene, short renderType, int layerIndex, LayerOperType type ) | bool 成 功返回 true ，失败返回 false | 重载 . 更新场景，场景中屏幕元素变化之后调用 | scene ：场景对象 renderType ：渲染类型 layerIndex ：特效索引 type ：图层操作类型 |
| UpdateScene( Scene scene, int layerIndex, LayerOperType type ) | bool 成 功返回 true ，失败返回 false | 重载 . 更新场景，场景中图层变化之后调用 | scene ：场景对象 layerIndex ：图层序号 type ：图层操作类型 |
| WarpShadeEffect( Scene scene, int layerIndex, float left, float top, float right, float bottom ) | int 成功返回1，失败返回0 | 设置卷帘效果 | scene ：指定场景 layerIndex ：图层索引 left ：左方裁剪掉的位置比例 0 - 100 top ：上方裁剪掉的位置比例 0 - 100 right ：右方裁剪掉的位置比例 0 - 100 bottom ：下方裁剪掉的位置比例 0 - 100 |
| WpToLp ( int x, int y ) | Dot3D 成功返回逻辑坐标的三维点 | 屏幕坐标转地理坐标 | x ：屏幕坐标 X y ：屏幕坐标 Y |
| WpToLpByPlane( Dot3D dot, int x, int y, ref Dot3D outPick ) | bool 计算成 功返回 true ，失败返回 false | 屏幕坐标转地理坐标 ( 通过射线和构建平面交点来获取 ) （ 10.3.1.7 ） 说明：当前鼠标点和场景没有交点时用此方法，即通过构建的虚拟平面和射线求交来获取 | dot: 传入的点 ( 用来构建平面 ) x: 屏幕坐标 X y: 屏幕坐标 Y outPick: 【输出】拾取的结果 |
| WpToLpPlus( int x, int y, ref Dot3D outPick ) | bool 计算成 功返回 true ，失败返回 false | 屏幕坐标转地理坐标 | x: 屏幕坐标 X y: 屏幕坐标 Y outPick: 【输出】拾取的结果 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public new event EventHandler Click | 点击事件 | 无 |
| public event EventHandler doubleClick | 双击事件 | 无 |
| public event EventHandler InitFinished | 场景初始化完成事件 | 无 |
| public event SceneControl.SceneJumpEventHandle Jumped | 场景跳转事件 | rc ：跳转范围 |
| public new event KeyEventHandler KeyDown | 用户按键时触发的事件 | Alt ：该值指示是否曾按下 Alt 键 Control ：该值指示是否曾按下 Ctrl 键 Handled ：事件句柄 KeyCode ：键盘代码 KeyData ：键数据 KeyValue ：键盘值 Modifiers ：修饰符标志，这些标志指示按下的 Ctrl 、 Shift 和 Alt 键的组合 Shift ：该值指示是否曾按下 Shift 键 SuppressKeyPress ：该值指示键事件是否应传递到基础控件 |
| public new event KeyEventHandler KeyUp | 按键弹起事件 | Alt ：该值指示是否曾按下 Alt 键 Control ：该值指示是否曾按下 Ctrl 键 Handled ：事件句柄 KeyCode ：键盘代码 KeyData ：键数据 KeyValue ：键盘值 Modifiers ：修饰符标志，这些标志指示按下的 Ctrl 、 Shift 和 Alt 键的组合 Shift ：该值指示是否曾按下 Shift 键 SuppressKeyPress ：该值指示键事件是否应传递到基础控件 |
| public new event EventHandler MouseCaptureChanged | 捕获鼠标输入属性 Capture 改变事件 | 无 |
| public new event EventHandler MouseClick | 鼠标点击事件 | 无 |
| public new event MouseEventHandler MouseDoubleClick | 鼠标双击事件 | Button ：曾按下的是哪个鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标双击事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public new event MouseEventHandler MouseDown | 鼠标左键按下时事件 | Button ：曾按下的是哪个鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标左键按下事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public new event MouseEventHandler MouseMove | 鼠标移动时触发事件 | Button ：触发的鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标移动事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public new event MouseEventHandler MouseUp | 鼠标松开事件 | Button ：触发的鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标松开事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public new event MouseEventHandler MouseWheel | 鼠标滚动事件 | Button ：触发的鼠标按钮 Clicks ：按下并释放鼠标按钮的次数 Delta ：鼠标轮已转动的制动器数的有符号计数乘以 WHEEL_DELTA 常数 Location ：产生鼠标滚动事件时的位置 X ：屏幕 X 坐标 Y ：屏幕 Y 坐标 |
| public event ProgressChangedHandle ProgressChanged | 进度条变化事件 | 无 |
| public new event EventHandler Scroll | 滚动时触发事件 | 无 |

### 示例

#### Append(Label) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; using MapGIS.GeoObjects; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; // 创建文本标注对象 TextAnno textan = new TextAnno(); // 设置文本标注控制点 textan.AnchorDot = new Dot(119.1, 19); // 设置文本内容 textan.Text = " 中地数码 " ; // 创建文本标注显示参数 TextAnnInfo annInfo = new TextAnnInfo(); // 字体是否加粗 annInfo.Bold= true ; // 字体颜色 annInfo.Color = System.Drawing.Color.Red.ToArgb(); // 文本高 annInfo.Height = 60; // 文本宽 annInfo.Width = 60; // 设置文本标注显示参数 textan.SetAnnInfo(annInfo); // 创建三维标注对象 MapGIS.Scene3D.Label label = new MapGIS.Scene3D.Label(); // 设置文本标注 label.AnnDat = textan; // 标注添加到三维场景视图，三维场景视图控件须先拖入到 form 窗体中 this .sceneControl1.Append(label); |  |

#### Append(Model) 方法示例

| C# |  |
| --- | --- |
| SceneControl sceneCtrl = new SceneControl(); Server svr = new Server(); IGeometry newGeometry = null ; // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开简单要素类 bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 建筑物 _result" ); if (rtn) { // 根据索引，获取模型要素信息 newGeometry = sfcls.GetGeometry(5); if (newGeometry != null ) { Model model = new Model(); // 根据新模型几何信息构造模型 model = model.FromGeometry(newGeometry); if (model != null ) { // 面图形参数对象 SurfaceInfo info = new SurfaceInfo(); // 设置面填充颜色 info.FillColor = 3; // 填充透明度 info.TransparentColor = 0; // 设置模型的面参数信息 model.SetSurfaceInfo(info); // 添加模型到三维场景视图 uint index = this .sceneCtrl.Append(model); // 更新场景视图 this .sceneCtrl.Refresh(); // 复位显示 this .sceneCtrl.Reset(); } } } |  |

#### Append(Scene) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; // 场景对象 private Scene s = null ; // 三维图层 private Vector3DLayer layer = null ; // 初始化矢量图层对象 layer = new Vector3DLayer(0); // 设置矢量图层数据 Url layer.URL = "gdbp://MapGisLocal/HNSFDLG01/ds/25w/sfcls/XZQ_XZ_25w_polygon" ; // 设置图层显示名称 layer.Name = "hnerweiLayer" ; // 设置图层状态 layer.State = LayerState.Visible; // 初始化场景对象 s = new Scene(); // 添加图层到场景对象中 s.Append(layer); // 场景对象添加到场景视图控件，场景视图控件须先拖入 form 窗体中 uint uid = this .sceneControl1.Append(s); |  |

#### EnableInputTool 方法示例

| C# |  |
| --- | --- |
| using MapGIS.SceneControll; private void 画矩形 _Click( object sender, EventArgs e) { // 控制场景不会随着鼠标移动而移动 this .sc.EnableInputTool( false ); // 三维绘图工具 DrawTool m_drawTool = null ; // 初始化工具 m_drawTool = new DrawTool( this .sc); // 设置绘图参数 // m_drawTool.SetDrawAgs(145, 123, 1.0f, 2f, LineSymbol.LINE_SYMBOL_SOLID); //LineStyle lineType m_drawTool.SetDrawAgs(145, 123, 1.0f, 2f, LineStyle.LINE_STYLE_SOLID); // 设置图形类型 m_drawTool.SetShapeType(DrawType.DRAW_TYPE_RECTANGLE); // 矩形 // 启动绘制 m_drawTool.Start(); // 激活该工具 this .sc.SetActiveTool(m_drawTool); } |  |

#### GetLabelMgr 方法示例

此处示例代码主要是介绍了获取标注管理类的实现 .

| C# |  |
| --- | --- |
| using MapGIS.SceneControll; void sceneControl_MouseDoubleClick( object sender, MouseEventArgs e) { Dot3D dot; // 三维点 Label3DManager l3dmrg; // 三维标注管理类 if (!isStart || e.Button == System.Windows.Forms.MouseButtons.Right) { isStart = true ; return ; } // 获取标注管理类 l3dmrg = this .sceneControl.GetLabelMgr(); // 获取三维点 dot = this .sceneControl.WpToLp(e.X, e.Y); // 关联 SceneControl 控件 l3dmrg.SetActiveView( this .sceneControl); // 添加气泡 string n = l3dmrg.AddBubble( " 中地数码 " , dot, " 宋体 " , 20, 6, true , 1, 100, 0, 50, 50, 1, ElevationType.Relative, "" ); } |  |

#### GetSky 方法示例

此处示例代码主要介绍关于天空对象的操作 .

| C# |  |
| --- | --- |
| using MapGIS.SceneControll; private void 天空设置 ToolStripMenuItem_Click( object sender, EventArgs e) { MessageBox.Show( " 天空设置 " ); Sky sk = new Sky(); // 获取场景视图中的天空对象，视图控件须先在 form 创建 sc.GetSky( ref sk); // 是否启用 1 ：启用， 0 ：不启用 sk.StartFlag = 1; // 设置材质名称 sk.MaterialName = "Examples/NoonSkyBox" ; // 天空高度 sk.Distance = 500000; // 设置天空 x 、 y 、 z 三方向的旋转角 Dot3D dot = new Dot3D(); dot.X = 90; dot.Y = 100; dot.Z = 90; sk.SetRotate(dot); // 设置天空对象 sc.SetSky(sk); } |  |

#### Remove 方法示例

| C# |  |
| --- | --- |
| // 模型几何对象 IGeometry geometry = null ; IGeometry newGeometry = null ; Server svr = new Server(); // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开简单要素类 sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 建筑物 _result" ); // 根据索引，获取模型要素信息 bool r = sfcls.Get(4, out geometry, out rcd, out geomInfo); // 通过复制设置新模型几何信息 newGeometry = geometry.Clone() as IGeometry3D; // 获取模型对应的实体号 Model model = new Model(); model = model.FromGeometry(newGeometry); uint u = sceneCtrl.Append(model); // 根据 ID, 删除旧的模型 bool r = sceneCtrl.Remove(u); if (r) MessageBox.Show( " 成功！ " ); else MessageBox.Show( " 失败！ " ); |  |

#### SetCamera 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; // 初始化相机对象 Camera ca = new Camera(); // 获取场景视图中的相机对象，视图控件须先在 form 创建 this .sceneControl1.GetCamera( ref ca); // 设置相机背景光 ca.SetBGLightColor(System.Drawing.Color.Green); // 填充模式 ca.DetailType = SceneDetailLevel.SDL_WIREFRAME; // 投影模式 ca.ProjectionType = ProjectionType.PT_PERSPECTIVE; // 近平面 ca.NearClip = 127560.2744140625; // 远平面 ca.FarClip = 250125472; // 设置方位角 ca.AzimuthAngle = 30; // 设置高度角 ca.TiltAngle = 10; // 获取控件中相机的位置 Dot3D d3 = ca.GetPosition(); // 重新设置相机的位置 x d3.X = 119; // 重新设置相机的位置 y d3.Y = 20; // 相机高度 d3.Z = 100000; // 设置相机位置 ca.SetPosition(d3); // 设置场景视图中的相机属性 this .sceneControl1.SetCamera(ca); |  |

#### SetEnvLight 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; // 初始化环境光对象 EnvLight en = new EnvLight(); // 获取场景视图中的环境光对象，视图控件须先在 form 创建 this .sceneControl1.GetEnvLight( ref en); // 获取环境光对象的颜色信息 System.Drawing.Color c = en.GetColor(); // 重设颜色 c = System.Drawing.Color.Red; en.SetColor(c); // 设置场景视图的环境光属性 this .sceneControl1.SetEnvLight(en); |  |

#### SetFog 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; // 初始化雾效对象 Fog fg = new Fog(); // 获取场景控件的雾效对象 this .sceneControl1.GetFog( ref fg); // 设置雾效浓度系数 fg.Density = 0.01; // 设置雾效开始 fg.Start = 0.01; // 设置雾效结束 fg.End = 1; // 设置雾效类型 fg.Mode = FogMode.FOG_EXP; // 设置雾效颜色 fg.SetColor(System.Drawing.Color.LightBlue); // 设置场景视图雾效，场景视图控件须先添加到 form 窗体 this .sceneControl1.SetFog(fg); |  |

#### SetSky 方法

此处示例代码主要介绍了 , 设置天空属性的操作 .

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; // 初始化天空对象 Sky sk = new Sky(); // 获取场景视图中的天空对象，视图控件须先在 form 创建 this .sceneControl1.GetSky( ref sk); // 是否启用 1 ：启用， 0 ：不启用 sk.StartFlag = 1; // 设置材质名称 sk.MaterialName = "Examples/NoonSkyBox" ; // 天空高度 sk.Distance = 500000; // 设置天空 x 、 y 、 z 三方向的旋转角度 Dot3D dot = new Dot3D(); dot.X = 90; dot.Y = 100; dot.Z = 90; sk.SetRotate(dot); // 设置天空对象 this .sceneControl1.SetSky(sk); |  |

#### SetViewRect(Rect3D) 方法示例

本示例为设置三维场景的当前显示范围，该范围为场景中图层的范围，成功运行本示例，需在 Form 中添加 SceneControl 控件。

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; Document doc = new Document(); // 打开地图文档（有场景的地图文档） doc.Open( @"D:\MapGIS 10\Sample\ 三维景观建模 .mapx" ); if (doc.GetScenes ().Count <= 0) { MessageBox.Show( " 无场景！ " ); return ; } Scene scene = doc.GetScenes().GetScene(0); if (scene.LayerCount <= 0) { MessageBox.Show( " 无图层！ " ); return ; } // 取场景里的图层 G3DLayer layer= scene.GetLayer(0); // 设为当前显示范围 this .sceneCtrl.SetViewRect(layer.GetExtent()); |  |

#### SetViewRect(Rect) 方法示例

此方法可以设置视图跳转图层的显示范围。

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; // 场景对象 Scene s = null ; // 三维图层 Vector3DLayer layer = null ; // 初始化矢量图层对象 layer = new Vector3DLayer(0); // 设置矢量图层数据 Url layer.URL = "gdbp://MapGisLocal/HNSFDLG01/ds/25w/sfcls/XZQ_XZ_25w_polygon" ; // 设置图层显示名称 layer.Name = "hnerweiLayer" ; // 设置图层状态 layer.State = LayerState.Visible; // 初始化场景对象 s = new Scene(); // 添加图层到场景对象中 s.Append(layer); // 场景对象添加到场景视图控件，场景视图控件须先拖入 form 窗体中 uint uid = this .sceneControl1.Append(s); // 获取图层范围 Rect3D rc = s.GetLayer(s.LayerCount - 1).GetExtent(); // 初始化当前显示范围参数 Rect rc1 = new Rect(rc.XMin, rc.YMin, rc.XMax, rc.YMax); // 设置视图场景控件的当前显示范围 this .sceneControl1.SetViewRect(rc1); |  |

#### ShowNavigateTool 方法示例

| C# |  |
| --- | --- |
| using MapGIS.SceneControll; private void 导航条 ToolStripMenuItem_Click( object sender, EventArgs e) { flag = !flag; sc.ShowNavigateTool(flag); // 导航条工具 } |  |

备注： flag 是是否显示导航条工具标记，为 true 时，显示导航条工具，否则不显示。

#### UpdateScene(Scene,UInt32,PropertySet) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; Server svr = new Server(); SceneControl sceneCtrl = new SceneControl(); // 设置场景显示模式为平面 sceneCtrl.Mode = SceneMode.LOCAL; // 构建场景对象 Scene scene = new Scene(); // 设置场景名称 scene.Name = " 新场景 1" ; sceneCtrl.Append(scene); // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开简单要素类 bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 模型 " ); if (rtn) { // 创建模型图层对象 ModelLayer modelLayer = new ModelLayer(); // 关联数据 modelLayer.AttachData(sfcls); Scene scene = this .sceneCtrl.GetScene(0); // 添加模型图层到场景中 scene.Append(modelLayer); // 更新场景视图 this .sceneCtrl.Refresh(); // 复位显示 this .sceneCtrl.Reset(); // 获取粒子元素，烟花特效 ParticleElement particleElement = ParticleElement.GetUserParticleFromTemplate(DefParticleType.FireWork); if (particleElement != null ) { // 取场景中点，在中点处添加特效 Rect3D rect3d = new Rect3D(); scene.GetExtent( ref rect3d); double x = (rect3d.XMax + rect3d.XMin) / 2; double y = (rect3d.YMax + rect3d.YMin) / 2; double z = (rect3d.ZMax + rect3d.ZMin) / 2; Dot3D dot3d = new Dot3D(x, y, z); // 特效位置设置 particleElement.Position = dot3d; // 获取一个粒子元素里面第 1 个粒子效果 ParticleEffect particleEffect = particleElement.GetParticleEffect(0); // 获取粒子发射器 Emitter emitter = particleEffect.GetEmitter(0); // 设置粒子发射器相对场景节点位置 Dot3D pos = new Dot3D(0, 0, 16); emitter.Offset = pos; // 每秒发射的粒子数 emitter.EmissionRate = 5000; // 粒子发射器的最大偏移角度 emitter.Angle = 180; // 添加到场景 scene.AddRenderElement(particleElement); // 获取离子特效个数 int num = scene.GetRenderElementNum(0); // 更新场景 , 场景中屏幕元素变化之后更新场景 sceneCtrl.UpdateScene(scene, 0, num - 1, LayerOperType.SetLayerAppend); } |  |

备注： 通过本方法，可以更新场景视图，该示例为在场景的中心添加烟花特效。

#### UpdateScene(Scene,Int16,Int32,LayerOperType) 方法示例

本示例为场景中同时添加降雨和降雪特效，成功运行本示例，需在 Form 窗体中加入场景显示控件。

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Scene3D; using MapGIS.GeoObjects.Geometry; SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开简单要素类 bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 模型 " ); if (rtn) { // 创建模型图层对象 ModelLayer modelLayer = new ModelLayer(); modelLayer.URL = sfcls.URL; // 关联数据 modelLayer.ConnectData(); // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 添加图层 scene.Append(modelLayer); // 更新场景视图 this .sceneCtrl.Refresh(); // 复位显示 this .sceneCtrl.Reset(); // 获取粒子元素，降雨特效 ParticleElement particleElement = ParticleElement.GetUserParticleFromTemplate(DefParticleType.Rain); ParticleElement particleElementSnow = ParticleElement.GetUserParticleFromTemplate(DefParticleType.Snow); if (particleElement != null ) { // 取场景中点，在中点处添加降雨特效 Rect3D rect3d = new Rect3D(); scene.GetExtent( ref rect3d); double x = (rect3d.XMax + rect3d.XMin) / 2; double y = (rect3d.YMax + rect3d.YMin) / 2; double z = (rect3d.ZMax + rect3d.ZMin) / 2; Dot3D dot3d = new Dot3D(x, y, z); // 获取场景范围的宽、高 double width = rect3d.XMax - rect3d.XMin; double height = rect3d.YMax - rect3d.YMin; // 设置特效位置 particleElement.Position = dot3d; particleElementSnow.Position = dot3d; // 获取一个粒子元素里面第 1 个粒子效果 ParticleEffect particleEffect = particleElement.GetParticleEffect(0); ParticleEffect particleEffectSnow = particleElementSnow.GetParticleEffect(0); // 获取粒子发射器 Emitter emitter = particleEffect.GetEmitter(0); Emitter emitterSnow = particleEffectSnow.GetEmitter(0); // 设置粒子发射器类型为盒状 BoxEmitter boxEmitter = emitter as BoxEmitter; BoxEmitter boxEmitterSnow = emitterSnow as BoxEmitter; // 设置粒子发射器参数，宽度、高度、深度 boxEmitter.SetBoxInfo(200, 100, 0); boxEmitterSnow.SetBoxInfo(200, 100, 0); // 设置粒子发射器相对场景节点位置 Dot3D pos = new Dot3D(0, 0, 16); emitter.Offset = pos; emitterSnow.Offset = pos; // 每秒发射的粒子数 emitter.EmissionRate = 1000; emitterSnow.EmissionRate = 1000; // 粒子发射器的最大偏移角度 emitter.Angle = 1; emitterSnow.Angle = 1; // 添加到场景 int rain = scene.AddRenderElement(particleElement); int snow = scene.AddRenderElement(particleElementSnow); int num = scene.GetRenderElementNum(0); // 更新场景 , 场景中屏幕元素变化之后更新场景 bool r = sceneCtrl.UpdateScene(scene, 0, num - 1, LayerOperType.SetLayerAppend); bool rr=sceneCtrl.UpdateScene(scene, 0, num - 2, LayerOperType.SetLayerAppend); if (r) { MessageBox.Show( " 添加成功！ " ); } } } sfcls.Close(); } |  |

#### WpToLp 方法示例

此处示例代码主要是介绍屏幕坐标转地理坐标 .

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.SceneControll; #region 鼠标双击事件添加气泡 void sceneControl_MouseDoubleClick( object sender, MouseEventArgs e) { Dot3D dot; // 三维点 Label3DManager l3dmrg; // 三维标注管理类 if (!isStart || e.Button == System.Windows.Forms.MouseButtons.Right) { isStart = true ; return ; } // 获取标注管理类 l3dmrg = this .sceneControl.GetLabelMgr(); // 获取三维点 dot = this .sceneControl.WpToLp(e.X, e.Y); // 关联 SceneControl 控件 l3dmrg.SetActiveView( this .sceneControl); // 添加气泡 string n = l3dmrg.AddBubble( " 中地数码 " , dot, " 宋体 " , 20, 6, true , 1, 100, 0, 50, 50, 1, ElevationType.Relative, "" ); } #endregion |  |

## SceneProjector类

- Kind: `class`
- API name: `SceneProjector`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-SceneProjector%E7%B1%BB.htm
- Content checksum: `eed225f98a5e792670df804b65b4e3381464786ef81395e9b1aaf2141b4dbdd4`

## SceneProjector 类

场景 投影

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| sceneProjectorHandle | IntPtr | 只读，场景投影对象句柄 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CreateProjTexture( uint colorValue, CameraParam camParam ) | bool 成 功返回 true ，失败返回 false | 重载 . 创建投影纹理 | colorValue ：颜色值 camParam ：相机参数 |
| CreateProjTexture( uint colorValue ) | bool 成 功返回 true ，失败返回 false | 重载 . 创建投影纹理 | colorValue ：颜色值 |
| CreateProjTexture( string filePath, ProjectorTexType dataType, CameraParam camParam ) | bool 成 功返回 true ，失败返回 false | 重载 . 创建投影纹理 | filePath ：文件路径 dataType ：纹理类型（视频 / 图片） camParam ：相机参数 |
| CreateProjTexture( string filePath, ProjectorTexType dataType ) | bool 成 功返回 true ，失败返回 false | 重载 . 创建投影纹理 | filePath ：文件路径 dataType ：纹理类型（视频 / 图片） |
| CreateProjTexture( byte[] picData, int height, int width ) | bool 成 功返回 true ，失败返回 false | 重载 . 投影纹理像素流 （ 10.3.3.10 新增） | picData: 像素流 height: 高 width: 宽 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetClipPlane() | float 成功返回投放距离 | 获取投放距离 | 无 |
| getName() | string 成功返回名称 | 获取名称 | 无 |
| GetPlayState() | bool 返回true(播放中) ， false(暂停) | 获取播放状态 | 无 |
| GetProjCameraInf( ref Dot3D camPos, ref float screenFov, ref float screenTilt, ref float dirHori, ref float dirVerti, ref string path ) | 无 | 获取参数 | camPos ：【输出】相机位置 screenFov ：【输出】视频垂直角度，俯仰角（单位度） screenTilt ：【输出】视频水平角度（单位度） dirHori ：【输出】水平角度（单位度） dirVerti ：【输出】竖直角度（单位度） path ：【输出】路径 |
| GetProjectColor() | uint 返回颜色，与传入的类型相同 | 获取投影的颜色 | 无 |
| GetProjectFilePath() | string 返回投影的文件路径 | 获取投影的文件路径 | 无 |
| GetProjectorTexType() | ProjectorTexType 返回场景投影的类型 | 获取场景投影的类型 | 无 |
| GetVideoCurrentPos() | int 返回视频当前播放帧数（位置） | 获取视频当前播放帧数 | 无 |
| GetVideoFrameNum() | int 返回视频总长度 | 获取视频总帧数（视频总长度） | 无 |
| GetVideoFrameTime() | float 返回每一帧显示时间 | 获取每一帧显示时间 | 无 |
| GetVisible() | bool 返回 true 为可见，返回 false 为不可见 | 获取视频是否可见 | 无 |
| IsDrawBound() | bool 返回 true 为绘制，返回 false 为不绘制 | 获取是否绘制边框 | 无 |
| MoveBottomEdge( float angle ) | 无 | 移动视频线框下边界 | angle ：下移角度 ( 张角 ) （单位度） |
| MoveLeftEdge( float angle ) | 无 | 移动视频线框左边界 | angle ：左移角度 ( 角 ) （单位度） |
| MoveRightEdge( float angle ) | 无 | 移动视频线框右边界 | angle ：右移角度 ( 张角 ) （单位度） |
| MoveTopEdge( float angle ) | 无 | 移动视频线框上边界 | angle ：上移角度 ( 角 ) （单位度） |
| PauseVideo() | 无 | 暂停视频 | 无 |
| PlayVideo() | 无 | 播放视频 | 无 |
| Reset() | 无 | 复位视频播放 | 无 |
| SetCamDirHori( float dirHori ) | 无 | 设置相机水平角 ( 方位角 ) | dirHori ：水平角度（方位角）（单位度） |
| SetCamDirVerti( float dirVerti ) | 无 | 设置相机垂直角（俯仰角） | dirVerti ：垂直角度（单位度） |
| SetCamPosition( Dot3D camPos ) | 无 | 设置相机位置 | camPos ：相机位置 |
| SetClipPlane( float clipLen ) | 无 | 设置投放距离（裁剪面） | clipLen ：投放距离 |
| SetDrawBound( bool isDraw ) | 无 | 设置是否绘制边框 | isDraw ：是否绘制 |
| SetLoopPlayVideo( bool isLoop ) | 无 | 设置视频是否循环播放 | isLoop ：是否循环播放 |
| setName( string name ) | 无 | 设置名称 | name ：名称 |
| SetScreenFov( float screenFov ) | 无 | 设置视频垂直视角 | screenFov ：垂直角度 ( 垂直张角 ) （单位度） |
| SetScreenTilt( float screenTilt ) | 无 | 设置视频水平视角 | screenTilt ：水平角度 ( 水平张角 ) （单位度） |
| SetUpdateNotifyCallBack( UpdateNotifyCallBack notifyFunction ) | bool 成功返回 true ，失败返回 false | 通知场景投放更新事件 | notifyFunction: 回调函数 |
| SetVideoPos( int framePos ) | 无 | 设置视频播放位置 | framePos ：帧位置 |
| SetVisible( bool bVisble ) | 无 | 设置视频是否可见 | bVisble ：是否可见 |
| UpdateProjTexture( byte[] picData, int height, int width ) | bool 成功返回 true ，失败返回 false | 更新投影纹理像素流 | picData: 像素流 height: 高 width: 宽 |
| UpdateProjTexture( string filePath, int height, int width ) | bool 成功返回 true ，失败返回 false | 更新投影纹理图像 | filePath: 图片地址 height: 高 width: 宽 |

## SceneProjManager类

- Kind: `class`
- API name: `SceneProjManager`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-SceneProjManager%E7%B1%BB.htm
- Content checksum: `e134e7977ea432bfd83414fd76fc57812437892c6ebda06f2ad3b7c2c3af319b`

## SceneProjManager 类

场景投影管理

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CreateSceneProj( string name ) | SceneProjector 成功返回场景投影对象 | 创建场景投影对象 | name ：场景投影对象名 |
| DeleteSceneProj( string name ) | bool 成 功返回 true ，失败返回 false | 删除场景投影对象 | name ：场景投影对象名 |
| Dispose() | bool 成 功返回 true ，失败返回 false | 销毁对象 | 无 |
| GetSceneProj( string name ) | SceneProjector 成功返回场景投影对象 | 根据名称获取场景投影对象 | name ：场景投影对象名称 |
| GetSceneProjNameList( ref List<string> nameList ) | bool 成 功返回 true ，失败返回 false | 获取场景投影对象列表名单 | nameList ：【输出】场景投影对象列表名单 |
| Load( string path ) | List<string> 成功返回加载的场景投影对象名单列表 | 加载保存的场景投影文档 | path ：文档路径 |
| Save( string path ) | bool 成 功返回 true ，失败返回 false | 保存场景对象到文档 | path ：保存路径 |

## ScreenDrawImageTool类

- Kind: `class`
- API name: `ScreenDrawImageTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-ScreenDrawImageTool%E7%B1%BB.htm
- Content checksum: `0d0a526ceb6277163f475efdd8b25c86217df55990d5cc2f152ad1885e593900`

## ScreenDrawImageTool 类

屏幕贴图工具

| 父类 | 描述 |
| --- | --- |
| BasTool | 三维工具基类 |

构造函数： public ScreenDrawImageTool(SceneControl control);

| 参数 | 描述 |
| --- | --- |
| control | 当前场景视图控件 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读，子类型 ( 从 MapGIS.Scene3D.BasTool 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddImage( string imagepath ) | int 返回当前添加对应的ID | 添加指定路径的图片，返回当前添加对应的 ID ，用于后面的删除、编辑等操作 | Imagepath ：图片路径 |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放处理 ( 从 MapGIS.Scene3D.BasTool 继承 ) | bFree ：是否自动释放 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| GetState( int handle ) | int 成功返回状态值 | 获取指定 id 的状态 | handle: id 值 , 返回值 0 为不可见， 1 为可见， 2 为编辑状态 |
| Load( string path, ref Dictionary<int,string> mapconfig ) | bool 成 功返回 true ，失败返回 false | 加载指定配置文件 xml 格式 | path: xml 路径 mapconfig: 返回的参数， id 对应路径名 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.Scene3D.BasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标弹起 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| RemoveImage( int handle ) | bool 成 功返回 true ，失败返回 false | 移除 指定 id 的 图片 | handle ： id 值 |
| Save( string path ) | bool 成 功返回 true ，失败返回 false | 保存到配置文件 xml 格式 | path: xml 路径 |
| SetVisible( int handle, bool bVisible ) | bool 成 功返回 true ，失败返回 false | 设置指定 ID 的图片是否可见 | handle ： id 值 bVisible ：是否可见 |
| Start() | 无 | 工具开启 | 无 |
| StartEditImage( int handle ) | bool 成 功返回 true ，失败返回 false | 开始编辑指定 ID 图片 | handle ： id 值 |
| Stop() | 无 | 工具结束 | 无 |
| StopEditImage() | bool 成 功返回 true ，失败返回 false | 停止编辑 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Finish | 完成事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |

## Select3DEventArgs类

- Kind: `class`
- API name: `Select3DEventArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-Select3DEventArgs%E7%B1%BB.htm
- Content checksum: `64fa3f446e3e628e9e52a6d8a302a46bf5e1c826bb29ebd5fd71cb340b826523`

## Select3DEventArgs 类

三维 查询 事件参数类

构造函数： public Select3DEventArgs( bool success, Select3DSet selset);

| 参数 | 描述 |
| --- | --- |
| success | 是否成功 |
| selset | 查询到的结果集 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| IsSuccess | bool | 只读，是否成功 |
| SelSet | Select3DSet | 只读，三维查询结果集 |

## SelectTool类

- Kind: `class`
- API name: `SelectTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-SelectTool%E7%B1%BB.htm
- Content checksum: `2a016d00a17965cb74f99fea4814de6ba1fe211f31115c59f3cdcaee8bd6facc`

## SelectTool 类

三维选择工具

构造函数： public SelectTool( SceneControl control, SelectOption opt);

| 参数 | 描述 |
| --- | --- |
| control | 三维场景控件 |
| opt | 查询参数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标按下 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标弹起 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| SetSelectTolerance( uint pixel ) | 无 | 设置拾取容差度 ( 拾取精度 ) | pixel ：需要设置的像素容差半径，以像素为单位 |
| Start() | 无 | 重写 . 开始 | 无 |
| Stop() | 无 | 重写 . 停止 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event SelectTool.SelectHandler Selected | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | IsSuccess: 是否成功 SelSet: 三维选择结果 |

## ShadowRateAnalyseToolFactory类

- Kind: `class`
- API name: `ShadowRateAnalyseToolFactory`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-ShadowRateAnalyseToolFactory%E7%B1%BB.htm
- Content checksum: `d07d91308c1221c1e572ea40e5dc7dc8548f2473b244021b540aeea55eb7c215`

## ShadowRateAnalyseToolFactory 类

阴影率分析 工具 工厂

构造函数： public ShadowRateAnalyseToolFactory(SceneControl control);

| 参数 | 描述 |
| --- | --- |
| control | 当前场景视图控件 |

构造函数： public ShadowRateAnalyseToolFactory( SceneControl control , string name);

| 参数 | 描述 |
| --- | --- |
| control | 当前场景视图控件 |
| name | 初始化工具名 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ToolNum | int | 只读，阴影率分析工具数量 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CreateShadowRateAnalyseInstance() | string 返回工具名称 | 创建阴影率分析工具 | 无 |
| DeleteShadowRateAnalyseInstance( string toolName ) | 无 | 删除阴影率分析工具 | toolName: 工具名称 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetShadowRate( string toolName, int nMouseX, int nMouseY, out double dShadowRate, out Dot3D dot3D ) | bool 成 功返回 true ，失败返回 false | 获取阴影率 | toolName: 工具名称 nMouseX: 屏幕鼠标 X 位置 nMouseY: 屏幕鼠标 Y 位置 dShadowRate: 【输出】该位置阴影率 dot3D: 【输出】该位置对应的三维点坐标 |
| GetToolInfo( string toolName ) | SunLightInfo 成功返回光照信息 | 获取阴影率分析工具光照信息 | toolName: 工具名称 |
| SetToolDots( string toolName, Dots3D dots3D ) | 无 | 设置阴影率分析工具分析范围 | toolName: 工具名称 dots3D: 工具分析范围 ( 暂支持矩形 ) |
| SetToolInfo( string toolName, SunLightInfo info ) | 无 | 设置阴影率分析工具光照信息 | toolName: 工具名称 info: 工具光照信息 |
| SetToolParam( string toolName, SunLightInfo info, Dots3D dots3D ) | 无 | 设置阴影率分析工具各项参数 | toolName: 工具名称 info: 工具光照信息 dots3D: 工具分析范围 ( 暂支持矩形 ) |
| StartTool( string toolName ) | 无 | 开始阴影率分析工具 | toolName: 工具名称 |
| StopTool( string toolName ) | 无 | 停止阴影率分析工具 | toolName: 工具名称 |

## ShadowRateAnalyseTool类

- Kind: `class`
- API name: `ShadowRateAnalyseTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-ShadowRateAnalyseTool%E7%B1%BB.htm
- Content checksum: `dc1fdf0831eea71f92a1743ded1f800522cfb8d042abd53f55ea50dd2c31a946`

## ShadowRateAnalyseTool 类

阴影率分析工具

| 父类 | 描述 |
| --- | --- |
| BasTool | 三维工具基类 |

构造函数： public ShadowRateAnalyseTool(SceneControl control);

| 参数 | 描述 |
| --- | --- |
| control | 当前场景视图控件 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读，子类型 ( 从 MapGIS.Scene3D.BasTool 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放处理 ( 从 MapGIS.Scene3D.BasTool 继承 ) | bFree ：是否自动释放 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| GetInfo() | SunLightInfo 成功返回光照信息 | 获取阴影率分析工具光照信息 | 无 |
| GetShadowRate( int nMouseX, int nMouseY, out double dShadowRate, out Dot3D dot3D ) | bool 成 功返回 true ，失败返回 false | 获取阴影率 | nMouseX ：屏幕鼠标 X 位置 nMouseY ：屏幕鼠标 Y 位置 dShadowRate ：【输出】输出该位置阴影率 dot3D ：【输出】输出该位置对应的三维点坐标 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.Scene3D.BasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标弹起 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| SetInfo( SunLightInfo info ) | 无 | 设置日照分析参数 | info ：日照分析信息 |
| Start() | 无 | 开启阴影率分析工具 | 无 |
| Stop() | 无 | 停止阴影率分析工具 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Finish | 完成事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |

## SrchLightInfo类

- Kind: `class`
- API name: `SrchLightInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-SrchLightInfo%E7%B1%BB.htm
- Content checksum: `ed03e9bc903d0cbc779d104d8d6a26f85df48f957db34eb9a74bade6cc71976b`

## SrchLightInfo 类

探照灯信息类

构造函数： public SrchLightInfo() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Dirction | Dot3D | 可读写，方向 |
| name | string | 可读写，名称 |
| Position | Dot3D | 可读写，位置 |
| Type | LightType | 可读写，光照类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SunLightInfo类

- Kind: `class`
- API name: `SunLightInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-SunLightInfo%E7%B1%BB.htm
- Content checksum: `3d94253b605203b483033a24a95c49763394b4bc4426064d0c50e9230009d4ef`

## SunLightInfo 类

日照分析信息类

构造函数： public SunLightInfo() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| IsPlaneMode | bool | 可读写，是否使用平面模式 |
| IsUseAmbient | bool | 可读写，是否使用环境光 |
| LocalLat | double | 可读写，纬度 |
| LocalLon | double | 可读写，经度 |
| MaxHeight | double | 可读写，最大高度 |
| MinHeight | double | 可读写，最小高度 |
| nColorsNum | List<int> | 可读写， 阴影率颜色号 |
| SampDistance | double | 可读写，采样距离 |
| SampFrequency | int | 可读写，采样频率 |
| StartSysTime | ValueType | 可读写，开始时间 |
| StopSysTime | ValueType | 可读写，结束时间 |
| SysTime | ValueType | 可读写，时间 |
| TimeZone | int | 可读写，时区 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SunLightTool类

- Kind: `class`
- API name: `SunLightTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-SunLightTool%E7%B1%BB.htm
- Content checksum: `4f7ebf91c14903f8d51d60aa7cee2599b23ce71ea147070f3e3c3232e07cb311`

## SunLightTool 类

日照 分析 工具

| 父类 | 描述 |
| --- | --- |
| BasTool | 三维工具基类 |

构造函数： public SunLightTool(SceneControl control);

| 参数 | 描述 |
| --- | --- |
| control | 场景视图控件 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读，子类型 ( 从 MapGIS.Scene3D.BasTool 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放处理 ( 从 MapGIS.Scene3D.BasTool 继承 ) | bFree ：是否自动释放 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.Scene3D.BasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标弹起 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| SetInfo ( SunLightInfo info ) | 无 | 设置日照分析参数 | info ：日照分析信息 |
| Start() | 无 | 重写 . 开始 | 无 |
| Stop() | 无 | 重写 . 停止 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Finish | 完成事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |

### 示例

#### SetInfo 方法示例

运行本示例，需在 Form 窗体里添加场景显示控件 SceneControl 。

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Scene3D; // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建简单要素类对象 SFeatureCls sfcls = new SFeatureCls(); // 打开简单要素类（模型） bool t = sfcls.Open( @"gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 模型 " ); if (t) { ModelLayer modelLayer = new ModelLayer(); // 关联数据 modelLayer.URL = sfcls.URL; modelLayer.Name = sfcls.ClsName; modelLayer.ConnectData(); // 添加模型图层到场景中 scene.Append(modelLayer); scene.ActiveLayer = modelLayer; // 创建日照分析工具 SunLightTool tool = new SunLightTool( this .sceneCtrl); // 创建日照分析信息 SunLightInfo info = new SunLightInfo(); // 设置日照分析高度角 info.AltitudeAngle = 30; // 设置日照分析方位角 info.AzimuthAngle = 30; // 设置日照分析模式为平面模式 info.IsPlaneMode = true ; // 设是是否使光环境用 info.IsUseAmbient = true ; // 设置日照分析信息 tool.SetInfo(info); // 开始分析 tool.Start(); } else { MessageBox.Show( " 打开失败！ " ); } sfcls.Close(); |  |

## SurfaceAreaInfo类

- Kind: `class`
- API name: `SurfaceAreaInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-SurfaceAreaInfo%E7%B1%BB.htm
- Content checksum: `40e56f936fcb9386d74220ed6152c7f6b04b9425a9bf74fc5a698ec71566f458`

## SurfaceAreaInfo 类

地表面积信息类

构造函数： public SurfaceAreaInfo() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Area | double | 只读，表面积 |
| PrjArea | double | 只读，投影面积 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## TerrainAnalyzeArgs类

- Kind: `class`
- API name: `TerrainAnalyzeArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-TerrainAnalyzeArgs%E7%B1%BB.htm
- Content checksum: `f06ab98731a274b2f463117a92db80466a56b8d738f9f54f3a10086bdc781336`

## TerrainAnalyzeArgs 类

地形分析事件参数类

构造函数： public TerrainAnalyzeArgs(TerrainAnalyzeInfo analyzeInfo);

| 参数 | 描述 |
| --- | --- |
| analyzeInfo | 地形分析参数信息 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnalyzeInfo | TerrainAnalyzeInfo | 只读，地形分析参数信息 |

## TerrainAnalyzeInfo类

- Kind: `class`
- API name: `TerrainAnalyzeInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-TerrainAnalyzeInfo%E7%B1%BB.htm
- Content checksum: `f4869afdb52e5927bf20fdf2c9f85d6ad53145eefb9d63edd4c6405f402492c6`

## TerrainAnalyzeInfo 类

地形分析 参数 基类，以前只有数据类型一个变量，数据全部在派生类中。为了支持没有界面没有交互的情况下， 地形分析的参数全部由用户输入，所以增加了一些变量。 原有的带界面的地形分析插件不修改该类中除了类型外的其他变量即可正常使用。 坡度分析、坡向分析传参数时直接使用基类即可。

构造函数： public TerrainAnalyzeInfo() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnalyzeType | TerrainAnalyzeType | 可读写，类型 |
| DataType | int | 可读写，数据模式控制，交互拾取和用户输入两种。 0 ：交互拾取模式； 1: 用户输入模式。 |
| DotsList | Dots3D | 可读写，点列表 动态可视域分析、地形剖切、距离量算、面积量算多边形方式时作为点列表。 点序列是否封闭以各个分析功能需要为准。 |
| EndDot | Dots3D | 可读写，终点 洪山淹没分析、坡度分析、坡向分析、填挖方分析、可视域分析时作为分析区域的终点 ; 面积量算时圆形方式下作为圆上一点 ; 两点通视性判断时作为终点。 |
| ObserveDot | Dots3D | 可读写，观察点 洪山淹没分析、可视域分析时作为观察点 ; 单点地形参数查询时作为单点。 |
| StartDot | Dots3D | 可读写，起点 洪山淹没分析、坡度分析、坡向分析、填挖方分析、可视域分析时作为分析区域的起点 ; 面积量算时圆形方式下作为圆心点 ; 两点通视性判断时作为起点。 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

### 示例

#### AnalyzeType 属性示例

本示例为用户输入模式的可视域分析功能，成功运行该示例，需在 Form 窗体中添加场景显示控件 SceneControl 。

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Scene3D; using MapGIS.GeoDataBase.GeoRaster; // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建栅格数据集对象 RasterDataSet rasSet = new RasterDataSet(); // 打开栅格数据集 bool t = rasSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_ReadOnly); if (t) { // 创建地形图层对象 TerrainLayer terrainLayer = new TerrainLayer(); // 关联数据 terrainLayer.URL = rasSet.URL; terrainLayer.Name = rasSet.ClsName; terrainLayer.ConnectData(); // 添加地形图层到场景中 scene.Append(terrainLayer); scene.ActiveLayer = terrainLayer; // 创建地形分析工具 TerrainAnalyzeTool terrainAnalyzeTool = new TerrainAnalyzeTool( this .sceneCtrl); // 创建地形分析信息 TerrainAnalyzeInfo terrainInfo = new TerrainAnalyzeInfo(); // 设置分析模式为可视域分析 terrainInfo.AnalyzeType = TerrainAnalyzeType.ViewShed_Analyze; ViewShedAnalyzeInfo viewInfo = new ViewShedAnalyzeInfo(); // 数据模式控制，交互拾取和用户输入两种。 0 ：交互拾取模式； 1: 用户输入模式 terrainInfo.DataType = 1; // 设置观察方式、观察点、分析区域 Dot3D startdot = new Dot3D(570651.44, 4749119.50, 261.61); Dot3D ObserveDot = new Dot3D(570651.44, 4749119.50, 261.61); Dot3D enddot = new Dot3D(575740.31, 4752836, 330.57); // 设置观察点 viewInfo.ObserveDot = ObserveDot; // 设置可视域分析区的起始点 viewInfo.StartDot = startdot; // 设置可视域分析区的结束点 viewInfo.EndDot = enddot; viewInfo.Alpha = 0.5; viewInfo.DataType = 1; viewInfo.ViewClr = 2; viewInfo.ShedClr = 5; viewInfo.Height = 261.61; // 设置地形分析信息 terrainAnalyzeTool.SetAnalyzeInfo(viewInfo); // 开始分析 terrainAnalyzeTool.Start(); terrainAnalyzeTool.UpdateData(); } else { MessageBox.Show( " 打开失败！ " ); } rasSet.Close(); |  |

## TerrainAnalyzeTool类

- Kind: `class`
- API name: `TerrainAnalyzeTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-TerrainAnalyzeTool%E7%B1%BB.htm
- Content checksum: `914a84d9da2c82983e9ee455a0d5d7267e3ce36b2bce3519f9b3b3f6b492837a`

## TerrainAnalyzeTool 类

地形分析 工具

| 父类 | 描述 |
| --- | --- |
| BasTool | 三维工具基类 |

构造函数： public TerrainAnalyzeTool(SceneControl control);

| 参数 | 描述 |
| --- | --- |
| control | 场景视图控件 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读，子类型 ( 从 MapGIS.Scene3D.BasTool 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放处理 ( 从 MapGIS.Scene3D.BasTool 继承 ) | bFree ：是否自动释放 |
| Clear() | 无 | 清除 | 无 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| GetAnalyzeInfo( out TerrainAnalyzeInfo info ) | int 成功返回大于0，失败返回小于等于0 | 获取分析信息 | info ：【输出】地形分析参数信息 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.Scene3D.BasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 重写 . 鼠标弹起 | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| SetAnalyzeInfo ( TerrainAnalyzeInfo info ) | 无 | 设置分析信息 | info ：分析信息 |
| SetColorIndex( string colorIndex ) | 无 | 设置颜色号 | colorIndex ：颜色号 |
| SetHeightArray( string heightArray ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 设置分层 | heightArray ：分层数组 |
| SetMaxHeightOfColor ( float maxHeight ) | 无 | 设置分层的最大值 | maxHeight ：分层最大值 |
| SetMinHeightOfColor( float minHeight ) | 无 | 设置分层的最小值 | minHeight ：分层最小值 |
| SetOverlayPosition( float x, float y ) | 无 | 设置叠加位置 | x ： X 坐标 y ： Y 坐标 |
| SetPathOfColorFile( string filePath ) | 无 | 设置颜色文件路径 | filePath ：颜色文件的路径 |
| Start() | 无 | 重写 . 开始 | 无 |
| Stop() | 无 | 重写 . 停止 | 无 |
| UpdateData () | int 更新成功大于0，更新失败小于0 | 更新演示工具数据 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event TerrainAnalyzeTool.AnalyzeHandler Analyze | 分析事件 | 无 |
| public event ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Finish | 完成事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |

### 示例

#### SetAnalyzeInfo 方法示例

此处示例代码主要介绍了用户输入模式的洪水淹没分析功能的实现以及分析信息的设置；运行该示例需在 Form 窗体中添加场景显示控件 SceneControl 。

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.Scene3D; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoDataBase.GeoRaster; Server svr = new Server(); // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); // 获取场景数 int count= this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建栅格数据集对象 RasterDataSet rasSet = new RasterDataSet(); // 打开栅格数据集 bool t = rasSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_ReadOnly); if (t) { // 创建地形图层对象 TerrainLayer terrainLayer = new TerrainLayer(); // 关联数据 terrainLayer.URL = rasSet.URL; terrainLayer.Name = rasSet.ClsName; terrainLayer.ConnectData(); // 添加地形图层到场景中 scene.Append(terrainLayer); scene.ActiveLayer = terrainLayer; // 洪水淹没演示 FloodAnalyzeInfo floodAnalyzeInfo = new FloodAnalyzeInfo(); // 透明度 (0-1.0 之间有效 ) floodAnalyzeInfo.Alpha = 0.5; // 淹没区域颜色 floodAnalyzeInfo.FloodCol = 5; // 设置当前高程 floodAnalyzeInfo.Height = 330.43; // 设置最大高程 floodAnalyzeInfo.MaxHgh = 488.9689; // 设置最小高程 floodAnalyzeInfo.MinHgh = 330.43; // 淹没区域扩大倍数 floodAnalyzeInfo.RegZoom = 1; // 数据模式控制，交互拾取和用户输入两种。 0 ：交互拾取模式； 1: 用户输入模式。 floodAnalyzeInfo.DataType = 1; // 设置观察方式、观察点、分析区域 Dot3D ObserveDot = new Dot3D(570424.75, 4749015.5, 330.43); Dot3D startdot = new Dot3D(570651.44, 4749119.50, 261.61); Dot3D enddot = new Dot3D(575740.31, 4752836, 330.57); // 设置观测点 floodAnalyzeInfo.ObserveDot = ObserveDot; // 设置分析区的起始点 floodAnalyzeInfo.StartDot = startdot; // 设置分析区的结束点 floodAnalyzeInfo.EndDot = enddot; // 创建地形分析工具 TerrainAnalyzeTool floodAnalyzeTool = new TerrainAnalyzeTool( this .sceneCtrl); // 设置洪水淹没信息 floodAnalyzeTool.SetAnalyzeInfo(floodAnalyzeInfo); // 开始分析 floodAnalyzeTool.Start(); } rasSet.Close(); svr.DisConnect(); |

#### SetMaxHeightOfColor 方法示例

本示例为在三维场景中根据色表生成图例； 成功运行本示例，需先在 Form 中添加 scenetrol 控件。

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; // 定义地形分析工具 TerrainAnalyzeTool demAnalyzeTool = new TerrainAnalyzeTool( this .sceneCtrl); // 设置分层文件路径（该文件可通过色表编辑功能导出得到） demAnalyzeTool.SetPathOfColorFile( @"D:\ 分层文件 .txt" ); // 设置分层的最大值 demAnalyzeTool.SetMaxHeightOfColor(556); // 设置分层的最小值 demAnalyzeTool.SetMinHeightOfColor(78); // 设置图例显示位置 demAnalyzeTool.SetOverlayPosition(100, 200); TerrainAnalyzeInfo info = new TerrainAnalyzeInfo(); // 设置分析类型为从文件读取色表信息显示图例 info.AnalyzeType = TerrainAnalyzeType.CutLineFormFile_Show; demAnalyzeTool.SetAnalyzeInfo(info); demAnalyzeTool.Start(); |  |

#### UpdateData 方法示例

此处代码主要介绍了洪水淹没演示的实现 .

| C# |  |
| --- | --- |
| using MapGIS.ScenetControll; // 选区按钮点击事件 private void button2_Click( object sender, EventArgs e) { viewShedTool.UpdateData(); viewShedInfo.StartPos = 0; // 开始选择起点 viewShedInfo.StartReg = 1; // 开始选择淹没区 // 默认可视域颜色 if ( this .comboBox1.Text == "" ) { viewShedInfo.ViewClr = 0; // 可视域颜色 } else viewShedInfo.ViewClr = int .Parse( this .comboBox1.Text); // 默认非可视域颜色 if ( this .comboBox2.Text == "" ) { viewShedInfo.ShedClr = 256; // 非可视域颜色 } else viewShedInfo.ShedClr = int .Parse( this .comboBox2.Text); ; // 非可视域颜色 // 默认观察高程 if ( this .textBox1.Text == "" ) { viewShedInfo.Height = 20000; // 观察点高程 } else viewShedInfo.Height = int .Parse( this .textBox1.Text); // 观察点高程 // 默认透明度 if ( this .textBox2.Text == "" ) { viewShedInfo.Alpha = 0; } else viewShedInfo.Alpha = int .Parse( this .textBox1.Text); // 透明度（ 0-1.0 之间有效） viewShedTool.SetAnalyzeInfo(viewShedInfo); viewShedTool.Start(); } |  |

备注： 此处代码主要是为了描述 viewShedTool.UpdateData() ，完整实例参考 2D3DManage.

## TerrainCutInfo类

- Kind: `class`
- API name: `TerrainCutInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-TerrainCutInfo%E7%B1%BB.htm
- Content checksum: `4d22e32b94ba9031d0dc55cf2da6745286facbcda94d4875d8c39246147dedda`

## TerrainCutInfo 类

地形剖切 参数 信息

构造函数： public TerrainCutInfo() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CutLinClr | int | 可读写，切割线颜色 |
| GraphClr | int | 可读写，剖面图颜色 示例：请参考 CutLinClr 属性 |
| GraphLinClr | int | 可读写，剖面线颜色 示例：请参考 CutLinClr 属性 |
| Height | double | 可读写，指定淹没线的高度 |
| LinWidth | double | 可读写，线宽，大于 0 有效 示例：请参考 CutLinClr 属性 |
| SamplePntNum | int | 可读写，采样点数 示例：请参考 CutLinClr 属性 |
| SampleState | int | 可读写，剖面图模式： 0= 依线段长度采样高程点， 1= 平均采样高程点 示例：请参考 CutLinClr 属性 |
| ShowCutLine | int | 可读写，标识是否显示指定高度的剖切面 |
| ShowSection | int | 可读写，是否显示剖面 示例：请参考 CutLinClr 属性 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

### 示例

#### CutLinClr 属性示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Scene3D; using MapGIS.GeoDataBase.GeoRaster; // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建栅格数据集对象 RasterDataSet rasSet = new RasterDataSet(); // 打开栅格数据集 bool t = rasSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_ReadOnly); if (t) { // 创建地形图层对象 TerrainLayer terrainLayer = new TerrainLayer(); // 关联数据 terrainLayer.URL = rasSet.URL; terrainLayer.Name = rasSet.ClsName; terrainLayer.ConnectData(); // 添加地形图层到场景中 scene.Append(terrainLayer); scene.ActiveLayer = terrainLayer; // 创建地形分析工具 TerrainCutTool terrainCutTool = new TerrainCutTool( this .sceneCtrl); // 创建地形剖切信息 TerrainCutInfo terrainCutInfo = new TerrainCutInfo(); // 切割线颜色 terrainCutInfo.CutLinClr = 6; // 线宽，大于 0 有效 terrainCutInfo.LinWidth = 10; // 是否显示剖面 terrainCutInfo.ShowSection = 1; // 剖面图模式： 0= 依线段长度采样高程点， 1= 平均采样高程点 terrainCutInfo.SampleState = 0; // 采样点数 terrainCutInfo.SamplePntNum = 50; // 剖面图颜色 terrainCutInfo.GraphClr = 7; // 剖面线颜色 terrainCutInfo.GraphLinClr = 7; terrainCutTool.SetSetionInfo(terrainCutInfo); terrainCutTool.Start(); } else { MessageBox.Show( " 打开失败！ " ); } rasSet.Close(); |  |

## TerrainCutTool类

- Kind: `class`
- API name: `TerrainCutTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-TerrainCutTool%E7%B1%BB.htm
- Content checksum: `1d4b70b0aafa6fb6d8c082227ce1cb4440c059ef14a0546dd710c1a9c8e60b1f`

## TerrainCutTool 类

地形剖切 工具

| 父类 | 描述 |
| --- | --- |
| BasTool | 三维工具基类 |

构造函数： public TerrainCutTool(SceneControl control);

| 参数 | 描述 |
| --- | --- |
| control | 场景视图控件 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SubType | int | 只读，子类型 ( 从 MapGIS.Scene3D.BasTool 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放处理 ( 从 MapGIS.Scene3D.BasTool 继承 ) | bFree ：是否自动释放 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.Scene3D.BasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标弹起 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| SetSetionInfo( TerrainCutInfo info ) | 无 | 设置地形剖切参数 示例：参考 TerrainCutInfo 类的 CutLinClr 属性示例 | info ：需要设置的地形剖切参数 |
| Start() | 无 | 重写 . 开始 | 无 |
| Stop() | 无 | 重写 . 停止 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Finish | 完成事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |

## TurnInfo类

- Kind: `class`
- API name: `TurnInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-TurnInfo%E7%B1%BB.htm
- Content checksum: `54ce6f2f2a3b7a75e2f52151cb6daf343aa9d2b84f0e376a073258d826049a4e`

## TurnInfo 类

模型 转动 参数

构造函数： public TurnInfo() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Axistype | AxisDirection | 可读写，轴向 |
| SelType | SelectType | 可读写， 交互编辑工具选择方式 |
| Time | float | 可读写，时间 |
| TurnLoop | bool | 可读写，是否循环 |
| Turntype | TurnType | 可读写，模型转动类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## TurnTool类

- Kind: `class`
- API name: `TurnTool`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-TurnTool%E7%B1%BB.htm
- Content checksum: `c52b83fa0aa5cf041f789d00953e63ef6bb500db867f3f2eca834cab037e2acf`

## TurnTool 类

模型转动工具

| 父类 | 描述 |
| --- | --- |
| BasTool | 三维工具基类 |

构造函数： public TurnTool(SceneControl control);

| 参数 | 描述 |
| --- | --- |
| control | 场景视图控件 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AutoFreeHandle( bool bFree ) | 无 | 自动释放处理 ( 从 MapGIS.Scene3D.BasTool 继承 ) | bFree ：是否自动释放 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.BasTool 继承 ) | 无 |
| OnActive( object sender, GISEventArgs e ) | 无 | 激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnCancel( object sender, GISEventArgs e ) | 无 | 取消 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnContextMenu( int X, int Y ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 右键菜单 ( 从 MapGIS.Scene3D.BasTool 继承 ) | X ：右键位置 X 坐标 Y ：右键位置 Y 坐标 |
| OnFinish( object sender, GISEventArgs e ) | 无 | 完成 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnKeyDown( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnKeyUp( object sender, KeyEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 键盘松开 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：键盘事件参数对象 |
| OnMouseDbClick( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标双击 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseDown( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标按下 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseMove( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标移动 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseUp( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标弹起 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnMouseWheel( object sender, MouseEventArgs e ) | int 成 功返回大于 0 ，失败返回小于等于 0 | 鼠标滚轮 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ：鼠标事件参数对象 |
| OnPostRefresh( object sender, GISEventArgs e ) | 无 | 刷新之后 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnPreRefresh( object sender, GISEventArgs e ) | 无 | 刷新之前 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| OnUnactive( object sender, GISEventArgs e ) | 无 | 取消激活 ( 从 MapGIS.Scene3D.BasTool 继承 ) | sender ：当前触发事件的组件 e ： GIS 事件参数对象 |
| SetTurnParam( TurnInfo infoParam ) | 无 | 转动参数设置 | infoParam ：模型转动参数 |
| Start() | 无 | 启用模型转动工具 | 无 |
| Stop() | 无 | 停止模型转动工具 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event ToolEventHandler Active | 激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Cancel | 取消事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Finish | 完成事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PostRefresh | 视图刷新之后响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler PreRefresh | 视图刷新之前响应 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |
| public event ToolEventHandler Unactive | 关闭激活事件 ( 从 MapGIS.Scene3D.BasTool 继承 ) | Geom ：几何类型 SubType ：子类型 |

## ViewShedAnalyzeInfo类

- Kind: `class`
- API name: `ViewShedAnalyzeInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-ViewShedAnalyzeInfo%E7%B1%BB.htm
- Content checksum: `4fb1575b4ef0441bd94440ffba860cbad9ff6d686db84c5c54b8bd02db8ea642`

## ViewShedAnalyzeInfo 类

可 视域 分析参数信息

| 父类 | 描述 |
| --- | --- |
| TerrainAnalyzeInfo | 地形分析参数基类 |

构造函数： public ViewShedAnalyzeInfo() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Alpha | double | 可读写，透明度 (0-1.0 之间有效 ) |
| AnalyzeType | TerrainAnalyzeType | 可读写，类型 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| DataType | int | 可读写，数据模式控制，交互拾取和用户输入两种。 0 ：交互拾取模式； 1: 用户输入模式。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| DotsList | Dots3D | 可读写，点列表 动态可视域分析、地形剖切、距离量算、面积量算多边形方式时作为点列表。 点序列是否封闭以各个分析功能需要为准。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| EndDot | Dot3D | 可读写，终点 洪山淹没分析、坡度分析、坡向分析、填挖方分析、可视域分析时作为分析区域的终点 ; 面积量算时圆形方式下作为圆上一点 ; 两点通视性判断时作为终点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| Height | double | 可读写，观察点高程 示例：请参考 Alpha 属性 |
| ObserveDot | Dot3D | 可读写，观察点 洪山淹没分析、可视域分析时作为观察点 ; 单点地形参数查询时作为单点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| ShedClr | int | 可读写，观察点高程 示例：请参考 Alpha 属性 |
| StartDot | Dot3D | 可读写，起点 洪山淹没分析、坡度分析、坡向分析、填挖方分析、可视域分析时作为分析区域的起点 ; 面积量算时圆形方式下作为圆心点 ; 两点通视性判断时作为起点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| StartPos | int | 可读写，开始选择起点 |
| StartReg | int | 可读写，开始选择淹没区 |
| ViewClr | int | 可读写，可视域颜色 示例：请参考 Alpha 属性 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) | 无 |

### 示例

#### Alpha 属性 /AnalyzeType 属性示例

本示例为用户输入模式的可视域分析功能，成功运行该示例，需在 Form 窗体中添加场景显示控件 SceneControl 。

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Scene3D; using MapGIS.GeoDataBase.GeoRaster; // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建栅格数据集对象 RasterDataSet rasSet = new RasterDataSet(); // 打开栅格数据集 bool t = rasSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_ReadOnly); if (t) { // 创建地形图层对象 TerrainLayer terrainLayer = new TerrainLayer(); // 关联数据 terrainLayer.URL = rasSet.URL; terrainLayer.Name = rasSet.ClsName; terrainLayer.ConnectData(); // 添加地形图层到场景中 scene.Append(terrainLayer); scene.ActiveLayer = terrainLayer; // 创建地形分析工具 TerrainAnalyzeTool terrainAnalyzeTool = new TerrainAnalyzeTool( this .sceneCtrl); // 创建地形分析信息 TerrainAnalyzeInfo terrainInfo = new TerrainAnalyzeInfo(); // 设置分析模式为可视域分析 terrainInfo.AnalyzeType = TerrainAnalyzeType.ViewShed_Analyze; ViewShedAnalyzeInfo viewInfo = new ViewShedAnalyzeInfo(); // 数据模式控制，交互拾取和用户输入两种。 0 ：交互拾取模式； 1: 用户输入模式 terrainInfo.DataType = 1; // 设置观察方式、观察点、分析区域 Dot3D startdot = new Dot3D(570651.44, 4749119.50, 261.61); Dot3D ObserveDot = new Dot3D(570651.44, 4749119.50, 261.61); Dot3D enddot = new Dot3D(575740.31, 4752836, 330.57); // 设置观察点 viewInfo.ObserveDot = ObserveDot; // 设置可视域分析区的起始点 viewInfo.StartDot = startdot; // 设置可视域分析区的结束点 viewInfo.EndDot = enddot; viewInfo.Alpha = 0.5; viewInfo.DataType = 1; viewInfo.ViewClr = 2; viewInfo.ShedClr = 5; viewInfo.Height = 261.61; // 设置地形分析信息 terrainAnalyzeTool.SetAnalyzeInfo(viewInfo); // 开始分析 terrainAnalyzeTool.Start(); terrainAnalyzeTool.UpdateData(); } else { MessageBox.Show( " 打开失败！ " ); } rasSet.Close(); |  |

## ViewShedManage类

- Kind: `class`
- API name: `ViewShedManage`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-ViewShedManage%E7%B1%BB.htm
- Content checksum: `2be5d02aca823fb67abab9e2ff86dfe4d8cb5aae1248fc3fa6316945e0d0f625`

## ViewShedManage 类

可视域分析

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddDynamicViewShed( ViewShedParam viewParam ) | string 返回可视域名称 | 添加动态可视域 | viewParam ：动态可视域参数 |
| AddViewShed( ViewShedParam viewParam ) | string 返回可视域名称 | 添加可视域 | viewParam ：可视域参数 |
| CalViewShedParam( Dot3D viewDot, Dot3D centrDot, ref double radius, ref double azimAngle, ref double pitchAngle ) | 无 | 根据两个点计算方位角、俯仰角、距离 | viewDot: 观察点 centrDot: 观察者位置 radius: 【输出】可视距离 azimAngle: 【输出】方位角 pitchAngle: 【输出】俯仰角 |
| DeleteAllViewShed() | 无 | 删除所有可视域 | 无 |
| DeleteViewShed( string name ) | 无 | 根据名称删除对应的可视域 | name ：可视域名称 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetDefaultShedParam() | ViewShedParam 返回可视域默认参数 | 获取当前场景的可视域分析默认参数 | 无 |
| GetViewShedParam( string name ) | ViewShedParam 返回名称所对应的可视域参数 | 根据名称获取可视域参数 | name ：可视域名称 |
| GetVisible( string name ) | bool 成 功返回 true ，失败返回 false | 获取可视域的显示状态 | name: 可视域名称 |
| LoadParamFromVcx( string filePath, ref Dictionary<string, ViewShedParam > vseParamDiction ) | int 正确读取返回 1, 读取根节点错误返回 0 | 通过文件加载可视域 | filePath ：文件全路径 vseParamDiction ：【输出】可视域列表 |
| Pause( string name ) | 无 | 暂停指定的动态可视域分析 | name: 可视域名称 |
| Play ( string name ) | 无 | 开始指定的动态可视域分析 | name: 可视域名称 |
| Reset( string name ) | bool 成 功返回 true ，失败返回 false | 复位指定的可视域 | name: 可视域名称 |
| SaveParamToVcx( string filePath ) | int 获取根节点失败返回 0 ，场景中没有分析区域返回 -1 ，成功返回 1 | 保存可视域到 vcx 文件 | filePath ：文件全路径 |
| SetBorderHighLight( string name ) | int 返回 -1 表示当前传入的可视域边界已经是高亮显示， -2 表示场景管理器是空的， 1 为成功， 0 为内部对象为空 | 设置高亮 | name ：可视域名称 |
| SetFirstPesonState( string name, bool bon ) | 无 | 设置动态可视域第一人称状态 | name: 可视域名称 bon: 第一人称开关 |
| SetTrackState( string name, bool bon ) | 无 | 设置动态可视域视图相机状态 | name: 可视域名称 bon: 视图相机跟随开关 |
| SetViewShedParam( string name, ViewShedParam viewParam ) | 无 | 根据名称设置可视域参数 | name ：可视域名称 viewParam ：可视域参数 |
| SetVisible( string name, bool bVisible ) | bool 成 功返回 true ，失败返回 false | 指定可视域的显示状态 | name: 可视域名称 bVisible: 显示状态 |

## ViewShedParam类

- Kind: `class`
- API name: `ViewShedParam`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-ViewShedParam%E7%B1%BB.htm
- Content checksum: `e7f679891e2bea9bcd6fbea2d54cc837c077675f17956488368349b8e6e31d7f`

## ViewShedParam 类

可 视域 参数类

构造函数： public ViewShedParam() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AzimuthAngle | double | 可读写，方位角 |
| Center | Dot3D | 可读写，观察者的位置 |
| DyIsLoop | bool | 可读写，动态可视域是否沿路径循环分析 |
| DyModelParam | AnimeModelParam | 可读写，动态可视域模型参数 |
| DyPointList | List< Dot3D > | 可读写，动态可视域轨迹点列表 |
| DySpeed | float | 可读写，动态可视域是否沿路径循环分析 |
| HorizontAngle | double | 可读写，水平夹角 |
| IsDynamic | bool | 可读写，当前参数类是否为动态可视域 |
| PitchAngle | double | 可读写，俯仰角 |
| VerticalAngle | double | 可读写，竖直夹角 |
| ViewPos | Dot3D | 可读写，观察者所观察的位置 |
| ViewRadius | double | 可读写，视距 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## VisibleInfo类

- Kind: `class`
- API name: `VisibleInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-VisibleInfo%E7%B1%BB.htm
- Content checksum: `9dd424fe77781a2958fcda02c54bbfc57e70e4fb726f4bbc154baca0b3fbc60c`

## VisibleInfo 类

可视 信息 类

| 父类 | 描述 |
| --- | --- |
| TerrainAnalyzeInfo | 地形分析参数基类 |

构造函数： public VisibleInfo() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnalyzeType | TerrainAnalyzeType | 可读写，类型 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| DataType | int | 可读写，数据模式控制，交互拾取和用户输入两种。 0 ：交互拾取模式； 1: 用户输入模式。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| DotsList | Dots3D | 可读写，点列表 动态可视域分析、地形剖切、距离量算、面积量算多边形方式时作为点列表。 点序列是否封闭以各个分析功能需要为准。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| EndDot | Dot3D | 可读写，终点 洪山淹没分析、坡度分析、坡向分析、填挖方分析、可视域分析时作为分析区域的终点 ; 面积量算时圆形方式下作为圆上一点 ; 两点通视性判断时作为终点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| ObserveDot | Dot3D | 可读写，观察点 洪山淹没分析、可视域分析时作为观察点 ; 单点地形参数查询时作为单点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| StartDot | Dot3D | 可读写，起点 洪山淹没分析、坡度分析、坡向分析、填挖方分析、可视域分析时作为分析区域的起点 ; 面积量算时圆形方式下作为圆心点 ; 两点通视性判断时作为起点。 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) |
| Visible | int | 可读写，是否可见 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.TerrainAnalyzeInfo 继承 ) | 无 |

### 示例

#### AnalyzeType 属性信息

本示例为用户输入模式的可视域分析功能，成功运行该示例，需在 Form 窗体中添加场景显示控件 SceneControl 。

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.Scene3D; using MapGIS.GeoDataBase.GeoRaster; // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建栅格数据集对象 RasterDataSet rasSet = new RasterDataSet(); // 打开栅格数据集 bool t = rasSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_ReadOnly); if (t) { // 创建地形图层对象 TerrainLayer terrainLayer = new TerrainLayer(); // 关联数据 terrainLayer.URL = rasSet.URL; terrainLayer.Name = rasSet.ClsName; terrainLayer.ConnectData(); // 添加地形图层到场景中 scene.Append(terrainLayer); scene.ActiveLayer = terrainLayer; // 创建地形分析工具 TerrainAnalyzeTool terrainAnalyzeTool = new TerrainAnalyzeTool( this .sceneCtrl); // 创建地形分析信息 TerrainAnalyzeInfo terrainInfo = new TerrainAnalyzeInfo(); // 设置分析模式为可视域分析 terrainInfo.AnalyzeType = TerrainAnalyzeType.ViewShed_Analyze; ViewShedAnalyzeInfo viewInfo = new ViewShedAnalyzeInfo(); // 数据模式控制，交互拾取和用户输入两种。 0 ：交互拾取模式； 1: 用户输入模式 terrainInfo.DataType = 1; // 设置观察方式、观察点、分析区域 Dot3D startdot = new Dot3D(570651.44, 4749119.50, 261.61); Dot3D ObserveDot = new Dot3D(570651.44, 4749119.50, 261.61); Dot3D enddot = new Dot3D(575740.31, 4752836, 330.57); // 设置观察点 viewInfo.ObserveDot = ObserveDot; // 设置可视域分析区的起始点 viewInfo.StartDot = startdot; // 设置可视域分析区的结束点 viewInfo.EndDot = enddot; viewInfo.Alpha = 0.5; viewInfo.DataType = 1; viewInfo.ViewClr = 2; viewInfo.ShedClr = 5; viewInfo.Height = 261.61; // 设置地形分析信息 terrainAnalyzeTool.SetAnalyzeInfo(viewInfo); // 开始分析 terrainAnalyzeTool.Start(); terrainAnalyzeTool.UpdateData(); } else { MessageBox.Show( " 打开失败！ " ); } rasSet.Close(); |  |

## WaterEffectsManager类

- Kind: `class`
- API name: `WaterEffectsManager`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-WaterEffectsManager%E7%B1%BB.htm
- Content checksum: `498a6136a9fb7461e0b3b770d0052f71d64530238a98ad96941cc17c7721d9ea`

## WaterEffectsManager 类

水面效果管理类

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CreateWaterEffect( string strName, bool bVisible, Dots3D dots, bool bIsGlobe ) | 无 | 根据参数创建水面元素 | strName: 名称 bVisible: 是否可见 dots: 点序列 bIsGlobe: 是否是球面模式 |
| DestoryWaterEffect( string strName ) | 无 | 删除指定名称的水面效果 | strName: 名称 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetAmplitude( string strName ) | float 成功返回振动幅度 | 获取振动幅度 | strName: 名称 |
| GetBoundPoint( string strName, Dots3D dots ) | 无 | 获取水面边界点 | strName ：名称 dots ：边界点 |
| GetFrequency( string strName ) | float 成功返回振动频率 | 获取振动频率 | strName: 名称 |
| GetTexScale( string strName ) | float 成功返回 纹理缩放系数 | 获取纹理缩放系数 | strName: 名称 |
| GetVisible( string strName ) | bool 返回 true 为可见， false 为不可见 | 根据名称获取水面元素可见性 | strName: 名称 |
| GetWaterEffect( out List<string> nameList ) | bool 成功返回 true ，失败返回 false | 获取水面元素名称合集 | nameList: 【输出】名称合集 |
| LoadFromWcx( string strPath ) | bool 成功返回 true ，失败返回 false | 从配置文件加载水面元素效果 | strPath: 配置文件路径 |
| SaveToWcx( string strPath ) | bool 成功返回 true ，失败返回 false | 保存水面效果到配置文件 | strPath: 配置文件路径 |
| SetAmplitude( string strName, float fAmp ) | 无 | 设置振动幅度 | strName: 名称 fAmp: 振动幅度 |
| SetFrequency( string strName, float fFreq ) | 无 | 设置振动频率 | strName: 名称 fFreq: 振动频率 |
| SetTexScale( string strName, float fScale ) | 无 | 设置纹理缩放系数 | strName: 名称 fScale: 纹理缩放系数 |
| SetVisible( string strName, bool bVisible ) | 无 | 根据名称设置水面可见性 | strName: 名称 bVisible: 是否可见 |

## WaterEffects类

- Kind: `class`
- API name: `WaterEffects`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/1-WaterEffects%E7%B1%BB.htm
- Content checksum: `f0e44ae8ca7d6768fa29dad88285abb3caa4caf062e282aee52a503aae99841e`

## WaterEffects 类

水面 效果

构造函数： public WaterEffects() ；

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Position | Dot3D | 可读写，位置点 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CreateEffects() | bool 成功返回 true ，失败返回 false | 创建水面特效 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetSize( ref float width, ref float height ) | bool 成功返回 true ，失败返回 false | 获取大小 | width ：宽 height ：高 |
| SetSize( float width, float height ) | bool 成功返回 true ，失败返回 false | 设置大小 | width ：宽 height ：高 |

## AnimationAnalyse.NotifyMessage委托

- Kind: `delegate`
- API name: `AnimationAnalyse.NotifyMessage`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-AnimationAnalyse.NotifyMessage%E5%A7%94%E6%89%98.htm
- Content checksum: `44d3a3960744315f230a619ea560963bcba2503c46d2914b40cf53cb8d6d8565`

## AnimationAnalyse.NotifyMessage 委托

动画位置通知委托，表示处理动画位置通知事件的方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate NotifyMessage( int index, double x, double y, double z ) | int | 动画位置通知委托 | index ： 动画索引号 x ： 位置点 X 坐标 y ： 位置点 Y 坐标 z ： 位置点 Z 坐标 |

## DrawTool.DrawEndHandler委托

- Kind: `delegate`
- API name: `DrawTool.DrawEndHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-DrawTool.DrawEndHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `b1e6eef421a34ef73dceb811046a08b4e93cfe9777e919ad164477c1d5440181`

## DrawTool.DrawEndHandler 委托

表示处理绘制结束事件的方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate DrawEndHandler( object sender, DrawToolEventArgs e ) | void | 处理绘制结束事件 | sender ：源事件 e ：包含事件数据的绘制工具事件参数类 |

## HistoryOperate.Event3DHand委托

- Kind: `delegate`
- API name: `HistoryOperate.Event3DHand`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-HistoryOperate.Event3DHand%E5%A7%94%E6%89%98.htm
- Content checksum: `91d69aeaee69e20e37d5c08d2083a7d85e3ee05a2c3b65d9bdc91fad6af8f9ba`

## HistoryOperate.Event3DHand 委托

历史操作的场景事件处理方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate Event3DHand( object sender, History3DEventArgs e ) | void | 历史操作的场景事件处理 | sender ：源事件 e ：包含事件数据的场景历史记录事件参数类 |

## LightEditTool.SelectHandler委托

- Kind: `delegate`
- API name: `LightEditTool.SelectHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-LightEditTool.SelectHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `23e7d3f1513dca022af32150430d43734764893ddff75f9e64869e9a0658587c`

## LightEditTool.SelectHandler 委托

处理灯光编辑工具的拾取事件的方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate SelectHandler() | void | 处理灯光编辑工具的拾取事件 | 无 |

## MoveEditTool.KeyQHandler委托

- Kind: `delegate`
- API name: `MoveEditTool.KeyQHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-MoveEditTool.KeyQHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `3a09fd32cd9d329e3e1cf42cade1fa17e42991f06803c1f2cd22ee5edf134206`

## MoveEditTool.KeyQHandler 委托

模型 移动 编辑工具的键盘 Q 事件处理方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate KeyQHandler( object sender, bool bValue ) | void | 模型 移动 编辑工具的键盘 Q 事件处理 | sender ：源事件 bValue ：是否有值 |

## MoveEditTool.MoveEditHandler委托

- Kind: `delegate`
- API name: `MoveEditTool.MoveEditHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-MoveEditTool.MoveEditHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `94d4ea2e076993ac2d4c11776efb73caa8d67899dfcc2f02e477cc84e1e2fd38`

## MoveEditTool.MoveEditHandler 委托

模型移动编辑工具的移动编辑事件处理方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate MoveEditHandler( object sender, Pick3DEventArgs e, EditToolInfo info ) | void | 模型移动编辑工具的移动编辑事件处理 | sender ：源事件 e ：三维拾取工具事件参数类 info ：编辑工具信息类 |

## MoveEditTool.PNTSelectHandler委托

- Kind: `delegate`
- API name: `MoveEditTool.PNTSelectHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-MoveEditTool.PNTSelectHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `56f35ace97b6cc301dd91931f2c6d4e82a5a1d1320010d462a2fd3d669d3c66f`

## MoveEditTool.PNTSelectHandler 委托

模型移动 编辑 工具的点选事件处理的方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate PNTSelectHandler( object sender, Select3DEventArgs e ) | void | 模型移动 编辑 工具的点选事件处理 | sender ：源事件 e ：三维选择事件参数类 |

## PickTool.PickHandler委托

- Kind: `delegate`
- API name: `PickTool.PickHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-PickTool.PickHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `bf11eddeae7b7c2016089b956e45a1ad3a51ef12b7ebc0db7249690eb6e510c3`

## PickTool.PickHandler 委托

模型拾取 工具 的拾取事件处理的方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate PickHandler( object sender, Pick3DEventArgs e ) | void | 模型拾取 工具 的拾取事件处理 | sender ：源事件 e ：模型拾取事件参数类 |

## RotateEditTool.KeyQHandler委托

- Kind: `delegate`
- API name: `RotateEditTool.KeyQHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-RotateEditTool.KeyQHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `38d78f883f314cad5b3f718552d8441c7f4acb24c7a9de4f378ef01ec532f6c4`

## RotateEditTool.KeyQHandler 委托

模型旋转工具的键盘 Q 事件处理的方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate KeyQHandler( object sender, bool bValue ) | void | 模型旋转工具的键盘 Q 事件处理 | sender ：源事件 bValue ：是否有值 |

## RotateEditTool.PNTSelectHandler委托

- Kind: `delegate`
- API name: `RotateEditTool.PNTSelectHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-RotateEditTool.PNTSelectHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `2160a0cccb11e6cd35a1dd0caf132db6f18f585e670587bfa8366f7916af03c8`

## RotateEditTool.PNTSelectHandler 委托

模型旋转 工具 的点选事件处理的方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate PNTSelectHandler( object sender, Select3DEventArgs e ) | void | 模型旋转 工具 的点选事件处理 | sender ：源事件 e ：三维选择事件参数类 |

## RotateEditTool.RotateEditHandler委托

- Kind: `delegate`
- API name: `RotateEditTool.RotateEditHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-RotateEditTool.RotateEditHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `745974d6816bfe529d7744c24d93920adb9245c25ef9d09120c846e558aef70b`

## RotateEditTool.RotateEditHandler 委托

模型旋转工具的 旋转 编辑事件处理的方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate RotateEditHandler( object sender, Pick3DEventArgs e, EditToolInfo info ) | void | 模型旋转工具的 旋转 编辑事件处理 | sender ：源事件 e ：三维拾取工具事件参数类 info ：编辑工具信息类 |

## ScaleEditTool.KeyQHandler委托

- Kind: `delegate`
- API name: `ScaleEditTool.KeyQHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-ScaleEditTool.KeyQHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `aed6033aa1f0b1d6db62f10dfc075a19253af3e27070ad0958351ce40d95e8a7`

## ScaleEditTool.KeyQHandler 委托

模型缩放工具的键盘 Q 事件处理的方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate KeyQHandler( object sender, bool bValue ) | void | 模型缩放工具的键盘 Q 事件处理 | sender ：源事件 bValue ：是否有值 |

## ScaleEditTool.PNTSelectHandler委托

- Kind: `delegate`
- API name: `ScaleEditTool.PNTSelectHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-ScaleEditTool.PNTSelectHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `ea44f9d4dd2829d5a92ce583af1d4a0621fbbbe43add33814d0053db6a22dafb`

## ScaleEditTool.PNTSelectHandler 委托

模型缩放工具的点选事件处理的方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate PNTSelectHandler( object sender, Select3DEventArgs e ) | void | 模型缩放工具的点选事件处理 | sender ：源事件 e ：三维选择事件参数类 |

## ScaleEditTool.ScaleEditHandler委托

- Kind: `delegate`
- API name: `ScaleEditTool.ScaleEditHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-ScaleEditTool.ScaleEditHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `406d614dca6221131d41660169d9dd11e6b12ea3621b1308f25fc1f09f5b32f1`

## ScaleEditTool.ScaleEditHandler 委托

模型缩放工具的缩放编辑事件处理的方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate ScaleEditHandler( object sender, Pick3DEventArgs e, EditToolInfo info ) | void | 模型缩放工具的缩放编辑事件处理 | sender ：源事件 e ：三维拾取工具事件参数类 info ：编辑工具信息类 |

## SceneControl.ProgressChangedHandle委托

- Kind: `delegate`
- API name: `SceneControl.ProgressChangedHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-SceneControl.ProgressChangedHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `eea800c1e78b4990cfea7aca599f26548d1004982e70aa7e94f268efd759db7c`

## SceneControl.ProgressChangedHandle 委托

场景视图控件的加载进度变更事件处理的方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate ProgressChangedHandle( object sender, uint percent ) | void | 场景视图控件的加载进度变更事件处理的方法 | sender ：源事件 percent ：进度百分比值 |

## SceneControl.SceneJumpEventHandle委托

- Kind: `delegate`
- API name: `SceneControl.SceneJumpEventHandle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-SceneControl.SceneJumpEventHandle%E5%A7%94%E6%89%98.htm
- Content checksum: `007055c4f84f179ab0db97ccb2239c1fc640cae0367229cb321c60b5f877e204`

## SceneControl.SceneJumpEventHandle 委托

场景视图控件的场景跳转事件处理的方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate SceneJumpEventHandle( object sender, JumpedEventArgs e ) | void | 场景视图控件的场景跳转事件处理的方法 | sender ：源事件 e ：场景跳转事件参数类 |

## SceneProjector.UpdateNotifyCallBack委托

- Kind: `delegate`
- API name: `SceneProjector.UpdateNotifyCallBack`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-SceneProjector.UpdateNotifyCallBack%E5%A7%94%E6%89%98.htm
- Content checksum: `b80182abe87b9bdec6299b85384f6ba95078eaeb8917d7279e8508c8ee884ae1`

## SceneProjector.UpdateNotifyCallBack 委托

场景投影类的 更新 通知事件处理的方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate UpdateNotifyCallBack( int param ) | int | 场景投影类的 更新 通知事件处理的方法 | param ：更新的参数 |

## SelectTool.SelectHandler委托

- Kind: `delegate`
- API name: `SelectTool.SelectHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-SelectTool.SelectHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `4370d9103a5ca86fd74c1e15134b369e9115137b0e15b0f2aa8039df273c1bfd`

## SelectTool.SelectHandler 委托

处理三维选择工具的选择事件处理的方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate SelectHandler( object sender, Select3DEventArgs e ) | void | 处理三维选择工具的选择事件处理的方法 | sender ：源事件 e ：三维选择事件参数类 |

## TerrainAnalyzeTool.AnalyzeHandler委托

- Kind: `delegate`
- API name: `TerrainAnalyzeTool.AnalyzeHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/3-TerrainAnalyzeTool.AnalyzeHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `ce16b0ab75227ca0140be55c6eab7d211dd5a73147908a9bc78582b4387fdcee`

## TerrainAnalyzeTool.AnalyzeHandler 委托

处理地形分析工具的分析事件处理的方法类

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate AnalyzeHandler( object sender, TerrainAnalyzeArgs args ) | void | 处理地形分析工具的分析事件处理的方法 | sender ：源事件 e ：地形分析事件参数类 |

## AreaMeasureType枚举

- Kind: `enum`
- API name: `AreaMeasureType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-AreaMeasureType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `f6f66b81a9db3e0507f6d9a6946130fbd7f540dc56a88c0224edbe18d726baed`

## AreaMeasureType 枚举

表面积 测量 方式

### 成员

| 成员 | 说明 |
| --- | --- |
| Circle_Area | 圆形量测 |
| Polygon_Area | 多边形量测 |

## AxisDirection枚举

- Kind: `enum`
- API name: `AxisDirection`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-AxisDirection%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `61d50264fc7c90c2b32ba45ee9f27e42a5e4cab7383e8265587e328e2079a2ce`

## AxisDirection 枚举

轴向 枚举

### 成员

| 成员 | 说明 |
| --- | --- |
| Axis_X | X 轴 |
| Axis_Y | Y 轴 |
| Axis_Z | Z 轴 |
| Extends_Type | 扩展 |
| None | 无 |
| Opposite_X | X 轴反向 |
| Opposite_Y | Y 轴反向 |
| Opposite_Z | Z 轴反向 |

## BombType枚举

- Kind: `enum`
- API name: `BombType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-BombType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `7e0a7a2198e84be72cfcc6ea728a289156d11d561e7968047b45fc7e4ee3c5b8`

## BombType 枚举

爆炸 方式 枚举

### 成员

| 成员 | 说明 |
| --- | --- |
| Axial_Bomb | 沿轴向爆炸 |
| Random_Bomb | 任意爆炸 |
| Whole_Bomb | 整体爆炸 |

## CacheNodeType枚举

- Kind: `enum`
- API name: `CacheNodeType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-CacheNodeType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `bfbe7570622edd40379fa694f7b43ac37e7f090219600216e9763816993d9f66`

## CacheNodeType 枚举

生成缓存的数据分块划分方式

### 成员

| 成员 | 说明 |
| --- | --- |
| OCTREENODE | 八叉树节点 |
| PAGEBLOCK | 页面块 |
| PAGEOCTREE | 八叉树页面 |
| SCENENODE | 场景节点 |

## CustomDisplayType枚举

- Kind: `enum`
- API name: `CustomDisplayType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-CustomDisplayType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `59c597811ddd0e01db30dc07911e667595cf7e536346a32f48739eac48d15f0a`

## CustomDisplayType 枚举

自定义显示类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Flash | 发光 |
| HighLight | 高亮 |
| Translucent | 半透明 |

## DrawType枚举

- Kind: `enum`
- API name: `DrawType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-DrawType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `33f3d52c8edf7a063355ac2d2856f3bde44977335357eb68229b2a5203d614e3`

## DrawType 枚举

绘制 类型

### 成员

| 成员 | 说明 |
| --- | --- |
| DRAW_TYPE_ELLIPSE | 椭圆 |
| DRAW_TYPE_LABEL | 标注 |
| DRAW_TYPE_LINES | 线 |
| DRAW_TYPE_POLYGON | 多边形 |
| DRAW_TYPE_RECTANGLE | 矩形 |

## ElevationType枚举

- Kind: `enum`
- API name: `ElevationType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-ElevationType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `7b1462250bc857be6d1b0689f23cf20c98fd96b7a490e6b7f83dd2aeaf8707db`

## ElevationType 枚举

显示 类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Absolute | 绝对高程 |
| AsTerrain | 贴近于地形 |
| Relative | 相对于地表 |

## InteractionType枚举

- Kind: `enum`
- API name: `InteractionType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-InteractionType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `269af586f087fc5d4390d200873329c12aaf63fade0b0983d4ad2e79749dd5a5`

## InteractionType 枚举

交互类型

### 成员

| 成员 | 说明 |
| --- | --- |
| INTER_INPUTFREELOOK | 鼠标交互 freelook 类型 |
| INTER_INPUTGLOBE | globe 类型，球面模式 |
| INTER_INPUTMAYA | 鼠标交互 maya 类型 |
| INTER_INPUTPLANET | planet 类型，平面模式 |

## LabelType枚举

- Kind: `enum`
- API name: `LabelType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-LabelType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `dc544cf7a6b06cbfe97860eadb81df9e0ddbd322e8d70b7ef2b9eff64da228e2`

## LabelType 枚举

标注类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Label_Bubble | Bubble 标注 |
| Label_Icon | Icon 标注 |
| Label_Img | 图片标注 |
| Label_Text | 文本标注 |
| Label_ToolTip | ToolTip 标注 |
| Label_Unkonwn | 未知类型 |

## LayerFormType枚举

- Kind: `enum`
- API name: `LayerFormType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-LayerFormType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `8784af53b6b56f20df55449c9b24b65f3803ea1aae79e02168612105a3cd0c41`

## LayerFormType 枚举

图层参数类型

### 成员

| 成员 | 说明 |
| --- | --- |
| MODELTOM3DLAYERTYPE | 模型生成 m3d 缓存相关参数 |
| MODELTOREGIONLAYERTYPE | 模型生成 region 缓存相关参数 |
| OSGBLAYERTYPE | 倾斜数据相关参数 |

## LayerOperType枚举

- Kind: `enum`
- API name: `LayerOperType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-LayerOperType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `a42a076340813049843fb2e5b195a9d0d7b3fcbbf616be820db13a350db8db6b`

## LayerOperType 枚举

图层操作类型

### 成员

| 成员 | 说明 |
| --- | --- |
| SetLayerActive | 图层激活 |
| SetLayerAppend | 图层添加 |
| SetLayerDelete | 图层删除 |
| SetLayerUnVisible | 图层不可见 |
| SetLayerUpdate | 图层更新 |
| SetLayerVisible | 图层可见 |

## LengthMeasureType枚举

- Kind: `enum`
- API name: `LengthMeasureType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-LengthMeasureType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `48b24d8f2ca2c91a1a781d55ce1dbd58ce9f5f60ee6f139b6c6bff07ae1e44b6`

## LengthMeasureType 枚举

距离量测工具测量方式

### 成员

| 成员 | 说明 |
| --- | --- |
| Direct_Length | 直接距离 |
| Horizon_Length | 水平距离 |
| Surface_Length | 地表距离 |
| Vertical_Length | 垂直距离 |

## LineStyle枚举

- Kind: `enum`
- API name: `LineStyle`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-LineStyle%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `98673c6b096eced45ef66cbf4fad24ba7df7c44cacaeae64fa4c74b747da1456`

## LineStyle 枚举

线样式

### 成员

| 成员 | 说明 |
| --- | --- |
| LINE_STYLE_DASH | 线条式短线 |
| LINE_STYLE_DASHDOT | 虚线 |
| LINE_STYLE_DASHDOTDOT | 虚线点样式线 |
| LINE_STYLE_DOT | 点线 |
| LINE_STYLE_SOLID | 实线 |

## LodType枚举

- Kind: `enum`
- API name: `LodType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-LodType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `47180062293c352a333cdd34af49c3cd369750290c43f733b4722878c73a6f5d`

## LodType 枚举

LOD 类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Null |  |
| Two_Curved_Surface | 二曲面 |
| Vertex_Surface | 顶点曲面 |

## LookStateType枚举

- Kind: `enum`
- API name: `LookStateType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-LookStateType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `9f23cdf2ac5b32cfe53cb0cb9f3bca1cbd726824fa29424abc82b7959f2c83b8`

## LookStateType 枚举

可视状态类型

### 成员

| 成员 | 说明 |
| --- | --- |
| BACKFRONT | 后前 |
| DOWNUP | 下上 |
| FRONTBACK | 前后 |
| LEFTRIGHT | 左右 |
| RIGHTLEFT | 右左 |
| UPDOWN | 上下 |

## ModelOperType枚举

- Kind: `enum`
- API name: `ModelOperType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-ModelOperType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `4e6ea5f7ad65cdf62d716d442761efedef9f2fe4ebbdd2d9e3fb55a26a787078`

## ModelOperType 枚举

模型操作类型

### 成员

| 成员 | 说明 |
| --- | --- |
| AppendMdl | 模型添加 |
| DeleteMdl | 模型删除 |
| UpdateMdl | 模型更新 |

## ProjectorTexType枚举

- Kind: `enum`
- API name: `ProjectorTexType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-ProjectorTexType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `ab1f6a38878e98916ef8bdf26edcdc3ada2fdaf0f35ff48126e18dc2b2d44c47`

## ProjectorTexType 枚举

纹理 类型

### 成员

| 成员 | 说明 |
| --- | --- |
| ColorTex | 颜色纹理 |
| GifTex | Gif 图片纹理 |
| PictureTex | 图片纹理 |
| VideoTex | 视频纹理 |

## QualityType枚举

- Kind: `enum`
- API name: `QualityType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-QualityType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `338407f50690937b399a136c6979fc885d42e8c9a701d9a9a82a520418a3bb46`

## QualityType 枚举

显示质量类型

### 成员

| 成员 | 说明 |
| --- | --- |
| HighQuality | 高 |
| LowQuality | 低 |
| MiddleQuality | 标准 |

## SelectType枚举

- Kind: `enum`
- API name: `SelectType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-SelectType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `50c32216b4fe51e35ada80a514da9692664e16ed7c2e546448c7c8e44d3755f1`

## SelectType 枚举

交互编辑工具选择方式

### 成员

| 成员 | 说明 |
| --- | --- |
| Point_Select | 点选模式 |
| Rect_Select | 框选模式 |

## SWSideType枚举

- Kind: `enum`
- API name: `SWSideType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-SWSideType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `2c581457ad36bcac01c2ba51229837e69d9cb55eab9ef06aa2dccaf9a3dde57d`

## SWSideType 枚举

剖切参数

### 成员

| 成员 | 说明 |
| --- | --- |
| LEFT_Side | 切左边 |
| RIGHT_Side | 切右边 |

## TerrainAnalyzeType枚举

- Kind: `enum`
- API name: `TerrainAnalyzeType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-TerrainAnalyzeType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `e45ea19497c34344de9501aec27b3cd716793563abbe74951e065e350dde3baa`

## TerrainAnalyzeType 枚举

地形分析类型枚举

### 成员

| 成员 | 说明 |
| --- | --- |
| Aspect_Analyze | 坡向分析 |
| ColorTable_Set | 坡度坡向分层设色 |
| CutFill_Analyze | 填挖方计算 |
| CutLineFormFile_Show | 从文件读取色表信息显示图例 |
| CutLineOverlay_Show | 显示色表图例 |
| DynamicViewShed_Analyze | 动态可视域分析 |
| Flood_Analyze | 洪水淹没演示 |
| Point_Query | 单点地形参数查询 |
| SecLin_Show | 等高线显示 |
| Slope_Analyze | 坡度分析 |
| Unknown | 未知类型 |
| ViewShed_Analyze | 可视域分析 |
| Visible_Analyze | 两点通视性判断 |

## TrackCartoonType枚举

- Kind: `enum`
- API name: `TrackCartoonType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-TrackCartoonType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `6b2f0738a43729e4111fbb3b41d7b11120992a56d389f360162905aee89c20f8`

## TrackCartoonType 枚举

轨迹动画类型

### 成员

| 成员 | 说明 |
| --- | --- |
| TRACKALL | 动态点数据轨迹 |
| TRACKANALYSE | 轨迹分析 |
| TRACKFOLLOW | 轨迹追踪 |
| TRACKSHOW | 轨迹展示漫游 |
| TRACKWANDER | 轨迹漫游 |

## TurnType枚举

- Kind: `enum`
- API name: `TurnType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/10-MapGIS.SceneControl/MapGIS.Scene3D/4-TurnType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `6f3504a86dd671c722103b20c6932d1eea6c19b41b0b89cfde98523462068a9f`

## TurnType 枚举

模型转动类型

### 成员

| 成员 | 说明 |
| --- | --- |
| LayerTurn | 整个图层模型转动模式 |
| SingleTurn | 单个模型转动模式 |
