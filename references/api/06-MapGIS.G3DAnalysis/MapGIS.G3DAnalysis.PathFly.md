# MapGIS.G3DAnalysis.PathFly

- Assembly: `06-MapGIS.G3DAnalysis`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.G3DAnalysis.PathFly命名空间

- Kind: `namespace`
- API name: `MapGIS.G3DAnalysis.PathFly`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/0-MapGIS.G3DAnalysis.PathFly%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `799b5d11c6874ccc783ad4c6fd9b15c194f50dd8a5da37c71bc00d9f96c13082`

# MapGIS.G3DAnalysis.PathFly 命名空间

三维场景路径漫游

| 类 | 说明 |
| --- | --- |
| AngleInfo | 角度信息 |
| AnimFlyNodeInfo | 路径漫游路径节点信息 |
| FlyingEventArgs | 路径漫游的漫游事件参数 |
| FlyStateChangeEventArgs | 路径漫游状态改变事件参数 |
| G3DAnimFly | 动画漫游操作类 |
| G3DPathFly | 路径漫游操作类 |
| G3DPathFlyFile | 路径漫游操路径信息操作类 |
| G3DPathOperate | 路径操作 |
| HeightInfo | 高度信息 |
| InsertValueInfo | 插值信息 |
| ModelInfo | 模型信息 |
| PathFlyNodeInfo | 路径漫游路径节点信息 |
| SpeedInfo | 速度信息 |

| 委托 | 说明 |
| --- | --- |
| G3DPathFly.FlyProHandler | 路径漫游的漫游事件处理函数 |
| G3DPathFly.FlyStateChangeHandler | 路径漫游的漫游状态改变事件处理函数 |

| 枚举 | 说明 |
| --- | --- |
| FlyHeightType | 飞行高度模式 |
| FlyStateType | 飞行状态模式 |
| FlyType | 飞行模式 |
| FlyViewType | 漫游观察类型 |
| HeightType | 飞行高度模式 |
| InterpolationType | 插值类型 |
| PathSmoothType | 路径光滑效果枚举 |
| RadiusType | 插值半径类型 |
| RotateType | 线性插值时的旋转方式 |
| SpeedType | 速度类型 |

## AngleInfo类

- Kind: `class`
- API name: `AngleInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/1-AngleInfo%E7%B1%BB.htm
- Content checksum: `a14d7c27f1a5c2ced32c330f179ea2b3cfcf2444ecd51fbac567fde05665b11b`

## AngleInfo 类

角度信息

构造函数： public AngleInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| IsUseFixedPitchAngle | bool | 可读写，是否使用统一俯仰角 |
| IsUseFixedRotateAngle | bool | 可读写，是否使用统一方位角 |
| IsUseFixedSlopeAngle | bool | 可读写，是否使用统一倾斜角 |
| PitchAngle | float | 可读写，俯仰角度 |
| RotateAngle | float | 可读写，旋转角度（方位角） |
| SlopeAngle | float | 可读写，倾斜角度 |

## AnimFlyNodeInfo类

- Kind: `class`
- API name: `AnimFlyNodeInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/1-AnimFlyNodeInfo%E7%B1%BB.htm
- Content checksum: `0264f1680615071110f6e9d6b031b9d46d7c5a4dbdb3842f49ea9f1141b09cbf`

## AnimFlyNodeInfo 类

路径漫游路径节点信息

构造函数： public AnimFlyNodeInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Pos | Dot3D | 可读写，路径点坐标 |
| Speed | float | 可读写，速度 |

## FlyingEventArgs类

