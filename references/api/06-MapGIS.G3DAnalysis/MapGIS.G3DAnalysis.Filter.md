# MapGIS.G3DAnalysis.Filter

- Assembly: `06-MapGIS.G3DAnalysis`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.G3DAnalysis.Filter命名空间

- Kind: `namespace`
- API name: `MapGIS.G3DAnalysis.Filter`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Filter/0-MapGIS.G3DAnalysis.Filter%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `419490a5a3284488c6d9f6abe185b28b61ef84e2bd780551d3eab773e5705e6a`

# MapGIS.G3DAnalysis.Filter 命名空间

三维模型操作，包括光滑类、细分类、化简类等

| 类 | 说明 |
| --- | --- |
| PickFace | 面拾取类 |
| Simplification | 化简类 |
| Smooth | 光滑类 |
| Subdivision | 细分类 |

| 委托 | 说明 |
| --- | --- |
| Simplification.ProHandler | 进度句柄，在 CLI 层进行要素类的 topo 检查或重建时用事件抛出进度信息，外面可以在事件中取消过程。 |

## PickFace类

- Kind: `class`
- API name: `PickFace`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Filter/1-PickFace%E7%B1%BB.htm
- Content checksum: `e809f219f07f16337de5b502cfd2a82222fdc0bf5d5a42deb0721bb2c133e07b`

## PickFace 类

面拾取类

构造函数： public PickFace();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static PickFaceFun( Dot3D dot, GeoAnySurface surf, double width, double height ) | int 成功返回三角形的序号 | 面拾取，通过 dot ， width ， height 构建一个盒子，分别和所有的面判断是否相交，相交的话就是要拾取的面。 | dot ：以该点作为标准拾取最合适的面 surf ：要拾取的面 width ：以 width 为宽构建一个盒子 height ：以 height 为高构建一个盒子 |

## Simplification类

- Kind: `class`
- API name: `Simplification`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Filter/1-Simplification%E7%B1%BB.htm
- Content checksum: `53269f8c09f47f45a36db3bbd6e909af6efdbbafdcf4fe03c2d643b21f2e3bf6`

## Simplification 类

化简类

构造函数： public Simplification();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Dispose() | 无 | 销毁对象 | 无 |
| Simplify( SFeatureCls srcSFC, SFeatureCls destSFC, double rate ) | int 统一返回 1 ，因为此函数要求数据不能有拓扑错误，必须联通，所以如果简单要素类中 存在这种错误会导致化简失败，为了避免这种情况，在出现这种情况时不进行化简。 | 重载 . 化简算法 | srcSFC ：化简对象 destSFC ：化简之后的对象 rate ：化简率 ( 表示化简掉边的比率 ) |
| Simplify( IGeometry3D srcGeom, out IGeometry3D destGeom, double rate ) | int 返回值为 1 表示成功 ; 返回 0 表示失败 ; 返回 -1 表示存在不联通的面导致化简失败 ; 返回 -2 表示存在拓扑错误导致化简失败 ; | 重载 . 化简算法 | srcGeom ：化简对象 destGeom ：化简之后的对象 rate ：化简率 ( 表示化简掉边的比率 ) |

### 事件

| 事件 | 说明 | 事件数据 |
| --- | --- | --- |
| Public event Simplification.ProHandler Progress | 进度事件 | 无 |

## Smooth类

- Kind: `class`
- API name: `Smooth`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Filter/1-Smooth%E7%B1%BB.htm
- Content checksum: `014bc6cd60727de6d1fdfa3fbe8cc82e2b986e062d0c5de758ad94c62893dec2`

## Smooth 类

光滑类

