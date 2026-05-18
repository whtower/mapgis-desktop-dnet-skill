# MapGIS.Scene3D

- Assembly: `03-MapGIS.GeoMap`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.Scene3D命名空间

- Kind: `namespace`
- API name: `MapGIS.Scene3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/0-MapGIS.Scene3D%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `1e7985a62179b61207cc779fcfba4df7a8605561a63f91786fa16fd4fc3914af`

# MapGIS.Scene3D 命名空间

场景管理及可视化组件，主要提供了有关三维场景相关的操作，以及三维粒子效果等相关设置。

| 类 | 说明 |
| --- | --- |
| Affector | 粒子影响器基类 |
| BoxEmitter | 包围盒信息 |
| Camera | 相机 |
| ChartTheme3D | 统计专题图 |
| Emitter | 粒子发射器 |
| EnvLight | 环境灯光 |
| Fog | 雾效设置 |
| G3DLayer | 三维图层 |
| Group3DLayer | 三维组图层 |
| Label | 标注 |
| LabelLayer | 标注图层 |
| LinearAffector | 线型粒子影响器 |
| Model | 模型 |
| ModelCacheLayer | 缓存图层 |
| ModelLayer | 模型层 |
| Render3DElement |  |
| Scene | 三维场景 |
| SceneArgs | 场景参数 |
| SceneEventArgs | 场景事件参数 |
| SceneExceptionEventArgs | 场景提示信息事件参数 |
| Scenes | 场景列表 |
| SeachLight | 探照灯 |
| Select3DSet | 三维选择集 |
| Select3DSetItem | 三维选择项 |
| Server3DLayer | 三维服务图层 |
| Sky | 天空 |
| Terrain | 地形 |
| TerrainLayer | 地形图层 |
| Theme3D | 三维专题图基类 |
| Themes3D | 三维专题图集合 |
| UniqueTheme3D | 三维单值专题图 |
| Vector3DLayer | 矢量图层 |
| WaterElement | 水面特效元素 |

| 枚举 | 说明 |
| --- | --- |
| AffectorType | 粒子影响器类型 |
| Chart3DType | 统计专题图类型 |
| CutModelType | 模型切割类型 |
| DefParticleType | 粒子模版类型 |
| EmitterType | 粒子发射器类型 |
| FogMode | 雾效模式 |
| LabelOriginType | 标注的相对原点位置 |
| LightType | 灯光类型 |
| ModelDataType | 模型数据类型 |
| ModelRenderType | 模型渲染方式 |
| ProjectionType | 投影模式 |
| RenderFaceType | 粒子方向 |
| RenderType | 渲染类型 |
| SceneDetailLevel | 填充模式 |
| SceneMode | 场景模式 |
| StereoMode | 立体显示模式 |
| TerrainType | 地形的数据类型 |
| Theme3DType | 三维专题图类型 |

## Affector类

- Kind: `class`
- API name: `Affector`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Affector%E7%B1%BB.htm
- Content checksum: `12ce64ad339212c0c4009eabe3fa06c22dd45d303f5476e44ece610b78eed7cb`

## Affector 类

粒子影响器基类

构造函数： public Affector();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Type | AffectorType | 只读，获取粒子加速器类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| Save() | Byte[] 成功返回字节流数组 | 保存为二进制字节流 | 无 |

## BoxEmitter类

- Kind: `class`
- API name: `BoxEmitter`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-BoxEmitter%E7%B1%BB.htm
- Content checksum: `acfb0f5e6c4c176edc04b7c0a6fcc5e722fd10f6a33a47caee14d0dc4570e535`

## BoxEmitter 类

包围盒信息

| 父类 | 描述 |
| --- | --- |
| Emitter | 粒子发射器 |

构造函数： public BoxEmitter();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Angle | float | 可读写， 粒子可以偏移发射方向的最大角度 ( 从 MapGIS.Scene3D.Emitter 继承 ) |
| Direction | Dot3D | 可读写，粒子发射器方向 ( 从 MapGIS.Scene3D.Emitter 继承 ) |
| EmissionRate | float | 可读写，粒子发射器每秒发射粒子数 ( 从 MapGIS.Scene3D.Emitter 继承 ) |
| MaxDuration | float | 可读写，粒子发射器最小活动时间 ( 从 MapGIS.Scene3D.Emitter 继承 ) |
| MaxLiveTime | float | 可读写，粒子最大生存时间 ( 从 MapGIS.Scene3D.Emitter 继承 ) |
| MaxRepeatDelay | float | 可读写，粒子发射器重复发射最长延迟 ( 从 MapGIS.Scene3D.Emitter 继承 ) |
| MaxVelocity | float | 可读写，粒子发射最大速度 ( 从 MapGIS.Scene3D.Emitter 继承 ) |
| MinDuration | float | 可读写，粒子发射器最小活动时间 ( 从 MapGIS.Scene3D.Emitter 继承 ) |
| MinLiveTime | float | 可读写，粒子最小生存时间 ( 从 MapGIS.Scene3D.Emitter 继承 ) |
| MinRepeatDelay | float | 可读写，粒子发射器重复发射最短延迟 ( 从 MapGIS.Scene3D.Emitter 继承 ) |
| MinVelocity | float | 可读写，粒子发射最小速度 ( 从 MapGIS.Scene3D.Emitter 继承 ) |
| Offset | Dot3D | 可读写，设置粒子发射器相对场景节点位置 ( 从 MapGIS.Scene3D.Emitter 继承 ) |
| Type | EmitterType | 只读，重写 . 获取粒子发射器类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.Emitter 继承 ) | 无 |
| GetBoxInfo( ref float fWidth, ref float fHeight, ref float fDepth ) | 无 | 获取盒状粒子发射器参数 | fWidth ：宽度 fHeight ：高度 fDepth ：深度 |
| GetEndColour() | Color 成功返回颜色对象 | 获取粒子发射器结束颜色 ( 从 MapGIS.Scene3D.Emitter 继承 ) | 无 |
| GetStartColour() | Color 成功返回颜色对象 | 获取粒子发射器开始颜色 ( 从 MapGIS.Scene3D.Emitter 继承 ) | 无 |
| Save() | Byte[] 成功返回字节流数组 | 重写 . 保存为二进制字节流 | 无 |
| SetBoxInfo( float fWidth, float fHeight, float fDepth ) | 无 | 获取盒状粒子发射器参数 | fWidth ：宽度 fHeight ：高度 fDepth ：深度 |
| SetColourRange( Color color_start, Color color_end ) | 无 | 设置粒子发射器颜色 渐变起始颜色渐变结束颜色 ( 从 MapGIS.Scene3D.Emitter 继承 ) | color_start ：渐变起始颜色 color_end ：渐变结束颜色 |
| SetDurationRange( float duration_min, float duration_max ) | 无 | 设置粒子发射器活动时间 最小活动时间最大活动时间 ( 从 MapGIS.Scene3D.Emitter 继承 ) | duration_min ：最小活动时间 duration_max ：最大活动时间 |
| SetRepeatDelayRange( float repeat_delay_min, float repeat_delay_max ) | 无 | 设置粒子发射器延迟 最短延迟最大延迟 ( 从 MapGIS.Scene3D.Emitter 继承 ) | repeat_delay_min ：最短延迟 repeat_delay_max ：最大延迟 |
| SetTimeLiveRange( float time_live_min, float time_live_max ) | 无 | 设置粒子生存时间 最小生存时间最大生存时间 ( 从 MapGIS.Scene3D.Emitter 继承 ) | time_live_min ：最小生存时间 time_live_max ：最大生存时间 |
| SetVelocityRange( float velocity_min, float velocity_max ) | 无 | 设置粒子发射器速度 最小速度最大速度 ( 从 MapGIS.Scene3D.Emitter 继承 ) | velocity_min ：最小速度 velocity_max ：最大速度 |

## Camera类

- Kind: `class`
- API name: `Camera`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Camera%E7%B1%BB.htm
- Content checksum: `fbb17a3dcb5db01572a6535608548c1a824d7c6a446386e44c2df5adf75adcb3`

## Camera 类

相机

构造函数： public Camera();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AzimuthAngle | double | 可读写，方位角 |
| BankAngle | double | 可读写，旋摆角 |
| CutOutFlag | byte | 可读写，是否实体裁剪 |
| DetailType | SceneDetailLevel | 可读写，填充模式 |
| FarClip | double | 可读写，远平面 |
| Fov | double | 可读写， FOV 角 |
| Name | String | 可读写，名称 |
| NearClip | double | 可读写，近平面 |
| ProjectionType | ProjectionType | 可读写，投影模式 |
| TiltAngle | double | 可读写，高度角 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetBGLightColor() | Color 成功返回颜色对象 | 获取相机背景灯光 | 无 |
| GetPosition() | Dot3D 3D 点对象 | 获取相机位置 | 无 |
| SetBGLightColor ( Color clr ) | 无 | 设置相机背景灯光 | clr ：颜色 |
| SetPosition ( Dot3D pnt ) | 无 | 设置相机位置 | pnt ： 3D 点对象 |

### 示例

#### SetBGLightColor 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; using MapGIS.GeoObjects.Geometry3D; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects; // 初始化相机对象 Camera ca = new Camera(); // 获取场景视图中的相机对象，视图控件须先在 form 创建 this .sceneCtrl.GetCamera( ref ca); // 设置相机背景光 ca.SetBGLightColor(System.Drawing.Color.Green); // 填充模式 ca.DetailType = SceneDetailLevel.SDL_WIREFRAME; // 投影模式 ca.ProjectionType = ProjectionType.PT_PERSPECTIVE; // 近平面 ca.NearClip = 127560.2744140625; // 远平面 ca.FarClip = 250125472; // 设置方位角 ca.AzimuthAngle = 30; // 设置高度角 ca.TiltAngle = 10; // 获取控件中相机的位置 Dot3D d3 = ca.GetPosition(); // 重新设置相机的位置 x d3.X = 119; // 重新设置相机的位置 y d3.Y = 20; // 相机高度 d3.Z = 100000; // 设置相机位置 ca.SetPosition(d3); // 设置场景视图中的相机属性 this .sceneCtrl.SetCamera(ca); |  |

#### SetPosition 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; private void 相机设置 ToolStripMenuItem_Click( object sender, EventArgs e) { Camera ca = new Camera(); // 获取场景视图中的相机对象，视图控件须先在 form 创建 sc.GetCamera( ref ca); // 设置相机背景光 ca.SetBGLightColor(System.Drawing.Color.Empty); // 填充模式 ca.DetailType = SceneDetailLevel.SDL_WIREFRAME; // 投影模式 ca.ProjectionType = ProjectionType.PT_PERSPECTIVE; // 近平面 ca.NearClip = 127560.2744140625; // 远平面 ca.FarClip = 250125472; // 设置方位角 ca.AzimuthAngle = 30; // 设置高度角 ca.TiltAngle = 10; // 获取控件中相机的位置 Dot3D d3 = ca.GetPosition(); // 重新设置相机的位置 x d3.X = 119; // 重新设置相机的位置 y d3.Y = 20; // 相机高度 d3.Z = 100000; // 设置相机位置 ca.SetPosition(d3); // 设置场景视图中的相机属性 sc.SetCamera(ca); } |  |

## ChartTheme3D类

- Kind: `class`
- API name: `ChartTheme3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-ChartTheme3D%E7%B1%BB.htm
- Content checksum: `86372008ba0a2e5f95e2f9e59c34c47c9f1e6cedc2dd46370f8bc0844e597cca`

## ChartTheme3D 类

统计专题图

| 父类 | 描述 |
| --- | --- |
| Theme3D | 三维专题图基类 |

构造函数： public ChartTheme3D();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ChartTypeWraper | Chart3DType | 可读写，统计专题图类型 |
| Count | int | 只读，统计专题图信息项数目 |
| IsBaseTheme | bool | 只读，重写 . 是否是单值或者分段专题图 |
| Name | string | 可读写，专题图名称 ( 从 MapGIS.Scene3D.Theme3D 继承 ) |
| themeRepresentInfo | ChartThemeRepresentInfo | 可读写，统计专题图尺寸 \ 角度信息 |
| Type | Theme3DType | 只读，重写 . 专题图类型 |
| Visible | bool | 可读写，专题图可见性 ( 从 MapGIS.Scene3D.Theme3D 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AppendChartItem ( ChartThemeInfo themeInfo ) | bool 成功返回 True, 失败返回 Flase | 添加统计图专题图的每一项的信息 | themeInfo ：统计图专题图信息 |
| Clear() | bool 成功返回 True, 失败返回 Flase | 清除信息 | 无 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.Theme3D 继承 ) | 无 |
| ExchangeItem( int index1, int index2 ) | bool 成功返回 True, 失败返回 Flase | 根据索引交换对应项的信息 | index1 ：待交换的项目索引 index2 ：待交换的项目索引 |
| FromXML( string strXML ) | bool 成功返回 True, 失败返回 Flase | 重写 . 从 XML 导入 | strXML ： XML 的路径 |
| GetCovering( Rect rc ) | Covering 成功返回 Covering 对象 | 重写 . 获取包含指定范围内的指定依附层 | rc ：指定范围 |
| GetDefaultInfo( G3DLayer layer ) | ChartThemeRepresentInfo 成功返回统计专题图图形参数类对象 | 获取三维统计专题图默认参数 | layer ：传入所附属的矢量图层 |
| GetItem( int index ) | ChartThemeInfo 成功返回统计专题图信息对象 | 根据索引得到对应项信息 | index ：项目索引 |
| GetLabels( Rect rc ) | LabelSet 成功返回标注集合 LabelSet 对象 | 获取包含指定范围内所有标注 ( 从 MapGIS.Scene3D.Theme3D 继承 ) | rc ：指定范围 |
| GetModels( Rect rc ) | ModelSet 成功返回模型几何对象 | 重写 . 获取包含指定范围内的所有模型或矢量几何 | rc ：指定范围 |
| GetProperty( string name ) | object 成功返回属性值 | 重载 . 获得指定名称的属性值 ( 引用 ) 属性名称 ( 从 MapGIS.Scene3D.Theme3D 继承 ) | name ：属性名称 |
| GetProperty( string name, ref object val ) | bool 成功返回 true ，失败返回 false | 重载 . 获得指定名称的属性值 ( 引用 ) 属性名称 ( 从 MapGIS.Scene3D.Theme3D 继承 ) | name ：属性名称 val ：【输出】属性值 |
| GetTerrain( Rect rc ) | Terrain 成功返回地形类对象 | 获取包含指定范围内地形 ( 从 MapGIS.Scene3D.Theme3D 继承 ) | rc ：指定范围 |
| IndexOf( string strItemExpression ) | int 成功返回项的索引值，失败返回小于或等于 0 | 根据值得到索引项索引 | strItemExpression ：项的表达式名称 |
| InsertItem( int index, ChartThemeInfo themeInfo ) | bool 成功返回 True, 失败返回 Flase | 在指定位置插入统计图专题图的每一项的信息 插入的位置统计图专题图信息 | index ：插入的位置 themeInfo ：统计图专题图信息 |
| Remove( int index ) | bool 成功返回 True, 失败返回 Flase | 移除指定位置统计图专题图的每一项的信息 | index ：移除的位置 |
| SetItem( int index, ChartThemeInfo newVal ) | bool 成功返回 True, 失败返回 Flase | 设置指定索引处的字段表达式的信息 | index ：项索引 newVal ：项信息 |
| SetProperty( string name, object val ) | bool 成功返回 True, 失败返回 Flase | 设置指定名称的属性值 ( 从 MapGIS.Scene3D.Theme3D 继承 ) | name ：属性名称 val ：属性值 |
| ToXML() | String 成功返回 XML | 重写 . 导出 XML | 无 |

### 示例

#### AppendChartItem 方法示例

| C# |
| --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry3D; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; Scene scene = null ; // 二维图层 Vector3DLayer v3Dlayer = null ; // 初始化矢量图层对象 v3Dlayer = new Vector3DLayer(); // 设置矢量图层数据 Url v3Dlayer.URL = "gdbp://MapGisLocal/ 平台基础示例数据 /ds/ 武汉市区 /sfcls/ 城市植被 " ; // 设置图层显示名称 v3Dlayer.Name = "hnerweiLayer" ; // 设置图层状态 v3Dlayer.State = LayerState.Visible; // 初始化场景对象 scene = new Scene(); // 添加图层到场景对象中 scene.Append(v3Dlayer); // 场景添加到场景控件用于显示 this .sceneCtrl.Append(scene); ChartTheme3D chartTheme = new ChartTheme3D(); ChartThemeInfo chartThemeInfo = null ; ChartThemeInfo chartThemeInfo1 = null ; // 构建统计图图形信息 chartThemeInfo = new ChartThemeInfo(); chartThemeInfo.Caption = "zondy" ; chartThemeInfo.Expression = "mpArea" ; chartThemeInfo.IsVisible = true ; RegInfo rInfo = new RegInfo(); rInfo.FillClr = 3; rInfo.Ovprnt = true ; chartThemeInfo.GeoInfo = rInfo; chartThemeInfo1 = new ChartThemeInfo(); chartThemeInfo1.Caption = "zondy1" ; chartThemeInfo1.Expression = "ID" ; chartThemeInfo1.IsVisible = true ; RegInfo rInfo1 = new RegInfo(); rInfo1.FillClr = 4; rInfo1.Ovprnt = true ; chartThemeInfo1.GeoInfo = rInfo1; // 构建 chartTheme.ChartTypeWraper = Chart3DType.Type_3DPieModel; // 统计图名称 chartTheme.Name = " 城市植被 " ; // 配置统计图样式等信息 ChartThemeRepresentInfo chartThemeRepresentInfo = null ; chartThemeRepresentInfo = new ChartThemeRepresentInfo(); // 小数位数 chartThemeRepresentInfo.DigitLabel = 1; // 实际值 chartThemeRepresentInfo.FormatLabel = ChartLabelFormat.Value; // 各饼图采用相同大小 chartThemeRepresentInfo.PieSizeFixFlag = 1; // 饼图最小半径 chartThemeRepresentInfo.MinRadius = 5; // 设计统计图样式 chartTheme.themeRepresentInfo = chartThemeRepresentInfo; // 添加统计题图的字段表达式信息 chartTheme.AppendChartItem(chartThemeInfo); chartTheme.AppendChartItem(chartThemeInfo1); Themes3D themes3D = v3Dlayer.Get3DThemes(); themes3D.Append(chartTheme); |

## Emitter类

- Kind: `class`
- API name: `Emitter`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Emitter%E7%B1%BB.htm
- Content checksum: `4d3e737ad8cc59cbefdc91d17c2e02aed75ae33d851c900ed75f8f7d1baa15fd`

## Emitter 类

粒子发射器

构造函数： public Emitter();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Angle | float | 可读写， 粒子可以偏移发射方向的最大角度 |
| Direction | Dot3D | 可读写，粒子发射器方向 |
| EmissionRate | float | 可读写，粒子发射器每秒发射粒子数 |
| MaxDuration | float | 可读写，粒子发射器最小活动时间 |
| MaxLiveTime | float | 可读写，粒子最大生存时间 |
| MaxRepeatDelay | float | 可读写，粒子发射器重复发射最长延迟 |
| MaxVelocity | float | 可读写，粒子发射最大速度 |
| MinDuration | float | 可读写，粒子发射器最小活动时间 |
| MinLiveTime | float | 可读写，粒子最小生存时间 |
| MinRepeatDelay | float | 可读写，粒子发射器重复发射最短延迟 |
| MinVelocity | float | 可读写，粒子发射最小速度 |
| Offset | Dot3D | 可读写，设置粒子发射器相对场景节点位置 |
| Type | EmitterType | 只读，重写 . 获取粒子发射器类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetEndColour() | Color 成功返回颜色对象 | 获取粒子发射器结束颜色 | 无 |
| GetStartColour() | Color 成功返回颜色对象 | 获取粒子发射器开始颜色 | 无 |
| Save() | Byte[] 成功返回字节流数组 | 重写 . 保存为二进制字节流 | 无 |
| SetColourRange( Color color_start, Color color_end ) | 无 | 设置粒子发射器颜色 渐变起始颜色渐变结束颜色 | color_start ：渐变起始颜色 color_end ：渐变结束颜色 |
| SetDurationRange( float duration_min, float duration_max ) | 无 | 设置粒子发射器活动时间 最小活动时间最大活动时间 | duration_min ：最小活动时间 duration_max ：最大活动时间 |
| SetRepeatDelayRange( float repeat_delay_min, float repeat_delay_max ) | 无 | 设置粒子发射器延迟 最短延迟最大延迟 | repeat_delay_min ：最短延迟 repeat_delay_max ：最大延迟 |
| SetTimeLiveRange( float time_live_min, float time_live_max ) | 无 | 设置粒子生存时间 最小生存时间最大生存时间 | time_live_min ：最小生存时间 time_live_max ：最大生存时间 |
| SetVelocityRange( float velocity_min, float velocity_max ) | 无 | 设置粒子发射器速度 最小速度最大速度 | velocity_min ：最小速度 velocity_max ：最大速度 |

## EnvLight类

- Kind: `class`
- API name: `EnvLight`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-EnvLight%E7%B1%BB.htm
- Content checksum: `b2f7e99f608f745e6afc4397377c4b477b38e0db4308a137e7c072c50c4ee81d`

## EnvLight 类

环境灯光

构造函数： public EnvLight();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetColor() | Color 成功返回颜色对象 | 获取环境光颜色 | 无 |
| SetColor ( Color clr ) | 无 | 设置环境光颜色 | clr ：颜色 |

## Fog类

- Kind: `class`
- API name: `Fog`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Fog%E7%B1%BB.htm
- Content checksum: `e2b921c12668530793df69cd5fd0860938ade8c7fb44cd390980ba4ab1c8332e`

## Fog 类

雾效设置