- Kind: `class`
- API name: `FlyingEventArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/1-FlyingEventArgs%E7%B1%BB.htm
- Content checksum: `8e9da4b40b35d5e0dc191a573f78de14e34e3ca5a561762335624c33aaeeddd6`

## FlyingEventArgs 类

路径漫游漫游事件消息

构造函数： public FlyingEventArgs(Dot3D currentPos);

| 参数 | 描述 |
| --- | --- |
| currentPos | 当前位置 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| CurrentPos | Dot3D | 只读，当前位置 |

## FlyStateChangeEventArgs类

- Kind: `class`
- API name: `FlyStateChangeEventArgs`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/1-FlyStateChangeEventArgs%E7%B1%BB.htm
- Content checksum: `ca58fc23ed9c8cff1671aedcaaadc5bfc43c7d6829e08ddcc56466c5c9050b8a`

## FlyStateChangeEventArgs 类

路径漫游状态改变事件参数

构造函数： public FlyStateChangeEventArgs(FlyStateType state);

| 参数 | 描述 |
| --- | --- |
| state | 飞行状态模式 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| State | FlyStateType | 只读，获取飞行状态模式 |

## G3DAnimFly类

- Kind: `class`
- API name: `G3DAnimFly`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/1-G3DAnimFly%E7%B1%BB.htm
- Content checksum: `e3e25fe7ec385de097c2828daa21e167fb9dd48139952b238e5540ce6b28b8b1`

## G3DAnimFly 类

动画漫游操作类

构造函数： public G3DAnimFly();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Back() | 无 | 相机以后退的方式看漫游 | 无 |
| Begin() | 无 | 开始漫游 | 无 |
| CreateAnimFly( Camera camera, List< Dot3D > posInfo, double defaultSpeed, string meshfile, FlyType flyMode ) | bool 成功返回 true | 重载 . 创建动画漫游 | camera ：相机 posInfo ：动画漫游的路径位置信息 defaultSpeed ：路径漫游的默认速度 meshfile ：动画的模型文件名 flyMode ：漫游的模式，分为平面和球面 |
| CreateAnimFly ( Camera camera, List< AnimFlyNodeInfo > nodeInfo, string meshfile, FlyType flyMode ) | bool 成功返回 true | 重载 . 创建动画漫游 | camera: 相机 nodeInfo: 动画漫游的路径信息 meshfile: 动画的模型文件名 flyMode: 漫游的模式，分为平面和球面 |
| DestroyAnimFly() | bool 成功返回 true | 销毁动画漫游 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| EnableAnimation( int index, bool enable ) | bool 成功返回 true | 设置动画状态 | index ：需要进行设置的动画对应的索引值 enable ： true: 动画有效， false: 动画无效 |
| End() | 无 | 结束漫游 | 无 |
| FlyToEndPos() | bool 成功返回 true | 定位到终点 | 无 |
| FlyToStartPos() | bool 成功返回 true | 定位到起始点 | 无 |
| GetAnimationCount() | int 成功返回动画的动作个数 | 获取动画的动作个数 | 无 |
| GetAnimationName( int index ) | string 获取的动画名 | 根据索引获取动画名 | index ：需要获取名字的动画索引值 |
| GetFlyHeight() | double 飞行时的高度 | 获取飞行时的高度 | 无 |
| IsFollowTerrain() | bool 成功返回 true | 设置漫游的高程模式是否为依附于地形 | 无 |
| IsKeepCamera() | bool true: 相机位置不变 ,false: 相机跟随物体运动 | 是否保持相机位置不变 | 无 |
| Reverse() | 无 | 反向漫游 | 无 |
| SetCameraoffset( Dot3D offset ) | bool 成功返回 true | 设置相机相对于跟随物体的偏移 | offset ：相机对于漫游物体的偏移量 |
| SetCommonHeight( double height ) | bool 成功返回 true | 设置统一的高度，设置后，节点信息里面的高度将不起作用 | height ：统一的高度值，和是否依附于地形的高程模式相关联 |
| SetFollowObjRotate( double degree, Dot3D direct ) | bool 成功返回 true | 设置跟随物体的旋转 | degree ：旋转角度 direct ：旋转方向 |
| SetFollowObjScale ( Dot3D objScale ) | bool 成功返回 true | 设置跟随物体的缩放比例 | objScale ：跟随物体的缩放比 |
| SetFollowObjSize( double modelsize ) | bool 成功返回 true | 设置跟随物体的尺寸 | modelsize ：跟随物体的尺寸 |
| SetInsertInfo ( InsertValueInfo insertValueInfo ) | bool 成功返回 true | 设置插值信息 | insertValueInfo ：路径漫游插值信息 |
| SetIsFollowTerrain( bool isFollowTerrain ) | bool 成功返回 true | 设置高度模式是否依附于地形 | isFollowTerrain ：是否依附地形， true: 依附于地形 , 采用相对地形的高度模式 ;false: 不依附于地形，采用绝对高度 |
| SetIsKeepCamera( bool isKeep ) | bool 成功返回 true | 是否保持相机位置不变 | isKeep ： true: 保持相机位置不变 false: 相机跟随模型一起漫游 |
| SetIsLoop( bool isLoop ) | bool 成功返回 true | 设置是否循环 | isLoop ：路径漫游是否循环 |
| SetPathInfoList( List< AnimFlyNodeInfo > nodeInfo ) | bool 成功返回 true | 更新动画漫游的路径节点信息 | nodeInfo ：动画漫游路径点序列信息 |
| SetSpeedInfo( SpeedInfo speedInfo ) | bool 成功返回 true | 设置速度信息 | speedInfo ：路径漫游速度信息 |
| SetStaticLookPoint( Dot3D staticPoint ) | bool 成功返回 true | 设置在某个点上定点观察 | staticPoint: 进行顶点观察的点位置 |
| Suspend() | 无 | 暂停漫游 | 无 |

### 示例

#### CreateAnimFly(Camera,List<AnimFlyNodeInfo>,String,FlyType) 方法示例

| C# |
| --- |
| using MapGIS.G3DAnalysis.PathFly; using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; using MapGIS.G3DAnalysis.GeoModeling; using MapGIS.GeoObjects.Geometry; Server svr = new Server(); // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开简单要素类 bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 模型 " ); if (rtn) { // 创建模型图层对象 ModelLayer modelLayer = new ModelLayer(); // 关联数据 modelLayer.AttachData(sfcls); // 创建场景对象 Scene scene = new Scene(); // 添加模型图层到场景中 scene.Append(modelLayer); // 添加场景到场景显示控件中 this .sceneCtrl.Append(scene); // 更新场景视图 this .sceneCtrl.Refresh(); // 复位显示 this .sceneCtrl.Reset(); // 创建相机对象 Camera camera = new Camera(); // 获取当前场景的相机 sceneCtrl.GetCamera( ref camera); G3DAnimFly g3dAnimFly = new G3DAnimFly(); // 控制点信息列表 List<AnimFlyNodeInfo> nodeInfoLst = new List<AnimFlyNodeInfo>(); // 路径操作对象 G3DPathOperate pathOper = new G3DPathOperate(camera); // 设置漫游路径坐标点 ( 设置设置三个点） Dot3D dot1 = new Dot3D(26.1345386505127, 19.2962131500244, 3.70347356796265); Dot3D dot2 = new Dot3D(48.90087890625, 36.9625549316406, 8.543212890625); Dot3D dot3 = new Dot3D(61.8438110351563, 53.5401191711426, 9.49627590179443); // 分别设置三个节点的漫游信息 AnimFlyNodeInfo nodeInfo1 = new AnimFlyNodeInfo(); // 路径点坐标 nodeInfo1.Pos = dot1; // 设置节点速度 nodeInfo1.Speed = 5; // 路径漫游路径节点信息 AnimFlyNodeInfo nodeInfo2 = new AnimFlyNodeInfo(); nodeInfo2.Pos = dot2; nodeInfo2.Speed = 5; // 路径漫游路径节点信息 AnimFlyNodeInfo nodeInfo3 = new AnimFlyNodeInfo(); nodeInfo3.Pos = dot3; nodeInfo3.Speed = 5; // 将路径漫游节点信息添加到数组中 nodeInfoLst.Add(nodeInfo1); nodeInfoLst.Add(nodeInfo2); nodeInfoLst.Add(nodeInfo3); // 创建插值对象 InsertValueInfo insertValueInfo = new InsertValueInfo(); // 设置插值类型为线性插值 insertValueInfo.InsertValueType = InterpolationType.Type_Spline; // 是否过控制点 insertValueInfo.IsPassControlPnt = true ; // 开始段比例 insertValueInfo.StartScale = 0.2f; // 结束段比例 insertValueInfo.EndScale = 0.2f; // 光滑度数，范围为 1 到 10, 值越大越光滑，仅对样条插值有效 insertValueInfo.SmoothValue = PathSmoothType.Smooth_Nice; if (pathOper != null ) { // 清除绘制 pathOper.ClearDraw(); // 设置路径信息， pathOper.SetPathInfo(nodeInfoLst, false ); // 设置路径漫游插值信息 pathOper.SetInsertInfo(insertValueInfo); // 绘制路径 pathOper.DrawPathInfo(); } // 动画模型名称 string meshfile = "robot.mesh" ; // 动画的动作名称 string animationName = "Walk" ; // 物体缩放比 double objScaleX = 0.08; double objScaleY = 0.08; double objScaleZ = 0.06; // 物体旋转的角度 double degree = 1; // 物体旋转的方向 double directX = 0; double directY = 0; double directZ = 1.2; // 漫游前设置合适的飞行模式 FlyType flytype = this .sceneCtrl.Mode == SceneMode.LOCAL ? FlyType.Type_Plane : FlyType.Type_Spere; // 创建动画 bool createFlag = g3dAnimFly.CreateAnimFly(camera, nodeInfoLst, @meshfile, flytype); |

备注

运行该示例 ,MapGIS 10 安装路径下（ D:\MapGIS 10\Program\media\PathFlyEdit\models ）需有 robot.mesh 文件。

#### SetFollowObjScale 方法示例

| C# |
| --- |
| Server svr = new Server(); // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开简单要素类 bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 模型 " ); if (rtn) { // 创建模型图层对象 ModelLayer modelLayer = new ModelLayer(); // 关联数据 modelLayer.AttachData(sfcls); // 创建场景对象 Scene scene = new Scene(); // 添加模型图层到场景中 scene.Append(modelLayer); // 添加场景到场景显示控件中 this .sceneCtrl.Append(scene); // 更新场景视图 this .sceneCtrl.Refresh(); // 复位显示 this .sceneCtrl.Reset(); // 创建相机对象 Camera camera = new Camera(); // 获取当前场景的相机 sceneCtrl.GetCamera( ref camera); G3DAnimFly g3dAnimFly = new G3DAnimFly(); // 控制点信息列表 List<AnimFlyNodeInfo> nodeInfoLst = new List<AnimFlyNodeInfo>(); // 路径操作对象 G3DPathOperate pathOper = new G3DPathOperate(camera); // 设置漫游路径坐标点 ( 设置设置三个点） Dot3D dot1 = new Dot3D(26.1345386505127, 19.2962131500244, 3.70347356796265); Dot3D dot2 = new Dot3D(48.90087890625, 36.9625549316406, 8.543212890625); Dot3D dot3 = new Dot3D(61.8438110351563, 53.5401191711426, 9.49627590179443); // 分别设置三个节点的漫游信息 AnimFlyNodeInfo nodeInfo1 = new AnimFlyNodeInfo(); // 路径点坐标 nodeInfo1.Pos = dot1; // 设置节点速度 nodeInfo1.Speed = 5; // 路径漫游路径节点信息 AnimFlyNodeInfo nodeInfo2 = new AnimFlyNodeInfo(); nodeInfo2.Pos = dot2; nodeInfo2.Speed = 5; // 路径漫游路径节点信息 AnimFlyNodeInfo nodeInfo3 = new AnimFlyNodeInfo(); nodeInfo3.Pos = dot3; nodeInfo3.Speed = 5; // 将路径漫游节点信息添加到数组中 nodeInfoLst.Add(nodeInfo1); nodeInfoLst.Add(nodeInfo2); nodeInfoLst.Add(nodeInfo3); // 创建插值对象 InsertValueInfo insertValueInfo = new InsertValueInfo(); // 设置插值类型为线性插值 insertValueInfo.InsertValueType = InterpolationType.Type_Spline; // 是否过控制点 insertValueInfo.IsPassControlPnt = true ; // 开始段比例 insertValueInfo.StartScale = 0.2f; // 结束段比例 insertValueInfo.EndScale = 0.2f; // 光滑度数，范围为 1 到 10, 值越大越光滑，仅对样条插值有效 insertValueInfo.SmoothValue = PathSmoothType.Smooth_Nice; if (pathOper != null ) { // 清除绘制 pathOper.ClearDraw(); // 设置路径信息， pathOper.SetPathInfo(nodeInfoLst, false ); // 设置路径漫游插值信息 pathOper.SetInsertInfo(insertValueInfo); // 绘制路径 pathOper.DrawPathInfo(); } // 动画模型名称 string meshfile = "robot.mesh" ; // 动画的动作名称 string animationName = "Walk" ; // 物体缩放比 double objScaleX = 0.08; double objScaleY = 0.08; double objScaleZ = 0.06; // 物体旋转的角度 double degree = 1; // 物体旋转的方向 double directX = 0; double directY = 0; double directZ = 1.2; // 漫游前设置合适的飞行模式 FlyType flytype = this .sceneCtrl.Mode == SceneMode.LOCAL ? FlyType.Type_Plane : FlyType.Type_Spere; // 创建动画 bool createFlag = g3dAnimFly.CreateAnimFly(camera, nodeInfoLst, @meshfile, flytype); // 设置使用动画的动作 for ( int j = 0; j < g3dAnimFly.GetAnimationCount(); j++) { if (g3dAnimFly.GetAnimationName(j).Equals(animationName)) { g3dAnimFly.EnableAnimation(j, true ); break ; } } // 设置物体的缩放比 g3dAnimFly.SetFollowObjScale( new Dot3D(objScaleX, objScaleY, objScaleZ)); // 设置是否保持相机 g3dAnimFly.SetIsKeepCamera( false ); // 设置物体的角度 g3dAnimFly.SetFollowObjRotate(degree, new Dot3D(directX, directY, directZ)); // 设置插值信息 g3dAnimFly.SetInsertInfo(insertValueInfo); // 设置是否固定地形 g3dAnimFly.SetIsFollowTerrain( false ); // 开始漫游 g3dAnimFly.Begin(); } |

备注

运行该示例 ,MapGIS 10 安装路径下（ D:\MapGIS 10\Program\media\PathFlyEdit\models ）需有 robot.mesh 文件。

#### SetInsertInfo 方法示例

| C# |
| --- |
| using MapGIS.G3DAnalysis.PathFly; using MapGIS.Scene3D; using MapGIS.GeoMap; using MapGIS.GeoDataBase; using MapGIS.G3DAnalysis.GeoModeling; using MapGIS.GeoObjects.Geometry; Server svr = new Server(); // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开简单要素类 bool rtn = sfcls.Open( "gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 模型 " ); if (rtn) { // 创建模型图层对象 ModelLayer modelLayer = new ModelLayer(); // 关联数据 modelLayer.AttachData(sfcls); // 创建场景对象 Scene scene = new Scene(); // 添加模型图层到场景中 scene.Append(modelLayer); // 添加场景到场景显示控件中 this .sceneCtrl.Append(scene); // 更新场景视图 this .sceneCtrl.Refresh(); // 复位显示 this .sceneCtrl.Reset(); // 创建相机对象 Camera camera = new Camera(); // 获取当前场景的相机 sceneCtrl.GetCamera( ref camera); G3DAnimFly g3dAnimFly = new G3DAnimFly(); // 控制点信息列表 List<AnimFlyNodeInfo> nodeInfoLst = new List<AnimFlyNodeInfo>(); // 路径操作对象 G3DPathOperate pathOper = new G3DPathOperate(camera); // 设置漫游路径坐标点 ( 设置设置三个点） Dot3D dot1 = new Dot3D(26.1345386505127, 19.2962131500244, 3.70347356796265); Dot3D dot2 = new Dot3D(48.90087890625, 36.9625549316406, 8.543212890625); Dot3D dot3 = new Dot3D(61.8438110351563, 53.5401191711426, 9.49627590179443); // 分别设置三个节点的漫游信息 AnimFlyNodeInfo nodeInfo1 = new AnimFlyNodeInfo(); // 路径点坐标 nodeInfo1.Pos = dot1; // 设置节点速度 nodeInfo1.Speed = 5; // 路径漫游路径节点信息 AnimFlyNodeInfo nodeInfo2 = new AnimFlyNodeInfo(); nodeInfo2.Pos = dot2; nodeInfo2.Speed = 5; // 路径漫游路径节点信息 AnimFlyNodeInfo nodeInfo3 = new AnimFlyNodeInfo(); nodeInfo3.Pos = dot3; nodeInfo3.Speed = 5; // 将路径漫游节点信息添加到数组中 nodeInfoLst.Add(nodeInfo1); nodeInfoLst.Add(nodeInfo2); nodeInfoLst.Add(nodeInfo3); // 创建插值对象 InsertValueInfo insertValueInfo = new InsertValueInfo(); // 设置插值类型为线性插值 insertValueInfo.InsertValueType = InterpolationType.Type_Spline; // 是否过控制点 insertValueInfo.IsPassControlPnt = true ; // 开始段比例 insertValueInfo.StartScale = 0.2f; // 结束段比例 insertValueInfo.EndScale = 0.2f; // 光滑度数，范围为 1 到 10, 值越大越光滑，仅对样条插值有效 insertValueInfo.SmoothValue = PathSmoothType.Smooth_Nice; if (pathOper != null ) { // 清除绘制 pathOper.ClearDraw(); // 设置路径信息， pathOper.SetPathInfo(nodeInfoLst, false ); // 设置路径漫游插值信息 pathOper.SetInsertInfo(insertValueInfo); // 绘制路径 pathOper.DrawPathInfo(); } // 动画模型名称 string meshfile = "robot.mesh" ; // 动画的动作名称 string animationName = "Walk" ; // 物体缩放比 double objScaleX = 0.08; double objScaleY = 0.08; double objScaleZ = 0.06; // 物体旋转的角度 double degree = 1; // 物体旋转的方向 double directX = 0; double directY = 0; double directZ = 1.2; // 漫游前设置合适的飞行模式 FlyType flytype = this .sceneCtrl.Mode == SceneMode.LOCAL ? FlyType.Type_Plane : FlyType.Type_Spere; // 创建动画 bool createFlag = g3dAnimFly.CreateAnimFly(camera, nodeInfoLst, @meshfile, flytype); // 设置使用动画的动作 for ( int j = 0; j < g3dAnimFly.GetAnimationCount(); j++) { if (g3dAnimFly.GetAnimationName(j).Equals(animationName)) { g3dAnimFly.EnableAnimation(j, true ); break ; } } // 设置物体的缩放比 g3dAnimFly.SetFollowObjScale( new Dot3D(objScaleX, objScaleY, objScaleZ)); // 设置是否保持相机 g3dAnimFly.SetIsKeepCamera( false ); // 设置物体的角度 g3dAnimFly.SetFollowObjRotate(degree, new Dot3D(directX, directY, directZ)); // 设置插值信息 g3dAnimFly.SetInsertInfo(insertValueInfo); // 设置是否固定地形 g3dAnimFly.SetIsFollowTerrain( false ); // 开始漫游 g3dAnimFly.Begin(); } |

备注

运行该示例 ,MapGIS 10 安装路径下（ D:\MapGIS 10\Program\media\PathFlyEdit\models ）需有 robot.mesh 文件。

## G3DPathFlyFile类

- Kind: `class`
- API name: `G3DPathFlyFile`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/1-G3DPathFlyFile%E7%B1%BB.htm
- Content checksum: `d3f26c273a08658514c14a6a479350ef088324ce1ef0aad373201b81f98571da`

## G3DPathFlyFile 类

路径漫游操路径信息操作类

构造函数： public G3DPathFlyFile();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| GetHeightInfo() | HeightInfo | 得到高度信息 | 无 |
| GetInsertInfo() | InsertValueInfo | 得到插值信息 | 无 |
| GetPathInfoList() | List< PathFlyNodeInfo > | 读取（控制点）的信息列表 | 无 |
| OpenPathFile( string strFilePath ) | bool | 根据文件路径打开文件 | strFilePath ：文件路径 |
| SetHeightInfo( HeightInfo heightInfo ) | bool | 设置高度信息 | heightInfo ：高度信息 |
| SetInfoToFile( string strSaveFilePath ) | bool | 将漫游路径信息保存到路径 | strSaveFilePath ：保存路径 |
| SetPathInfoList( List< PathFlyNodeInfo > nodeInfoList, InsertValueInfo insertValueInfo ) | bool | 设置 ( 控制点 ) 信息 | nodeInfoList ：路径漫游路径点信息 insertValueInfo ：路径漫游插值信息 |

## G3DPathFly类

- Kind: `class`
- API name: `G3DPathFly`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/1-G3DPathFly%E7%B1%BB.htm
- Content checksum: `90f7d46ecca21037fbaf993679f09d2ced66b4d38b14afdd633f6c7d79762ce4`

## G3DPathFly 类

路径漫游操作类

构造函数： public G3DPathFly();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Begin () | 无 | 开始漫游 | 无 |
| CreatePathFly ( Camera camera, List< PathFlyNodeInfo > nodeInfo, FlyType flyMode ) | bool 成功返回 true | 创建路径漫游 | camera ：场景的相机 nodeInfo ：漫游的路径节点信息 flyMode ：漫游的飞行模式，为平面或者球面 |
| Dispose() | 无 | 销毁对象 | 无 |
| DistroyPathFly() | bool 成功返回 true | 销毁路径漫游 | 无 |
| End() | 无 | 结束漫游 | 无 |
| FlyToEndPos() | bool 成功返回 true | 定位到终点 | 无 |
| FlyToStartPos() | bool 成功返回 true | 定位到起始点 | 无 |
| GetFlyHeight() | double 飞行时的高度 | 获取飞行时的高度 | 无 |
| GetViewType() | FlyViewType 返回漫游的观察类型，为第一视角或者第三人称视角 | 获取漫游观察类型 | 无 |
| IsFlying() | bool true: 正在漫游， false: 没有漫游 | 是否正在漫游 | 无 |
| IsFollowTerrain() | bool true: 高程依附于地形， false: 高程不依附于地形 | 获取高程模式为是否依附于地形 | 无 |
| IsKeepCamera() | bool true: 相机位置保持不变 false: 相机位置跟随物体一起运动 | 获取是否保持相机位置不变，只针对第三人称视角 | 无 |
| SetCameraoffset( Dot3D offset ) | bool 成功返回 true | 设置相机相对于漫游物体的偏移 | offset ：设置的偏移量 |
| SetCommonHeight( double height ) | bool 成功返回 true | 设置统一的高度，设置后，节点信息里面的高度将不起作用 | height ：统一的高度值，和是否依附于地形的高程模式相关联 |
| SetInsertInfo( InsertValueInfo insertValueInfo ) | bool 成功返回 true | 设置插值信息 | insertValueInfo ：路径漫游插值信息 |
| SetIsFollowTerrain ( bool isFollowTerrain ) | bool 成功返回 true | 设置高度模式是否依附于地形 | isFollowTerrain ：是否依附地形， true: 依附于地形 , 采用相对地形的高度模式 ;false: 不依附于地形，采用绝对高度 |
| SetIsKeepCamera( bool isKeep ) | bool 成功返回 true | 设置是否保持相机位置不变，只针对第三人称视角 | isKeep ：是否保持相机位置不变 |
| SetIsLoop( bool isLoop ) | bool 成功返回 true | 设置是否循环 | isLoop ：路径漫游是否循环 true: 循环 flase: 不循环，默认为循环 |
| SetLookAtStaticPoint( Dot3D staticPoint ) | bool 成功返回 true | 设置定点观察的定点 | staticPoint ：定点的位置 |
| SetModelInfo( ModelInfo modelInfo ) | bool 成功返回 true | 设置模型信息当使用第 3 人称模型时候调用此函数 路径漫游模型信息 | modelInfo ：路径漫游模型信息 |
| SetPathInfoList( List< PathFlyNodeInfo > nodeInfo ) | bool 成功返回 true | 更新点列表 | nodeInfo ：路径漫游点序列信息 |
| SetScale( Dot3D scale ) | 无 | 重载 . 设置模型显示比例，模型上路径漫游使用 ( 在函数 CreatePathFly 后调用 ) | scale ：模型显示比例 |
| SetScale( double scale ) | 无 | 重载 . 设置模型显示比例，模型上路径漫游使用 ( 在函数 CreatePathFly 后调用 ) | scale ：地形缩放比 |
| SetShowUICtrl( bool show ) | bool 成功返回 true | 设置是否显示交互面板 | show ：否显示交互面板 |
| SetSpeedInfo( SpeedInfo speedInfo ) | bool 成功返回 true | 设置速度信息 | speedInfo ：路径漫游速度信息 |
| SetViewType( FlyViewType type ) | bool 成功返回 true | 设置视角类型 | type ：漫游视角类型 |
| Suspend() | 无 | 暂停漫游 | 无 |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| public event G3DPathFly.FlyProHandler Flying | 漫游事件 | CurrentPos ：当前位置 |
| public event G3DPathFly.FlyStateChangeHandler FlyStateChange | 漫游状态改变事件 | State ：状态 |

### 示例

#### Begin 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.G3DAnalysis.PathFly; using MapGIS.GeoDataBase.GeoRaster; using MapGIS.G3DAnalysis.Filter; using MapGIS.GeoObjects.Geometry; Server svr = new Server(); // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建栅格数据集对象 RasterDataSet rasSet = new RasterDataSet(); // 打开栅格数据集 bool t = rasSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_ReadOnly); if (t) { // 创建地形图层对象 TerrainLayer terrainLayer = new TerrainLayer(); // 关联数据 terrainLayer.URL = rasSet.URL; terrainLayer.Name = rasSet.ClsName; terrainLayer.ConnectData(); // 添加地形图层到场景中 scene.Append(terrainLayer); scene.ActiveLayer = terrainLayer; // 创建相机对象 Camera camera = new Camera(); // 获取当前场景的相机 sceneCtrl.GetCamera( ref camera); // 路径操作对象 G3DPathOperate pathOper = new G3DPathOperate(camera); // 控制点信息列表 List<PathFlyNodeInfo> nodeInfoLst = new List<PathFlyNodeInfo>(); // 设置漫游路径坐标点 ( 设置设置三个点） Dot3D dot1 = new Dot3D(565107.6, 4749713, 100); Dot3D dot2 = new Dot3D(569318.1, 4748831, 48); Dot3D dot3 = new Dot3D(571183.4, 4752264, 200); // 分别设置三个节点的漫游信息 PathFlyNodeInfo nodeInfo1 = new PathFlyNodeInfo(); // 路径点坐标 nodeInfo1.Pos = dot1; // 设置节点速度 nodeInfo1.Speed = 5; // 路径漫游路径节点信息 PathFlyNodeInfo nodeInfo2 = new PathFlyNodeInfo(); nodeInfo2.Pos = dot2; nodeInfo2.Speed = 5; // 路径漫游路径节点信息 PathFlyNodeInfo nodeInfo3 = new PathFlyNodeInfo(); nodeInfo3.Pos = dot3; nodeInfo3.Speed = 5; // 将路径漫游节点信息添加到数组中 nodeInfoLst.Add(nodeInfo1); nodeInfoLst.Add(nodeInfo2); nodeInfoLst.Add(nodeInfo3); // 插值信息 InsertValueInfo insertValueInfo = new InsertValueInfo(); // 设置插值类型为线性插值 insertValueInfo.InsertValueType = InterpolationType.Type_Line; // 是否过控制点 insertValueInfo.IsPassControlPnt = true ; if (pathOper != null ) { // 清除绘制 pathOper.ClearDraw(); // 设置路径信息， pathOper.SetPathInfo(nodeInfoLst, false ); // 设置路径漫游插值信息 pathOper.SetInsertInfo(insertValueInfo); // 绘制路径 pathOper.DrawPathInfo(); } // 创建路径漫游操作对象 G3DPathFly pathFly = new G3DPathFly(); // 创建模型信息 MapGIS.G3DAnalysis.PathFly.ModelInfo model = new MapGIS.G3DAnalysis.PathFly.ModelInfo(); // 是否使用第三人称模型，设置模型的名称 model.ModelName = "PathEdit_ 飞机 1.mesh" ; // 模型大小 model.ModelSize = 10; // 模型显示名称 model.ModelShowName = "plane" ; // 创建飞行路径，第三个参数为设置飞行模式，这里为平面模式 pathFly.CreatePathFly(camera, nodeInfoLst, FlyType.Type_Plane); // 设置漫游视角类型 , 这里设置的是第三人称视角 pathFly.SetViewType(FlyViewType.Type_Third); // 设置模型信息，当使用第 3 人称模型时候调用此函数 路径漫游模型信息 pathFly.SetModelInfo(model); // 设置飞行节点信息 pathFly.SetPathInfoList(nodeInfoLst); pathFly.SetIsFollowTerrain( true ); // 开始飞行 pathFly.Begin(); } rasSet.Close(); |

#### CreatePathFly 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.G3DAnalysis.PathFly; using MapGIS.GeoDataBase.GeoRaster; using MapGIS.G3DAnalysis.Filter; using MapGIS.GeoObjects.Geometry; Server svr = new Server(); // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); // 获取场景数 int count = this .sceneCtrl.GetSceneNum(); Scene scene = new Scene(); if (count > 0) { // 获取场景 scene = this .sceneCtrl.GetScene(0); } else { // 添加场景 this .sceneCtrl.Append(scene); } // 创建栅格数据集对象 RasterDataSet rasSet = new RasterDataSet(); // 打开栅格数据集 bool t = rasSet.Open( @"gdbp://MapGisLocal/sample/ras/ 高程数据 " , RasAccessType.RasAccessType_ReadOnly); if (t) { // 创建地形图层对象 TerrainLayer terrainLayer = new TerrainLayer(); // 关联数据 terrainLayer.URL = rasSet.URL; terrainLayer.Name = rasSet.ClsName; terrainLayer.ConnectData(); // 添加地形图层到场景中 scene.Append(terrainLayer); scene.ActiveLayer = terrainLayer; // 创建相机对象 Camera camera = new Camera(); // 获取当前场景的相机 sceneCtrl.GetCamera( ref camera); // 路径操作对象 G3DPathOperate pathOper = new G3DPathOperate(camera); // 控制点信息列表 List<PathFlyNodeInfo> nodeInfoLst = new List<PathFlyNodeInfo>(); // 设置漫游路径坐标点 ( 设置设置三个点） Dot3D dot1 = new Dot3D(565107.6, 4749713, 100); Dot3D dot2 = new Dot3D(569318.1, 4748831, 48); Dot3D dot3 = new Dot3D(571183.4, 4752264, 200); // 分别设置三个节点的漫游信息 PathFlyNodeInfo nodeInfo1 = new PathFlyNodeInfo(); // 路径点坐标 nodeInfo1.Pos = dot1; // 设置节点速度 nodeInfo1.Speed = 5; // 路径漫游路径节点信息 PathFlyNodeInfo nodeInfo2 = new PathFlyNodeInfo(); nodeInfo2.Pos = dot2; nodeInfo2.Speed = 5; // 路径漫游路径节点信息 PathFlyNodeInfo nodeInfo3 = new PathFlyNodeInfo(); nodeInfo3.Pos = dot3; nodeInfo3.Speed = 5; // 将路径漫游节点信息添加到数组中 nodeInfoLst.Add(nodeInfo1); nodeInfoLst.Add(nodeInfo2); nodeInfoLst.Add(nodeInfo3); // 插值信息 InsertValueInfo insertValueInfo = new InsertValueInfo(); // 设置插值类型为线性插值 insertValueInfo.InsertValueType = InterpolationType.Type_Line; // 是否过控制点 insertValueInfo.IsPassControlPnt = true ; if (pathOper != null ) { // 清除绘制 pathOper.ClearDraw(); // 设置路径信息， pathOper.SetPathInfo(nodeInfoLst, false ); // 设置路径漫游插值信息 pathOper.SetInsertInfo(insertValueInfo); // 绘制路径 pathOper.DrawPathInfo(); } // 创建路径漫游操作对象 G3DPathFly pathFly = new G3DPathFly(); // 创建模型信息 MapGIS.G3DAnalysis.PathFly.ModelInfo model = new MapGIS.G3DAnalysis.PathFly.ModelInfo(); // 是否使用第三人称模型，设置模型的名称 model.ModelName = "PathEdit_ 飞机 1.mesh" ; // 模型大小 model.ModelSize = 10; // 模型显示名称 model.ModelShowName = "plane" ; // 创建飞行路径，第三个参数为设置飞行模式，这里为平面模式 pathFly.CreatePathFly(camera, nodeInfoLst, FlyType.Type_Plane); // 设置漫游视角类型 , 这里设置的是第三人称视角 pathFly.SetViewType(FlyViewType.Type_Third); // 设置模型信息，当使用第 3 人称模型时候调用此函数 路径漫游模型信息 pathFly.SetModelInfo(model); // 设置飞行节点信息 pathFly.SetPathInfoList(nodeInfoLst); pathFly.SetIsFollowTerrain( true ); // 开始飞行 pathFly.Begin(); } rasSet.Close(); |

#### SetIsFollowTerrain 方法示例

| C# |
| --- |
| Server svr = new Server(); Scene scene = new Scene(); // 连接数据源 svr.Connect( "mapgislocal" , "" , "" ); SFeatureCls sfcls = new SFeatureCls(); // 根据 url 打开简单要素类 bool rtn = sfcls.Open( "gdbp://MapGisLocal/sample/ras/ 高程数据 " ); if (rtn) { // 创建地形图层对象 TerrainLayer terLayer = new TerrainLayer(); // 关联数据 terLayer.AttachData(sfcls); // 创建场景对象 Scene scene = new Scene(); // 添加模型图层到场景中 scene.Append(terLayer); // 添加场景到场景显示控件中 this .sceneCtrl.Append(scene); // 更新场景视图 this .sceneCtrl.Refresh(); // 复位显示 this .sceneCtrl.Reset(); // 创建相机对象 Camera camera = new Camera(); // 获取当前场景的相机 sceneCtrl.GetCamera( ref camera); // 路径操作对象 G3DPathOperate pathOper = new G3DPathOperate(camera); // 控制点信息列表 List<PathFlyNodeInfo> nodeInfoLst = new List<PathFlyNodeInfo>(); // 设置漫游路径坐标点 ( 设置设置三个点） Dot3D dot1 = new Dot3D(565107.6, 4749713, 100); Dot3D dot2 = new Dot3D(569318.1, 4748831, 48); Dot3D dot3 = new Dot3D(571183.4, 4752264, 200); // 分别设置三个节点的漫游信息 PathFlyNodeInfo nodeInfo1 = new PathFlyNodeInfo(); // 路径点坐标 nodeInfo1.Pos = dot1; // 设置节点速度 nodeInfo1.Speed = 5; // 路径漫游路径节点信息 PathFlyNodeInfo nodeInfo2 = new PathFlyNodeInfo(); nodeInfo2.Pos = dot2; nodeInfo2.Speed = 5; // 路径漫游路径节点信息 PathFlyNodeInfo nodeInfo3 = new PathFlyNodeInfo(); nodeInfo3.Pos = dot3; nodeInfo3.Speed = 5; // 将路径漫游节点信息添加到数组中 nodeInfoLst.Add(nodeInfo1); nodeInfoLst.Add(nodeInfo2); nodeInfoLst.Add(nodeInfo3); // 插值信息 InsertValueInfo insertValueInfo = new InsertValueInfo(); // 设置插值类型为线性插值 insertValueInfo.InsertValueType = InterpolationType.Type_Line; // 是否过控制点 insertValueInfo.IsPassControlPnt = true ; if (pathOper != null ) { // 清除绘制 pathOper.ClearDraw(); // 设置路径信息， pathOper.SetPathInfo(nodeInfoLst, false ); // 设置路径漫游插值信息 pathOper.SetInsertInfo(insertValueInfo); // 绘制路径 pathOper.DrawPathInfo(); } // 创建路径漫游操作对象 G3DPathFly pathFly = new G3DPathFly(); // 创建模型信息 MapGIS.G3DAnalysis.PathFly.ModelInfo model = new MapGIS.G3DAnalysis.PathFly.ModelInfo(); // 是否使用第三人称模型，设置模型的名称 model.ModelName = "PathEdit_ 飞机 1.mesh" ; // 模型大小 model.ModelSize = 10; // 模型显示名称 model.ModelShowName = "plane" ; // 创建飞行路径，第三个参数为设置飞行模式，这里为平面模式 pathFly.CreatePathFly(camera, nodeInfoLst, FlyType.Type_Plane); // 设置漫游视角类型 , 这里设置的是第三人称视角 pathFly.SetViewType(FlyViewType.Type_Third); // 设置模型信息，当使用第 3 人称模型时候调用此函数 路径漫游模型信息 pathFly.SetModelInfo(model); // 设置飞行节点信息 pathFly.SetPathInfoList(nodeInfoLst); pathFly.SetIsFollowTerrain( true ); // 开始飞行 pathFly.Begin(); } |

## G3DPathOperate类

- Kind: `class`
- API name: `G3DPathOperate`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/1-G3DPathOperate%E7%B1%BB.htm
- Content checksum: `72766b672b0c1bea5167ed96f17908222da661a6c63a64bebe516cc15e2fcf96`

## G3DPathOperate 类

路径操作

构造函数： public G3DPathOperate(Camera camera);

| 参数 | 描述 |
| --- | --- |
| camera | 相机 |

构造函数： public G3DPathOperate(Camera camera,List<AnimFlyNodeInfo> pathinfo,bool followTerrain);

| 参数 | 描述 |
| --- | --- |
| camera | 相机 |
| pathinfo | 路径漫游路径节点信息 |
| followTerrain | 是否依附于地形 |

构造函数： public G3DPathOperate(Camera camera,List<PathFlyNodeInfo> pathinfo,bool followTerrain)

| 参数 | 描述 |
| --- | --- |
| camera | 相机 |
| pathinfo | 路径漫游路径节点信息 |
| followTerrain | 是否依附于地形 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| ClearDraw() | 无 | 清除绘制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| DrawPathInfo() | 无 | 绘制路径 | 无 |
| GetFinalAnimPathInfo() | List< AnimFlyNodeInfo > 获取出的最终路径信息 | 获取插值后的最终路径 | 无 |
| GetFinalFlyPathInfo() | List< PathFlyNodeInfo > 获取出的最终路径信息 | 获取插值后的最终路径 | 无 |
| GetLineColor() | int 返回颜色号 | 获取路径线的颜色 MapGIS 颜色号 | 无 |
| GetLineWidth() | int 返回线宽度 | 获取路径线的宽度 | 无 |
| GetPathLineVisible() | bool 可见 / 不可见 true/false | 获取当前路径线显示状态 | 无 |
| GetPathPointVisible() | bool 可见 / 不可见 true/false | 获取当前路径控制点的显示状态 | 无 |
| IsNodeAutoScale() | bool true: 自动调节绘制的节点大小，保持一个固定的像素大小 false: 不自动调节大小，节点会随着相机拉近看上去变大 | 节点是否自动缩放 | 无 |
| SetInsertInfo( InsertValueInfo insertValueInfo ) | bool 成功返回 true | 设置插值信息 | insertValueInfo ：路径漫游插值信息 |
| SetLineColor( int colorID ) | 无 | 设置路径线的颜色 MapGIS 颜色号 | colorID ：颜色号 |
| SetLineWidth( float width ) | 无 | 设置路径线的宽度 | width ：线宽 |
| SetNodeAutoScale( bool enable ) | 无 | 设置绘制节点的自动缩放 | enable ： true: 自动调节绘制的节点大小，保持一个固定的像素大小 false: 不自动调节大小，节点会随着相机拉近看上去变大 |
| SetPathInfo( List< AnimFlyNodeInfo > pathinfo, bool followTerrain ) | bool 成功返回 true | 重载 . 设置动画漫游路径 | pathinfo ：路径信息 followTerrain ：是否贴地形 |
| SetPathInfo( List< PathFlyNodeInfo > pathinfo, bool followTerrain ) | bool 成功返回 true | 重载 . 设置路径漫游插值路径 | pathinfo ：路径信息 followTerrain ：是否紧贴地形 |
| SetPathLineVisible( bool bVisible ) | 无 | 设置路径线显示与否 | bVisible: 显示与否 |
| SetPathPointVisible( bool bVisible ) | 无 | 设置路径上的控制点显示与否 | bVisible: 显示与否 |
| SetScale( Dot3D scale ) | 无 | 重载 . 设置模型显示比例，模型上路径漫游使用 | scale ：模型显示比例 |
| SetScale( double scale ) | 无 | 重载 . 设置地形缩放比 , 地形上路径漫游使用 | scale ：地形缩放比 |

## HeightInfo类

- Kind: `class`
- API name: `HeightInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/1-HeightInfo%E7%B1%BB.htm
- Content checksum: `0d870fec5ac8b7e71bb8a9104ee9c772e4a23202502912b306c85cdacf67175d`