构造函数： public Smooth();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static DepthSmooth( SFeatureCls srcSFC, SFeatureCls destSFC, int stepSmoothNum, bool smoothBound ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . 深度光滑算法：一种限制顶点只能在视线方向移动的拉普拉斯光滑扩展算法。 | srcSFC ：平滑对象 destSFC ：平滑处理之后的对象 stepSmoothNum ：平滑迭代次数 smoothBound ：是否平滑边界， true 平滑边界， false 不平滑边界 |
| static DepthSmooth( IGeometry3D srcGeom, out IGeometry3D destGeom, int stepSmoothNum, bool smoothBound ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . 深度光滑算法：一种限制顶点只能在视线方向移动的拉普拉斯光滑扩展算法。 | srcGeom ：光滑对象 destGeom ：光滑处理之后的对象 stepSmoothNum ：光滑迭代次数 smoothBound ：是否光滑边界， true 光滑边界， false 不光滑边界 |
| static DSISmooth( SFeatureCls srcSFC, SFeatureCls destSFC, double eps, Dots3D pDots ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . DSI 光滑算法：在离散化数据点间建立相互联络的网络，如果网络上的已知节点值满足某种约束条件，则未知节点上的值可以通过解线性方程而得到。 | srcSFC ：光滑对象 destSFC ：光滑处理之后的对象 eps ：光滑参数 pDots ：控制点数组 |
| static DSISmooth( IGeometry3D srcGeom, out IGeometry3D destGeom, double eps, Dots3D pDots ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . DSI 光滑算法：在离散化数据点间建立相互联络的网络，如果网络上的已知节点值满足某种约束条件，则未知节点上的值可以通过解线性方程而得到。 | srcGeom ：光滑对象 destGeom ：光滑处理之后的对象 eps ：光滑参数 pDots ：控制点数组 |
| static HCLaplacianSmooth ( SFeatureCls srcSFC, SFeatureCls destSFC, bool smoothBound ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . HC 拉普拉斯算法：扩展拉普拉斯的算法 | srcSFC ：平滑对象 destSFC ：平滑处理之后的对象 smoothBound ：是否平滑边界， true 平滑边界， false 不平滑边界 |
| static HCLaplacianSmooth( IGeometry3D srcGeom, out IGeometry3D destGeom, bool smoothBound ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . HC 拉普拉斯算法：扩展拉普拉斯的算法 | srcGeom ：光滑对象 destGeom ：光滑处理之后的对象 smoothBound ：是否光滑边界， true 光滑边界， false 不光滑边界 |
| static LaplacianKeepSmooth( SFeatureCls srcSFC, SFeatureCls destSFC, int iternum, float dthreshold, bool smoothBound ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . 不进行面修正的拉普拉斯算法：通过临近点位置的平均值计算目标点坐标，只有当目标点坐标仍然在原始面上，才移动顶点。 | srcSFC ：平滑对象 destSFC ：平滑处理之后的对象 iternum ：平滑迭代次数 dthreshold ：平滑点移动距离阈值，默认为 0.5 smoothBound ：是否平滑边界， true 平滑边界， false 不平滑边界 |
| static LaplacianKeepSmooth( IGeometry3D srcGeom, out IGeometry3D destGeom, int iternum, float dthreshold, bool smoothBound ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . 不进行面修正的拉普拉斯算法：通过临近点位置的平均值计算目标点坐标，只有当目标点坐标仍然在原始面上，才移动顶点。 | srcGeom ：光滑对象 destGeom ：光滑处理之后的对象 iternum ：光滑迭代次数 dthreshold ：平滑点移动距离阈值，默认为 0.5 smoothBound ：是否光滑边界， true 光滑边界， false 不光滑边界 |
| static LaplacianSmooth( SFeatureCls srcSFC, out SFeatureCls destSFC, int stepSmoothNum, bool boundarySmooth, bool cotangentWeight, bool smoothBound ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . 拉普拉斯平滑算法：通过邻近点位置的平均值计算目标点的坐标。 | srcSFC ：平滑对象 destSFC ：平滑处理之后的对象 stepSmoothNum ：平滑迭代次数 boundarySmooth ：如果 smoothBound=false, 则该参数 true 或 false 对结果没有影响， 否则如果是 boundarySmooth=true 可以减少边界收缩 cotangentWeight ：余切， true 时计算顶点位置的时候使用余切值， false 不使用 smoothBound ：是否平滑边界， true 平滑边界， false 不平滑边界 |
| static LaplacianSmooth( IGeometry3D srcGeom, out IGeometry3D destGeom, int stepSmoothNum, bool boundarySmooth, bool cotangentWeight, bool smoothBound ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . 拉普拉斯平滑算法：通过邻近点位置的平均值计算目标点的坐标。 | srcGeom ：光滑对象 destGeom ：光滑处理之后的对象 stepSmoothNum ：光滑迭代次数 boundarySmooth ：如果 smoothBound=false, 则该参数 true 或 false 对结果没有影响， 否则如果是 boundarySmooth=true 可以减少边界收缩 cotangentWeight ：余切， true 时计算顶点位置的时候使用余切值， false 不使用 smoothBound ：是否光滑边界， true 光滑边界， false 不光滑边界 |
| static LoadOFFFile( GeoAnySurface p, string filename ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . 加载 OFF 格式的文件并保存为 MapGIS 面对象 | p ： MapGIS 面对象 filename ： OFF 格式文件路径 |
| static SaveOFFFile( GeoAnySurface p, string filename ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . 将 MapGIS 面对象保存为 OFF 格式的文件 | p ： MapGIS 面对象 filename ： OFF 格式文件路径 |
| static SDLaplacianSmooth( SFeatureCls srcSFC, SFeatureCls destSFC, int stepSmoothNum, float delta ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . 尺度依赖拉普拉斯算法：基于 Fujiwara 伞算子的拉普拉斯扩展算法，此方法对边界进行平滑 | srcSFC ：平滑对象 destSFC ：平滑处理之后的对象 stepSmoothNum ：平滑迭代次数 delta ：δ值 |
| static SDLaplacianSmooth( IGeometry3D srcGeom, out IGeometry3D destGeom, int stepSmoothNum, float delta ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . 尺度依赖拉普拉斯算法：基于 Fujiwara 伞算子的拉普拉斯扩展算法，此方法对边界进行平滑 | srcGeom ：光滑对象 destGeom ：光滑处理之后的对象 stepSmoothNum ：光滑迭代次数 delta ：δ值 ,world unit |
| static TaubinSmooth( SFeatureCls srcSFC, SFeatureCls destSFC, int stepSmoothNum, float lambda, float mu, bool smoothBound ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . Taubin 平滑：每次迭代都向前平滑，向后平滑； | srcSFC ：平滑对象 destSFC ：平滑处理之后的对象 stepSmoothNum ：平滑迭代次数 lambda ：λ值 mu ：μ值 smoothBound ：是否平滑边界， true 平滑边界， false 不平滑边界 |
| static TaubinSmooth( IGeometry3D srcGeom, out IGeometry3D destGeom, int stepSmoothNum, float lambda, float mu, bool smoothBound ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . Taubin 平滑：每次迭代都向前平滑，向后平滑； | srcGeom ：光滑对象 destGeom ：光滑处理之后的对象 stepSmoothNum ：光滑迭代次数 lambda ：λ值 ,0.5 mu ：μ值 ,-0.53 smoothBound ：是否光滑边界， true 光滑边界， false 不光滑边界 |
| static TwoStepSmooth( SFeatureCls srcSFC, SFeatureCls destSFC, int stepSmoothNum, float normalThr, int stepNormalNum, int stepFitNum, bool smoothBound ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . 两步光滑 | srcSFC ：光滑对象 destSFC ：光滑处理之后的对象 stepSmoothNum ：光滑迭代次数 normalThr ：指定起作用的法向量的角度上限， 0->no smoothing ， 90-> all smoothing stepNormalNum ：法向量光滑的次数，越大越光滑，但是速度越慢 stepFitNum ：顶点 fitting 次数 smoothBound ：是否光滑边界， true 光滑边界， false 不光滑边界 |
| static TwoStepSmooth( IGeometry3D srcGeom, out IGeometry3D destGeom, int stepSmoothNum, float normalThr, int stepNormalNum, int stepFitNum, bool smoothBound ) | int 成功返回 1 ，失败返回小于等于 0 | 重载 . 两步光滑 | srcGeom ：光滑对象 destGeom ：光滑处理之后的对象 stepSmoothNum ：光滑迭代次数 normalThr ：指定起作用的法向量的角度上限， 0->no smoothing ， 90-> all smoothing stepNormalNum ：法向量光滑的次数，越大越光滑，但是速度越慢 stepFitNum ：顶点 fitting 次数 smoothBound ：是否光滑边界， true 光滑边界， false 不光滑边界 |

### 示例

#### HCLaplacianSmooth(SFeatureCls,SFeatureCls,Boolean) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.G3DAnalysis.Filter; // 创建简单要素类对象 SFeatureCls sfcls = new SFeatureCls(); // 打开简单要素类（模型） bool t = sfcls.Open( @"gdbp://MapGisLocal/ 示例数据 /ds/ 三维示例 /sfcls/ 景观 _ 模型 " ); if (t) { SFeatureCls desSFcls = new SFeatureCls(); desSFcls.Create( "gdbp://MapGisLocal/TestDB/sfcls/ 光滑类结果 " , sfcls.GeomType); //HC 拉普拉斯算法 HCLaplacianSmooth int result = Smooth.HCLaplacianSmooth(sfcls, desSFcls, false ); if (result > 0) { MessageBox.Show( " 光滑处理成功！ " ); } else { MessageBox.Show( " 失败！ " ); } desSFcls.Close(); } sfcls.Close(); |  |

## Subdivision类

- Kind: `class`
- API name: `Subdivision`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Filter/1-Subdivision%E7%B1%BB.htm
- Content checksum: `665364c192a1095f78d44c7566f637bf75d264f7f7734c87b9e281f92ad2cfec`

## Subdivision 类

细分类

构造函数： public Subdivision();

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static ButterflySubdivision ( SFeatureCls srcSFC, SFeatureCls destSFC, float threshold, int iterations, bool smoothBound ) | int 成功返回 1 | 重载 . 蝴蝶细分算法：一种插值细分算法，每条边的中间增加一个新的顶点，该顶点通过 8 点模版中的顶点加权得到。 | srcSFC ：细分对象 destSFC ：细分处理之后的对象 threshold ：细分三角形边的上限 iterations ：迭代次数 smoothBound ：是否细分边界， true 细分边界， false 不细分边界 |
| static ButterflySubdivision( IGeometry3D srcGeom, out IGeometry3D destGeom, float threshold, int iterations, bool smoothBound ) | int 成功返回 1 | 重载 . 蝴蝶细分算法：一种插值细分算法，每条边的中间增加一个新的顶点，该顶点通过 8 点模版中的顶点加权得到。 | srcGeom ：细分对象 destGeom ：细分处理之后的对象 threshold ：细分三角形边的上限 iterations ：迭代次数 smoothBound ：是否细分边界， true 细分边界， false 不细分边界 |
| static CCSubdivision( SFeatureCls srcSFC, SFeatureCls destSFC ) | int 成功返回 1 | 重载 . Catmull-Clark 细分算法：一种逼近四面分裂型算法，此方法对边界进行平滑。 | srcSFC ：细分对象 destSFC ：细分处理之后的对象 |
| static CCSubdivision( IGeometry3D srcGeom, out IGeometry3D destGeom ) | int 成功返回 1 | 重载 . Catmull-Clark 细分算法：一种逼近四面分裂型算法，此方法对边界进行平滑。 | srcGeom ：细分对象 destGeom ：细分处理之后的对象 |
| static LoopSubdivision( SFeatureCls srcSFC, SFeatureCls destSFC, int LoopWeight, float threshold, int iterations, bool smoothBound ) | int 成功返回 1 | 重载 . Loop 细分算法：一种逼近细分算法，包括生成边点和移动原有顶点两步。 | srcSFC ：细分对象 destSFC ：细分处理之后的对象 LoopWeight ：权重，可取值 1,2,3 threshold ：细分三角形边的上限 iterations ：迭代次数 smoothBound ：是否细分边界， true 细分边界， false 不细分边界 |
| static LoopSubdivision( IGeometry3D srcGeom, out IGeometry3D destGeom, int LoopWeight, float threshold, int iterations, bool smoothBound ) | int 成功返回 1 | 重载 . Loop 细分算法：一种逼近细分算法，包括生成边点和移动原有顶点两步。 | srcGeom ：细分对象 destGeom ：细分处理之后的对象 LoopWeight ：权重，可取值 1,2,3 threshold ：细分三角形边的上限 iterations ：迭代次数 smoothBound ：是否细分边界， true 细分边界， false 不细分边界 |
| static MidPointSubdivision( SFeatureCls srcSFC, SFeatureCls destSFC, float threshold, int iterations, bool smoothBound ) | int 成功返回 1 | 重载 . 中点细分算法：每条边在中点分解，一个三角形被分成四个。 | srcSFC ：细分对象 destSFC ：细分处理之后的对象 threshold ：细分三角形边的上限 iterations ：迭代次数 smoothBound ：是否细分边界， true 细分边界， false 不细分边界 |
| static MidPointSubdivision( IGeometry3D srcGeom, out IGeometry3D destGeom, float threshold, int iterations, bool smoothBound ) | int 成功返回 1 | 重载 . 中点细分算法：每条边在中点分解，一个三角形被分成四个。 | srcGeom ：细分对象 destGeom ：细分处理之后的对象 threshold ：细分三角形边的上限 iterations ：迭代次数 smoothBound ：是否细分边界， true 细分边界， false 不细分边界 |
| static S3LoopSubdivision( SFeatureCls srcSFC, SFeatureCls destSFC, int LoopWeight, float threshold, int iterations, bool smoothBound ) | int 成功返回 1 | 重载 . LS3 细分算法：一种带权重的 Loop 细分，把法向量计算在内。 | srcSFC ：细分对象 destSFC ：细分处理之后的对象 LoopWeight ：权重，可取 1,2,3 ； 2- 提高规则性， 3- 提高连续性 threshold ：细分三角形边的上限 iterations ：迭代次数 smoothBound ：是否细分边界， true 细分边界， false 不细分边界 |
| static S3LoopSubdivision( IGeometry3D srcGeom, out IGeometry3D destGeom, int LoopWeight, float threshold, int iterations, bool smoothBound ) | int 成功返回 1 | 重载 . LS3 细分算法：一种带权重的 Loop 细分，把法向量计算在内。 | srcGeom ：细分对象 destGeom ：细分处理之后的对象 LoopWeight ：权重，可取 1,2,3 ； 2- 提高规则性， 3- 提高连续性 threshold ：细分三角形边的上限 iterations ：迭代次数 smoothBound ：是否细分边界， true 细分边界， false 不细分边界 |

### 示例

#### ButterflySubdivision(SFeatureCls,SFeatureCls,Single,Int32,Boolean) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.G3DAnalysis.Filter; // 创建简单要素类对象 SFeatureCls sfcls = new SFeatureCls(); // 打开简单要素类（模型） bool t = sfcls.Open( @"gdbp://MapGisLocal/TestDB/sfcls/ 光滑类结果 " ); if (t) { SFeatureCls desSFcls = new SFeatureCls(); desSFcls.Create( "gdbp://MapGisLocal/TestDB/sfcls/ 细分类结果 " , sfcls.GeomType); // 细分三角形的上限 float threshold = 0; // 迭代次数 int iterations = 1; // 蝴蝶细分算法 ButterflySubdivision,Catmull-Clark 细分算法 CCSubdivision,Loop 细分算法 LoopSubdivision, 中点细分算法 MidPointSubdivision,LS3 细分算法 S3LoopSubdivision int result = Subdivision.ButterflySubdivision(sfcls, desSFcls, threshold, iterations, true ); if (result > 0) { MessageBox.Show( " 成功！ " ); } else { MessageBox.Show( " 失败！ " ); } desSFcls.Close(); } sfcls.Close(); |  |

## Simplification.ProHandler委托

- Kind: `delegate`
- API name: `Simplification.ProHandler`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/06-MapGIS.G3DAnalysis/MapGIS.G3DAnalysis.Filter/3-Simplification.ProHandler%E5%A7%94%E6%89%98.htm
- Content checksum: `fd0b33fab7f35d2a469d31d169da2ab1eff950a0f59d1c57e28fc2035231ae90`

## Simplification.ProHandler 委托

进度句柄，在 CLI 层进行要素类的 topo 检查或重建时用事件抛出进度信息，外面可以在事件中取消过程。

### 委托

| 委托 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| delegate Simplification.ProHandler( SFeatureCls sfcls, long oid, double progress, ref bool cancel, string msg ) | 无 | 进度句柄，在 CLI 层进行要素类的 topo 检查或重建时用事件抛出进度信息，外面可以在事件中取消过程。 | sfcls: 正在进行拓扑检查的要素类 oid: 正在进行检查的要素 ID ，约定 -1 表示检查结束 progress: 已完成拓扑检查的比重，区间为 0 到 1.0 cancel: 是否取消检查 msg: 扩展信息，暂时都为空。 |