构造函数： public Fog ();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Density | double | 可读写，浓度系数 |
| End | double | 可读写，结束 |
| Mode | FogMode | 可读写，雾效类型 |
| Start | double | 可读写，开始 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetColor() | Color 成功返回颜色对象 | 获取 雾效 颜色 | 无 |
| SetColor ( Color clr ) | 无 | 设置 雾效 颜色 | clr ：颜色 |

### 示例

#### SetColor 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; using MapGIS.GeoObjects.Geometry3D; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; using MapGIS.GeoObjects; // 初始化雾效对象 Fog fg = new Fog(); // 获取场景控件的雾效对象 this .sceneCtrl.GetFog( ref fg); // 设置雾效浓度系数 fg.Density = 0.01; // 设置雾效开始 fg.Start = 0.01; // 设置雾效结束 fg.End = 1; // 设置雾效类型 fg.Mode = FogMode.FOG_EXP; // 设置雾效颜色 fg.SetColor(System.Drawing.Color.LightBlue); // 设置场景视图雾效，场景视图控件须先添加到 form 窗体 this .sceneCtrl.SetFog(fg); |  |

## G3DLayer类

- Kind: `class`
- API name: `G3DLayer`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-G3DLayer%E7%B1%BB.htm
- Content checksum: `23a564ae04fc3eba696a8a4317f535e46506d00939635f5fc36cadc5b41ab83b`

## G3DLayer 类

三维图层