## HeightInfo 类

高度信息

构造函数： public HeightInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| AddValue | float | 可读写，当 heightType=Type_AddHeight 时的增加高度值 |
| FixedVlaue | float | 可读写，当 heightType=Type_fixedHeight 时 de 固定高度值 |
| IsUseTerrain | bool | 可读写，是否依附地形 |
| TerrainAddValue | float | 可读写，地形增量，当 bUseTerrain=true 时有效 |
| Type | HeightType | 可读写，高度值类型 , 在 bUseTerrain=false 时有效 |

## InsertValueInfo类

- Kind: `class`
- API name: `InsertValueInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/1-InsertValueInfo%E7%B1%BB.htm
- Content checksum: `9ec1771a6988169f8bade460aec8d8def09315a08ad61598bde6f86886814c8b`

## InsertValueInfo 类

插值信息

构造函数： public InsertValueInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| EndScale | float | 可读写，结束段比例 |
| InsertValueType | InterpolationType | 可读写，插值类型 |
| IsPassControlPnt | bool | 可读写，是否过控制点 |
| SmoothValue | PathSmoothType | 可读写，光滑度数，范围为 1 到 10, 值越大越光滑，仅对样条插值有效 |
| StartScale | float | 可读写，开始段比例 |

## ModelInfo类

- Kind: `class`
- API name: `ModelInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/1-ModelInfo%E7%B1%BB.htm
- Content checksum: `2e44a67e34abe2672da98849c0c4981160f1c72c995b081c1f700777797b71a1`

