# MapGIS.GeoObjects.Att

- Assembly: `01-MapGIS.GeoObjects`
- Source catalog: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html
- Generated at: `2026-05-18T15:37:13+00:00`

## MapGIS.GeoObjects.Att命名空间

- Kind: `namespace`
- API name: `MapGIS.GeoObjects.Att`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Att/0-MapGIS.GeoObjects.Att%E5%91%BD%E5%90%8D%E7%A9%BA%E9%97%B4.htm
- Content checksum: `6331b640525b0f55111ddfe7abb9fb45ec914f18631c524f01c216d0b0e76b7d`

# MapGIS.GeoObjects.Att 命名空间

属性结构组件，提供了属性结构、属性字段、子类型的设置、扩展字段等定义及操作的功能。

| 类 | 说明 |
| --- | --- |
| ExtField | 扩展字段类，描述字段的扩展信息，如字段别名、域集、最大值、最小值等信息。 |
| Field | 属性字段类，描述属性字段相关信息，如字段序号、名称、长度、偏移值等信息。 |
| Fields | 属性结构类 |
| Numeric | 数值型类 |
| Record | 属性记录类 |
| SubType | 子类型，主要用于详细描述某一字段信息。如描述该线要素表示的是公路还是铁路。 |
| SubTypes | 子类型信息管理对象（子类型字段对象） |

| 枚举 | 说明 |
| --- | --- |
| FieldShape | 字段形态枚举类型，包含按钮、复选框、下拉框、编辑框等类型。 |
| FieldType | 字段类型枚举，包含二进制大对象类型、布尔型、字节型等常用类型。 |

## ExtField类

- Kind: `class`
- API name: `ExtField`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Att/1-ExtField%E7%B1%BB.htm
- Content checksum: `9aefd19b9980bd8fc129a49556bb93e7404d2d30d53bf8352e4e28cd65d11a2b`

## ExtField 类

扩展字段类，描述字段的扩展信息，如字段别名、域集、最大值、最小值等信息。

构造函数： public ExtField();

构造函数： public ExtField (FieldType type,int shapeInfoNum);

| 参数 | 描述 |
| --- | --- |
| type | 字段类型 |
| shapeInfoNum | shape 信息编号 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Alias | string | 可读写，字段别名 |
| DefVal | object | 可读写，缺省值 |
| DmnID | int | 可读写，域 ID |
| FieldType | FieldType | 只读，取字段类型 |
| HasDefVal | bool | 只读，是否设置缺省值 |
| HasMaxVal | bool | 只读，是否设置最大值 |
| HasMinVal | bool | 只读，是否设置最小值 |
| IsNull | bool | 可读写，获取 / 设置是否为空 |
| MaxVal | object | 可读写，最大值 |
| MinVal | object | 可读写，最小值 |
| Shape | FieldShape | 可读写，字段形态 |
| ShapeInfoNum | short | 只读，值数目 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddShapeInfo ( string ttlStr, object newVal ) | bool 成功返回 true ，失败返回 false | 添加字段形态子项信息，该方法主要用于“组合框”类型字段添加选项及对应值。 | ttlStr ：选项名称 newVal ：对应取值 |
| Clone() | ExtField 成功返回一个新的 ExtField 对象 | 克隆操作 | 无 |
| DeleteShapeInfo ( short seqNo ) | bool 成功返回 true ，失败返回 false | 删除字段形态信息 | seqNo ：字段形态子项序号 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetShapeInfo ( short seqNo, out string ttlStr ) | Object 成功返回字段形态信息，失败返回空 | 获取字段形态信息 | seqNo ：字段形态编号 ttlStr ：字段形态名称 |
| SetShapeInfo( short seqNo, string ttlStr, object newVal ) | bool 成功返回 true ，失败返回 false | 设置字段形态信息，包括字段形态名称及取值，取值类型根据扩展信息的初始化类型确定 | seqNo ：字段形态子项序号 ttlStr ：字段形态名称 newVal ：取值 |

### 示例

#### ExtField 类示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; SFeatureCls Sfcls = new SFeatureCls(); // 创建 6X 数据 if (Sfcls.Open( "gdbp://MapGisLocal/ 测试数据库 /sfcls/test" )) { Field fldArea = new Field(); fldArea.FieldName = "Wfield" ; fldArea.FieldType = FieldType.FldDouble; // 字段字符长度 fldArea.MskLength = 15; // 小数位数 fldArea.PointLength = 6; // 是否可编辑 fldArea.Editable = 1; // 获取拓展字段 ExtField fldAreaExt = fldArea.GetExtField(); if (fldAreaExt == null ) fldAreaExt = new ExtField(FieldType.FldDouble, 0); // 设置可为空 fldAreaExt.IsNull = true ; fldArea.SetExtField(fldAreaExt); // 添加字段 Fields fields = Sfcls.Fields; fields.AppendField(fldArea); Sfcls.Fields = fields; } |

#### ExtField 构造函数 (FieldType,Int32) 示例