| 父类 | 描述 |
| --- | --- |
| DocumentItem | 地图文档元素基类 |

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| m_isFree | bool | 是否释放 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ClsType | XClsType | 只读，获取类类型 |
| DataSourceType | ConnectType | 只读，获取数据源类型 |
| DocItemType | DocItemType | 只读，获取项类型 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| GeometryType | GeomType | 只读，获取几何类型 |
| IsValid | bool | 只读，是否有效 |
| Name | string | 可读写，图层名称 |
| Parent | DocumentItem | 可读写，父项 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| PropertySet | PropertySet | 只读，获得该存储对应的一个属性集实例 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| State | LayerState | 可读写，图层状态 |
| Type | G3DLayerType | 只读，获取图层类型 |
| URL | string | 可读写，图层 URL |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AttachData ( IBasCls cls ) | bool 成功返回 true ，失败返回 flase | 附加外部数据 | cls ：外部数据对象 |
| Clear() | bool 成功返回 true ，失败返回 flase | 清空属性存储 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| Clone () | G3DLayer 成功返回克隆之后的图层 | 复制图层 | 无 |
| ConnectData () | bool 成功返回 true ，失败返回 flase | 连接数据 | 无 |
| DelProperty( string name ) | bool 成功返回 true ，失败返回 flase | 删除指定名称的属性 , 如不支持删除则返回 false ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 |
| DetachData () | bool 成功返回 true ，失败返回 flase | 附加解除 | 无 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| FromXML( string strXML ) | int 成功返回值大于 0 | 保存 xml 结点 | strXML ： XML 文件路径 |
| GetCovering( Rect rc, ref Covering cover ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的指定依附层 | rc ： 指定范围 cover ：【输出】 指定依附层对象 |
| GetData () | IBasCls 成功返回外部数据对象 | 获取数据 | 无 |
| GetDocItemType () | DocItemType 成功返回图层类型 | 获取图层类型 | 无 |
| GetExtent () | Rect3D 成功返回图层范围 | 获取图层范围 | 无 |
| GetLabels ( Rect rc, ref LabelSet labels ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内所有标注 | rc ：指定矩形范围 labels ：【输出】 指定范围标注对象 |
| GetLayerInstance( IntPtr handle ) | G3DLayer 成功返回三维图层对象 | 获取三维图层实例 | handle ：非托管对象指针 |
| GetLayerRenderIndex () | int 成功返回图层索引号 | 获取三维图层渲染索引号 | 无 |
| GetLODLevel ( ref int lBeginLevel, ref int lEndLevel ) | bool 成功返回 true ，失败返回 flase | 获取起止 LOD 级别 | lBeginLevel ：【输出】起始 LOD 级别 lEndLevel ：【输出】终止 LOD 级别 |
| GetModels ( Rect rc, ref ModelSet geoms ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的所有模型或矢量几何 | rc ：矩形范围 geoms ：【输出】 指定范围模型或矢量几何对象 |
| GetProperty ( string name ) | object 成功返回属性值 | 重载 . 重写 . 获得指定名称的属性值 | name ： 属性名称 |
| GetProperty( string name, ref object val ) | bool 成功返回 true ，失败返回 flase | 重载 . 重写 . 获得指定名称的属性值 | name ： 属性名称 object ：【输出】指定属性名称的属性值 |
| GetPropertyEx( string key ) | string 返回扩展属性值 | 获取扩展属性 | key ：扩展属性子键 |
| GetSRS () | SRefData 成功返回图层参照系 | 获取图层参照系 | 无 |
| GetSRSIndex( ref ElpTransParam directParam, ref ElpTransParam reverseParam ) | int 成功返回值大于 0 | 获取椭球投影转换参数 | directParam ：【输出】正面投影参数 reverseParam ：【输出】背面投影参数 |
| GetTerrain ( Rect rc, ref Terrain terrain ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的地形 | rc ：矩形范围 terrain ：【输出】 指定范围地形对象 |
| SetExtent ( Rect3D box ) | bool 成功返回 true ，失败返回 flase | 设置图层范围 | box ：图层范围 |
| SetLODLevel( int lBeginLevel, int lEndLevel ) | bool 成功返回 true ，失败返回 flase | 设置起止 LOD 级别 | lBeginLevel ：起始 LOD 级别 lEndLevel ：终止 LOD 级别 |
| SetProperty( string name, object val ) | bool 成功返回 true ，失败返回 flase | 重写 . 设置指定名称的属性值 | name ： 属性名称 val ： 属性值 |
| SetPropertyEx( string key, string value ) | 无 | 设置扩展属性 | key ：扩展属性子键 value ：扩展属性值 |
| SetSRS( SRefData srefData ) | bool 成功返回 true ，失败返回 flase | 设置图层参照系 | srefData ：图层参照系 |
| SetSRSIndex( ElpTransParam directParam, ElpTransParam reverseParam ) | int 成功返回值大于 0 | 设置椭球投影转换参数 | directParam ：正面投影参数 reverseParam ：背面投影参数 |
| ToXML | string 成功返回 XML 文件路径 | 保存 xml 结点 | 无 |

### 示例

#### AttachData 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 建筑模型 " ); if (rtn) { rtn = false ; G3DLayer layer = new ModelLayer(); layer.Name = " 景观 " ; layer.State = LayerState.Visible; rtn = layer.AttachData(sfcls); if (rtn) { MessageBox.Show( " 导入成功 " ); } else MessageBox.Show( " 导入失败 " ); sfcls.Close(); } |  |

#### Clone 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 三维景观建模 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); // 获取索引为 0 的场景 scene = scenes.GetScene(0); int count = scene.LayerCount; if (count <= 0) return ; G3DLayer layer = scene.GetLayer(0); G3DLayer clone = layer.Clone(); if (clone != null ) { MessageBox.Show( " 克隆成功 " ); } else { MessageBox.Show( " 克隆失败 " ); } |  |

#### ConnectData 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 建筑模型 " ); if (rtn) { rtn = false ; G3DLayer layer = new ModelLayer(); layer.URL = sfcls.URL; rtn = layer.ConnectData(); if (rtn) { MessageBox.Show( " 导入成功 " ); } else MessageBox.Show( " 导入失败 " ); sfcls.Close(); |  |

#### DetachData 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 建筑模型 " ); if (rtn) { rtn = false ; G3DLayer layer = new ModelLayer(); layer.Name = " 景观 " ; layer.State = LayerState.Visible; rtn = layer.AttachData(sfcls); if (rtn) { MessageBox.Show( " 导入成功 " ); rtn = layer.DetachData(); if (rtn) { MessageBox.Show( " 解除成功 " ); } else MessageBox.Show( " 解除失败 " ); } else MessageBox.Show( " 导入失败 " ); sfcls.Close(); |  |

#### GetData 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 三维景观建模 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); if (scenes.Count <= 0) return ; scene = scenes.GetScene(0); if (scene.LayerCount <= 0) return ; G3DLayer layer = scene.GetLayer(0); IBasCls ibs = layer.GetData(); if (ibs != null ) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); } else MessageBox.Show( " 文档打开失败 " ); |  |

#### GetDocItemType 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 三维景观建模 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); scene = scenes.GetScene(0); G3DLayer layer = scene.GetLayer(0); DocItemType type = layer.GetDocItemType(); MessageBox.Show( " 类型为 :" +type); } else MessageBox.Show( " 文档打开失败 " ); |  |

#### GetExtent 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 三维景观建模 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); scene = scenes.GetScene(0); G3DLayer layer = scene.GetLayer(0); Rect3D rect3d = layer.GetExtent(); if (rect3d != null ) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); } else MessageBox.Show( " 文档打开失败 " ); |  |

#### GetLabels 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 地图文档 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); scene = scenes.GetScene(0); // 加载注记图层 G3DLayer layer = scene.GetLayer(0); Rect3D rect3d = layer.GetExtent(); Rect rect = new Rect(200, 800, 300, 1000); LabelSet labels = new LabelSet(); bool rtn = layer.GetLabels(rect, ref labels); if (rtn) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); } else MessageBox.Show( " 文档打开失败 " ); |  |

#### GetLayerRenderIndex 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 三维景观建模 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); scene = scenes.GetScene(0); G3DLayer layer = scene.GetLayer(0); int index = layer.GetLayerRenderIndex(); if (index >= 0) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); } else MessageBox.Show( " 文档打开失败 " ); |  |

#### GetLODLevel 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 三维景观建模 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); scene = scenes.GetScene(0); G3DLayer layer = scene.GetLayer(0); int lBeginLevel = 0; int EndLevel = 0; bool rtn = layer.GetLODLevel( ref lBeginLevel, ref EndLevel); if (rtn) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); } else MessageBox.Show( " 文档打开失败 " ); |  |

#### GetModels 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 三维景观建模 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); scene = scenes.GetScene(0); G3DLayer layer = scene.GetLayer(0); ModelSet geoms = new ModelSet(); Rect rect = new Rect(50, 50, 60, 60); bool rtn = layer.GetModels(rect, ref geoms); if (rtn) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); } else MessageBox.Show( " 文档打开失败 " ); |  |

#### GetProperty(String) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 三维景观建模 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); scene = scenes.GetScene(0); G3DLayer layer = scene.GetLayer(0); string name = "mpArea" ; object ob = layer.GetProperty(name); if (ob != null ) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); } else MessageBox.Show( " 文档打开失败 " ); |  |

#### GetSRS 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 三维景观建模 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); scene = scenes.GetScene(0); G3DLayer layer = scene.GetLayer(0); SRefData srefDate = layer.GetSRS(); if (srefDate != null ) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); } else MessageBox.Show( " 文档打开失败 " ); |  |

#### GetTerrain 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; DataBase gdb = null ; Server svr = new Server(); // 连接数据源，打开数据库 bool rtnCon = svr.Connect( "MapGisLocal" , "" , "" ); gdb = svr.OpenGDB( " 示例数据 " ); RasterDataSet _RasterDataSet = new RasterDataSet(gdb); bool rtn = _RasterDataSet.Open( " 中国晕眩图 " , RasAccessType.RasAccessType_ReadOnly); G3DLayer layer = new TerrainLayer(); bool rtn2 = layer.AttachData(_RasterDataSet); Rect3D rect3d = layer.GetExtent(); Rect rect = new Rect(200, 800, 300, 1000); int rNum = 100; int cNum = 100; Terrain terrain = new Terrain(rNum, cNum); bool rtn1 = layer.GetTerrain(rect, ref terrain); if (rtn1) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); gdb.Close(); svr.DisConnect(); |  |

#### SetExtent 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry3D; DataBase gdb = null ; Server svr = new Server(); // 连接数据源，打开数据库 bool rtnCon = svr.Connect( "MapGisLocal" , "" , "" ); if (rtnCon) { gdb = svr.OpenGDB( " 示例数据 " ); RasterDataSet _RasterDataSet = new RasterDataSet(gdb); bool rtn = _RasterDataSet.Open( " 中国晕眩图 " , RasAccessType.RasAccessType_ReadOnly); G3DLayer layer = new TerrainLayer(); bool rtn2 = layer.AttachData(_RasterDataSet); Rect3D box = new Rect3D(-800, 200, 10, 200, 1700, 100); // 设置图层范围 bool rtn3 = layer.SetExtent(box); if (rtn3) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); gdb.Close(); |  |

## Group3Dlayer类

- Kind: `class`
- API name: `Group3Dlayer`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Group3Dlayer%E7%B1%BB.htm
- Content checksum: `82e00f36d81ee149e3df9313b82f48b52984b4483d2332b70048097fbfeee842`

## Group3Dlayer 类

三维组图层

| 父类 | 描述 |
| --- | --- |
| G3DLayer | 三维图层 |

构造函数： public Group3Dlayer();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| m_isFree | bool | 是否释放 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ClsType | XClsType | 只读，获取类类型 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| Count | int | 只读，图层个数 |
| DataSourceType | ConnectType | 只读，获取数据源类型 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| DocItemType | DocItemType | 只读，获取项类型 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| GeometryType | GeomType | 只读，获取几何类型 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| IsValid | bool | 只读，是否有效 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| Name | string | 可读写，图层名称 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| Parent | DocumentItem | 可读写，父项 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| PropertySet | PropertySet | 只读，获得该存储对应的一个属性集实例 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| State | LayerState | 可读写，图层状态 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| Type | G3DLayerType | 只读，获取图层类型 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| URL | string | 可读写，图层 URL ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append( G3DLayer layer ) | int 成功返回添加的位置，失败返回 -1 | 添加图层 | layer ：向组图层中添加的图层 |
| AttachData( IBasCls cls ) | bool 成功返回 true ，失败返回 flase | 附加外部数据 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | cls ：外部数据对象 |
| Clear() | bool 成功返回 true ，失败返回 flase | 清空属性存储 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| Clone() | G3DLayer 成功返回克隆之后的图层 | 复制图层 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | 无 |
| ConnectData() | bool 成功返回 true ，失败返回 flase | 连接数据 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | 无 |
| DelProperty( string name ) | bool 成功返回 true ，失败返回 flase | 删除指定名称的属性 , 如不支持删除则返回 false ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 |
| DetachData() | bool 成功返回 true ，失败返回 flase | 附加解除 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | 无 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| DragIn( int index, G3DLayer layer ) | int 成功返回值大于 0 ，失败返回小于等于 0 | 拽入图层 | index ：拽入的位置 layer ：拽入的图层 |
| DragOut( G3DLayer layer ) | int 成功返回值大于 0 ，失败返回小于等于 0 | 拽出图层 | layer ：三维图层 |
| FromXML( string strXML ) | int 成功返回值大于 0 | 保存 xml 结点 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | strXML ： XML 文件路径 |
| GetCovering( Rect rc, ref Covering cover ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的指定依附层 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | rc ： 指定范围 cover ：【输出】 指定依附层对象 |
| GetData() | IBasCls 成功返回外部数据对象 | 获取数据 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | 无 |
| GetDocItemType() | DocItemType 成功返回图层类型 | 获取图层类型 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | 无 |
| GetExtent() | Rect3D 成功返回图层范围 | 获取图层范围 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | 无 |
| GetLabels( Rect rc, ref LabelSet labels ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内所有标注 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | rc ：指定矩形范围 labels ：【输出】 指定范围标注对象 |
| GetLayer( int index ) | G3DLayer 成功返回三维图层，失败返回 null | 根据图层在当前组的位置获取图层 | index ：在当前组的位置 |
| GetLayerRenderIndex() | int 成功返回图层索引号 | 获取三维图层渲染索引号 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | 无 |
| GetLODLevel( ref int lBeginLevel, ref int lEndLevel ) | bool 成功返回 true ，失败返回 flase | 获取起止 LOD 级别 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | lBeginLevel ：【输出】起始 LOD 级别 lEndLevel ：【输出】终止 LOD 级别 |
| GetModels( Rect rc, ref ModelSet geoms ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的所有模型或矢量几何 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | rc ：矩形范围 geoms ：【输出】 指定范围模型或矢量几何对象 |
| GetProperty( string name ) | object 成功返回属性值 | 重载 . 重写 . 获得指定名称的属性值 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ： 属性名称 |
| GetProperty( string name, ref object val ) | bool 成功返回 true ，失败返回 flase | 重载 . 重写 . 获得指定名称的属性值 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ： 属性名称 object ：【输出】指定属性名称的属性值 |
| GetPropertyEx( string key ) | string 返回扩展属性值 | 获取扩展属性 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | key ：扩展属性子键 |
| GetSRS() | SRefData 成功返回图层参照系 | 获取图层参照系 | 无 |
| GetSRSIndex( ref ElpTransParam directParam, ref ElpTransParam reverseParam ) | int 成功返回值大于 0 | 获取椭球投影转换参数 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | directParam ：【输出】正面投影参数 reverseParam ：【输出】背面投影参数 |
| GetTerrain( Rect rc, ref Terrain terrain ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的地形 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | rc ：矩形范围 terrain ：【输出】 指定范围地形对象 |
| IndexOf( G3DLayer layer ) | int 成功返回图层在当前组中的位置 | 根据图层获得在当前组中的位置 | layer ：图层 |
| Insert( int index, G3DLayer layer ) | int 成功返回 1 ，失败返回 -1 | 插入图层 | index ：插入的图层位置 layer ：向组图层中插入的图层 |
| Move( int fromIndex, int toIndex ) | bool 成功返回 true ，失败返回 flase | 将图层从 fromIndex 移至 toIndex | fromIndex ：移动的图层对应起始位置 toIndex ：移动的图层对应终止位置 |
| MoveToBottom( int index ) | bool 成功返回 true ，失败返回 flase | 移动图层到最下面 ( 最先绘制 ) | index ：移动的图层对应位置 |
| MoveToDown( int index ) | bool 成功返回 true ，失败返回 flase | 下移图层 | index ：移动的图层对应位置 |
| MoveToTop( int index ) | bool 成功返回 true ，失败返回 flase | 移动图层到最上面 ( 最后绘制 ) | index ：移动的图层对应位置 |
| MoveToUp( int index ) | bool 成功返回 true ，失败返回 flase | 上移图层 | index ：移动的图层对应位置 |
| Remove( int fromIndex, int count ) | bool 成功返回 true ，失败返回 flase | 重载 . 移除图层 | fromIndex ：移除的起始位置 count ：移除图层的个数 |
| Remove( int index ) | bool 成功返回 true ，失败返回 flase | 重载 . 移除图层 | index ：当前组中删出的图层的位置 |
| Remove( G3DLayer layer ) | bool 成功返回 true ，失败返回 flase | 重载 . 移除图层 | layer ：移除的图层 |
| RemoveAll() | bool 成功返回 true ，失败返回 flase | 移除当前组的所有图层 | 无 |
| SetExtent( Rect3D box ) | bool 成功返回 true ，失败返回 flase | 设置图层范围 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | box ：图层范围 |
| SetLODLevel( int lBeginLevel, int lEndLevel ) | bool 成功返回 true ，失败返回 flase | 设置起止 LOD 级别 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | lBeginLevel ：起始 LOD 级别 lEndLevel ：终止 LOD 级别 |
| SetProperty( string name, object val ) | bool 成功返回 true ，失败返回 flase | 设置指定名称的属性值 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ： 属性名称 val ： 属性值 |
| SetPropertyEx( string key, string value ) | 无 | 设置扩展属性 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | key ：扩展属性子键 value ：扩展属性值 |
| SetSRS( SRefData srefData ) | bool 成功返回 true ，失败返回 flase | 设置图层参照系 | srefData ：图层参照系 |
| SetSRSIndex( ElpTransParam directParam, ElpTransParam reverseParam ) | int 成功返回值大于 0 | 设置椭球投影转换参数 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | directParam ：正面投影参数 reverseParam ：背面投影参数 |
| ToXML | string 成功返回 XML 文件路径 | 保存 xml 结点 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event Group3DLayer.InsertLayerHandle InsertLayer | 插入图层事件 | FromIndex ：获取起始索引 GroupLayer ：获取组图层对象 Index ：获取操作图层的索引 InsertedLayer ：获取插入的图层对象 RemovedLayer ：获取删除的图层对象 ToIndex ：获取目的索引 |
| public event Group3DLayer.MoveLayerHandle MoveLayer | 移动图层事件 | FromIndex ：获取起始索引 GroupLayer ：获取组图层对象 Index ：获取操作图层的索引 InsertedLayer ：获取插入的图层对象 RemovedLayer ：获取删除的图层对象 ToIndex ：获取目的索引 |
| public event G3DLayer.PropertyChangeHandle PropertyChanged | 属性改变事件 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | Layer ：获取图层对象 PropertyName ：获取属性名称 PropertyValue ：获取属性值 |
| public event Group3DLayer.RemoveLayerHandle RemoveLayer | 移除图层事件 | FromIndex ：获取起始索引 GroupLayer ：获取组图层对象 Index ：获取操作图层的索引 InsertedLayer ：获取插入的图层对象 RemovedLayer ：获取删除的图层对象 ToIndex ：获取目的索引 |

## LabelLayer类

- Kind: `class`
- API name: `LabelLayer`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-LabelLayer%E7%B1%BB.htm
- Content checksum: `a7d622ee71e7f8d756a2b6fde4769a6a240d57c9147d218e988ddcf2621050ed`

## LabelLayer 类

标注图层

| 父类 | 描述 |
| --- | --- |
| G3DLayer | 三维图层 |

构造函数： public LabelLayer();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| m_isFree | bool | 是否释放 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ClsType | XClsType | 只读，获取类类型 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| DataSourceType | ConnectType | 只读，获取数据源类型 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| DocItemType | DocItemType | 只读，获取项类型 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| GeometryType | GeomType | 只读，获取几何类型 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| IsValid | bool | 只读，是否有效 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| Name | string | 可读写，图层名称 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| Parent | DocumentItem | 可读写，父项 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| PropertySet | PropertySet | 只读，获得该存储对应的一个属性集实例 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| State | LayerState | 可读写，图层状态 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| SymbolScale | double | 可读写，符号缩放比 |
| Type | G3DLayerType | 只读，获取图层类型 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| URL | string | 可读写，图层 URL( 从 MapGIS.Scene3D.G3DLayer 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AttachData( IBasCls bascls ) | bool 成功返回 true ，失败返回 flase | 重写，关联数据 | bascls ：基础类对象 |
| Clear() | bool 成功返回 true ，失败返回 flase | 清空属性存储 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| Clone() | G3DLayer 成功返回克隆之后的图层 | 重写，复制图层 | 无 |
| ConnectData() | bool 成功返回 true ，失败返回 flase | 重写，连接数据 | 无 |
| DelProperty( string name ) | bool 成功返回 true ，失败返回 flase | 删除指定名称的属性 , 如不支持删除则返回 false ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 |
| DetachData() | bool 成功返回 true ，失败返回 flase | 重写，断开连接 | 无 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| FromXML( string strXML ) | int 成功返回值大于 0 | 重写，保存 xml 结点 | strXML ： XML 文件路径 |
| GetCovering( Rect rc, ref Covering cover ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的指定依附层 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | rc ： 指定范围 cover ：【输出】 指定依附层对象 |
| GetData() | IBasCls 成功返回外部数据对象 | 重写 . 获取图层关联的数据 | 无 |
| GetDocItemType() | DocItemType 成功返回图层类型 | 获取图层类型 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | 无 |
| GetExtent() | Rect3D 成功返回三维矩形范围 | 重写，获取图层范围 | 无 |
| GetImgeURLExper() | string 成功返回图片路径表达式 | 获取图片注记图片路径表达式 | 无 |
| GetImgSourceType() | LabelImgSourceType 返回图片来源标识 | 获取图片注记图片来源标识 | 无 |
| GetLabelLayerStyle() | LabelLayerStyle 返回注记层显示样式 | 获取注记层显示样式 | 无 |
| GetLabels( Rect rc, ref LabelSet labels ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内所有标注 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | rc ：指定矩形范围 labels ：【输出】 指定范围标注对象 |
| GetLayerRenderIndex() | int 成功返回图层索引号 | 获取三维图层渲染索引号 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | 无 |
| GetLODLevel( ref int lBeginLevel, ref int lEndLevel ) | bool 成功返回 true ，失败返回 flase | 重写，获取起止 LOD 级别 | lBeginLevel ：【输出】起始 LOD 级别 lEndLevel ：【输出】终止 LOD 级别 |
| getMaxDispDist() | double 返回最远显示距离 | 获取最远显示距离 | 无 |
| getMinDispDist() | double 返回最近显示距离 | 获取最近显示距离 | 无 |
| GetModels( Rect rc, ref ModelSet geoms ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的所有模型或矢量几何 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | rc ：矩形范围 geoms ：【输出】 指定范围模型或矢量几何对象 |
| GetProperty( string name ) | object 成功返回属性值 | 重载 . 重写 . 获得指定名称的属性值（引用） ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ： 属性名称 |
| GetProperty( string name, ref object val ) | bool 成功返回 true ，失败返回 flase | 重载 . 重写 . 获得指定名称的属性值（复制） ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ： 属性名称 object ：【输出】指定属性名称的属性值 |
| GetPropertyEx( string key ) | string 返回扩展属性值 | 获取扩展属性 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | key ：扩展属性子键 |
| GetRelaTerRenderIndex() | int 返回图层号 | 获得依附的地形图层的图层标识（图层号） | 无 |
| GetRelationShip() | RelationShip 返回相对位置 | 获取文本图片注记的相对位置 | 无 |
| GetSRS() | SRefData 成功返回图层参照系 | 重写，获取图层参照系 | 无 |
| GetSRSIndex( ref ElpTransParam directParam, ref ElpTransParam reverseParam ) | int 成功返回值大于 0 | 获取椭球投影转换参数 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | directParam ：【输出】正面投影参数 reverseParam ：【输出】背面投影参数 |
| GetTerrain( Rect rc, ref Terrain terrain ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的地形 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | rc ：矩形范围 terrain ：【输出】 指定范围地形对象 |
| SetExtent( Rect3D box ) | bool 成功返回 true ，失败返回 flase | 重写，设置图层范围 | box ：图层范围 |
| SetImgSourceType( LabelImgSourceType imgSourceType ) | bool 成功返回 true ，失败返回 flase | 设置图片注记图片来源标识 | imgSourceType ：图片来源标识 |
| SetImgURLExper( string imgPath ) | bool 成功返回 true ，失败返回 flase | 设置图片注记图片路径表达式 | imgPath ：图片路径表达式 |
| SetLabelLayerStyle( LabelLayerStyle labelLayerStyle ) | bool 成功返回 true ，失败返回 flase | 设置注记层显示样式 | labelLayerStyle ：显示样式 |
| SetLODLevel( int lBeginLevel, int lEndLevel ) | bool 成功返回 true ，失败返回 flase | 重写，设置起止 LOD 级别 | lBeginLevel ：起始 LOD 级别 lEndLevel ：终止 LOD 级别 |
| setMaxDispDist( double maxDispDist ) | bool 成功返回 true ，失败返回 flase | 设置最远显示距离 | maxDispDist ：最远显示距离 |
| setMinDispDist( double minDispDist ) | bool 成功返回 true ，失败返回 flase | 设置最近显示距离 | minDispDist ：最近显示距离 |
| SetProperty( string name, object val ) | bool 成功返回 true ，失败返回 flase | 重写 . 设置指定名称的属性值 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ： 属性名称 val ： 属性值 |
| SetPropertyEx( string key, string value ) | 无 | 设置扩展属性 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | key ：扩展属性子键 value ：扩展属性值 |
| SetRelaTerRenderIndex( int index ) | bool 成功返回 true ，失败返回 flase | 设置依附的地形图层的图层标识（图层号） | index ：图层号 |
| SetRelationShip( RelationShip relatonShip ) | bool 成功返回 true ，失败返回 flase | 设置文本图片注记的相对位置 | relatonShip ：相对位置 |
| SetSRS( SRefData srefData ) | bool 成功返回 true ，失败返回 flase | 重写，设置图层参照系 | srefData ：图层参照系 |
| SetSRSIndex( ElpTransParam directParam, ElpTransParam reverseParam ) | int 成功返回值大于 0 | 设置椭球投影转换参数 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | directParam ：正面投影参数 reverseParam ：背面投影参数 |
| SetVisible( bool isvisible ) | bool 成功返回 true ，失败返回 flase | 设置是否可见 | isvisible ：是否可见 |
| ToXML | string 成功返回 XML 文件路径 | 重写，保存 xml 结点 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event G3DLayer.PropertyChangeHandle PropertyChanged | 属性改变事件 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | Layer ：获取图层对象 PropertyName ：获取属性名称 PropertyValue ：获取属性值 |

## Label类

- Kind: `class`
- API name: `Label`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Label%E7%B1%BB.htm
- Content checksum: `940ea6a35240f94d35a13b81aaa34e0fafefcd0139489ceffe8e76fba5cd2cfa`

## Label 类

标注

构造函数： public Label();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AnnDat | GeoAnno | 可读写，取注记信息 |
| AnnPos | Dot3D | 可读写，注记位置 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

### 示例

#### Label 类示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; using MapGIS.GeoObjects.Geometry3D; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; using MapGIS.GeoObjects; TextAnno textan = new TextAnno(); textan.AnchorDot = new Dot(119.1, 19); textan.Text = " 中地数码 " ; // 注记图形参数 TextAnnInfo txtAnnInfo = new TextAnnInfo(); txtAnnInfo.Bold = true ; txtAnnInfo.Color = 0xFFFFFF; txtAnnInfo.Height = 20; txtAnnInfo.Width = 20; textan.SetAnnInfo(txtAnnInfo); MapGIS.Scene3D.Label label = new MapGIS.Scene3D.Label(); label.AnnDat = textan; this .sceneCtrl.Append(label); |  |

## LinearAffector类

- Kind: `class`
- API name: `LinearAffector`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-LinearAffector%E7%B1%BB.htm
- Content checksum: `6bc59e5adb653ca48fc700d277871db642be31683a689b42fd3bd40c6c516aa6`

## LinearAffector 类

线型粒子影响器

| 父类 | 描述 |
| --- | --- |
| Affector | 粒子影响器基类 |

构造函数： public LinearAffector();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ForceVector | Dot3D | 可读写，获取线性粒子加速器作用力向量 |
| Type | AffectorType | 只读，重写 . 获取粒子加速器类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.Affector 继承 ) | 无 |
| Save () | Byte[] 成功返回字节流数组 | 重写 . 保存为二进制字节流 | 无 |

## ModelCacheLayer类

- Kind: `class`
- API name: `ModelCacheLayer`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-ModelCacheLayer%E7%B1%BB.htm
- Content checksum: `e01b03d13d8b18e9e2fc22200d70fa8941f49391e49124ccde804c54eebb4aeb`

## ModelCacheLayer 类

模型缓存图层

| 父类 | 描述 |
| --- | --- |
| G3DLayer | 三维图层 |

构造函数： public ModelCacheLayer();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| m_isFree | bool | 是否释放 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ClsType | XClsType | 只读，获取类类型 ( 从 MapGIS.Scene3D.G3DLayer 继承） |
| DataSourceType | ConnectType | 只读，获取数据源类型 ( 从 MapGIS.Scene3D.G3DLayer 继承） |
| DocItemType | DocItemType | 只读，获取项类型 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| GeometryType | GeomType | 只读，获取几何类型 ( 从 MapGIS.Scene3D.G3DLayer 继承） |
| IsValid | bool | 只读，是否有效 ( 从 MapGIS.Scene3D.G3DLayer 继承） |
| Name | string | 可读写，图层名称 ( 从 MapGIS.Scene3D.G3DLayer 继承） |
| Parent | DocumentItem | 可读写，父项 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| PropertySet | PropertySet | 只读，获得该存储对应的一个属性集实例 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| State | LayerState | 可读写，图层状态 ( 从 MapGIS.Scene3D.G3DLayer 继承） |
| Type | G3DLayerType | 只读，获取图层类型 ( 从 MapGIS.Scene3D.G3DLayer 继承） |
| URL | string | 可读写，图层 URL ( 从 MapGIS.Scene3D.G3DLayer 继承） |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AttachData( IBasCls bascls ) | bool 成功返回 true ，失败返回 flase | 重写 . 附加外部数据 | bascls ：外部数据对象 |
| Clear() | bool 成功返回 true ，失败返回 flase | 清空属性存储 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| Clone() | G3DLayer 成功返回克隆之后的图层 | 重写 . 图层克隆 | 无 |
| ConnectData() | bool 成功返回 true ，失败返回 flase | 重写 . 连接数据 | 无 |
| DelProperty( string name ) | bool 成功返回 true ，失败返回 flase | 删除指定名称的属性 , 如不支持删除则返回 false ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 |
| DetachData() | bool 成功返回 true ，失败返回 flase | 重写 . 附加解除 | 无 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| Focus() | bool 成功返回 true ，失败返回 flase | 模型复位 | 无 |
| FromXML( string strxml ) | int 成功返回值为 1 ，失败为 0 | 重写 . 载入 xml 结点 | strxml ： xml 序列 |
| GetCovering( Rect rc, ref Covering cover ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的指定依附层 ( 从 MapGIS.Scene3D.G3DLayer 继承） | rc ： 指定范围 cover ：【输出】 指定依附层对象 |
| GetData() | IBasCls 成功返回外部数据对象 | 重写 . 获取数据 | 无 |
| GetDataType() | ModelDataType 成功返回数据类型 | 获取数据类型 | 无 |
| GetDocItemType () | DocItemType 成功返回图层类型 | 重写 . 获取图层类型 ( 从 MapGIS.Scene3D.G3DLayer 继承） | 无 |
| GetExtent() | Rect3D 成功返回图层范围 | 重写 . 获取图层范围 | 无 |
| GetLabels ( Rect rc, ref LabelSet labels ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内所有标注 ( 从 MapGIS.Scene3D.G3DLayer 继承） | rc ：指定矩形范围 labels ：【输出】 指定范围标注对象 |
| GetLayerRenderIndex() | int 成功返回图层索引号 | 获取三维图层渲染索引号 ( 从 MapGIS.Scene3D.G3DLayer 继承） | 无 |
| GetLODDistance() | double 成功返回 LOD 显示距离 | 获取 LOD 显示距离 | 无 |
| GetLODLevel( ref int beginLevel, ref int endLevel ) | bool 成功返回 true ，失败返回 flase | 重写 . 获取起止 LOD 级别 | beginLevel ：【输出】起始 LOD 级别 endLevel ：【输出】终止 LOD 级别 |
| GetMaxDispLen() | double 成功返回最远显示距离 | 获取最远显示距离 | 无 |
| GetMinDispLen() | double 成功返回最近显示距离 | 获取最近显示距离 | 无 |
| GetMinDispPix() | double 成功返回最小显示像素 | 获取最小显示像素 | 无 |
| GetModels ( Rect rc, ref ModelSet geoms ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的所有模型或矢量几何 ( 从 MapGIS.Scene3D.G3DLayer 继承） | rc ：矩形范围 geoms ：【输出】 指定范围模型或矢量几何对象 |
| GetPosiTion() | Dot3D 成功返回三维点对象 | 获取定位点 | 无 |
| GetPreloadFlag() | bool true ：预加载， false ：不进行预加载 | 获取数据预加载标志 | 无 |
| GetPreloadMultiple() | float 返回数据预加载倍数 | 获取数据预加载倍数 | 无 |
| GetProperty( string name ) | object 成功返回属性值 | 重载 . 获得指定名称的属性值（引用） ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ： 属性名称 |
| GetProperty( string name, out object val ) | bool 成功返回 true ，失败返回 flase | 重载 . 获得指定名称的属性值（复制） ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ： 属性名称 object ：【输出】指定属性名称的属性值 |
| GetPropertyEx( string key ) | string 成功返回扩展属性值 | 获取扩展属性 ( 从 MapGIS.Scene3D.G3DLayer 继承） | key ：扩展属性子键 |
| GetRenderType() | ModelRenderType 成功返回模型层渲染类型 | 获取模型层渲染类型 | 无 |
| GetScale() | Dot3D 成功返回模型显示比的三维点 | 获取三维显示比 | 无 |
| GetSRS () | SRefData 成功返回图层参照系 | 获取图层参照系 ( 从 MapGIS.Scene3D.G3DLayer 继承） | 无 |
| GetSRSIndex( ref ElpTransParam directParam, ref ElpTransParam reverseParam ) | int 成功返回值大于 0 | 获取椭球投影转换参数 ( 从 MapGIS.Scene3D.G3DLayer 继承） | directParam ：【输出】正面投影参数 reverseParam ：【输出】背面投影参数 |
| GetTerrain ( Rect rc, ref Terrain terrain ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的地形 ( 从 MapGIS.Scene3D.G3DLayer 继承） | rc ：矩形范围 terrain ：【输出】 指定范围地形对象 |
| GetTopLevelDataNum() | int 成功返回顶层数据数目 | 获取顶层数据数目 | 无 |
| GetTransparency() | short 成功返回透明度值 | 获取透明度 | 无 |
| GetUnLoadTopNodeFlag( ref bool bUnLoadTopNodeFlag ) | 无 | 获取是否卸载场景顶级节点标志 | bUnLoadTopNodeFlag: true ：启用， false ：不启用 |
| GetVecLayerPath() | string 获取依附的矢量图层的路径 | 获取矢量图层路径 | 无 |
| IsDispCridNet() | bool 成功返回 true ，失败返回 flase | 显示场景坐标网格 | 无 |
| IsDispScenceBox() | bool 成功返回 true ，失败返回 flase | 显示场景包围盒 | 无 |
| IsSetMaxMinDispLen() | bool 返回 tru 为进行远近距离显示控制， fals 为不进行远近距离显示控制 | 获取远近距离显示控制标志 | 无 |
| SetDataType( ModelDataType dataType ) | int 成功返回 1 ，失败返回 0 | 设置数据类型 | dataType ：数据类型 |
| SetDispCridNet( bool bDisp ) | bool 成功返回 true ，失败返回 flase | 显示场景坐标网格 | bDisp ：是否显示（ true/false ） |
| SetDispScenceBox( bool bDisp ) | bool 成功返回 true ，失败返回 flase | 显示场景包围盒 | bDisp ：是否显示（ true/false ） |
| SetExtent ( Rect3D box ) | bool 成功返回 true ，失败返回 flase | 设置图层范围 ( 从 MapGIS.Scene3D.G3DLayer 继承） | box ：图层范围 |
| SetLODDistance( double distance ) | int 成功返回 1 ，失败返回 0 | 设置 LOD 显示距离 | distance ： LOD 显示距离 |
| SetLODLevel( int beginLevel, int endLevel ) | bool 成功返回 true ，失败返回 flase | 重写 . 设置起止 LOD 级别 | beginLevel ：起始 LOD 级别 endLevel ：终止 LOD 级别 |
| SetMaxDispLen( double maxLen ) | int 成功返回 1 ，失败返回 0 | 设置最远显示距离 | maxLen ：最远显示距离 |
| SetMinDispLen( double minLen ) | int 成功返回 1 ，失败返回 0 | 设置最近显示距离 | minLen ：最近显示距离 |
| SetMinDispPix( double minPix ) | int 成功返回 1 ，失败返回 0 | 设置最小显示像素 | minPix ：最小显示像素 |
| SetMinMaxDispLen( bool dispLen ) | int 成功返回 1 ，失败返回 0 | 设置是否进行远近距离显示控制 | dispLen ：远近距离显示控制标志 |
| SetPosiTion( Dot3D posiTion ) | bool 成功返回 true ，失败返回 flase | 设置定位点 | posiTion ：位置点坐标 |
| SetPreloadFlag( bool bPreloadFlag ) | 无 | 设置数据预加载标志 | bPreloadFlag: true ：预加载， false ：不进行预加载 |
| SetPreloadMultiple( float fPreloadMultiple ) | int 1 ：设置倍数成功， 0 ：当前倍数不在预加载倍数范围内，设置失败 | 设置数据预加载倍数 | fPreloadMultiple: 设置数据预加载倍数，支持 1-1.5 倍 |
| SetProperty( string name, object val ) | bool 成功返回 true ，失败返回 flase | 设置指定名称的属性值 , 如不支持设定则返回 false ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ： 属性名称 val ： 属性值 |
| SetPropertyEx( string key, string value ) | 无 | 设置扩展属性 ( 从 MapGIS.Scene3D.G3DLayer 继承） | key ：扩展属性子键 value ：扩展属性值 |
| SetRenderType( ModelRenderType renderType ) | int 成功返回 1 ，失败返回 0 | 设置模型层渲染类型 | renderType ：渲染类型 |
| SetScale( Dot3D scale3D ) | bool 成功返回 true ，失败返回 flase | 设置模型显示比 | scale3D ：显示比 |
| SetSRS( SRefData srefData ) | bool 成功返回 true ，失败返回 flase | 设置图层参照系 ( 从 MapGIS.Scene3D.G3DLayer 继承） | srefData ：图层参照系 |
| SetSRSIndex( ElpTransParam directParam, ElpTransParam reverseParam ) | int 成功返回值大于 0 | 设置椭球投影转换参数 ( 从 MapGIS.Scene3D.G3DLayer 继承） | directParam ：正面投影参数 reverseParam ：背面投影参数 |
| SetTransparency( short trans ) | bool 成功返回 true ，失败返回 flase | 设置透明度 | trans ：透明度值 ,0-100 默认为 0, 表示不透明 |
| SetUnLoadTopNodeFlag( bool bUnLoadTopNodeFlag ) | 无 | 设置是否卸载场景顶级节点标志 | bUnLoadTopNodeFlag: true ：启用， false ：不启用 |
| SetVecLayerPath( string vecPath ) | int 成功返回值大于 0 | 设置依附矢量层的路径 | vecPath ：设置依附的矢量图层的路径 |
| SetVisible( bool isvisible ) | bool 成功返回 true ，失败返回 flase | 模型显示、关闭 | isvisible ：显示 / 关闭 |
| ToXML | string 成功返回 XML 序列 | 重新 . 保存 xml 结点 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event G3DLayer.PropertyChangeHandle PropertyChanged | 属性改变事件 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | Layer ：获取图层对象 PropertyName ：获取属性名称 PropertyValue ：获取属性值 |

### 示例

#### ModelCacheLayer 类示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; ModelCacheLayer cacheLayer = new ModelCacheLayer(); cacheLayer.URL = @"FILE:///F:\data\3Ddata\1. 倾斜摄影数据 \qxData1.mcx" ; if (cacheLayer != null ) { bool bok = cacheLayer.ConnectData(); cacheLayer.Name = "TiltData" ; cacheLayer.State = LayerState.Visible; // 设置模型层渲染类型 cacheLayer.SetRenderType(ModelRenderType.RenderGrid); // 设置数据类型 cacheLayer.SetDataType(ModelDataType.Oblique); Scene scene = this .sceneCtrl.GetScene(0); int i = scene.Append(cacheLayer); if (i > 0) { this .sceneCtrl.Reset(); } else { MessageBox.Show( " 数据加载失败！ " ); } } |  |

备注：本示例为在场景中加载倾斜影像数据的索引文件，实现倾斜影响数据的可视化功能。

#### GetDocItemType 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 三维景观建模 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); scene = scenes.GetScene(0); G3DLayer layer = scene.GetLayer(0); DocItemType type = layer.GetDocItemType(); MessageBox.Show( " 类型为 :" +type); } else MessageBox.Show( " 文档打开失败 " ); |  |

#### GetLabels 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 地图文档 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); scene = scenes.GetScene(0); // 加载注记图层 G3DLayer layer = scene.GetLayer(0); Rect3D rect3d = layer.GetExtent(); Rect rect = new Rect(200, 800, 300, 1000); LabelSet labels = new LabelSet(); bool rtn = layer.GetLabels(rect, ref labels); if (rtn) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); } else MessageBox.Show( " 文档打开失败 " ); |  |

#### GetModels 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 三维景观建模 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); scene = scenes.GetScene(0); G3DLayer layer = scene.GetLayer(0); ModelSet geoms = new ModelSet(); Rect rect = new Rect(50, 50, 60, 60); bool rtn = layer.GetModels(rect, ref geoms); if (rtn) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); } else MessageBox.Show( " 文档打开失败 " ); |  |

#### GetSRS 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 三维景观建模 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); scene = scenes.GetScene(0); G3DLayer layer = scene.GetLayer(0); SRefData srefDate = layer.GetSRS(); if (srefDate != null ) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); } else MessageBox.Show( " 文档打开失败 " ); |  |

#### GetTerrain 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; DataBase gdb = null ; Server svr = new Server(); // 连接数据源，打开数据库 bool rtnCon = svr.Connect( "MapGisLocal" , "" , "" ); gdb = svr.OpenGDB( " 示例数据 " ); RasterDataSet _RasterDataSet = new RasterDataSet(gdb); bool rtn = _RasterDataSet.Open( " 中国晕眩图 " , RasAccessType.RasAccessType_ReadOnly); G3DLayer layer = new TerrainLayer(); bool rtn2 = layer.AttachData(_RasterDataSet); Rect3D rect3d = layer.GetExtent(); Rect rect = new Rect(200, 800, 300, 1000); int rNum = 100; int cNum = 100; Terrain terrain = new Terrain(rNum, cNum); bool rtn1 = layer.GetTerrain(rect, ref terrain); if (rtn1) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); gdb.Close(); svr.DisConnect(); |  |

#### SetExtent 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry3D; DataBase gdb = null ; Server svr = new Server(); // 连接数据源，打开数据库 bool rtnCon = svr.Connect( "MapGisLocal" , "" , "" ); if (rtnCon) { gdb = svr.OpenGDB( " 示例数据 " ); RasterDataSet _RasterDataSet = new RasterDataSet(gdb); bool rtn = _RasterDataSet.Open( " 中国晕眩图 " , RasAccessType.RasAccessType_ReadOnly); G3DLayer layer = new TerrainLayer(); bool rtn2 = layer.AttachData(_RasterDataSet); Rect3D box = new Rect3D(-800, 200, 10, 200, 1700, 100); // 设置图层范围 bool rtn3 = layer.SetExtent(box); if (rtn3) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); gdb.Close(); |  |

## ModelLayer类

- Kind: `class`
- API name: `ModelLayer`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-ModelLayer%E7%B1%BB.htm
- Content checksum: `be6d449668be25b1bc8708bba44839dfee8a55303f2e742f5b21ac8f3c41eca0`

## ModelLayer 类

模型图层

| 父类 | 描述 |
| --- | --- |
| G3DLayer | 三维图层 |

构造函数： public ModelLayer();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| m_isFree | bool | 是否释放 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ClsType | XClsType | 只读，获取类类型 ( 从 MapGIS.Scene3D.G3DLayer 继承） |
| DataSourceType | ConnectType | 只读，获取数据源类型 ( 从 MapGIS.Scene3D.G3DLayer 继承） |
| DocItemType | DocItemType | 只读，获取项类型 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| GeometryType | GeomType | 只读，获取几何类型 ( 从 MapGIS.Scene3D.G3DLayer 继承） |
| IsValid | bool | 只读，是否有效 ( 从 MapGIS.Scene3D.G3DLayer 继承） |
| Name | string | 可读写，图层名称 ( 从 MapGIS.Scene3D.G3DLayer 继承） |
| Parent | DocumentItem | 可读写，父项 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| PropertySet | PropertySet | 只读，获得该存储对应的一个属性集实例 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| State | LayerState | 可读写，图层状态 ( 从 MapGIS.Scene3D.G3DLayer 继承） |
| SfclsGuid | Guid | 只读， 获取图层简单要素类的GUID |
| SysLibrary | SystemLibrary | 可读写， 系统库 |
| SysLibraryGuid | Guid | 可读写， 系统库Guid |
| Type | G3DLayerType | 只读，获取图层类型 ( 从 MapGIS.Scene3D.G3DLayer 继承） |
| URL | string | 可读写，图层 URL ( 从 MapGIS.Scene3D.G3DLayer 继承） |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AttachData( IBasCls bascls ) | bool 成功返回 true ，失败返回 flase | 重写 . 附加外部数据 | bascls ：外部数据对象 |
| Clear() | bool 成功返回 true ，失败返回 flase | 清空属性存储 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| Clone() | G3DLayer 成功返回克隆之后的图层 | 重写 . 图层克隆 | 无 |
| ConnectData() | bool 成功返回 true ，失败返回 flase | 重写 . 连接数据 | 无 |
| DelProperty( string name ) | bool 成功返回 true ，失败返回 flase | 删除指定名称的属性 , 如不支持删除则返回 false ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 |
| DetachData() | bool 成功返回 true ，失败返回 flase | 重写 . 附加解除 | 无 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| Focus() | bool 成功返回 true ，失败返回 flase | 模型复位 | 无 |
| FromXML( string strxml ) | int 成功返回值为 1 ，失败为 0 | 重写 . 载入 xml 结点 | strxml ： xml 序列 |
| GetCovering( Rect rc, ref Covering cover ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的指定依附层 ( 从 MapGIS.Scene3D.G3DLayer 继承） | rc ： 指定范围 cover ：【输出】 指定依附层对象 |
| GetCachePath() | string 成功返回本地缓存目录路径 | 获取分页显示本地缓存目录路径 | 无 |
| GetData() | IBasCls 成功返回外部数据对象 | 重写 . 获取数据 | 无 |
| GetDocItemType() | DocItemType 成功返回图层类型 | 重写 . 获取图层类型 ( 从 MapGIS.Scene3D.G3DLayer 继承） | 无 |
| GetExtent() | Rect3D 成功返回图层范围 | 重写 . 获取图层范围 | 无 |
| GetLabels( Rect rc, ref LabelSet labels ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内所有标注 ( 从 MapGIS.Scene3D.G3DLayer 继承） | rc ：指定矩形范围 labels ：【输出】 指定范围标注对象 |
| GetLabel() | Label3D 返回三维标注对象 | 获取标注 | 无 |
| GetLayerRenderIndex() | int 成功返回图层索引号 | 获取三维图层渲染索引号 ( 从 MapGIS.Scene3D.G3DLayer 继承） | 无 |
| GetLodCount() | int 成功返回 LOD 级数 | 获取LOD级数 | 无 |
| GetLODDistance() | double 成功返回 LOD 显示距离 | 获取 LOD 显示距离 | 无 |
| GetLODLevel( ref int beginLevel, ref int endLevel ) | bool 成功返回 true ，失败返回 flase | 重写 . 获取起止 LOD 级别 | beginLevel ：【输出】起始 LOD 级别 endLevel ：【输出】终止 LOD 级别 |
| GetLodList( ref double[] pDisPool ) | int 成功返回 1 ，失败返回 0 | 获取LOD列表 | pDisPool: 【输出】 lod 列表 |
| GetMaxDispLen() | double 成功返回最远显示距离 | 获取最远显示距离 | 无 |
| GetMinDispLen() | double 成功返回最近显示距离 | 获取最近显示距离 | 无 |
| GetMinDispPix() | double 成功返回最小显示像素 | 获取最小显示像素 | 无 |
| GetModels( Rect rc, ref ModelSet geoms ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的所有模型或矢量几何 ( 从 MapGIS.Scene3D.G3DLayer 继承） | rc ：矩形范围 geoms ：【输出】 指定范围模型或矢量几何对象 |
| GetProperty( string name ) | object 成功返回属性值 | 重载 . 获得指定名称的属性值（引用） ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ： 属性名称 |
| GetProperty( string name, out object val ) | bool 成功返回 true ，失败返回 flase | 重载 . 获得指定名称的属性值（复制） ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ： 属性名称 object ：【输出】指定属性名称的属性值 |
| GetPropertyEx( string key ) | string 成功返回扩展属性值 | 获取扩展属性 ( 从 MapGIS.Scene3D.G3DLayer 继承） | key ：扩展属性子键 |
| GetRenderGridSize( ref int row, ref int col ) | int 成功返回 1 ，失败返回 0 | 获取渲染网格行列号 | row ：【输出】行 col ：【输出】列 |
| GetRenderType() | ModelRenderType 成功返回模型层渲染类型 | 获取模型层渲染类型 | 无 |
| GetScale() | Dot3D 成功返回模型显示比的三维点 | 获取三维显示比 | 无 |
| GetShowOutSideLine( ref int mapgiscolor, ref float radius ) | bool 返回true为显示，返回false为不显示 | 获取是否显示外轮廓 | mapgiscolor: 轮廓线颜色， mapgis 颜色号 radius: 轮廓线半径 |
| GetSRS() | SRefData 成功返回图层参照系 | 获取图层参照系 | 无 |
| GetSRSIndex( ref ElpTransParam directParam, ref ElpTransParam reverseParam ) | int 成功返回值大于 0 | 获取椭球投影转换参数 ( 从 MapGIS.Scene3D.G3DLayer 继承） | directParam ：【输出】正面投影参数 reverseParam ：【输出】背面投影参数 |
| GetTerrain( Rect rc, ref Terrain terrain ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的地形 ( 从 MapGIS.Scene3D.G3DLayer 继承） | rc ：矩形范围 terrain ：【输出】 指定范围地形对象 |
| GetTopLevelDataNum() | int 成功返回顶层数据数目 | 获取顶层数据数目 | 无 |
| GetTransparency() | short 成功返回获取出的模型层透明度值，范围 0-100 | 获取透明度， 100表示全透明 | 无 |
| GetTriangleDisply() | bool 返回true为显示，返回false为不显示 | 获取是否显示三角网 | 无 |
| IsDispCridNet() | bool 成功返回 true ，失败返回 flase | 显示场景坐标网格 | 无 |
| IsDispScenceBox() | bool 成功返回 true ，失败返回 flase | 显示场景包围盒 | 无 |
| IsSetMaxMinDispLen() | bool 返回 tru 为进行远近距离显示控制， fals 为不进行远近距离显示控制 | 获取远近距离显示控制标志 | 无 |
| SetCachePath( string cachePath ) | int 成功返回 1 ，失败返回 0 | 设置分页显示本地缓存目录路径 | cachePath: 本地缓存目录路径 |
| SetDispCridNet( bool bDisp ) | bool 成功返回 true ，失败返回 flase | 显示场景坐标网格 | bDisp ：是否显示（ true/false ） |
| SetDispScenceBox( bool bDisp ) | bool 成功返回 true ，失败返回 flase | 显示场景包围盒 | bDisp ：是否显示（ true/false ） |
| SetExtent( Rect3D box ) | bool 成功返回 true ，失败返回 flase | 设置图层范围 ( 从 MapGIS.Scene3D.G3DLayer 继承） | box ：图层范围 |
| SetLabel( Label3D label ) | bool 成功返回 true ，失败返回 flase | 设置三维标注 | label ：三维标注对象 |
| SetLODDistance( double distance ) | int 成功返回 1 ，失败返回 0 | 设置 LOD 显示距离 | distance ： LOD 显示距离 |
| SetLODLevel( int beginLevel, int endLevel ) | bool 成功返回 true ，失败返回 flase | 重写 . 设置起止 LOD 级别 | beginLevel ：起始 LOD 级别 endLevel ：终止 LOD 级别 |
| SetLodList( double[] pDisPool ) | int 成功返回 1 ，失败返回 0 | 设置Lod列表 | pDisPool: lod 列表 |
| SetMaxDispLen( double maxLen ) | int 成功返回 1 ，失败返回 0 | 设置最远显示距离 | maxLen ：最远显示距离 |
| SetMinDispLen( double minLen ) | int 成功返回 1 ，失败返回 0 | 设置最近显示距离 | minLen ：最近显示距离 |
| SetMinDispPix( double minPix ) | int 成功返回 1 ，失败返回 0 | 设置最小显示像素 | minPix ：最小显示像素 |
| SetMinMaxDispLen( bool dispLen ) | int 成功返回 1 ，失败返回 0 | 设置是否进行远近距离显示控制 | dispLen ：远近距离显示控制标志 |
| SetProperty( string name, object val ) | bool 成功返回 true ，失败返回 flase | 设置指定名称的属性值 , 如不支持设定则返回 false ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ： 属性名称 val ： 属性值 |
| SetPropertyEx( string key, string value ) | 无 | 设置扩展属性 ( 从 MapGIS.Scene3D.G3DLayer 继承） | key ：扩展属性子键 value ：扩展属性值 |
| SetRenderGridSize( int row, int col ) | int 成功返回 1 ，失败返回 0 | 设置渲染网格大小 | row ：行 col ：列 |
| SetRenderType( ModelRenderType renderType ) | int 成功返回 1 ，失败返回 0 | 设置模型层渲染类型 | renderType ：渲染类型 |
| SetScale( Dot3D scale3D ) | bool 成功返回 true ，失败返回 flase | 设置模型显示比 | scale3D ：显示比 |
| SetShowOutSideLine( bool bOn, int mapgiscolor, float radius ) | 无 | 设置是否显示外轮廓 | bOn: 是否显示外轮廓参数 mapgiscolor: 轮廓线颜色， mapgis 颜色号 radius: 轮廓线半径 |
| SetSRS( SRefData srefData ) | bool 成功返回 true ，失败返回 flase | 设置图层参照系 ( 从 MapGIS.Scene3D.G3DLayer 继承） | srefData ：图层参照系 |
| SetSRSIndex( ElpTransParam directParam, ElpTransParam reverseParam ) | int 成功返回值大于 0 | 设置椭球投影转换参数 ( 从 MapGIS.Scene3D.G3DLayer 继承） | directParam ：正面投影参数 reverseParam ：背面投影参数 |
| SetTransparency( short trans ) | bool 成功返回 true ，失败返回 flase | 设置透明度， 100表示全透明 | trans ：透明度值 ,0-100 默认为 0, 表示不透明 |
| SetTriangleDisply( bool isBisply ) | int 成功返回 1 ，失败返回 0 | 设置是否显示三角网 | isBisply: 是否显示 |
| SetVisible( bool isvisible ) | bool 成功返回 true ，失败返回 flase | 模型显示、关闭 | isvisible ：显示 / 关闭 |
| ToXML | string 成功返回 XML 序列 | 重写 . 保存 xml 结点 | 无 |

## Model类

- Kind: `class`
- API name: `Model`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Model%E7%B1%BB.htm
- Content checksum: `fdd8eaac4da83dd1bd220f49a3740f4381c02d9bab7a851c2b4ba4291c52c4ea`

## Model 类

模型

构造函数： public Model();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CreateAnyEntity() | GeoAnyEntity 成功返回单体对象 | 创建实体 | 无 |
| CreateAnySurface() | GeoAnySurface 成功返回单面对象 | 创建几何体 | 无 |
| CreateMultiEntity() | GeoMultiEntity 成功返回多体对象 | 创建实体 | 无 |
| CreateMultiSurface() | GeoMultiSurface 成功返回多面对象 | 创建几何体 | 无 |
| CreatePoints() | GeoPoints 成功返回几何多点对象 | 创建点 | 无 |
| CreatePolygon() | GeoPolygon 成功返回几何多边形对象 | 创建多边形 | 无 |
| CreatePolyLine() | GeoLines 成功返回几何多线对象 | 创建线 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| FromGeometry( IGeometry geom ) | Model 成功返回模型对象 | 构造 Model | geom ：基本几何对象 |
| Get() | IGeometry 成功返回几何对象 | 取几何 | 无 |
| GetEntityInfo() | EntityInfo 成功返回体信息对象 | 获取体信息 | 无 |
| GetLine3DInfo() | LinInfo3D 成功返回三维线信息对象 | 获取三维线信息 | 无 |
| GetLineInfo() | LinInfo 成功返回线图形参数信息对象 | 取线参数信息 | 无 |
| GetMatrialScript() | string 成功返回材质脚本 | 取材质脚本 | 无 |
| GetModelID() | long 成功返回模型 ID 值 | 获取模型 ID | 无 |
| GetPoint3DInfo() | PntInfo3D 成功返回三维点图形参数信息对象 | 取三维点参数信息 | 无 |
| GetPointInfo() | PntInfo 成功返回点图形参数信息对象 | 取点参数信息 | 无 |
| GetRegionInfo() | RegInfo 成功返回区图形参数信息对象 | 取区参数信息 | 无 |
| GetSurfaceInfo() | SurfaceInfo 成功返回面图形参数对象 | 取面 / 体参数信息 | 无 |
| SetEntityInfo( EntityInfo inf ) | int 成功返回值大于 0 | 设置体符号信息 | inf ：需要设置的体符号信息 |
| SetLine3DInfo( LinInfo3D inf ) | int 成功返回值大于 0 | 设置三维线符号信息 | inf ：需要设置的三维符号信息 |
| SetLineInfo( LinInfo inf ) | int 成功返回值大于 0 | 设置线参数信息 | inf ：需要设置的线参数信息 |
| SetMatrialScript( string path ) | int 成功返回值大于 0 | 设置材质脚本 | path ：材质脚本 |
| SetModelID( long fid ) | int 成功返回值大于 0 | 设置模型的 fid | fid ：需要设置的 fid 值 |
| SetPoint3DInfo( PntInfo3D inf ) | int 成功返回值大于 0 | 设置三维点符号信息 | inf ：需要设置的三维符号信息 |
| SetPointInfo( PntInfo inf ) | int 成功返回值大于 0 | 设置点参数信息 | inf ：需要设置的点参数信息 |
| SetRegionInfo( RegInfo inf ) | int 成功返回值大于 0 | 设置区参数信息 | inf ：需要设置的区参数信息 |
| SetSurfaceInfo( SurfaceInfo inf ) | int 成功返回值大于 0 | 设置面 / 体参数信息 | inf ：需要设置的面 / 体参数信息 |

## Render3DElement类

- Kind: `class`
- API name: `Render3DElement`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Render3DElement%E7%B1%BB.htm
- Content checksum: `1e4a5fffd44e15643f4f396aca55b201002a746ae31d4342a3c2965929ccccfb`

## Render3DElement 类

| 父类 | 描述 |
| --- | --- |
| DocumentItem | 地图文档元素基类 |

构造函数： public Render3DElement();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Type | RenderType | 只读，获取渲染类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| abstract FromXML( string strXml ) | bool | 从 XML 格式中加载 字符串 | strXml ：字符串 |
| abstract ToXML() | string | 保存为 XML 格式 | 无 |

## SceneArgs类

- Kind: `class`
- API name: `SceneArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-SceneArgs%E7%B1%BB.htm
- Content checksum: `906c046711284494628e02714e8f16f6df73c33eac482931ca7b9662ecd24856`

## SceneArgs 类

场景事件参数

构造函数： public SceneArgs();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| PropertyName | string | 只读，获取属性名称 |
| PropertyValue | object | 只读，获取移除图层 |
| Sence | Scene | 只读，获取场景对象 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SceneEventArgs类

- Kind: `class`
- API name: `SceneEventArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-SceneEventArgs%E7%B1%BB.htm
- Content checksum: `203ed967587cf38a8d28c7424ebb4bfd005b8e9b73228b101d5352ff923eb08e`

## SceneEventArgs 类

场景事件参数

构造函数： public SceneEventArgs();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| FromIndex | int | 只读，起始图层索引 |
| Index | int | 只读，图层索引 |
| InsertedLayer | G3DLayer | 只读，获取插入图层 |
| RemovedLayer | G3DLayer | 只读，获取移除图层 |
| SenceWraper | Scene | 只读，获取场景对象 |
| ToIndex | int | 只读，最大图层索引 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## SceneExceptionEventArgs类

- Kind: `class`
- API name: `SceneExceptionEventArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-SceneExceptionEventArgs%E7%B1%BB.htm
- Content checksum: `193f513a5a28c53e72dea36d13c066c08948968e53f09270b645887c1aadcc21`

## SceneExceptionEventArgs 类

场景提示信息事件参数

构造函数： public SceneExceptionEventArgs();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SceneExceptionInfoEnum | SceneExceptionInfo | 只读，场景异常信息枚举 |
| SceneExceptionInfoType | string | 只读，场景异常信息枚举类型 |
| SceneExceptionLayer | G3DLayer | 只读，获取插入图层 |
| SceneExceptionMsg | string | 只读，场景异常信息描述 |
| SenceWraper | Scene | 只读，获取场景对象 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## Scenes类

- Kind: `class`
- API name: `Scenes`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Scenes%E7%B1%BB.htm
- Content checksum: `64060efb436e24b271fcef2ccb69b95ce82825bd39ff295ae1d7a1416855e04f`

## Scenes 类

场景列表

| 父类 | 描述 |
| --- | --- |
| DocumentItem | 地图文档元素基类 |

构造函数： public Scenes();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| m_isFree | bool | ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，场景数目 |
| DocItemType | DocItemType | 只读，获取项类型 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| Parent | DocumentItem | 可读写，父项 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| PropertySet | PropertySet | 只读，获得该存储对应的一个属性集实例 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append( Scene scene ) | int 成功返回场景索引 | 添加场景，此函数返回索引（从 0 开始） | scene ：场景对象 |
| Clear() | bool 成功返回 true ，失败返回 flase | 清空属性存储 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| DelProperty( string name ) | bool 成功返回 true ，失败返回 flase | 删除指定名称的属性 , 如不支持删除则返回 false ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 |
| Dispose() | 无 | ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| GetProperty( string name ) | Object 成功返回属性值 | 重载 . 获得指定名称的属性值 ( 引用 ) ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 |
| GetProperty( string name, out object val ) | bool 成功返回 true ，失败返回 flase | 重载 . 获得指定名称的属性值 ( 复制 ) ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 val ：【输出】属性值 |
| GetScene ( int index ) | Scene 成功返回场景 | 得到指定索引的场景 | index ：场景索引 |
| IndexOf( Scene scene ) | Int32 成功返回地图的索引 | 得到索引 | scene ：场景对象 |
| Insert( int index, Scene scene ) | Int32 插入后的 ID | 插入场景 | index ：场景索引 scene ：场景 |
| Remove( int index ) | bool 成功返回 true ，失败返回 flase | 移除场景 | index ：场景索引 |
| RemoveAll() | bool 成功返回 true ，失败返回 flase | 移除所有场景 | 无 |
| SetProperty( string name, object val ) | bool 成功返回 true ，失败返回 flase | 设置指定名称的属性值 , 如不支持设定则返回 false ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名称 val ：属性值 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event Scenes.InsertSceneHandle InsertScene | 插入场景事件 | Index ：获取场景对象索引 InsertedScene ：获取插入的场景对象 RemovedScene ：获取删除的场景对象 Scenes ：获取场景集对象 |
| public event Scenes.RemoveSceneHandle RemoveScene | 删除场景事件 | Index ：获取场景对象索引 InsertedScene ：获取插入的场景对象 RemovedScene ：获取删除的场景对象 Scenes ：获取场景集对象 |

### 示例

#### GetScene 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; Document doc = null ; Scene scene = null ; Scenes scenes = null ; doc = new Document(); doc.Open( @"C:\HNVector.mapx" ); // 获取场景列表 scenes = doc.GetScenes(); // 获取第一个场景 scene = scenes.GetScene(0); MessageBox.Show(scene.Name); |  |

## Scene类

- Kind: `class`
- API name: `Scene`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Scene%E7%B1%BB.htm
- Content checksum: `b1cc0aecb5c5ea069e54676150046c98213381a457b18fe9bae6e2657be15e4b`

## Scene 类

场景

| 父类 | 描述 |
| --- | --- |
| DocumentItem | 地图文档元素基类 |

构造函数： public Scene();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| m_isFree | bool | ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ActiveLayer | G3DLayer | 可读写，激活图层 |
| Description | string | 可读写，场景描述 |
| DocItemType | DocItemType | 只读，获取项类型 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| EyesSpace | float | 可读写，立体显示视距 |
| FocalLength | float | 可读写，立体显示焦距 |
| IsProjTrans | bool | 可读写，动态投影标志 |
| IsReset | bool | 可读写，场景添加数据是否复位 |
| LayerCount | int | 只读，图层数 |
| Mode | SceneMode | 可读写，场景模型 |
| Name | string | 可读写，场景名字 |
| Parent | DocumentItem | 可读写，父项 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| PropertySet | PropertySet | 只读，获得该存储对应的一个属性集实例 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| Stereo | StereoMode | 可读写，立体显示模式 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddRenderElement ( Render3DElement renderElement ) | int 成功返回值为 1 ，失败为 0 | 将粒子元素添加到场景中 | renderElement ：粒子元素 |
| Append ( G3DLayer layer ) | int 成功则返回图层的序号 | 将图层添加到场景中 | layer ：图层对象 |
| Clear() | bool 成功返回 true ，失败返回 flase | 清空属性存储 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| ClearAllElement( short type ) | bool 成功返回 true ，失败返回 flase | 清空所有元素 | type ：元素类型 |
| CreateTerrainCache( int layerIndex, int startLevel, int endLevel, TerrainType cacheType ) | int 成功返回值为 1 ，失败为 0 | 生成地形缓存 | layerIndex ：当前图层索引 startLevel ：开始级数 endLevel ：终止级数 cacheType ：缓存类型， 1 表示原平台缓存， 2 表示针对 webGL 缓存缓存类型 |
| DelProperty( string name ) | bool 成功返回 true ，失败返回 flase | 删除指定名称的属性 , 如不支持删除则返回 false ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| DragIn( int index, G3DLayer layer ) | int 成功返回值为 1 ，失败为 0 | 拖拽入图层 | index ：指定位置序号 layer ：图层对象 |
| DragOut( G3DLayer layer ) | int 成功返回值为 1 ，失败为 0 | 拖拽出图层 | layer ：图层对象 |
| FromXML( string strXML ) | int 成功返回值为 1 ，失败为 0 | 载入 xml 结点 | strxml ： xml 序列 |
| GetEditLayer( EditLayerType dataType, SelectLayerControl layerState ) | List< G3DLayer > 获得满足条件的图层列表 | 根据外部指定的数据类型和图层状态 , 获取满足条件的图层 ( 一个图层可能返回多个图层 ) 获取图层列表 | dataType ：选择数据时的图层类型过滤符 layerState ：选择数据时的图层状态过滤符 |
| GetExtent ( ref Rect3D rc ) | bool 成功返回 true ，失败返回 flase | 获取范围 | rc ：【输出】获取的范围 |
| GetLayer( int index ) | G3DLayer 图层对象 | 获取图层对象 | index ：图层序号 |
| GetLayerEx( int renderIndex ) | G3DLayer 渲染索引对应的图层 | 根据渲染索引获取图层 | renderIndex ：图层的渲染索引值 |
| GetProjTrans() | SRefData 参考系信息 | 投影转换信息 | 无 |
| GetProperty( string name ) | Object 成功返回属性值 | 重载 . 获得指定名称的属性值 ( 引用 ) ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 |
| GetProperty( string name, out object val ) | bool 成功返回 true ，失败返回 flase | 重载 . 获得指定名称的属性值 ( 复制 ) ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 val ：【输出】属性值 |
| GetPropertyEx( string key ) | string 属性字符串 | 获取属性值 | key ：键值 |
| GetRenderElement( short type, int index ) | Render3DElement 粒子元素 | 获取粒子元素 | type ：特效类型 index ：索引 |
| GetRenderElementNum ( short type ) | int 成功则返回粒子特效元素个数 | 获取粒子元素个数 | type ：特效类型， 0 为粒子特效， 2 为水面特效。 |
| GetSDDriver() | ISDDriver 驱动对象 | 获取 ISD 驱动 | 无 |
| IndexOf( G3DLayer layer ) | int 成功则返回图层位置序号 | 获取图层序号 | layer ：图层对象 |
| Insert( int index, G3DLayer layer ) | int 成功返回值为 1 ，失败为 0 | 插入图层 | index ：位置序号 layer ：图层对象 |
| Move( int fromIndex, int toIndex ) | bool 成功返回 true ，失败返回 flase | 移动图层 | fromIndex ：开始位置序号 toIndex ：目标位置序号 |
| MoveToBottom( int index ) | bool 成功返回 true ，失败返回 flase | 移动到底 | index ：原位置序号 |
| MoveToDown( int index ) | bool 成功返回 true ，失败返回 flase | 往下移动 | index ：原位置序号 |
| MoveToTop( int index ) | bool 成功返回 true ，失败返回 flase | 移动到顶部 | index ：原位置序号 |
| MoveToUp( int index ) | bool 成功返回 true ，失败返回 flase | 往上移动 | index ：原位置序号 |
| Remove( int findex, int count ) | bool 成功返回 true ，失败返回 flase | 重载 . 删除图层 | findex ：开始位置序号 count ：删除个数 |
| Remove( int index ) | bool 成功返回 true ，失败返回 flase | 重载 . 删除图层 | index ：位置序号 |
| Remove( G3DLayer layer ) | bool 成功返回 true ，失败返回 flase | 重载 . 删除图层 | layer ：图层对象 |
| RemoveAll() | bool 成功返回 true ，失败返回 flase | 删除所有图层 | 无 |
| RemoveRenderElement ( short type, int index ) | bool 成功返回 true ，失败返回 flase | 删除粒子特效元素 | type ：粒子效果 ,0 为粒子特效， 2 为水面效果 index ：要删除元素的索引序号 |
| Select( QueryDef def, SelectOption opt ) | Select3DSet 成功返回结果集 | 图层选择 | def ：查询对象 opt ：图层选择参数信息 |
| SetProjTrans( SRefData newVal ) | 无 | 投影转换信息 | newVal ：参考系信息 |
| SetProperty( string key, string value ) | bool 成功返回 true ，失败返回 flase | 设置指定名称的属性值 , 如不支持设定则返回 false ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名称 val ：属性值 |
| SetPropertyEx( string key, string value ) | 无 | 设置属性值 | key ：键值 value ：具体值 |
| ToXML | string 成功返回 XML 序列 | 保存 xml 结点 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event Scene.Add3DElementHandle Add3DElement | 加载场景元素事件 | OwnScene ：获取场景对象 RenderElement ：获取渲染元素 |
| public event Scene.InsertLayerHandle InsertLayer | 插入图层事件 | FromIndex ：起始图层索引号 Index ：插入图层索引号 InsertedLayer ：获取插入图层 RemovedLayer ：获取移除图层 SenceWraper ：获取场景对象 ToIndex ：结束图层索引号 |
| public event Scene.MoveLayerHandle MoveLayer | 移动图层事件 | FromIndex ：起始图层索引号 Index ：插入图层索引号 InsertedLayer ：获取插入图层 RemovedLayer ：获取移除图层 SenceWraper ：获取场景对象 ToIndex ：结束图层索引号 |
| public event Scene.ProgressHandler ProgressMsg | 进度消息事件 | 无 |
| public event Scene.PropertyChangeHandle PropertyChanged | 属性改变事件 | 无 |
| public event Scene.Remove3DElementHandle Remove3DElement | 移除场景元素事件 | OwnScene ：获取场景对象 RenderElement ：获取渲染元素 |
| public event Scene.RemoveLayerHandle RemoveLayer | 移除图层事件 | FromIndex ：起始图层索引号 Index ：插入图层索引号 InsertedLayer ：获取插入图层 RemovedLayer ：获取移除图层 SenceWraper ：获取场景对象 ToIndex ：结束图层索引号 |

### 示例

#### AddRenderElement 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; Server svr = new Server(); SceneControl sceneCtrl = new SceneControl(); // 设置场景显示模式为平面 sceneCtrl.Mode = SceneMode.LOCAL; // 构建场景对象 Scene scene = new Scene(); // 设置场景名称 scene.Name = " 新场景 1" ; sceneCtrl.Append(scene); // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开简单要素类 bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 模型 " ); if (rtn) { // 创建模型图层对象 ModelLayer modelLayer = new ModelLayer(); // 关联数据 modelLayer.AttachData(sfcls); Scene scene = this .sceneCtrl.GetScene(0); // 添加模型图层到场景中 scene.Append(modelLayer); // 更新场景视图 this .sceneCtrl.Refresh(); // 复位显示 this .sceneCtrl.Reset(); // 获取粒子元素，烟花特效 ParticleElement particleElement = ParticleElement.GetUserParticleFromTemplate(DefParticleType.FireWork); if (particleElement != null ) { // 取场景中点，在中点处添加特效 Rect3D rect3d = new Rect3D(); scene.GetExtent( ref rect3d); double x = (rect3d.XMax + rect3d.XMin) / 2; double y = (rect3d.YMax + rect3d.YMin) / 2; double z = (rect3d.ZMax + rect3d.ZMin) / 2; Dot3D dot3d = new Dot3D(x, y, z); // 特效位置设置 particleElement.Position = dot3d; // 获取一个粒子元素里面第 1 个粒子效果 ParticleEffect particleEffect = particleElement.GetParticleEffect(0); // 获取粒子发射器 Emitter emitter = particleEffect.GetEmitter(0); // 设置粒子发射器相对场景节点位置 Dot3D pos = new Dot3D(0, 0, 16); emitter.Offset = pos; // 每秒发射的粒子数 emitter.EmissionRate = 5000; // 粒子发射器的最大偏移角度 emitter.Angle = 180; // 添加到场景 scene.AddRenderElement(particleElement); // 获取离子特效个数 int num = scene.GetRenderElementNum(0); // 更新场景 , 场景中屏幕元素变化之后更新场景 sceneCtrl.UpdateScene(scene, 0, num - 1, LayerOperType.SetLayerAppend); } |  |

备注： 1. 通过本方法，可以获取默认的粒子特效，该示例为在场景的中心添加烟花特效； 2. 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ， MapGIS.GeoMap.dll 。

#### Append 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; Scene scene = null ; // 二维图层 Vector3DLayer layer = null ; // 初始化矢量图层对象 layer = new Vector3DLayer(); // 设置矢量图层数据 Url layer.URL = "gdbp://MapGisLocal/HNSFDLG01/ds/25w/sfcls/XZQ_XZ_25w_polygon" ; // 设置图层显示名称 layer.Name = "hnerweiLayer" ; // 设置图层状态 layer.State = LayerState.Visible; // 初始化场景对象 scene = new Scene(); // 添加图层到场景对象中 scene.Append(layer); // 场景添加到场景控件用于显示 this .sceneCtrl.Append(scene); |  |

#### GetExtent 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; Server svr = new Server(); // 构建场景对象 Scene scene = new Scene(); // 设置场景名称 scene.Name = " 新场景 1" ; // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开简单要素类 bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 模型 " ); if (rtn) { // 创建模型图层对象 ModelLayer modelLayer = new ModelLayer(); // 关联数据 modelLayer.AttachData(sfcls); // 添加模型图层到场景中 scene.Append(modelLayer); // 取场景范围，在中点处添加特效 Rect3D rect3d = new Rect3D(); scene.GetExtent( ref rect3d); } |  |

备注： 通过本方法，可以获取场景的范围。此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ， MapGIS.GeoMap.dll 。

#### GetRenderElementNum 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; Server svr = new Server(); SceneControl sceneCtrl = new SceneControl(); // 设置场景显示模式为平面 sceneCtrl.Mode = SceneMode.LOCAL; // 构建场景对象 Scene scene = new Scene(); // 设置场景名称 scene.Name = " 新场景 1" ; sceneCtrl.Append(scene); // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开简单要素类 bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 模型 " ); if (rtn) { // 创建模型图层对象 ModelLayer modelLayer = new ModelLayer(); // 关联数据 modelLayer.AttachData(sfcls); Scene scene = this .sceneCtrl.GetScene(0); // 添加模型图层到场景中 scene.Append(modelLayer); // 更新场景视图 this .sceneCtrl.Refresh(); // 复位显示 this .sceneCtrl.Reset(); // 获取粒子元素，烟花特效 ParticleElement particleElement = ParticleElement.GetUserParticleFromTemplate(DefParticleType.FireWork); if (particleElement != null ) { // 取场景中点，在中点处添加特效 Rect3D rect3d = new Rect3D(); scene.GetExtent( ref rect3d); double x = (rect3d.XMax + rect3d.XMin) / 2; double y = (rect3d.YMax + rect3d.YMin) / 2; double z = (rect3d.ZMax + rect3d.ZMin) / 2; Dot3D dot3d = new Dot3D(x, y, z); // 特效位置设置 particleElement.Position = dot3d; // 获取一个粒子元素里面第 1 个粒子效果 ParticleEffect particleEffect = particleElement.GetParticleEffect(0); // 获取粒子发射器 Emitter emitter = particleEffect.GetEmitter(0); // 设置粒子发射器相对场景节点位置 Dot3D pos = new Dot3D(0, 0, 16); emitter.Offset = pos; // 每秒发射的粒子数 emitter.EmissionRate = 5000; // 粒子发射器的最大偏移角度 emitter.Angle = 180; // 添加到场景 scene.AddRenderElement(particleElement); // 获取离子特效个数 int num = scene.GetRenderElementNum(0); // 更新场景 , 场景中屏幕元素变化之后更新场景 sceneCtrl.UpdateScene(scene, 0, num - 1, LayerOperType.SetLayerAppend); } |  |

备注： 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoObjects.dll ， MapGIS.GeoMap.dll 。

#### RemoveRenderElement 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; Document doc = new Document(); int t = doc.Open( "E:\ 示例文档 .mapx" ); if (t > 0) { // 获取当前场景 Scene scene = this .sceneCtrl.GetScene(0); // 获取场景中粒子的个数， 0 为粒子效果 int num = scene.GetRenderElementNum(0); // 移除粒子特效，第一个参数是粒子效果，第二个参数是要删除元素的索引序号 bool t = scene.RemoveRenderElement(0, num - 1); // 更新场景，场景中屏幕元素变化之后调用，这里是移除粒子特效，最后一个参数选择 SetLayerDelete 方式 bool r = this .sceneCtrl.UpdateScene(scene, 0, num - 1, LayerOperType.SetLayerDelete); } |  |

备注： 此示例代码需要在 VS 工程里的引用下面添加如下组件，分别为 MapGIS.GeoDataBase.dll,MapGIS.GeoMap.dll 。

## SeachLight类

- Kind: `class`
- API name: `SeachLight`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-SeachLight%E7%B1%BB.htm
- Content checksum: `e84d21d05053fd755b34fa6348678f16356654bac243fbb8b9dcb7755c973094`

## SeachLight 类

探照灯

构造函数： public SeachLight();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetDiffColor() | Color 成功返回颜色对象 | 获取漫反射颜色 | 无 |
| GetSpColor() | Color 成功返回颜色对象 | 获取镜面反射颜色 | 无 |
| GetType() | int 成功返回灯光类型 | 获取灯光类型 | 无 |
| GetUse() | bool 使用返回 true ，不用返回 flase | 获取是否使用探照灯 | 无 |
| SetDiffColor( Color clr ) | 无 | 设置漫反射颜色 | clr ：颜色对象 |
| SetSpColor( Color clr ) | 无 | 设置镜面反射颜色 | clr ：颜色对象 |
| SetType( int type ) | 无 | 设置灯光类型 | type ：灯光类型 |
| SetUse( bool isUse ) | 无 | 设置是否使用探照灯 | isUse ：是否使用探照灯 |

## Select3DSetItem类

- Kind: `class`
- API name: `Select3DSetItem`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Select3DSetItem%E7%B1%BB.htm
- Content checksum: `063f97631a149cfb525e223a2ed943be4a70c1a3b13c1d869b27606cd8b7e1b3`

## Select3DSetItem 类

三维选择项

构造函数： public Select3DSetItem();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| IDList | List<long> | 可读写，要素 ID 列表 |
| Layer | G3DLayer | 可读写，三维图层 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |

## Select3DSet类

- Kind: `class`
- API name: `Select3DSet`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Select3DSet%E7%B1%BB.htm
- Content checksum: `c0187b7f981eed07ff2cd5a8612a93ba5f733c192438b40669128e1f368c9081`

## Select3DSet 类

三维选择集

构造函数： public Select3DSet();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append( G3DLayer layer, RecordSet xset ) | Int32 添加成功后的 ID | 重载 . 添加 ( 记录集 ) | layer ：三维图层 xset ：数据集 |
| Append( G3DLayer layer, List<long> ids ) | Int32 添加成功后的 ID | 重载 . 添加 ( 记录集 ) | layer ：三维图层 ids ：要素 ID 列表 |
| Clear( G3DLayer pLayer ) | bool 成功返回 true ，失败返回 flase | 重载 . 清空 | pLayer ：三维图层 |
| Clear() | bool 成功返回 true ，失败返回 flase | 重载 . 清空 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Get() | List< Select3DSetItem > 成功返回当前选择项 | 取 Select 3D SetItem | 无 |
| IndexOfSelectSetItem( G3DLayer layer, long oid ) | Int32 成功返回要素在选择集中的索引 | 是否存在 | layer ：层 oid ：要素 ID |
| Remove( G3DLayer layer, List<long> ids ) | bool 成功返回 true ，失败返回 flase | 重载 . 移除 ( 多个 ) | layer ：三维图层 ids ：要素 ID 列表 |
| Remove( G3DLayer layer, long oid ) | bool 成功返回 true ，失败返回 flase | 重载 . 移除 ( 单个 ) | layer ：三维图层 oid ：要素 ID |
| Union( Select3DSet selectSet, UnionMode mode ) | bool 成功返回 true ，失败返回 flase | 合并 | selectSet ：选择集 mode ：联合模式 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event Select3DSet.SelectSetChangedHandler SelectSetChanged | 查询设置对象改变事件 | 无 |

## Server3DLayer类

- Kind: `class`
- API name: `Server3DLayer`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Server3DLayer%E7%B1%BB.htm
- Content checksum: `c5bda78cb532ab32116480603cb091976f8a45e19d8530046d6418bdedb6373a`

## Server3DLayer 类

三维服务图层

| 父类 | 描述 |
| --- | --- |
| G3DLayer | 三维图层 |

构造函数： public Server3DLayer();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AccessMode | MapServerAccessMode | 可读写，服务访问模式 |
| IsShowCopyright | bool | 可读写，是否显示版权描述 |
| IsShowGrid | bool | 可读写，是否显示网格 ( 仅瓦片服务 ) |
| MapServer | MapServer | 可读写，地图服务 |
| TileCache | TileCache | 可读写，获取和设置瓦片缓存 |
| Transparent | short | 可读写，获取 / 设置图层透明度 |
| TransparentColor | int | 可读写，获取 / 设置图层透明色 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AdjustDisplayScale( Transformation trans, int dx, int dy, int ux, int uy, bool bUseMouseWheel, bool bRestore ) | bool 成功返回 true ，失败返回 false | 调整显示比例 | trans ：坐标转换对象 dx ： X 显示比 dy ： Y 显示比 ux ： X 显示比 uy ： Y 显示比 bUseMouseWheel ：是否使用鼠标滚轮 bRestore ：是否复位 |
| Clone() | G3DLayer 成功返回三维图层 | 克隆 | 无 |
| FromXML( string strxml ) | int 成功返回值为 1 ，失败为 0 | 重写 . 载入 xml 结点 | strxml ： xml 序列 |
| GetCustomGrid() | bool 自定义 :true 不自定义： false | 获得是否自定义网格信息 | 无 |
| GetLODLevel( ref int beginLevel, ref int endLevel ) | bool 成功返回 true ，失败返回 false | 获取 LOD 级别 | beginLevel ：【输出】开始级别 endLevel ：【输出】终止级别 |
| GetRelaTerRenderIndex() | int 成功返回图层号 | 获得依附的地形图层的图层标识（图层号） | 无 |
| GetRenderRect() | Rect 成功：渲染的范围，失败： null | 获取其渲染的范围 | 无 |
| GetTransparent( ref short alpha ) | bool 成功返回 true ，失败返回 false | 获取透明度 | alpha: 【输出】获取输出的透明度，范围 0-100 |
| GetTransparentColor( ref int colorNo ) | bool 成功返回 true ，失败返回 false | 获取透明色 | colorNo ：【输出】颜色号 |
| GetZoom() | int 返回显示级别 | 获取显示级别 | 无 |
| Prefetch( Rect rc, int minZoom, int maxZoom ) | bool 设置成功 True ，失败 False | 预设置图层信息 | rc ：范围 minZoom ：最小级别 maxZoom ：最大级别 |
| SetCustomGrid( bool custom ) | bool 设置成功 True ，失败 False | 设置是否自定义网格信息 | custom: true: 自定义， false 为不自定义 |
| SetLODLevel( int beginLevel, int endLevel ) | bool 设置成功 True ，失败 False | 设置 LOD 级别 | beginLevel ：开始级别 endLevel ：终止级别 |
| SetMapServerByType( MapServerType type ) | bool 设置成功 True ，失败 False | 设置地图服务类型 | type ：地图服务类型 |
| SetRelaTerRenderIndex( int index ) | bool 设置成功 True ，失败 False | 设置依附的地形图层的图层标识（图层号） | index: 图层号 |
| SetRenderRect( Rect rc ) | bool 设置成功 True ，失败 False | 设置其渲染的范围 | rc: 渲染的范围 |
| SetTransparent( short alpha ) | bool 成功： true 失败： false | 设置透明度 | alpha: 透明度，范围 0-100 |
| SetTransparentColor( int colorNo ) | bool 成功： true 失败： false | 设置透明色 | colorNo ：颜色号 |
| SetZoom( Transformation trans, int zoom, Dot dot ) | bool 成功： true 失败： false | 设置显示级别 | trans ：坐标转换对象 zoom ：显示级数 dot ：中心点 |
| ToXML() | string 成功返回 XML 序列 | 重写 . 保存 xml 结点 | 无 |

## Sky类

- Kind: `class`
- API name: `Sky`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Sky%E7%B1%BB.htm
- Content checksum: `4da7fd6cc60f55e59c2e9d5a7a8d85f5137580d68746eedc6c05fd4e631b04cb`

## Sky 类

天空

构造函数： public Sky();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Distance | double | 可读写，距离 |
| FirstDrawFlag | byte | 可读写，最先绘制 |
| MaterialName | string | 可读写，材质名称 |
| StartFlag | byte | 可读写，是否启用， 1 ：启用， 0 ：不启用 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetRotate() | Dot3D 成功返回天空旋转角度 | 获取天空 x 、 y 、 z 三方向的旋转角度 | 无 |
| SetRotate ( Dot3D angle ) | 无 | 设置天空 x 、 y 、 z 三方向的旋转角度 | angle ：各方向旋转角度 |

### 示例

#### SetRotate 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; using MapGIS.GeoDataBase; using MapGIS.GeoDataBase.GeoRaster; using MapGIS.GeoObjects.Geometry3D; using MapGIS.GeoObjects.Geometry; // 天空对象 Sky sk = new Sky(); // 获取场景视图中的天空对象 this .sceneCtrl.GetSky( ref sk); // 是否启用 1 ：启用， 0 ：不启用 sk.StartFlag = 1; // 设置材质名称 sk.MaterialName = "Examples/NoonSkyBox" ; // 天空高度 sk.Distance = 500000; // 设置天空 x 、 y 、 z 三方向的旋转角度 Dot3D dot = new Dot3D(); dot.X = 90; dot.Y = 100; dot.Z = 90; sk.SetRotate(dot); // 设置天空对象 this .sceneCtrl.SetSky(sk); |  |

备注： 此示例中涉及的场景控件对象 this .sceneCtrl ，是 Form 窗体中拖拽进来的场景控件，已进行界面布局等初始化，以下仅涉及天空设置功能相关。

下图分别是设置天空前的效果与设置天空之后的效果图：

## TerrainLayer类

- Kind: `class`
- API name: `TerrainLayer`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-TerrainLayer%E7%B1%BB.htm
- Content checksum: `2148134690627f7314f30ab7b8f1351616b30c5d66dc943f13b9e3c3740168ca`

## TerrainLayer 类

地形图层类

| 父类 | 描述 |
| --- | --- |
| Group3DLayer | 三维组图层 |

构造函数： public TerrainLayer();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| AttachData( IBasCls bascls ) | bool | 重写 . 附加外部数据 | bascls ：外部数据对象 |
| Clone() | G3DLayer 成功返回克隆之后的图层 | 重写 . 图层克隆 | 无 |
| ConnectData() | bool false 失败 true 成功 | 重写 . 连接数据 | 无 |
| DetachData() | bool false 失败 true 成功 | 重写 . 附加解除 | 无 |
| FromXML( string strxml ) | int 成功返回值为 1 ，失败为 0 | 重写 . 载入 xml 结点 | strxml ： xml 序列 |
| GetAltitude( Dots3D dots ) | int 成功返回值为 1 ，失败为 0 | 获取高程信息 | dots ：三维点 |
| GetCachePath() | string 图层缓存路径 | 获取图层的缓存路径 | 无 |
| GetCullingMode() | short 裁剪模式 1 空 ,2 顺时针 ,3 逆时针 , 失败为 0 | 获取地形的三角面片硬件裁剪模式 | 无 |
| GetCustomGrid() | bool 自定义 :true 不自定义： false | 获得是否自定义网格信息 | 无 |
| GetCutModel() | CutModelType 裁剪模式 0 最大范围， 1 地形范围 | 获取地形叠加地图或地形添加服务图层的裁剪模式 | 无 |
| GetData() | IBasCls 成功返回外部数据对象 | 重写 . 获取数据 | 无 |
| GetElevationScale( ref double scale ) | int 成功返回值为 1 ，失败为 0 | 获取高程比例尺 | scale ：【输出】高程比例尺 |
| GetExtent() | Rect3D 成功返回图层范围 | 重写 . 获取图层范围 | 无 |
| GetLayerHeight( ref double height ) | bool 成功返回 true ，失败返回 false | 获取图层的高度 | height: 【输出】图层高度 |
| GetLODLevel( ref int beginLevel, ref int endLevel ) | bool 成功返回 true ，失败返回 false | 重写 . 获取起止 LOD 级别 | beginLevel ：【输出】 起始 LOD 级别 endLevel ：【输出】 终止 LOD 级别 |
| GetMaxFrame( ref double wid, ref double hei ) | bool 获取成功 True ，失败 False | 获得网格大小 | wid: 【输出】网格的宽 hei: 【输出】网格的高 |
| GetOriginalPoint() | Dot 成功：网格原点，失败： null | 获得网格原点 | 无 |
| GetRenderRect() | Rect 成功：渲染的范围，失败： null | 获得其渲染的范围 | 无 |
| GetRenderSkirts() | bool 绘制裙边返回 True, 不绘制返回 Flase | 获取是否绘制裙边 | 无 |
| GetSRS() | SRefData 成功返回图层参照系 | 获取图层参照系 | 无 |
| GetTerrainColor() | string 成功返回地形设色的色表名称 | 获取地形设色的色表 | 无 |
| GetTerrainColorFile() | string 成功返回地形设色的色表文件路径 | 获取地形设色的色表文件路径 | 无 |
| GetTileGridNum() | int 成功返回瓦块网格数目，失败返回 -1 | 获取瓦块网格数目 | 无 |
| GetTransparency() | float 成功返回透明程度 , 失败返回 -1 | 获取地形透明度 | 无 |
| IsCheckHorizontal() | bool 是否开启了地平线检测 | 获取是否开启了地平线检测 | 无 |
| IsDiscardNeedLessPass() | bool 是否去掉不渲染的通道 | 获取是否去掉不渲染的通道 | 无 |
| IsTerrainColorDisp() | bool 是返回 true ，否返回 false | 获取是否地形设色 | 无 |
| SetCachePath( string cachePath ) | bool false 失败 true 成功 | 设置图层的缓存路径 | cachePath: 缓存路径 |
| SetCheckHorizontal( bool checkHorizontal ) | bool false 失败 true 成功 | 设置是否开启地平线检测 | checkHorizontal: 是否地平线检测 |
| SetCullingMode( short mode ) | bool false 失败 true 成功 | 设置地形的三角面片硬件裁剪模式 | mode ：裁剪模式 ( 1 空 ,2 顺时针 ,3 逆时针 |
| SetCustomGrid( bool custom ) | bool false 失败 true 成功 | 设置显示时关联的地图或者瓦片图层列表 | custom: true: 自定义 false ：不自定义 |
| SetCutModel( CutModelType model ) | bool false 失败 true 成功 | 设置地形叠加地图或地形添加服务 | model ：图层的裁剪模式 |
| SetDiscardNeedLessPass( bool discard ) | 无 | 设置是否去掉不渲染的通道 | discard: 是否去掉不渲染的通道 |
| SetElevationScale( double scale ) | int 0 失败 1 成功 | 设置高程比例尺 | scale ：高程比例尺 |
| SetExtent( Rect3D box ) | bool false 失败 true 成功 | 设置图层范围 | box ： 图层范围 |
| SetLayerHeight( double height ) | 无 | 设置图层的高度 | height ：图层高度 |
| SetLODLevel( int beginLevel, int endLevel ) | bool false 失败 true 成功 | 设置 LOD 级别 | beginLevel ：起始 LOD 级别 endLevel ：终止 LOD 级别 |
| SetMaxFrame( double wid, double hei ) | bool false 失败 true 成功 | 设置网格大小 | wid: 网格的宽 hei: 网格的高 |
| SetOriginalPoint( Dot oriDot ) | bool false 失败 true 成功 | 设置网格原点 | oriDot: 网格原点 |
| SetRenderRect( Rect rc ) | bool false 失败 true 成功 | 设置其渲染的范围 | rc: 渲染的范围 |
| SetRenderSkirts( bool render ) | bool false 失败 true 成功 | 设置是否绘制裙边 | render ：裁剪模式 ( 1 空 ,2 顺时针 ,3 逆时针 |
| SetSRS( SRefData srs ) | bool false 失败 true 成功 | 设置图层参照系 | srs ： 图层参照系 |
| SetTerrainColor( string colorTblName ) | int 0 失败 1 成功 | 设置地形设色 | colorTblName ：地形设色的色表名称 |
| SetTerrainColorDisp( bool disp ) | int 0 失败 1 成功 | 设置是否地形设色 | disp ：是否地形设色 |
| SetTerrainColorFile( string colorTblFile ) | int 0 失败 1 成功 | 设置地形设色文件路径 | colorTblFile ：地形设色的色表文件路径 |
| SetTileGridNum( int num ) | bool false 失败 true 成功 | 设置瓦块网格数目 | num ：需要设置的瓦块网格数目 |
| SetTransparency( float transparency ) | bool false 失败 true 成功 | 设置地形透明度 | transparency ：透明程度（ 0-100 ） |
| SetVisible( bool isvisible ) | bool false 失败 true 成功 | 设置是否可见 | isvisible ：是否可见 |
| ToXML() | string 成功返回 XML 序列 | 重写 . 保存 xml 结点 | 无 |

## Terrain类

- Kind: `class`
- API name: `Terrain`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Terrain%E7%B1%BB.htm
- Content checksum: `baa394e198b91877aacc8307a683225e4016edad9d37d9c66ee457dfee0f2426`

## Terrain 类

地形类

构造函数： public Terrain(int rNum, int cNum);

| 参数 | 描述 |
| --- | --- |
| rNum | 行数 |
| cNum | 列数 |

构造函数： public Terrain(int rNum, int cNum, TerrainType type);

| 参数 | 描述 |
| --- | --- |
| rNum | 行数 |
| cNum | 列数 |
| type | 地形类型 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ColNum | int | 只读，获取列数 |
| Matrix | double[] | 只读，获取行列矩阵 |
| MatrixUInt16 | ushort[] | 只读，获取 Uint16 行列矩阵 |
| Range | Rect | 只读，取矩形范围 |
| RowNum | int | 只读，获取行数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetTerrainMinMax( ref double terrainMin, ref double terrainMax ) | bool 成功返回 true ，失败返回 false | 获取地形某图层的最大值 , 最小值 | terrainMin: 【输出】最小值 terrainMax: 【输出】最大值 |
| New( int rNum, int cNum ) | double[] 成功返回 行列矩阵 | 新建地形数据 | rNum: 行数 cNum: 列数 |
| NewUInt16( int rNum, int cNum ) | ushort[] 成功返回 Uint16 行列矩阵 | 新建 Int16 的地形数据 | rNum: 行数 cNum: 列数 |
| SetRange( Rect rc ) | int 成功返回 1 ，失败返回小于等于 0 | 设置矩形范围 | rc: 矩形范围 |
| SetTerrainMinMax( double terrainMin, double terrainMax ) | bool 成功返回 true ，失败返回 false | 设置地形某图层的最大值 , 最小值 | terrainMin: 最小值 terrainMax: 最大值 |

## Theme3D类

- Kind: `class`
- API name: `Theme3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Theme3D%E7%B1%BB.htm
- Content checksum: `65f7a2a2fbd77e990287797078e2feee4701c4b08d26c4f550bde4154ea8b0e4`

## Theme3D 类

三维专题图基类

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| IsBaseTheme | bool | 只读，是否是单值或者分段专题图 |
| Name | string | 可读写，专题图名称 |
| Type | Theme3DType | 只读，专题图类型 |
| Visible | bool | 只读，专题图可见性 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| FromXML( string strXML ) | bool 成功返回 true ，失败返回 flase | 从 XML 导入 | strXML ： string 类型的 XML 文件 |
| GetCovering( Rect rc ) | Covering 成功返回 Covering 对象 | 获取包含指定范围内的指定依附层 | rc ：指定范围 |
| GetLabels( Rect rc ) | LabelSet 成功返回 LabelSet 对象 | 获取包含指定范围内所有标注 | rc ：指定范围 |
| GetModels( Rect rc ) | ModelSet 成功返回 ModelSet 对象 | 获取包含指定范围内的所有模型或矢量几何 | rc ：指定范围 |
| GetProperty( string name ) | Object 成功返回属性值 | 重载 . 获得指定名称的属性值 ( 引用 ) | name ：属性名称 |
| GetProperty( string name, ref object val ) | bool 成功返回 true ，失败返回 flase | 重载 . 获得指定名称的属性值 ( 复制 ) | name ：属性名称 val ：【 out 】属性值 |
| GetTerrain( Rect rc ) | Terrain 成功返回 Terrain 对象 | 获取包含指定范围内地形 | rc ：指定范围 |
| SetProperty( string name, object val ) | bool 成功返回 true ，失败返回 flase | 设置指定名称的属性值 , 如不支持设定则返回 0 | name ：属性名称 val ：属性值 |
| ToXML() | string 成功返回 XML 序列 | 导出 XML | 无 |

## Themes3D类

- Kind: `class`
- API name: `Themes3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Themes3D%E7%B1%BB.htm
- Content checksum: `621b2f1019ed88410072bc5cbebf0879084049ae3c51432556b3b857b912a465`

## Themes3D 类

三维专题图集合

构造函数： public Themes3D();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，获得专题图个数 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Append ( Theme3D theme ) | bool 成功返回 true ，失败返回 flase | 向集合中添加专题图 | theme ：专题图 |
| Clear() | bool 成功返回 true ，失败返回 flase | 清除集合中所有的专题图 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| FromXML( string strXML ) | bool 成功返回 true ，失败返回 flase | 从 XML 导入 | strXML ： string 类型的 XML 文件 |
| GetTheme( string strName ) | Theme3D 成功返回指定位置的专题图 | 重载 . 获取专题图，根据名称获得专题图 | strName ：专题图名称 |
| GetTheme( int index ) | Theme3D 成功返回指定位置的专题图 | 重载 . 获取专题图，根据索引获得专题图 | index ：专题图索引 |
| GetVisibleBaseTheme | Theme3D 成功返回三维专题图对象 | 获得可见的单值或统计专题图 | 无 |
| GetVisibleSurfaceTheme | Theme3D 成功返回三维专题图对象 | 获得可见的专题图 | 无 |
| Remove( int index ) | bool 成功返回 true ，失败返回 flase | 移除指定位置处的专题图 | index ：专题图位置 |
| ToXML() | string 成功返回 XML 序列 | 导出 XML | 无 |

### 示例

#### Append 方法示例

本示例为在三维场景中制作三维统一专题图，成功运行本示例，需在 Form 中添加 SceneControl 控件。

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; using MapGIS.GeoDataBase; // 打开简单要素类 SFeatureCls sfcls = new SFeatureCls(); bool t = sfcls.Open( @"gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /sfcls/ 省级行政区 " ); if (t) { // 初始化矢量图层对象 Vector3DLayer V3DLayer = new Vector3DLayer(); // 设置图层显示名称 V3DLayer.Name = sfcls.ClsName; // 设置图层状态 V3DLayer.State = LayerState.Visible; // 关联数据 V3DLayer.URL = sfcls.URL; V3DLayer.ConnectData(); // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 面图形信息 SurfaceInfo surInfo = new SurfaceInfo(); // 三维统一专题图 SimpleTheme3D theme3D = new SimpleTheme3D(); surInfo.FillColor = 5; // 设置名称 theme3D.Name = " 统一专题图 " ; // 设置可见 theme3D.Visible = true ; // 取图层的专题图集合 Themes3D themes3D = V3DLayer.Get3DThemes(); // 添加单值专题图到集合中 themes3D.Append(theme3D); scene.Append(V3DLayer); this .sceneCtrl.Reset(); } else { MessageBox.Show( " 打开失败！ " ); } sfcls.Close(); |  |

## UniqueTheme3D类

- Kind: `class`
- API name: `UniqueTheme3D`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-UniqueTheme3D%E7%B1%BB.htm
- Content checksum: `416dec3f66cc87d96292505c7e4f187592a8718942a1ae3f61a9bfd8ee6aa278`

## UniqueTheme3D 类

三维单值专题图

构造函数： public UniqueTheme3D();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| IsBaseTheme | bool | 只读，重写 . 是否是单值或者分段专题图 |
| Name | string | 可读写，专题图名称 ( 从 MapGIS.Scene3D.Theme3D 继承 ) |
| Type | Theme3DType | 只读，重写 . 专题图类型 |
| Visible | bool | 可读写，专题图可见性 ( 从 MapGIS.Scene3D.Theme3D 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddItem ( UniqueThemeInfo item ) | int 专题图信息序号 | 添加项 | item ：单值专题图信息 |
| Clear() | int 成功返回 1 ，失败返回 0 | 删除 | 无 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.Scene3D.Theme3D 继承 ) | 无 |
| FromXML( string strXML ) | bool 成功返回 true ，失败返回 flase | 重写 . 从 XML 导入 | strXML ： string 类型的 XML 文件 |
| GetAllOtherDataItemInfoSource() | Enum 成功返回其他数据绘制方式 | 获取其他数据绘制方式 | 无 |
| GetCovering( Rect rc ) | Covering 成功返回 Covering 对象 | 重写 . 获取包含指定范围内的指定依附层 | rc ：指定范围 |
| GetDefaultInfo() | ThemeInfo 成功返回 ThemeInfo 对象 | 获取缺省专题图信息 | 无 |
| GetExpression() | string 成功返回专题图表达式 | 获取专题图表达式 | 无 |
| GetItem( int index ) | UniqueThemeInfo 成功返回单值专题图信息 | 获取单值专题图信息 | index ：序号 |
| GetItemCount() | int 成功返回单值专题图信息个数 | 获取单值专题图信息个数 | 无 |
| GetLabels( Rect rc ) | LabelSet 成功返回 LabelSet 对象 | 获取包含指定范围内所有标注 ( 从 MapGIS.Scene3D.Theme3D 继承 ) | rc ：指定范围 |
| GetModels( Rect rc ) | ModelSet 成功返回 ModelSet 对象 | 重写 . 获取包含指定范围内的所有模型或矢量几何 | rc ：指定范围 |
| GetProperty( string name ) | object 成功返回属性值 | 重载 . 获得指定名称的属性值 ( 引用 ) ( 从 MapGIS.Scene3D.Theme3D 继承 ) | name ：属性名称 |
| GetProperty( string name, ref object val ) | bool 成功返回 true ，失败返回 flase | 重载 . 获得指定名称的属性值 ( 复制 ) ( 从 MapGIS.Scene3D.Theme3D 继承 ) | name ：属性名称 val ：【输出】属性值 |
| GetTerrain( Rect rc ) | Terrain 成功返回 Terrain 对象 | 获取包含指定范围内地形 ( 从 MapGIS.Scene3D.Theme3D 继承 ) | rc ：指定范围 |
| IndexOf( string strItemValue ) | int 成功返回索引号 | 寻找值为 strItemValue 的项索引 | strItemValue ：项 |
| InsertItem( int index, UniqueThemeInfo item ) | int 成功返回 1 ，失败返回 0 | 插入单值专题图信息 | index ：序号 item ：单值专题图信息 |
| MoveItemTo( int fromIndex, int toIndex ) | int 成功返回≥ 1 ，失败返回≤ 0 | 移动项 | fromIndex ：初始序号 toIndex ：移动位置序号 |
| OnGetInfoIndex( RecordSet currentSet ) | int 返回当前要素的 info 索引号，没找到返回 -1 | 获取当前要素的 info 索引号，没找到返回 -1 | currentSet ：当前要素集 |
| RemoveItem( string strItemValue ) | int 成功返回≥ 1 ，失败返回≤ 0 | 重载 . 移除单值专题图信息项 ，移除值为 strItemValue 的项 | strItemValue ：项值 |
| RemoveItem( int index ) | int 成功返回≥ 1 ，失败返回≤ 0 | 重载 . 移除单值专题图信息项，删除之后的语义是图元用未分类字段的颜色 | index ：序号 |
| ReverseInfo() | int 成功返回≥ 1 ，失败返回≤ 0 | 反转 | 无 |
| SetAllOtherDataItemInfoSource( Enum source ) | int 成功返回≥ 1 ，失败返回≤ 0 | 设置其他数据绘制方式 | source ：其他数据绘制方式 |
| SetDefaultInfo ( ThemeInfo geoInfo ) | int 成功返回≥ 1 ，失败返回≤ 0 | 设置缺省专题绘制信息 | geoInfo ：专题图信息 |
| SetExpression ( string strExpression ) | int 成功返回≥ 1 ，失败返回≤ 0 | 设置唯一字段表达式 | strExpression ：表达式 |
| SetItem( int index, UniqueThemeInfo item ) | int 成功返回≥ 1 ，失败返回≤ 0 | 修改单值专题图信息 | index ：序号 item ：单值专题图信息 |
| SetProperty( string name, object val ) | bool 成功返回 true ，失败返回 flase | 设置指定名称的属性值 ( 从 MapGIS.Scene3D.Theme3D 继承 ) | name ：属性名称 val ：属性值 |
| ToXML() | string 成功返回 XML 序列 | 重写 . 导出 XML | 无 |

### 示例

#### AddItem 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; using MapGIS.GeoObjects.Geometry3D; using MapGIS.GeoObjects.Geometry; using MapGIS.GeoObjects.Info; // 打开简单要素类 SFeatureCls sfcls = new SFeatureCls(); bool t = sfcls.Open( @"gdbp://MapGisLocal/ 示例数据 /ds/ 兰伯特 ( 全国 )_400 万 /sfcls/ 省级行政区 " ); if (t) { // 初始化矢量图层对象 Vector3DLayer V3DLayer = new Vector3DLayer(); // 设置图层显示名称 V3DLayer.Name = " 省级行政区 " ; // 设置图层状态 V3DLayer.State = LayerState.Visible; // 关联数据 V3DLayer.URL = sfcls.URL; V3DLayer.ConnectData(); // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 面图形信息 SurfaceInfo surInfo = new SurfaceInfo(); // 三维单值专题图 UniqueTheme3D uniqueTheme3D = new UniqueTheme3D(); // 属性字段唯一值 List< string > values = new List< string >(); // 设置字段表达式 uniqueTheme3D.SetExpression( " 省名 " ); // 设置名称 uniqueTheme3D.Name = " 单值专题图 " ; // 设置可见 uniqueTheme3D.Visible = true ; // 获取简单要素类中的该属性字段的属性值 ThemeCalculator.CalculateUniqueValues(sfcls, " 省名 " , out values); // 循环添加单值专题图项 for ( int i = 0; i < values.Count; i++) { // 面图形信息 surInfo.FillColor = 17 + i; surInfo.Ovprnt = true ; // 单值专题图信息 UniqueThemeInfo themeInfo = new UniqueThemeInfo(); // 设置面图形信息 themeInfo.GeoInfo = surInfo; // 设置值 themeInfo.Value = values[i].ToString(); // 设置名称 themeInfo.Caption = " 第 " + i + " 个 " ; // 添加项 uniqueTheme3D.AddItem(themeInfo); } // 设置缺省面图形信息 surInfo.FillColor = 6; surInfo.Ovprnt = true ; // 设置缺省信息 UniqueThemeInfo defaultInfo = new UniqueThemeInfo(); defaultInfo.GeoInfo = surInfo; defaultInfo.IsVisible = true ; uniqueTheme3D.SetDefaultInfo(defaultInfo); // 取图层的专题图集合 Themes3D themes3D = V3DLayer.Get3DThemes(); // 添加单值专题图到集合中 themes3D.Append(uniqueTheme3D); scene.Append(V3DLayer); this .sceneCtrl.Reset(); } else { MessageBox.Show( " 打开失败！ " ); } sfcls.Close(); |  |

备注： 运行该示例，需在 Form 里添加场景显示控件 SceneControl 。

#### SetDefaultInfo/SetExpression 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.SceneControll; #region 单值专题图 private void 单值专题图 ToolStripMenuItem_Click( object sender, EventArgs e) { // 取第一个场景 Scene scene = new Scene(); // 设置场景模式为平面模式 scene.Mode = SceneMode.LOCAL; // 取激活图层 Vector3DLayer layer = new Vector3DLayer(); layer.URL = "gdbp://MapGisLocal/Templates/sfcls/ 省级行政区 1" ; layer.State = LayerState.Editable; scene.Append(layer); // 面图形信息 SurfaceInfo surInfo = new SurfaceInfo(); // 三维单值专题图 UniqueTheme3D uniqueTheme3D = new UniqueTheme3D(); // 属性字段唯一值 List< string > values = new List< string >(); // 根据图层类型，把图层强转为简单要素类 SFeatureCls sfcls = layer.GetData() as SFeatureCls; // 三维矢量图层 Vector3DLayer V3DLayer = layer as Vector3DLayer; // 设置字段表达式 uniqueTheme3D.SetExpression( " 房地产业增加值 _2009" ); // 设置名称 uniqueTheme3D.Name = " 单值专题图 " ; // 设置可见 uniqueTheme3D.Visible = true ; // 获取简单要素类中的该属性字段的属性值 ThemeCalculator.CalculateUniqueValues(sfcls, " 房地产业增加值 _2009" , out values); // 循环添加单值专题图项 for ( int i = 0; i < values.Count; i++) { // 面图形信息 surInfo.FillColor = 166 + i; surInfo.Ovprnt = true ; // 单值专题图信息 UniqueThemeInfo themeInfo = new UniqueThemeInfo(); // 设置面图形信息 themeInfo.GeoInfo = surInfo; // 设置值 themeInfo.Value = values[i].ToString(); // 设置名称 themeInfo.Caption = " 第 " + i + " 个 " ; // 添加项 uniqueTheme3D.AddItem(themeInfo); } // 设置缺省面图形信息 surInfo.FillColor = 6; surInfo.Ovprnt = true ; // 设置缺省信息 UniqueThemeInfo defaultInfo = new UniqueThemeInfo(); defaultInfo.GeoInfo = surInfo; defaultInfo.IsVisible = true ; uniqueTheme3D.SetDefaultInfo(defaultInfo); // 取图层的专题图集合 Themes3D themes3D = V3DLayer.Get3DThemes(); // 添加单值专题图到集合中 themes3D.Append(uniqueTheme3D); // 添加专题图到场景控件用于显示 this .sceneControl.Append(scene); this .sceneControl.Refresh(); return ; } #endregion |  |

## Vector3DLayer类

- Kind: `class`
- API name: `Vector3DLayer`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-Vector3DLayer%E7%B1%BB.htm
- Content checksum: `4e6f0fc49ec911141795c4af9764364ec1d32e38e2a67c3abf311e246308564a`

## Vector3DLayer 类

矢量图层

| 父类 | 描述 |
| --- | --- |
| G3DLayer | 三维图层 |

构造函数： public Vector3DLayer();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| m_isFree | bool | 是否释放 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ClsType | XClsType | 只读，获取类类型 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| DataSourceType | ConnectType | 只读，获取数据源类型 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| DocItemType | DocItemType | 只读，获取项类型 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| GeometryType | GeomType | 只读，获取几何类型 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| IsValid | bool | 只读，是否有效 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| Name | string | 可读写，图层名称 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| Parent | DocumentItem | 可读写，父项 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| PropertySet | PropertySet | 只读，获得该存储对应的一个属性集实例 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| SfclsGuid | Guid | 只读，获取图层简单要素类的 GUID |
| State | LayerState | 可读写，图层状态 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| SysLibrary | SystemLibrary | 可读写，读写系统库 |
| SysLibraryGuid | Guid | 可读写，读写系统库 GUID |
| Type | G3DLayerType | 只读，获取图层类型 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |
| URL | string | 可读写，图层 URL ( 从 MapGIS.Scene3D.G3DLayer 继承 ) |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AttachData ( IBasCls bascls ) | bool 成功返回 true ，失败返回 flase | 重写 . 绑定数据 | bascls ：基础类 |
| Clear() | bool 成功返回 true ，失败返回 flase | 清空属性存储 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| Clone() | G3DLayer 成功返回 G3DLayer 对象 | 重写 . 克隆 | 无 |
| ConnectData() | bool 成功返回 true ，失败返回 flase | 重写 . 连接数据 | 无 |
| DelProperty( string name ) | bool 成功返回 true ，失败返回 flase | 删除指定名称的属性 , 如不支持删除则返回 false ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 |
| DetachData() | bool 成功返回 true ，失败返回 flase | 重写 . 断开连接数据 | 无 |
| Dispose() | bool 成功返回 true ，失败返回 flase | 销毁对象 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| FromXML( string strXML ) | bool 成功返回 true ，失败返回 flase | 重写 . 从 XML 导入 | strXML ： string 类型的 XML 文件 |
| Get3DThemes () | Themes3D 成功返回三维专题图 | 获取三维专题图 | 无 |
| GetBoardAutoPixelDistance ( ref double pixel, ref double maxDistance ) | bool 成功返回 true ，失败返回 flase | 获取点图层公告板模式下，自动放缩的像素大小和距离 | pixel ：【输出】像素大小 maxDistance ：【输出】公告板模式下自动放缩的最大距离 为 0 时 内部自动计算 ( 默认 ) |
| GetBoardOrigin () | bool 成功返回位置类型 | 获取和设置公告板显示的相对位置 | 无 |
| GetCachePath() | string 本地缓存目录路径 | 获取分页显示本地缓存目录路径 | 无 |
| GetCovering( Rect rc, ref Covering cover ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的指定依附层 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | rc ：指定范围 cover ：【输出】指定依附层对象 |
| GetData() | IBasCls 成功返回基础类对象 | 重写 . 获取数据 | 无 |
| GetDocItemType () | DocItemType 成功返回图层类型 | 获取图层类型 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | 无 |
| GetExtent() | Rect3D 成功返回三维矩形对象 | 重写 . 获取范围 | 无 |
| GetGlobeStretch () | bool 是返回 true ，否返回 flase | 获取是否球面拉伸 | 无 |
| GetIsDrawVector() | bool 成功返回 true ，失败返回 flase | 获取当前是否进行矢量绘制 | 无 |
| GetLabel() | Label3D 成功返回三维标注对象 | 获取三维标注 | 无 |
| GetLabels ( Rect rc, ref LabelSet labels ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内所有标注 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | rc ：指定矩形范围 labels ：【输出】指定范围标注对象 |
| GetLayerRenderIndex() | int 成功返回图层索引号 | 获取三维图层渲染索引号 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | 无 |
| GetLODLevel( ref int beginLevel, ref int endLevel ) | bool 成功返回 true ，失败返回 flase | 重写 . 获取起止 LOD 级别 | beginLevel ：【输出】开始级别 endLevel ：【输出】结束级别 |
| GetModels ( Rect rc, ref ModelSet geoms ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的所有模型或矢量几何 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | rc ：指定矩形范围 geoms ：【输出】指定范围模型或矢量几何对象 |
| GetProperty( string name ) | Object 成功返回属性值 | 重载 . 获得指定名称的属性值 ( 引用 ) ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 |
| GetProperty( string name, out object val ) | bool 成功返回 true ，失败返回 flase | 重载 . 获得指定名称的属性值 ( 复制 ) ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 val ：属性值 |
| GetPropertyEx( string key ) | string 返回扩展属性值 | 获取扩展属性 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | key ：扩展属性子键 |
| GetPointCloudMode() | bool 返回 true 为在使用 | 获取当前是否使用点云模式 | 无 |
| GetPointCloudSize( ref double size ) | int -2 表示中间层异常； 0 代表底层异常； 1 代表成功 | 获取当前使用点云模式下点的大小（像素级） | size: 点的大小 |
| GetRenderMode () | bool 返回 true 为矢量方式，返回 flase 为栅格方式 | 获取矢量图层在场景中的绘制方式 | 无 |
| GetRenderGridSize( ref int row, ref int col ) | int -2 表示当前为普通渲染，不能设置； -1 表示中间层异常； 0 代表底层异常； 1 代表成功 | 获取分块网格大小 | row: 【输出】行 col: 【输出】列 |
| GetRenderType() | ModelRenderType 返回渲染类型枚举值 | 获取图层渲染类型 | 无 |
| GetScale() | Dot3D 成功返回比例尺 | 获取三维显示比 | 无 |
| GetSRS() | SRefData 成功返回投影信息 | 重写 . 获取投影信息 | 无 |
| GetSRSIndex( ref ElpTransParam directParam, ref ElpTransParam reverseParam ) | int 成功返回＞ 0 ，失败返回≤ 0 | 获取椭球投影转换参数 【输出】正面投影参数【输出】背面投影参数 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | directParam ：【输出】正面投影参数 reverseParam ：【输出】背面投影参数 |
| GetStretchExpr () | string 返回拉伸字段表达式 | 获取拉伸字段表达式 | 无 |
| GetTerrain ( Rect rc, ref Terrain terrain ) | bool 成功返回 true ，失败返回 flase | 获取包含指定范围内的地形 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | rc ：指定矩形范围 terrain ：【输出】 指定范围地形对象 |
| GetTransparency () | Short 成功返回透明度值 | 获取透明度 | 无 |
| SetBoardAutoPixelDistance ( double pixel, double maxDistance ) | bool 成功返回 true ，失败返回 flase | 设置点图层公告板模式下，自动放缩的像素大小和距离 | pixel ：像素大小 为 0 时关闭自动放缩 默认 30 maxDistance ：放缩距离为 0 时自动计算放缩距离 默认 0 自动计算 |
| SetBoardOrigin( int type ) | bool 成功返回 true ，失败返回 flase | 设置公告板显示的相对位置 | type ：位置类型，默认在右上方（参数为 6 ） 0------1-------2 | | | 3------4-------5 | | | 6------7-------8 0 右下 1 中下 2 左下 3 右中 4 居中 5 左中 6 右上 7 中上 8 左上 如果返回值为 0 时，则公告板在指定点的右下方，如上图所示；其他的以此类推 |
| SetCachePath( string cachePath ) | int 1- 成功； 0- 失败 | 设置分页显示本地缓存目录路径 | cachePath: 本地缓存目录路径 |
| SetDrawVector( bool bIsVectorMode ) | bool 成功返回 true ，失败返回 flase | 设置图层为矢量方式绘制 | bIsVectorMode: 是否进行矢量方式绘制 |
| SetExtent( Rect3D box ) | bool 成功返回 true ，失败返回 flase | 重写 . 设置范围 | box ：三维矩形范围 |
| SetGlobeStretch ( bool bStretch ) | bool 成功返回 true ，失败返回 flase | 设置球面拉伸 | bStretch ：是否拉伸 |
| SetLabel( Label3D label ) | bool 成功返回 true ，失败返回 flase | 设置三维标注 | label ：三维标注对象 |
| SetLODLevel( int beginLevel, int endLevel ) | bool 成功返回 true ，失败返回 flase | 重写 . 设置起止 LOD 级别 | beginLevel ：开始级别 endLevel ：结束级别 |
| SetProperty( string name, object val ) | bool 成功返回 true ，失败返回 flase | 设置指定名称的属性值 , 如不支持设定则返回 false ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名称 val ：属性值 |
| SetPropertyEx( string key, string value ) | 无 | 设置扩展属性 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | key ：扩展属性子键 value ：扩展属性值 |
| SetPointCloudMode( bool isUse ) | int 返回 1 代表设置完成， -2 代表中间层异常， 0 代表底层异常 | 设置当前是否使用点云模式 | isUse: 是否使用 |
| SetPointCloudSize( double size ) | int 返回 1 代表设置完成， -2 代表中间层异常， 0 代表底层异常 | 设置当前使用点云模式下点的大小（像素级） | size: 点的大小 |
| SetRenderGridSize( int row, int col ) | int -1 表示当前为普通渲染，不能设置； -2 代表中间层异常； 0 代表底层异常； 1 代表成功 | 设置矢量图层分块网格大小 | row: 行 col: 列 |
| SetRenderType( ModelRenderType renderType ) | int -1 代表没有使用专题图显示，且图层类型非区数据时，尝试使用分块渲染导致失败； -2 代表中间层异常导致设置失败； 1 代表成功 | 设置图层的渲染方式（分块或者普通渲染） | renderType: 分块、普通渲染 |
| SetRenderMode ( bool bIsVectorMode ) | bool 成功返回 true ，失败返回 flase | 设置矢量图层在场景中的绘制方式 | bIsVectorMode ： true/false 矢量 / 栅格 |
| SetScale( Dot3D scale3D ) | bool 成功返回 true ，失败返回 flase | 设置三维显示比 | scale3D: 比例尺 |
| SetSRS ( SRefData srs ) | bool 成功返回 true ，失败返回 flase | 重写 . 设置投影信息 | srs ：投影信息 |
| SetSRSIndex( ElpTransParam directParam, ElpTransParam reverseParam ) | int 成功返回值大于 0 | 设置椭球投影转换参数 正面投影参数背面投影参数 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | directParam ：正面投影参数 reverseParam ：背面投影参数 |
| SetStretchExpr ( string strExpression ) | bool 成功返回 true ，失败返回 flase | 设置拉伸字段表达式 | strExpression ：拉伸字段表达式 |
| SetTransparency ( short trans ) | bool 成功返回 true ，失败返回 flase | 设置矢量图层的透明度 | trans ：透明度值，范围 0-100 |
| SetVisible ( bool isvisible ) | bool 成功返回 true ，失败返回 flase | 设置是否可见 | isvisible ：是否可见 |
| ToXML () | string 成功返回 XML 序列 | 重写 . 保存 xml 结点 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event G3DLayer.PropertyChangeHandle PropertyChanged | 属性改变事件 ( 从 MapGIS.Scene3D.G3DLayer 继承 ) | Layer ：获取图层对象 PropertyName ：获取属性名称 PropertyValue ：获取属性值 |

### 示例

#### AttachData 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; using MapGIS.GeoDataBase; Scene scene = null ; // 二维图层 Vector3DLayer layer = null ; // 二维数据 SFeatureCls sfcls = null ; sfcls = new SFeatureCls(); sfcls.Open( @"gdbp://MapGisLocal/HNSFDLG01/ds/25w/sfcls/XZQ_XZ_25w_polygon" ); // 初始化矢量图层对象 layer = new Vector3DLayer(); // 设置图层显示名称 layer.Name = "hnerweiLayer" ; // 设置图层状态 layer.State = LayerState.Visible; // 绑定数据 layer.AttachData(sfcls); // 初始化场景对象 scene = new Scene(); // 添加图层到场景对象中 scene.Append(layer); // 场景添加到场景控件用于显示 this .sceneCtrl.Append(scene); |  |

备注：也可以使用 URL 属性绑定要显示的数据，参考 Scene 类 ->Append 方法示例。

#### Get3DThemes 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoMap; using MapGIS.Scene3D; using MapGIS.SceneControll; Scene scene = new Scene(); // 设置场景模式为平面模式 scene.Mode = SceneMode.LOCAL; scene.RemoveAll(); // 取激活图层 Vector3DLayer layer = new Vector3DLayer(); Random rr = new Random(); layer.URL = "gdbp://MapGisLocal/Templates/sfcls/ 省级行政区 1" ; layer.State = LayerState.Editable; scene.Append(layer); // 三维统计专题图 ChartTheme3D chartTheme = new ChartTheme3D(); // 字段分段信息 ChartThemeInfo chartThemeInfo = null ; ChartThemeInfo chartThemeInfo1 = null ; // 设置字段分段信息 chartThemeInfo = new ChartThemeInfo(); chartThemeInfo.Caption = "zondy" ; chartThemeInfo.Expression = " 面积 " ; chartThemeInfo.IsVisible = true ; SurfaceInfo surInfo = new SurfaceInfo(); surInfo.FillColor = 6; surInfo.Ovprnt = true ; chartThemeInfo.GeoInfo = surInfo; // 设置字段分段信息 chartThemeInfo1 = new ChartThemeInfo(); chartThemeInfo1.Caption = "zondy1" ; chartThemeInfo1.Expression = " 周长 " ; chartThemeInfo1.IsVisible = true ; SurfaceInfo surInfo1 = new SurfaceInfo(); surInfo1.FillColor = 81; surInfo1.Ovprnt = true ; chartThemeInfo1.GeoInfo = surInfo1; // 配置统计专题图图形参数信息 ChartThemeRepresentInfo representInfo = new ChartThemeRepresentInfo(); // 小数位数 representInfo.DigitLabel = 1; // 实际值 representInfo.FormatLabel = ChartLabelFormat.Value; // 避免压盖 representInfo.IsAvoid = true ; // 最大长度 representInfo.MaxLength = 100; // 厚度百分比 representInfo.ThickPersent = 50; // 设置统计图样式 chartTheme.themeRepresentInfo = representInfo; // 设置统计图类型 --3D 直方图 chartTheme.ChartTypeWraper = Chart3DType.Type_3DBarModel; // 统计图名称 Random r = new Random(); chartTheme.Name = " 统计专题图 " + r.Next(1000); // 添加统计题图的字段表达式信息 chartTheme.AppendChartItem(chartThemeInfo); chartTheme.AppendChartItem(chartThemeInfo1); // 取三维矢量图层对象 Vector3DLayer v3Dlayer = layer as Vector3DLayer; // 取图层三维专题图集合 Themes3D themes3D = v3Dlayer.Get3DThemes(); // 添加三维统计专题图 themes3D.Append(chartTheme); if (themes3D != null ) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); // 添加专题图到场景控件用于显示 SceneControl sceneControl = new SceneControl(); sceneControl.Append(scene); sceneControl.Refresh(); |  |

#### GetBoardAutoPixelDistance 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 路面 " ); if (rtn) { // 创建模型图层对象 Vector3DLayer vector3dLayer = new Vector3DLayer(); vector3dLayer.URL = sfcls.URL; // 关联数据 vector3dLayer.ConnectData(); double pixel=0; double maxDistance = 0; bool rtn2 = vector3dLayer.GetBoardAutoPixelDistance( ref pixel, ref maxDistance); if (rtn2) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); sfcls.Close(); } else MessageBox.Show( " 数据打开失败 " ); |  |

#### GetBoardOrigin 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 路面 " ); if (rtn) { // 创建模型图层对象 Vector3DLayer vector3dLayer = new Vector3DLayer(); vector3dLayer.AttachData(sfcls); // 关联数据 int BoardOrigin = vector3dLayer.GetBoardOrigin(); MessageBox.Show( " 公告板显示的相对位置 :" +BoardOrigin); sfcls.Close(); } else MessageBox.Show( " 数据打开失败 " ); |  |

#### GetDocItemType 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 三维景观建模 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); scene = scenes.GetScene(0); G3DLayer layer = scene.GetLayer(0); DocItemType type = layer.GetDocItemType(); MessageBox.Show( " 类型为 :" +type); } else MessageBox.Show( " 文档打开失败 " ); |  |

#### GetGlobeStretch 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 路面 " ); if (rtn) { // 创建模型图层对象 Vector3DLayer vector3dLayer = new Vector3DLayer(); vector3dLayer.AttachData(sfcls); // 关联数据 bool rtn2 = vector3dLayer.GetGlobeStretch(); if (rtn2) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); sfcls.Close(); } else MessageBox.Show( " 数据打开失败 " ); |  |

#### GetLabels 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 地图文档 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); scene = scenes.GetScene(0); // 加载注记图层 G3DLayer layer = scene.GetLayer(0); Rect3D rect3d = layer.GetExtent(); Rect rect = new Rect(200, 800, 300, 1000); LabelSet labels = new LabelSet(); bool rtn = layer.GetLabels(rect, ref labels); if (rtn) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); } else MessageBox.Show( " 文档打开失败 " ); |  |

#### GetModels 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Geometry; Document doc = new Document(); int r = doc.Open( @"D:\studing software\MapGIS 10\Sample\ 三维景观建模 .mapx" ); if (r > 0) { Scene scene = new Scene(); Scenes scenes = doc.GetScenes(); scene = scenes.GetScene(0); G3DLayer layer = scene.GetLayer(0); ModelSet geoms = new ModelSet(); Rect rect = new Rect(50, 50, 60, 60); bool rtn = layer.GetModels(rect, ref geoms); if (rtn) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); } else MessageBox.Show( " 文档打开失败 " ); |  |

#### GetRenderMode 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 路面 " ); if (rtn) { // 创建模型图层对象 Vector3DLayer vector3dLayer = new Vector3DLayer(); vector3dLayer.AttachData(sfcls); // 关联数据 bool rtn2 = vector3dLayer.GetRenderMode(); if (rtn2) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); sfcls.Close(); } else MessageBox.Show( " 数据打开失败 " ); |  |

#### GetStretchExpr 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 路面 " ); if (rtn) { // 创建模型图层对象 Vector3DLayer vector3dLayer = new Vector3DLayer(); vector3dLayer.AttachData(sfcls); // 关联数据 string str = vector3dLayer.GetStretchExpr(); if (str!= null ) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); sfcls.Close(); } else MessageBox.Show( " 数据打开失败 " ); |  |

#### GetTerrain 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; DataBase gdb = null ; Server svr = new Server(); // 连接数据源，打开数据库 bool rtnCon = svr.Connect( "MapGisLocal" , "" , "" ); gdb = svr.OpenGDB( " 示例数据 " ); RasterDataSet _RasterDataSet = new RasterDataSet(gdb); bool rtn = _RasterDataSet.Open( " 中国晕眩图 " , RasAccessType.RasAccessType_ReadOnly); G3DLayer layer = new TerrainLayer(); bool rtn2 = layer.AttachData(_RasterDataSet); Rect3D rect3d = layer.GetExtent(); Rect rect = new Rect(200, 800, 300, 1000); int rNum = 100; int cNum = 100; Terrain terrain = new Terrain(rNum, cNum); bool rtn1 = layer.GetTerrain(rect, ref terrain); if (rtn1) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); gdb.Close(); svr.DisConnect(); |  |

#### GetTransparency 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 路面 " ); if (rtn) { // 创建模型图层对象 Vector3DLayer vector3dLayer = new Vector3DLayer(); vector3dLayer.AttachData(sfcls); // 关联数据 int Transparency = vector3dLayer.GetTransparency(); MessageBox.Show( " 透明度 :" + Transparency); sfcls.Close(); } else MessageBox.Show( " 数据打开失败 " ); |  |

#### SetBoardAutoPixelDistance 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 路面 " ); if (rtn) { // 创建模型图层对象 Vector3DLayer vector3dLayer = new Vector3DLayer(); vector3dLayer.AttachData(sfcls); // 关联数据 double pixel = 0; double maxDistance = 0; bool rtn2 = vector3dLayer.SetBoardAutoPixelDistance(pixel, maxDistance); if (rtn2) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); sfcls.Close(); } else MessageBox.Show( " 数据打开失败 " ); |  |

#### SetBoardOrigin 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 路面 " ); if (rtn) { // 创建模型图层对象 Vector3DLayer vector3dLayer = new Vector3DLayer(); vector3dLayer.AttachData(sfcls); // 关联数据 int type = 6; bool rtn2 = vector3dLayer.SetBoardOrigin(type); if (rtn2) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); sfcls.Close(); } else MessageBox.Show( " 数据打开失败 " ); |  |

#### SetGlobeStretch 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 路面 " ); if (rtn) { // 创建模型图层对象 Vector3DLayer vector3dLayer = new Vector3DLayer(); vector3dLayer.AttachData(sfcls); // 关联数据 bool rtn2 = vector3dLayer.SetGlobeStretch( true ); if (rtn2) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); sfcls.Close(); } else MessageBox.Show( " 数据打开失败 " ); |  |

#### SetRenderMode 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 路面 " ); if (rtn) { // 创建模型图层对象 Vector3DLayer vector3dLayer = new Vector3DLayer(); vector3dLayer.AttachData(sfcls); //true/false 矢量 / 栅格 bool mode = true ; bool rtn2 = vector3dLayer.SetRenderMode(mode); if (rtn2) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); sfcls.Close(); } else MessageBox.Show( " 数据打开失败 " ); |  |

#### SetSRS 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 路面 " ); if (rtn) { // 创建模型图层对象 Vector3DLayer vector3dLayer = new Vector3DLayer(); vector3dLayer.AttachData(sfcls); //true/false 矢量 / 栅格 SRefData sRefData = new SRefData(); sRefData.SRSName = " 大地坐标系 2" ; sRefData.Type = SRefType.JWD; sRefData.Spheroid = SRefEPType.Beijing54; // 椭球体类型 sRefData.ProjType = SRefPrjType.GaussKruger; // 投影类型 sRefData.Lon = 1102100; // 中央经线 sRefData.Rate = 1; // 空间数据水平比例尺倒数 sRefData.Unit = SRefLenUnit.Meter; bool rtn2 = vector3dLayer.SetSRS(sRefData); if (rtn2) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); sfcls.Close(); } else MessageBox.Show( " 数据打开失败 " ); |  |

#### SetStretchExpr 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 路面 " ); if (rtn) { // 创建模型图层对象 Vector3DLayer vector3dLayer = new Vector3DLayer(); vector3dLayer.AttachData(sfcls); string str = "" ; bool rtn2 = vector3dLayer.SetStretchExpr(str); if (rtn2) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); sfcls.Close(); } else MessageBox.Show( " 数据打开失败 " ); |  |

#### SetTransparency 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 路面 " ); if (rtn) { // 创建模型图层对象 Vector3DLayer vector3dLayer = new Vector3DLayer(); vector3dLayer.AttachData(sfcls); short tran = 10; bool rtn2 = vector3dLayer.SetTransparency(tran); if (rtn2) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); sfcls.Close(); } else MessageBox.Show( " 数据打开失败 " ); |  |

#### SetVisible 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 路面 " ); if (rtn) { // 创建模型图层对象 Vector3DLayer vector3dLayer = new Vector3DLayer(); vector3dLayer.AttachData(sfcls); //true/false 可见 / 不可见 bool isvisible = true ; bool rtn2 = vector3dLayer.SetVisible(isvisible); if (rtn2) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); sfcls.Close(); } else MessageBox.Show( " 数据打开失败 " ); |  |

#### ToXML 方法示例

| C# |  |
| --- | --- |
| using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; SFeatureCls sfcls = new SFeatureCls(); bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 路面 " ); if (rtn) { // 创建模型图层对象 Vector3DLayer vector3dLayer = new Vector3DLayer(); vector3dLayer.AttachData(sfcls); string str = vector3dLayer.ToXML(); if (str!= null ) { MessageBox.Show( " 成功 " ); } else MessageBox.Show( " 失败 " ); sfcls.Close(); } else MessageBox.Show( " 数据打开失败 " ); |  |

## WaterElement类

- Kind: `class`
- API name: `WaterElement`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/1-WaterElement%E7%B1%BB.htm
- Content checksum: `545581c46c7bc37ed008a75d018b82d328ac9c41331d584924e19cb9a142bf23`

## WaterElement 类

水面特效元素

| 父类 | 描述 |
| --- | --- |
| Render3DElement | 三维特效 |

构造函数： public WaterElement();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| m_isFree | bool | ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| DocItemType | DocItemType | 只读，获取项类型 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| Name | string | 可读写，名称 |
| Parent | DocumentItem | 可读写，父项 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| Position | Dot3D | 可读写，位置 |
| PropertySet | PropertySet | 只读，获得该存储对应的一个属性集实例 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) |
| Scale | Dot | 可读写，缩放 |
| Type | RenderType | 只读，重写 . 获取渲染类型 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clear() | bool 成功返回 true ，失败返回 flase | 清空属性存储 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| DelProperty( string name ) | bool 成功返回 true ，失败返回 flase | 删除指定名称的属性 , 如不支持删除则返回 false ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 |
| Dispose() | 无 | 销毁对象 ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | 无 |
| FromXML( string strXml ) | bool 成功返回 true ，失败返回 flase | 重写 . 从 XML 格式中加载 | strXml ：字符串 |
| GetProperty( string name ) | Object 成功返回属性值 | 重载 . 获得指定名称的属性值 ( 引用 ) ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 |
| GetProperty( string name, out object val ) | bool 成功返回 true ，失败返回 flase | 重载 . 获得指定名称的属性值 ( 复制 ) ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名 val ：【输出】属性值 |
| GetSize( ref double width, ref double height ) | bool 成功返回 true ，失败返回 flase | 获取大小 | width ：【输出】长度值 height ：【输出】高度值 |
| SetProperty( string name, object val ) | bool 成功返回 true ，失败返回 flase | 设置指定名称的属性值 , 如不支持设定则返回 false ( 从 MapGIS.GeoMap.DocumentItem 继承 ) | name ：属性名称 val ：属性值 |
| SetSize( double width, double height ) | 无 | 设置大小 | width ：长度值 height ：高度值 |
| ToXML | string 成功返回 XML 序列 | 重写 . 保存为 XML 格式 | 无 |

## AffectorType枚举

- Kind: `enum`
- API name: `AffectorType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-AffectorType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `0d240b402fc023ca5bf8cead111f7d96cf94997c2bb5e983d1e3560734ed9eb8`

## AffectorType 枚举

粒子影响器类型

### 成员

| 成员 | 说明 |
| --- | --- |
| ColourFader_Type | 单颜色类型 |
| ColourFader2_Type | 双颜色类型 |
| ColourImage_Type | 图片类型 |
| ColourInterpolator_Type | 颜色随时间渐变类型 |
| DefPlane_Type | 反射面类型 |
| DirRandom_Type | 随机发散类型 |
| Linear_Type | 线类型 |
| Rotator_Type | 类型 |
| Scaler_Type | 缩放类型 |
| Unknown_Type | 未知类型 |

## Chart3DType枚举

- Kind: `enum`
- API name: `Chart3DType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-Chart3DType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `35a3db90fd4c8f7970033560f429cffd5969e9382f389b1564dc92841b167d1b`

## Chart3DType 枚举

统计专题图类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Type_3DBarModel | 3D 直方图 |
| Type_3DLineModel | 3D 折线图 |
| Type_3DOverlayBarModel | 3D 叠置柱状图 |
| Type_3DPieModel | 3D 饼图 |
| Type_3DRingModel | 3D 环状图 |
| Type_Unknown | 未定义类型 |
| type3DCylinderModel | 3D 圆柱图 |

## CutModelType枚举

- Kind: `enum`
- API name: `CutModelType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-CutModelType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `42f210844bd7f93cbf13fca361ec715e4eb5c1a01a089cce183d54088adfba2e`

## CutModelType 枚举

模型切割类型

### 成员

| 成员 | 说明 |
| --- | --- |
| BIGER_RANGE | 最大范围 |
| TERRAIN_RANGE | 地形范围 |
| Unknown | 未知 |

## DefParticleType枚举

- Kind: `enum`
- API name: `DefParticleType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-DefParticleType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `70b75f6492879d171d049a48acedc332f0969a81cbba5a99c91c89145bd32ba4`

## DefParticleType 枚举

粒子模版类型

### 成员

| 成员 | 说明 |
| --- | --- |
| FireWork | 烟花 |
| Fount | 喷泉 |
| Rain | 降雨 |
| Smoke | 烟雾 |
| Snow | 降雪 |
| UserDefined | 用户自定义 |

## EmitterType枚举

- Kind: `enum`
- API name: `EmitterType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-EmitterType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `b351e3427aa0e6512d20e7655ea838a447f65df7356abd39c6588edb2c6918e6`

## EmitterType 枚举

粒子发射器类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Box_Emitter_Type | 盒子类型 |
| Cylinder_Emitter_Type | 圆柱类型 |
| Ellisoid_Emitter_Type | 椭圆类型 |
| HollowEllosoid_Emitter_Type | 带洞椭圆 |
| Point_Emitter_Type | 点类型 |
| Ring_Emitter_Type | 环状类型 |
| Unknown_Type | 未知类型 |

## FogMode枚举

- Kind: `enum`
- API name: `FogMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-FogMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `39d17df61b1a8ba34b783d8d59a422e43d53e8b27c22ee25dd6814c31d069929`

## FogMode 枚举

雾效模式

### 成员

| 成员 | 说明 |
| --- | --- |
| FOG_EXP | 扩张形 |
| FOG_EXP2 | 扩张形 2 |
| FOG_LINEAR | 线形 |
| FOG_NONE | 无雾效 |

## LabelOriginType枚举

- Kind: `enum`
- API name: `LabelOriginType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-LabelOriginType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `08d34908f22d8adf92c9acce11bb7c70d347d5012d54cc4ea9fb4647aafe8555`

## LabelOriginType 枚举

标注的相对原点位置

### 成员

| 成员 | 说明 |
| --- | --- |
| Bottom_Center | 底部中央 |
| Bottom_Left | 左下角 |
| Bottom_Right | 右下角 |
| Center | 正中心 |
| Center_Left | 左边中央 |
| Center_Right | 右边中央 |
| Top_Center | 顶部中央 |
| Top_Left | 左上角 |
| Top_Right | 右上角 |

## LightType枚举

- Kind: `enum`
- API name: `LightType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-LightType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `50288b3cadb4a4bd63a5990112de387735d322b37212651d0d664891c5d94b25`

## LightType 枚举

灯光类型

### 成员

| 成员 | 说明 |
| --- | --- |
| LT_DIRECTIONAL | 平行光 |
| LT_POINT | 点光源 |
| LT_SPOTLIGHT | 聚光灯 |
| LT_UNKNOWN |  |

## ModelDataType枚举

- Kind: `enum`
- API name: `ModelDataType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-ModelDataType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `41737bf9b0ba0c4e8d8dba2f7798e634a33ced0e7a50203841545aaf874c29ac`

## ModelDataType 枚举

模型数据类型

### 成员

| 成员 | 说明 |
| --- | --- |
| LandScape | 景观模型 |
| M3dCache | m3d 缓存 |
| Oblique | 倾斜摄影 |

## ModelRenderType枚举

- Kind: `enum`
- API name: `ModelRenderType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-ModelRenderType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `ffa88ec95c9969290cc482d251fef8d7b09d6505eacd73ca34fdd29b45aafcaf`

## ModelRenderType 枚举

模型渲染类型

### 成员

| 成员 | 说明 |
| --- | --- |
| RenderCommon | 普通渲染 |
| RenderGrid | 分块渲染 |

## ProjectionType枚举

- Kind: `enum`
- API name: `ProjectionType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-ProjectionType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `ba0d5e44dfc1a3525a8a21a77ac6600ac1276cbfb93886b7acfe15797e6da835`

## ProjectionType 枚举

三维场景投影类型

### 成员

| 成员 | 说明 |
| --- | --- |
| PT_ORTHOGRAPHIC | 平行投影（无近大远小效果） |
| HDF_Log | 透视投影 |

## RenderFaceType枚举

- Kind: `enum`
- API name: `RenderFaceType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-RenderFaceType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `b54d7abd146a9abc498efa83acbbe5867b51d1f3bf29d15b1527a3c7e545b01f`

## RenderFaceType 枚举

公告方向

### 成员

| 成员 | 说明 |
| --- | --- |
| Orientrd_Commom | 粒子面向一个固定的方向 |
| Orientrd_Self | 粒子面向自己的方向向量 |
| Perpendicluar_Common | 粒子垂直于一个共同的固定的方向向量 |
| Perpendicluar_Self | 粒子垂直于他们自己的方向向量 |
| Type_Point | 默认排序，完全面对摄像机 |

## RenderType枚举

- Kind: `enum`
- API name: `RenderType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-RenderType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `fb13b53d283adbd97e7af2cfae5a2d5973cb5c35aedcec1f5bb5df8d4062d01c`

## RenderType 枚举

渲染类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Type_Extend | 其他 |
| Type_Overlay | overlay 类型 |
| Type_Particle | 粒子类型 |
| Type_Water | 水面效果 |
| Unknown_Type | 未知类型 |

## SceneDetailLevel枚举

- Kind: `enum`
- API name: `SceneDetailLevel`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-SceneDetailLevel%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `922972e76a9a3ab2f03dd595d8fa63d2e43281758b5d052e750a63b5239f9419`

## SceneDetailLevel 枚举

三维场景模型显示模式

### 成员

| 成员 | 说明 |
| --- | --- |
| SDL_POINTS | 模型显示为点模式 |
| SDL_SOLID | 模型显示为面模式 |
| SDL_WIREFRAME | 模型显示为线框模式 |

## SceneMode枚举

- Kind: `enum`
- API name: `SceneMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-SceneMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `1fbe38b0a6321feb7ced559db03d258396e9cdb7f92d3a1ab381685cfcc5bfef`

## SceneMode 枚举

场景模式

### 成员

| 成员 | 说明 |
| --- | --- |
| GLOBE | 全球模式 |
| LOCAL | 局部沙盘模式 |

## StereoMode枚举

- Kind: `enum`
- API name: `StereoMode`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-StereoMode%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `210f29515ad4252a6f4da04390f24c0492e7c2227607fcdc7490851ae4595b16`

## StereoMode 枚举

立体显示模式

### 成员

| 成员 | 说明 |
| --- | --- |
| SM_ANAGLYPH_RC | 红青立体显示 |
| SM_ANAGLYPH_YB | 黄蓝立体显示 |
| SM_DUALOUTPUT | 模型显示为线框模式 |
| SM_INTERLACED_CB | 棋盘交错（水平垂直同时交错模式） |
| SM_INTERLACED_H | 水平交错模式 |
| SM_INTERLACED_V | 垂直交错模式 |
| SM_LIMIT | 不支持 |
| SM_NONE | 非立体显示 |
| SM_SHUTTERGLASSES | 四缓存主动立体 快门眼镜模式 |
| SM_TILE_H | 水平平铺（左右两个） |
| SM_TILE_V | 垂直平铺 上下两个 |

## TerrainType枚举

- Kind: `enum`
- API name: `TerrainType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-TerrainType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `46ddf65f4a964d58b47719e1059137aa179d5a150519a601b9102982135f95c9`

## TerrainType 枚举

地形的数据类型

### 成员

| 成员 | 说明 |
| --- | --- |
| SDL_POINTS | 模型显示为点模式 |
| SDL_SOLID | 模型显示为面模式 |
| SDL_WIREFRAME | 模型显示为线框模式 |

## Theme3DType枚举

- Kind: `enum`
- API name: `Theme3DType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/03-MapGIS.GeoMap/MapGIS.Scene3D/4-Theme3DType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `1f406cf4814655ad2d612751f5179a3285688a0272d66a69b4b0b54021a33ad9`

## Theme3DType 枚举

三维专题图类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Type_3DBaseTheme | 简单专题图 |
| Type_3DChartTheme | 统计专题图 |
| Type_3DLabelTheme | 三维动态标注专题图 |
| Type_3DMultiClassTheme | 多表达式分段专题图 |
| Type_3DUniqueTheme | 唯一值专题图 |
| Unknown | 未知类型 |