## ModelInfo 类

模型信息

构造函数： public ModelInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| ModelName | string | 可读写，模型名称，当 bUseThird = true 时有效 |
| ModelShowName | string | 可读写，模型显示名称 |
| ModelSize | float | 可读写，模型大小 , 当 bUseThird = true 时有效 |

## PathFlyNodeInfo类

- Kind: `class`
- API name: `PathFlyNodeInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/1-PathFlyNodeInfo%E7%B1%BB.htm
- Content checksum: `2bea49ffc1f6eed555a2ca782f21269a840e5bc70c80f1ee091fa3424ff07e52`

## PathFlyNodeInfo 类

路径漫游路径节点信息

构造函数： public PathFlyNodeInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| PitchAngle | float | 可读写，俯仰角度 |
| Pos | Dot3D | 可读写，路径点坐标 |
| RotateAngle | float | 可读写，旋转角度 |
| SlopeAngle | float | 可读写，倾斜角度 |
| Speed | float | 可读写，速度 |

## SpeedInfo类

- Kind: `class`
- API name: `SpeedInfo`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/1-SpeedInfo%E7%B1%BB.htm
- Content checksum: `5580b75f1e6759fc41f940e107874e2fa1a1cfc0c98e1118d9e19e39a058a6be`

## SpeedInfo 类

速度信息

构造函数： public SpeedInfo();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| SpeedValue | float | 可读写，速度值 speedType = Type_FixedSpeed 时的固定速度， |
| TimeValue | float | 可读写，固定时间 speedType = Type_FixedTime 时的固定时间 |
| Type | SpeedType | 可读写，速度类型 |

## G3DPathFly.FlyProHandler委托

- Kind: `delegate`
- API name: `G3DPathFly.FlyProHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/3-G3DPathFly.FlyProHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `7665c697929ba0c2c5978ff1ee0a38e93537ff78faf2cce40486d7fc0ff96fa7`