示例说明：为已有字段添加扩展字段

| C# |
| --- |
| using System; using System.Windows.Forms; using MapGIS.GeoDataBase; namespace MapGIS.GeoObjects.Att { public partial class Form1 : Form { public Form1() { InitializeComponent(); } private void 添加扩展字段 ToolStripMenuItem_Click( object sender, EventArgs e) { // 定义变量 Server srv = null ; DataBase db = null ; IVectorCls VecCls = null ; Fields Filds = null ; ExtField ExtFild = null ; Field Fild = null ; // 变量初始化 srv = new Server(); ExtFild = new ExtField(FieldType.FldString,0); // 连接数据源，打开数据库 srv.Connect( "MapGislocal" , "" , "" ); db = srv.OpenGDB( "sample" ); // 打开简单要素类 VecCls = db.GetXClass(XClsType.SFCls) as IVectorCls; VecCls.Open( "Ku6_1.wl" , 0); // 扩展字段 ExtFild.Alias = "Zondy" ; // 注意：这句代码不能丢，否则原来的字段会丢失 Filds = VecCls.Fields; // 防止该字段原来信息丢失 Fild = Filds.GetItem(1); // 指定扩展字段 Fild.SetExtField(ExtFild); // 修改属性字段 Filds.SetItem(1, Fild); // 对简单要素类设置属性 VecCls.Fields = Filds; // 关闭类、数据库、断开数据源连接 VecCls.Close(); db.Close(); srv.DisConnect(); } } } |

#### AddShapeInfo 方法示例

| C# |
| --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 定义变量 Server srv = null ; DataBase db = null ; IVectorCls VecCls = null ; Fields flds = null ; ExtField extFld = null ; Field fld = null ; // 变量初始化 srv = new Server(); extFld = new ExtField(FieldType.FldString, 0); // 连接数据源，打开数据库 srv.Connect( "MapGislocal" , "" , "" ); db = srv.OpenGDB( "sample" ); // 打开简单要素类 VecCls = db.GetXClass(XClsType.SFCls) as IVectorCls; VecCls.Open( " 省会城市 123" , 0); // 扩展字段 extFld.Alias = "Zondy" ; // 设置字段的别名 extFld.Shape = FieldShape.FldShpCombo; // 设置字段形态 // 添加字段形态子项信息，该方法主要用于 “ 组合框 ” 类型字段添加选项及对应值。 object name1 = "aaa" ; extFld.AddShapeInfo( " 别名 1" , name1); object name2 = "bbb" ; extFld.AddShapeInfo( " 别名 2" , name2); flds = VecCls.Fields; fld = flds.GetItem(0); // 设置扩展字段 fld.SetExtField(extFld); // 修改属性字段 flds.SetItem(0, fld); // 对简单要素类设置属性 VecCls.Fields = flds; // 关闭类、数据库、断开数据源连接 VecCls.Close(); db.Close(); srv.DisConnect(); |

备注： 此方法与扩展字段的字段形态（ FieldShape ）对应，当字段形态为 FieldShape.FldShpCombo （即组合框）时，此方法才有意义。

#### DeleteShapeInfo 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 定义变量 Server srv = null ; DataBase db = null ; IVectorCls VecCls = null ; Fields flds = null ; ExtField extFld = null ; Field fld = null ; // 变量初始化 srv = new Server(); extFld = new ExtField(FieldType.FldString, 0); // 连接数据源，打开数据库 srv.Connect( "MapGislocal" , "" , "" ); db = srv.OpenGDB( "sample" ); // 打开简单要素类 VecCls = db.GetXClass(XClsType.SFCls) as IVectorCls; VecCls.Open( " 省会城市 123" , 0); // 添加字段形态子项信息，该方法主要用于 “ 组合框 ” 类型字段添加选项及对应值。 object name1 = "aaa" ; extFld.AddShapeInfo( " 别名 1" , name1); object name2 = "bbb" ; extFld.AddShapeInfo( " 别名 2" , name2); // 获取属性结构 flds = VecCls.Fields; fld = flds.GetItem(0); // 获取字段 extFld = fld.GetExtField(); // 删除字段形态信息 extFld.DeleteShapeInfo(1); // 设置扩展字段 fld.SetExtField(extFld); // 修改属性字段 flds.SetItem(0, fld); // 对简单要素类设置属性 VecCls.Fields = flds; // 关闭类、数据库、断开数据源连接 VecCls.Close(); db.Close(); srv.DisConnect(); |  |

## Fields类

- Kind: `class`
- API name: `Fields`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Att/1-Fields%E7%B1%BB.htm
- Content checksum: `e0e7a30a817c2517d6dc707e331e3614d6bcab72b1410e69d73f7b8062b060bd`

## Fields 类

属性结构类

构造函数： public Fields();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，字段数 |
| this(string fieldName) | Field | 可读写，重载 . 获取字段 |
| this(int index) | Field | 可读写，重载 . 获取字段 ，默认索引属性，根据下标索引 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AppendField ( Field fld ) | int 成功返回字段序号，失败返回 0 或小于 0 的错误码 | 添加字段 | fld ：字段对象 |
| CalLengthOffset() | int 成功则返回字段偏移值，失败则返回 0 或小于 0 的错误码 | 计算各字段的字段偏移值（字段的二进制长度） | 无 |
| CalSize() | int 成功返回字节大小，失败返回 0 或小于 0 的错误码 | 计算占用内存空间大小 | 无 |
| Clone() | Fields 成功返回新的属性结构对象，失败返回空 | 复制 | 无 |
| DeleteField ( string name ) | bool 成功返回 true ，失败返回 false | 重载 . 根据字段名删除属性字段 | name ：字段名 |
| DeleteField( int index ) | bool 成功返回 true ，失败返回 false | 重载 . 根据字段序号删除属性字段 | index ：字段序号 |
| Dispose() | 无 | 销毁对象 | 无 |
| Equals( Fields flds ) | bool 返回 true 表示相等，返回 false 表示字段不相等 | 重载 . 比较字段是否相等 | flds ：待比较的属性结构 |
| GetItem( string fldName ) | Field 成功返回字段对象，失败返回空 | 重载 . 获取属性字段，根据名称获取字段 | fldName ：字段名称 |
| GetItem ( int index ) | Field 成功返回字段对象，失败返回空 | 重载 . 获取属性字段，根据序号获取字段 | index ：序号 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| IndexOf( string fldName ) | int 成功返回字段序号，失败返回 -1 | 根据字段名称获取字段序号 | fldName ：字段名称 |
| InsertField ( int pos, Field fld ) | int 成功返回字段序号，失败返回 0 或小于 0 的错误码 | 插入字段 | pos ：序号 fld ：字段对象 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 从二进制字节流数组中读取 | b ：二进制字节流数组 |
| Move( int srcIndex, int endIndex ) | 无 | 移动字段位置 | srcIndex ：源序号 endIndex ：目的序号 |
| Save() | Byte[] 成功返回二进制字节流数组 | 保存为二进制字节流数组 | 无 |
| SetItem( string fldName, Field newVal ) | 无 | 重载 . 修改字段，根据字段名称修改字段 | fldName ：字段名称 newVal ：新的字段对象 |
| SetItem ( int index, Field newVal ) | 无 | 重载 . 修改字段，根据字段序号修改字段 | index ：字段序号 newVal ：新的字段对象 |

### 示例

#### AppendField 方法示例

向示例数据 "Ku6_1.wl 添加一个属性字段 " 中地数码 "

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 定义变量 Server srv = null ; DataBase db = null ; IVectorCls VecCls = null ; Fields Filds = null ; Field Fild = null ; // 变量初始化 srv = new Server(); Fild = new Field(); // 连接数据源，打开数据库 bool rtn = srv.Connect( "MapGislocal" , "" , "" ); if (!rtn) { MessageBox.Show( " 连接数据源失败 " ); return ; } db = srv.OpenGDB( "sample" ); // 打开简单要素类 VecCls = db.GetXClass(XClsType.SFCls) as IVectorCls; VecCls.Open( "Ku6_1.wl" , 0); // 注意：这句代码不能丢，否则原来的字段会丢失 Filds = VecCls.Fields; // 设置要添加的字段 Fild.FieldName = " 中地数码 " ; // 字段长度 Fild.FieldLength = 255; // 字段类型 Fild.FieldType = FieldType.FldString; // 可编辑 Fild.Editable = 1; // 字段字符长度，必须设置 Fild.MskLength = 15; // 添加一个属性字段，字段名为：中地数码 Filds.AppendField(Fild); // 对简单要素类设置属性 VecCls.Fields = Filds; // 关闭类、数据库、断开数据源连接 VecCls.Close(); db.Close(); srv.DisConnect(); |  |

备注： 向一个已有属性字段的空间数据添加属性字段时，应先获取该空间数据已有属性结构，如上例中 Filds = VecCls.Fields; 再在已有属性结构对象基础上添加新字段，以防止已有属性结构丢失。

#### DeleteField(String) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects; // 定义变量 Server srv = null ; DataBase db = null ; IVectorCls VecCls = null ; Fields Filds = null ; Field Fild = null ; // 变量初始化 srv = new Server(); Fild = new Field(); // 连接数据源，打开数据库 srv.Connect( "MapGislocal" , "" , "" ); db = srv.OpenGDB( "sample" ); // 打开简单要素类 VecCls = db.GetXClass(XClsType.SFCls) as IVectorCls; VecCls.Open( "Ku6_1.wl" , 0); // 获取属性结构 Filds = VecCls.Fields; // 删除 Filds.DeleteField( " 中地数码 " ); // 修改属性结构 VecCls.Fields = Filds; VecCls.Close(); db.Close(); srv.DisConnect(); |  |

#### GetItem(Int32) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects; // 定义变量 Server srv = null ; DataBase db = null ; IVectorCls VecCls = null ; Fields Filds = null ; Field Fild = null ; // 变量初始化 srv = new Server(); Fild = new Field(); // 连接数据源，打开数据库 srv.Connect( "MapGislocal" , "" , "" ); db = srv.OpenGDB( "sample" ); // 打开简单要素类 VecCls = db.GetXClass(XClsType.SFCls) as IVectorCls; VecCls.Open( "Ku6_1.wl" , 0); Filds = VecCls.Fields; string [] names = null ; names = new string [Filds.Count]; for ( int i = 0; i < Filds.Count; i++) { // 根据序号获取字段名称 names[i] = Filds.GetItem(i).FieldName; } VecCls.Close(); db.Close(); srv.DisConnect(); |  |

备注： 从字段序号 0 起始， OID 不在可被获取之列。

#### InsertField 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects; // 定义变量 Server srv = null ; DataBase db = null ; IVectorCls VecCls = null ; Fields Filds = null ; Field Fild = null ; // 变量初始化 srv = new Server(); Fild = new Field(); // 连接数据源，打开数据库 srv.Connect( "MapGislocal" , "" , "" ); db = srv.OpenGDB( "sample" ); // 打开简单要素类 VecCls = db.GetXClass(XClsType.SFCls) as IVectorCls; VecCls.Open( "Ku6_1.wl" , 0); // 注意：这句代码不能丢，否则原有的字段会丢失 Filds = VecCls.Fields; // 设置要添加的字段 Fild.FieldName = " 北京中地 " ; // 字段长度 Fild.FieldLength = 255; // 字段类型 Fild.FieldType = FieldType.FldString; // 可编辑 Fild.Editable = 1; // 字段字符长度，必须设置 Fild.MskLength = 15; // 添加一个属性字段，字段名为：中地数码 Filds.InsertField(1,Fild); // 对简单要素类设置属性 VecCls.Fields = Filds; // 关闭类、数据库、断开数据源连接 VecCls.Close(); db.Close(); srv.DisConnect(); |  |

备注： 在对字段进行删除、插入、修改操作时，需要保证该属性结构所在的简单要素类、对象类等未被占用，否则无法操作成功。

#### SetItem(Int32,Field) 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects.Att; // 定义变量 Server srv = null ; DataBase db = null ; IVectorCls VecCls = null ; Fields Filds = null ; Field NewFild = null ; // 变量初始化 srv = new Server(); // 连接数据源，打开数据库 srv.Connect( "MapGislocal" , "" , "" ); db = srv.OpenGDB( "sample" ); // 打开简单要素类 VecCls = db.GetXClass(XClsType.SFCls) as IVectorCls; VecCls.Open( "Ku6_1.wl" , 0); // 注意：这句代码不能丢，否则原来的字段会丢失 Filds = VecCls.Fields; // 注意：防止该字段原来信息丢失 NewFild = Filds.GetItem(1); // 仅修改字段名称，该字段其它属性不变 NewFild.FieldName = " 武汉中地数码 " ; // 修改字段 Filds.SetItem(1, NewFild); VecCls.Fields = Filds; /** * 不能此种方式，修改会不成功 * VecCls.Fields.SetItem(1, NewFild); */ VecCls.Close(); db.Close(); srv.DisConnect(); |  |

备注： 在对字段进行删除、插入、修改操作时，需要保证该属性结构所在的简单要素类、对象类等未被占用状态，否则无法操作成功。

## Field类

- Kind: `class`
- API name: `Field`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Att/1-Field%E7%B1%BB.htm
- Content checksum: `b8e9d7f072f9c62a95a164aca407131f0bc59865581d5e6fd43c8cad4fd0d93e`

## Field 类

属性字段类，描述属性字段相关信息，如字段序号、名称、长度、偏移值等信息。

构造函数： public Field();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Editable | int | 可读写，编辑状态 0/1/2-- 不能编辑 / 能编辑 / 禁止编辑 |
| FieldLength | int | 可读写，字段字节长度 |
| FieldName | string | 可读写，字段名 |
| FieldOffset | int | 可读写，字段偏移值 |
| FieldType | FieldType | 可读写，字段类型 |
| HasExtField | bool | 只读，获取是否包含扩展字段 |
| IsExtField | bool | 只读，获取是否是扩展类型字段 |
| IsInherited | bool | 可读写，字段是否继承 |
| MskLength | int | 可读写，字段字符长度 |
| PointLength | int | 可读写，小数位数 |
| PtcPosition | int | 可读写，字段序号 |
| PtFlag | bool | 可读写，打印标志 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| CalculateSize() | int 成功返回字段占用空间大小值，失败返回 0 或小于 0 的错误码 | 计算字段头需要占用的存储空间 | 无 |
| Clone() | Field 成功返回新字段对象，失败返回空 | 克隆操作 | 无 |
| DeleteExtField() | bool 成功返回 true ，失败返回 false | 删除扩展字段 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| Equals( Field fld ) | bool 返回 true 则为相等，返回 False 则为不相等 | 重载 . 比较字段对象，用于比较两个属性字段是否相等。 | fld ：其他字段对象 |
| GetExtField () | ExtField 成功返回字段信息，失败返回空 | 获取扩展字段 | 无 |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 从二进制字节流信息中读取字段。 | b ：二进制字节流数组 |
| Save() | Byte[] 成功返回字节流数组，失败返回空 | 保存字段信息为二进制字节流数组 | 无 |
| Set( Field fld ) | bool 成功返回 true ，失败返回 false | 设置字段 ( 示例代码请参见 Fields.SetItem 示例 ) | fld ：字段对象 备注：在设置字段时，字段类型（ fieldtype ）与字段长度（ msk_leng ） 有一一对应关系，在设置的时候要把值赋正确，否则设置不会成功。 |
| SetExtField ( ExtField newVal ) | 无 | 设置扩展字段 | newVal ：扩展字段对象 |

### 示例

#### GetExtField 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects; SFeatureCls Sfcls = new SFeatureCls(); // 创建 6X 数据 if (Sfcls.Open( "gdbp://MapGisLocal/ 测试数据库 /sfcls/test" )) { Field fldArea = new Field(); fldArea.FieldName = "Wfield" ; fldArea.FieldType = FieldType.FldDouble; // 字段字符长度 fldArea.MskLength = 15; // 小数位数 fldArea.PointLength = 6; // 是否可编辑 fldArea.Editable = 1; // 获取拓展字段 ExtField fldAreaExt = fldArea.GetExtField(); if (fldAreaExt == null ) fldAreaExt = new ExtField(FieldType.FldDouble, 0); // 设置可为空 fldAreaExt.IsNull = true ; fldArea.SetExtField(fldAreaExt); // 添加字段 Fields fields = Sfcls.Fields; fields.AppendField(fldArea); Sfcls.Fields = fields; } |  |

#### SetExtField 方法示例

| C# |  |
| --- | --- |
| using MapGIS.GeoDataBase; using MapGIS.GeoObjects; // 定义变量 Server srv = null ; DataBase db = null ; IVectorCls VecCls = null ; Fields Filds = null ; ExtField ExtFild = null ; Field Fild = null ; // 变量初始化 srv = new Server(); ExtFild = new ExtField(FieldType.FldString,0); // 连接数据源，打开数据库 srv.Connect( "MapGislocal" , "" , "" ); db = srv.OpenGDB( "sample" ); // 打开简单要素类 VecCls = db.GetXClass(XClsType.SFCls) as IVectorCls; VecCls.Open( "Ku6_1.wl" , 0); // 扩展字段 ExtFild.Alias = "Zondy" ; // 设置字段的别名 // 注意：这句代码不能丢，否则原来的字段会丢失 Filds = VecCls.Fields; // 防止该字段原来信息丢失 Fild = Filds.GetItem(1); // 设置扩展字段 Fild.SetExtField(ExtFild); // 修改属性字段 Filds.SetItem(1, Fild); // 对简单要素类设置属性 VecCls.Fields = Filds; // 关闭类、数据库、断开数据源连接 VecCls.Close(); db.Close(); srv.DisConnect(); |  |

## Numeric类

- Kind: `class`
- API name: `Numeric`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Att/1-Numeric%E7%B1%BB.htm
- Content checksum: `3fc3fdab039066636924e3a0931dd88b3ae484b5a21a2697659a048484743cc6`

## Numeric 类

数值型类

构造函数： public Numeric();

构造函数： public Numeric(double num);

| 参数 | 描述 |
| --- | --- |
| num | 双精度浮点型 |

构造函数： public Numeric(int num);

| 参数 | 描述 |
| --- | --- |
| num | 整数类型 |

构造函数： public Numeric(string strVal);

| 参数 | 描述 |
| --- | --- |
| strVal | 数值型字符串 |

构造函数： public Numeric(short precision,short fraction);

| 参数 | 描述 |
| --- | --- |
| precision | 精度 |
| fraction | 分数 |

构造函数： public Numeric(short precision,short fraction,string bcdVal);

| 参数 | 描述 |
| --- | --- |
| precision | 精度 |
| fraction | 分数 |
| bcdVal | 数值型 BCD 字符串 |

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| BCDVal | string | 可读写，数值型 BCD 字符串 |
| StringVal | string | 可读写，数值型字符串 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | Numeric 成功返回数值型对象 | 拷贝 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| IsStringValid( string numStr ) | bool 成功返回 True, 失败返回 Flase | 判断数值型字符串的合法性 | numStr ：数值型字符串 |

### 运算符

| 运算符 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| static operator -( Numeric num1, Numeric num2 ) | Numeric 成功返回数值型对象 | 减法 | num1 ：数值 1 num2 ：数值 2 |
| static operator -( Numeric num1, double num2 ) | Numeric 成功返回数值型对象 | 减法 | num1 ：数值 1 num2 ： 双精度浮点型数值 2 |
| static operator -( double num1, Numeric num2 ) | Numeric 成功返回数值型对象 | 减法 | num1 ： 双精度浮点型数值 1 num2 ： 数值 2 |
| static operator -( Numeric num1, int num2 ) | Numeric 成功返回数值型对象 | 减法 | num1 ： 数值 1 num2 ：整型 数值 2 |
| static operator -( int num1, Numeric num2 ) | Numeric 成功返回数值型对象 | 减法 | num1 ：整型 数值 1 num2 ： 数值 2 |
| static operator *( Numeric num1, Numeric num2 ) | Numeric 成功返回数值型对象 | 乘法 | num1 ：数值 1 num2 ：数值 2 |
| static operator *( Numeric num1, double num2 ) | Numeric 成功返回数值型对象 | 乘法 | num1 ：数值 1 num2 ： 双精度浮点型数值 2 |
| static operator *( double num1, Numeric num2 ) | Numeric 成功返回数值型对象 | 乘法 | num1 ： 双精度浮点型数值 1 num2 ： 数值 2 |
| static operator *( Numeric num1, int num2 ) | Numeric 成功返回数值型对象 | 乘法 | num1 ： 数值 1 num2 ：整型 数值 2 |
| static operator *( int num1, Numeric num2 ) | Numeric 成功返回数值型对象 | 乘法 | num1 ：整型 数值 1 num2 ： 数值 2 |
| static operator /( Numeric num1, Numeric num2 ) | Numeric 成功返回数值型对象 | 除法 | num1 ：数值 1 num2 ：数值 2 |
| static operator /( Numeric num1, double num2 ) | Numeric 成功返回数值型对象 | 除法 | num1 ：数值 1 num2 ： 双精度浮点型数值 2 |
| static operator /( double num1, Numeric num2 ) | Numeric 成功返回数值型对象 | 除法 | num1 ： 双精度浮点型数值 1 num2 ： 数值 2 |
| static operator /( Numeric num1, int num2 ) | Numeric 成功返回数值型对象 | 除法 | num1 ： 数值 1 num2 ：整型 数值 2 |
| static operator /( int num1, Numeric num2 ) | Numeric 成功返回数值型对象 | 除法 | num1 ：整型 数值 1 num2 ： 数值 2 |
| static operator +( Numeric num1, Numeric num2 ) | Numeric 成功返回数值型对象 | 加法 | num1 ：数值 1 num2 ：数值 2 |
| static operator +( Numeric num1, double num2 ) | Numeric 成功返回数值型对象 | 加法 | num1 ：数值 1 num2 ： 双精度浮点型数值 2 |
| static operator +( double num1, Numeric num2 ) | Numeric 成功返回数值型对象 | 加法 | num1 ： 双精度浮点型数值 1 num2 ： 数值 2 |
| static operator +( Numeric num1, int num2 ) | Numeric 成功返回数值型对象 | 加法 | num1 ： 数值 1 num2 ：整型 数值 2 |
| static operator +( int num1, Numeric num2 ) | Numeric 成功返回数值型对象 | 加法 | num1 ：整型 数值 1 num2 ： 数值 2 |
| static operator <( Numeric num1, Numeric num2 ) | bool 是返回 true ，否返回 false | 小于 | num1 ：数值 1 num2 ：数值 2 |
| static operator <( Numeric num1, double num2 ) | bool 是返回 true ，否返回 false | 小于 | num1 ：数值 1 num2 ： 双精度浮点型数值 2 |
| static operator <( double num1, Numeric num2 ) | bool 是返回 true ，否返回 false | 小于 | num1 ： 双精度浮点型数值 1 num2 ： 数值 2 |
| static operator <( Numeric num1, int num2 ) | bool 是返回 true ，否返回 false | 小于 | num1 ： 数值 1 num2 ：整型 数值 2 |
| static operator <( int num1, Numeric num2 ) | bool 是返回 true ，否返回 false | 小于 | num1 ：整型 数值 1 num2 ： 数值 2 |
| static operator <=( Numeric num1, Numeric num2 ) | bool 是返回 true ，否返回 false | 小于等于 | num1 ：数值 1 num2 ：数值 2 |
| static operator <=( Numeric num1, double num2 ) | bool 是返回 true ，否返回 false | 小于等于 | num1 ：数值 1 num2 ： 双精度浮点型数值 2 |
| static operator <=( double num1, Numeric num2 ) | bool 是返回 true ，否返回 false | 小于等于 | num1 ： 双精度浮点型数值 1 num2 ： 数值 2 |
| static operator <=( Numeric num1, int num2 ) | bool 是返回 true ，否返回 false | 小于等于 | num1 ： 数值 1 num2 ：整型 数值 2 |
| static operator <=( int num1, Numeric num2 ) | bool 是返回 true ，否返回 false | 小于等于 | num1 ：整型 数值 1 num2 ： 数值 2 |
| static operator >( Numeric num1, Numeric num2 ) | bool 是返回 true ，否返回 false | 大于 | num1 ：数值 1 num2 ：数值 2 |
| static operator >( Numeric num1, double num2 ) | bool 是返回 true ，否返回 false | 大于 | num1 ：数值 1 num2 ： 双精度浮点型数值 2 |
| static operator >( double num1, Numeric num2 ) | bool 是返回 true ，否返回 false | 大于 | num1 ： 双精度浮点型数值 1 num2 ： 数值 2 |
| static operator >( Numeric num1, int num2 ) | bool 是返回 true ，否返回 false | 大于 | num1 ： 数值 1 num2 ：整型 数值 2 |
| static operator >( int num1, Numeric num2 ) | bool 是返回 true ，否返回 false | 大于 | num1 ：整型 数值 1 num2 ： 数值 2 |
| static operator >=( Numeric num1, Numeric num2 ) | bool 是返回 true ，否返回 false | 大于等于 | num1 ：数值 1 num2 ：数值 2 |
| static operator >=( Numeric num1, double num2 ) | bool 是返回 true ，否返回 false | 大于等于 | num1 ：数值 1 num2 ： 双精度浮点型数值 2 |
| static operator >=( double num1, Numeric num2 ) | bool 是返回 true ，否返回 false | 大于等于 | num1 ： 双精度浮点型数值 1 num2 ： 数值 2 |
| static operator >=( Numeric num1, int num2 ) | bool 是返回 true ，否返回 false | 大于等于 | num1 ： 数值 1 num2 ：整型 数值 2 |
| static operator >=( int num1, Numeric num2 ) | bool 是返回 true ，否返回 false | 大于等于 | num1 ：整型 数值 1 num2 ： 数值 2 |

## Record类

- Kind: `class`
- API name: `Record`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Att/1-Record%E7%B1%BB.htm
- Content checksum: `11b0e421aad3c9c37b539c966f427994afefac644000ddd8d140fed8df0cf9b6`

## Record 类

属性记录类

构造函数： public Record();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Fields | Fields | 可读写，属性结构 |
| FieldType(string name) | FieldType | 只读，重载 . 字段类型， name 为字段名称 |
| FieldType(int index) | FieldType | 只读，重载 . 字段类型， index 为字段序号 |
| FldVal(string name) | object | 可读写，重载 . 属性值， name 为字段名称 |
| FldVal(int index) | object | 可读写，重载 . 属性值， index 为字段序号 |
| IsFldNULL(string name) | bool | 可读写，重载 . 获取字段是否为空。 set 为若设置 IsFldNULL 为真，则设置字段值为 NULL 。 |
| IsFldNULL(int index) | bool | 可读写，重载 . 获取字段是否为空。 set 为若设置 IsFldNULL 为真，则设置字段值为 NULL 。 |
| this(string name) | object | 可读写，重载 . 获取 / 设置字段值， name 为字段名称 |
| this(int index) | object | 可读写，重载 . 获取 / 设置字段值 ， index 为字段序号 |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| Clone() | Record 类型 成功则返回新记录对象，失败返回空 | 复制 | 无 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetFieldType( string name ) | FieldType 成功返回属性字段对应的类型；失败返回 FldUnknown | 重载 . 获取属性字段类型，根据字段名称获取字段类型 | name ：字段名称 |
| GetFieldType( int index ) | FieldType 成功返回属性字段对应的类型；失败返回 FldUnknown | 重载 . 获取属性字段类型，根据字段 ID 获取字段类型 | index ：字段 ID |
| GetFldToStr( string name ) | string 成功返回字段值，失败返回空 | 重载 . 根据名称获取字段值字符串信息 | name ：字段名称 |
| GetFldToStr( int index ) | string 成功返回字段值，失败返回空 | 重载 . 根据序号获取字段值字符信息 | index ：字段 ID |
| GetObjectData( SerializationInfo info, StreamingContext context ) | 无 | 序列化 | info ：存储将对象序列化或反序列化所需的全部数据 context ：描述给定的序列化流的源和目标，并提供一个由调用方定义的附加上下文 |
| GetValue( string name ) | object 成功返回对象在该属性字段的值；失败返回 null | 重载 . 获取指定对象在该属性字段的值，根据字段名称获取属性值 | name ：字段名称 |
| GetValue( int index ) | object 成功返回对象在该属性字段的值；失败返回 null | 重载 . 获取指定对象在该属性字段的值，根据字段 ID 获取属性值 | index ：字段 ID |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 读取二进制字节流 | b ：字节流数组 |
| ReleaseBuffer() | 无 | 释放缓冲区 , 调用 SetFldValue 设置 Blob 或者 Binary 类型的字段值 , 必须调用该函数释放内存空间 | 无 |
| Save() | Byte[] 成功返回字节流数组，失败返回 null | 保存为二进制字节流 | 无 |
| SetAllFldNULL() | bool 成功返回 true ，失败返回 false | 设置所有字段为空 | 无 |
| SetFldFromStr( int index, string newVal ) | bool 成功返回 true ，失败返回 false | 重载 . 设置字段值，根据字段序号设置字段值 | index ：字段序号 newVal ：字段值 |
| SetFldFromStr( string name, string newVal ) | bool 成功返回 true ，失败返回 false | 重载 . 设置字段值，根据字段名称设置字段值 | name ：字段名 newVal ：字段值 |
| SetValue( string name, object newVal ) | bool 成功返回 true ，失败返回 false | 重载 . 设置对象在该属性字段的值，根据字段名称设置 | name ：字段名称 newVal ：对象在该属性字段的值 |
| SetValue( int index, object newVal ) | bool 成功返回 true ，失败返回 false | 重载 . 设置对象在该属性字段的值，根据字段 ID 设置 | index ：字段 ID newVal ：对象在该属性字段的值 |
| ToGeoJSON( long fid ) | string 成功返回转换的 GeoJSON 字符串，失败返回 null | 将属性记录转换为 GeoJSON 字符串 | fid: 指定的属性 ID |

## SubTypes类

- Kind: `class`
- API name: `SubTypes`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Att/1-SubTypes%E7%B1%BB.htm
- Content checksum: `5386f6623235be6731ec63e392861ed02d5be95b06c8075039bc1591976cd3b6`

## SubTypes 类

子类型信息管理对象

构造函数： public SubTypes();

### 属性

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| Count | int | 只读，子类型数目 |
| this(int index) | SubType | 只读，获取子类型对象 ， index 为子类型 ID |

### 方法

| 方法 | 返回值 | 描述 | 参数说明 |
| --- | --- | --- | --- |
| AddItem( SubType item ) | bool 成功返回 true ，失败返回 false | 添加子类型 | item ：子类型对象信息 |
| Clear() | bool 成功返回 true ，失败返回 false | 清除子类型 | 无 |
| Clone() | SubTypes 成功返回新的 SubTypes 对象，失败返回 null | 复制子类型 | 无 |
| DeleteItem( int index ) | bool 成功返回 true ，失败返回 false | 删除指定的子类型 | index ：子类型序号 |
| Dispose() | 无 | 销毁对象 | 无 |
| GetItem( int index ) | SubType 成功返回子类型对象，失败返回 null | 取指定的子类型 | index ：子类型序号 |
| Load( byte[] b ) | bool 成功返回 true ，失败返回 false | 读取二进制字节流 | b ：二进制字节流数组 |
| Save() | Byte[] 成功返回字节流数组，失败则返回 null | 保存为二进制字节流 | 无 |
| UpdateItem( int index, SubType item ) | bool 成功返回 true ，失败返回 false | 更新指定的子类型 | index ：子类型序号 item ：子类型对象 |

## SubType类

- Kind: `class`
- API name: `SubType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Att/1-SubType%E7%B1%BB.htm
- Content checksum: `e8669d7b2ff2d7a79d676403952eabf1984241e922aefa3335aba5c3e4a40970`

## SubType 类

子类型对象，主要用于详细描述某一字段信息。如描述该线要素表示的是公路还是铁路。

构造函数： public SubType();

### 字段

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| Code | int | 编码 |
| name | string | 名称 |

## FieldShape枚举

- Kind: `enum`
- API name: `FieldShape`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Att/4-FieldShape%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `d00302fa93e9ea14136b4871caad5bacb656d5899b9214ecf93d25d6d3ec5d29`

## FieldShape 枚举

字段形态枚举类型，包含按钮、复选框、下拉框、编辑框等类型。

### 成员

| 成员 | 说明 |
| --- | --- |
| FldShpButton | 按钮 |
| FldShpCheck | 复选框 |
| FldShpCombo | 下拉框 |
| FldShpEdit | 编辑框 |

## FieldType枚举

- Kind: `enum`
- API name: `FieldType`
- Source: http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/data/01-MapGIS.GeoObjects/MapGIS.GeoObjects.Att/4-FieldType%E6%9E%9A%E4%B8%BE.htm
- Content checksum: `7c57eaaa876e2e82c5f6da60518fd2f269d07caf551628810f345dfd0bbf421a`

## FieldType 枚举

字段类型枚举，包含二进制大对象类型、布尔型、字节型等常用类型。

### 成员

| 成员 | 说明 |
| --- | --- |
| FldBinary | 定长二进制类型 |
| FldBlob | 二进制大对象类型 |
| FldBool | 布尔型 |
| FldByte | 字节型 |
| FldDate | 日期型 |
| FldDouble | 双精度型 |
| FldExt | 扩展型 |
| FldFloat | 浮点型 |
| FldInt64 | Int64 型 |
| FldIPAddress | IP 地址型 |
| FldLong | 长整型 |
| FldMap | 地图型 |
| FldNumberic | 数字型 |
| FldPicture | 图象型 |
| FldShort | 短整型 |
| FldSound | 声音型 |
| FldString | 字符串 |
| FldTable | 表格型 |
| FldText | 文本型 |
| FldTime | 时间型 |
| FldTimeStamp | 邮戳型 |
| FldUnknown | 未知类型 |
| FldVideo | 视频型 |