## G3DPathFly.FlyProHandler 委托

路径漫游的漫游事件处理函数

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate G3DPathFly.FlyProHandler( object sender, FlyingEventArgs e ) | 无 | 路径漫游的漫游事件处理函数 | sender ：源事件 e ：漫游事件参数 |

## G3DPathFly.FlyStateChangeHandler委托

- Kind: `delegate`
- API name: `G3DPathFly.FlyStateChangeHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/3-G3DPathFly.FlyStateChangeHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `025dec033391e46fe303b25d1ba111c850a0323ffdd4d41b1706b825ea093cf8`

## G3DPathFly.FlyStateChangeHandler 委托

路径漫游的漫游状态改变事件处理函数

### 委托

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate G3DPathFly.FlyStateChangeHandler( object sender, FlyStateChangeEventArgs e ) | 无 | 路径漫游的漫游状态改变事件处理函数 | sender ：源事件 e ：漫游状态改变事件参数 |

## FlyHeightType枚举

- Kind: `enum`
- API name: `FlyHeightType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/4-FlyHeightType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `6675652497cba02e9917608f05e2ff1c7fe118e4ade6408b0c6127c5e0b6c612`

## FlyHeightType 枚举

飞行高度模式

### 成员

| 成员 | 说明 |
| --- | --- |
| Type_Abs | 使用绝对高程飞行 |
| Type_Actual | 以当前传进入的参数为准的实际高程 |
| Type_Terrain | 使用相对地形高度的方式飞行 |

## FlyStateType枚举

- Kind: `enum`
- API name: `FlyStateType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/4-FlyStateType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `75ec156f218f09abd1df806a7e636a9275d98225ac60659db6c96806c82bc4a6`

## FlyStateType 枚举

飞行状态模式

### 成员

| 成员 | 说明 |
| --- | --- |
| Sate_Flying | 漫游开始 |
| Sate_FlyStop | 漫游停止 |
| Sate_Unknown | 未定义 |

## FlyType枚举

- Kind: `enum`
- API name: `FlyType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/4-FlyType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `4517359c5a0501605345db63708dd1fb02ee70dcbbbe74ea080ef1e4cfeb996d`

## FlyType 枚举

飞行模式

### 成员

| 成员 | 说明 |
| --- | --- |
| Type_Plane | 平面模式 |
| Type_Spere | 球面模式 |
| Type_Unknown | 未定义模式 |

## FlyViewType枚举

- Kind: `enum`
- API name: `FlyViewType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/4-FlyViewType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `642b29ac13c2d9c8d6befc89c6b522917e6eabdceb105448f1f2452418668ecc`

## FlyViewType 枚举

漫游观察类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Type_First | 第一人称视角 |
| Type_Third | 第三人称视角 |
| Type_unknown | 未定义 |

## HeightType枚举

- Kind: `enum`
- API name: `HeightType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/4-HeightType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `c5f5c4dafd388d10831d5e5673475724988a28d395e36bdd4c1c864c625d2fad`

## HeightType 枚举

飞行高度模式

### 成员

| 成员 | 说明 |
| --- | --- |
| Type_AddHeight | 增加高度 |
| Type_fixedHeight | 固定高度 |
| Type_TerrainHeight | 使用地形增量高度 |
| Type_Unknown | 未定义 |

## InterpolationType枚举

- Kind: `enum`
- API name: `InterpolationType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/4-InterpolationType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `0a00c0d5b0838899989488b4f74ec2a0e8dbe7037ac601cca3d77bc9212d8ea5`

## InterpolationType 枚举

插值类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Type_Line | 线性 |
| Type_Spline | 样条 |

## PathSmoothType枚举

- Kind: `enum`
- API name: `PathSmoothType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/4-PathSmoothType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `c27ec373ad0a448ace46cde488309d21f7d0076cd135fde4d3a9584d41e8289c`

## PathSmoothType 枚举

路径光滑效果枚举

### 成员

| 成员 | 说明 |
| --- | --- |
| Smooth_Bad | 不 光滑 |
| Smooth_Better | 较 光滑 |
| Smooth_Nice | 很光滑 |
| Smooth_VeryGood | 非常 光滑 |

## RadiusType枚举

- Kind: `enum`
- API name: `RadiusType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/4-RadiusType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `0e9f94ae5c6e27d1686337b2122a23efb9f09dcb90748fbed34fb6489abd7fcf`

## RadiusType 枚举

插值半径类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Type_Double | 开始段和结束段都插值 |
| Type_End | 结束段插值 |
| Type_No | 全段插值 ( 没有使用插值半径，全段插值转弯 ) |
| Type_Start | 开始段插值 |

## RotateType枚举

- Kind: `enum`
- API name: `RotateType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/4-RotateType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `68e2c04b5fff00548e67548261cee7ecf5054b138d024677be0e7d556c8112dc`

## RotateType 枚举

线性插值时的旋转方式

### 成员

| 成员 | 说明 |
| --- | --- |
| Type_Line | 线性 |
| Type_Shpere | 球性 |

## SpeedType枚举

- Kind: `enum`
- API name: `SpeedType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.PathFly/4-SpeedType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `d286d32997bb40fdc934ebee3fe7189f842c96d7b0396cc5672f17a272e1b59b`

## SpeedType 枚举

速度类型

### 成员

| 成员 | 说明 |
| --- | --- |
| Type_FixedSpeed | 固定速度 |
| Type_FixedTime | 固定时间 |
| Type_Unknown | 未定义 |
