# Python 数据类型总览

**版本：Python 3.13.9**
**Author：codex**

## 一、内置数据类型

| 分类 | 类型 | 用途与特点 |
|---|---|---|
| 数值 | `int`、`float`、`complex`、`bool` | 整数、浮点数、复数、布尔值；`bool` 是 `int` 的子类 |
| 文本 | `str` | Unicode 文本；不可变序列，单个字符也是字符串 |
| 二进制 | `bytes`、`bytearray`、`memoryview` | 保存或操作字节数据；分别用于不可变字节、可变字节、内存视图 |
| 序列 | `list`、`tuple`、`range` | 有序数据；列表可变，元组不可变，范围常用于循环 |
| 集合 | `set`、`frozenset` | 无重复元素；`set` 可变，`frozenset` 不可变 |
| 映射 | `dict` | 键值对；键唯一且必须可哈希 |
| 空值 | `NoneType` | `None` 表示无值或尚无结果 |
| 特殊值 | `Ellipsis`、`NotImplemented` | 分别写作 `...` 和 `NotImplemented`，用于特殊场景 |

Python 还包含迭代器、生成器、函数、方法、类、模块、异常、切片对象等运行时对象类型。可用 `type(value)` 查看具体类型，用 `isinstance(value, Type)` 判断类型或其子类。`==` 比较值，`is` 判断是否为同一个对象。

## 二、数值类型

### `int`

整数精度不受固定机器位数限制。常见运算：`+`、`-`、`*`、`/`、`//`、`%`、`**`；整数还支持位运算 `&`、`|`、`^`、`~`、`<<`、`>>`。

**常用方法：** `bit_length()` 返回二进制位数；`bit_count()` 统计绝对值二进制表示中 `1` 的数量（Python 3.10+）。

**其他方法：** `as_integer_ratio()` 返回分子和分母；`is_integer()` 对整数恒返回 `True`（Python 3.12+）；`to_bytes()` 将整数转换为字节；`int.from_bytes()` 从字节创建整数，是类方法。

### `float`

浮点数通常是近似表示，例如 `0.1 + 0.2` 可能得到 `0.30000000000000004`。

**常用方法：** `is_integer()` 判断浮点数是否为整数值。

**其他方法：** `as_integer_ratio()` 返回精确分数；`hex()` 转成十六进制表示；`float.fromhex()` 从十六进制字符串创建浮点数，是类方法。

### `complex`

复数用 `j` 表示虚部，如 `1 + 2j`。属性 `.real`、`.imag` 分别表示实部和虚部。

**常用方法：** `conjugate()` 返回共轭复数。

**其他方法：** 无其他公开实例方法。

### `bool`

只有 `True` 和 `False`。日常主要用于条件判断和逻辑运算；虽然它是 `int` 的子类，但一般不要把布尔值当数字使用。

**方法：** 没有新增的布尔专属方法；继承 `int` 的方法，通常无需直接调用。注意：`~True` / `~False` 这种布尔按位取反从 Python 3.12 起已弃用，在 3.16 将报错；布尔值取反应使用 `not`。

### 常用数值函数

`abs()` 取绝对值，`round()` 四舍五入，`pow()` 求幂，`divmod()` 同时得到商和余数，`min()` / `max()` 求最小值 / 最大值，`sum()` 求和。需要精确十进制计算时，可使用 `decimal.Decimal`，并从字符串创建：`Decimal("0.1")`；需要精确分数时可使用 `fractions.Fraction`。

## 三、字符串 `str`

字符串不可变，支持下标、切片、拼接 `+`、重复 `*`、成员判断 `in`。切片 `s[start:stop:step]` 包含起点、不包含终点。字符串方法返回新结果，不会原地修改字符串。

### 常用方法

| 方法 | 用途 |
|---|---|
| `lower()` / `upper()` | 转小写 / 大写 |
| `strip()` / `lstrip()` / `rstrip()` | 去除两端 / 左侧 / 右侧空白或指定字符 |
| `split()` | 按分隔符切分为列表 |
| `sep.join(iterable)` | 用分隔符连接字符串序列 |
| `replace(old, new[, count])` | 替换子串 |
| `find(sub)` / `index(sub)` | 查找子串；未找到时分别返回 `-1` / 抛出 `ValueError` |
| `count(sub)` | 统计子串出现次数 |
| `startswith()` / `endswith()` | 判断前缀 / 后缀 |
| `removeprefix()` / `removesuffix()` | 删除匹配的前缀 / 后缀（Python 3.9+） |
| `capitalize()` / `title()` | 首字符大写 / 各单词首字母大写 |
| `isalnum()` / `isalpha()` | 判断是否仅含字母数字 / 字母 |
| `isdecimal()` / `isdigit()` / `isnumeric()` | 判断字符串是否由相应类别的数字字符组成 |

### 其他方法

| 类别 | 方法 |
|---|---|
| 大小写转换 | `casefold()`、`swapcase()` |
| 查找与切分 | `rfind()`、`rindex()`、`rsplit()`、`splitlines()`、`partition()`、`rpartition()` |
| 对齐与填充 | `center()`、`expandtabs()`、`ljust()`、`rjust()`、`zfill()` |
| 字符判断 | `isascii()`、`isidentifier()`、`islower()`、`isprintable()`、`isspace()`、`istitle()`、`isupper()` |
| 格式化与转换 | `format()`、`format_map()`、`encode()`、`maketrans()`、`translate()` |

格式化字符串常用 f-string：`f"年龄：{age}"`。`str()` 将对象转为字符串；`repr()` 返回适合调试查看的表示。`len(s)`、`min(s)`、`max(s)` 是内置函数，不是字符串方法。

## 四、列表 `list`

列表有序、可变、允许重复，支持下标、切片和切片赋值。`a[:]` 创建浅拷贝。

### 常用方法

| 方法 | 用途 |
|---|---|
| `append(x)` | 末尾追加一个元素；列表参数会整体作为一个元素 |
| `extend(iterable)` | 将可迭代对象逐项追加 |
| `insert(i, x)` | 在指定下标插入元素 |
| `pop([i])` | 删除并返回指定位置元素；默认删除末尾元素 |
| `remove(x)` | 删除第一个等于 `x` 的元素 |
| `sort(key=None, reverse=False)` | 原地排序；默认升序 |
| `index(x)` / `count(x)` | 查找首次出现下标 / 统计出现次数 |

### 其他方法

`clear()` 清空列表；`copy()` 创建浅拷贝；`reverse()` 原地反转元素顺序。

`sort()`、`reverse()` 和大多数修改型列表方法返回 `None`。`sorted(a)` 是内置函数，会返回新列表，不改变 `a`。`len()`、`min()`、`max()`、`sum()`、`enumerate()` 也是内置函数，不是列表方法。

## 五、元组 `tuple`

元组有序、允许重复、不可改变元素绑定。单元素元组要写成 `(value,)`。元组中的列表等可变对象，其内部内容仍可修改。

### 常用方法

- `count(x)`：统计元素出现次数。
- `index(x)`：返回元素首次出现的下标；找不到会抛出 `ValueError`。

### 其他方法

元组没有其他公开的专属数据方法。`count()` 和 `index()` 是元组的完整公开方法清单。

## 六、字典 `dict`

字典保存键值对，键唯一且必须可哈希。`d[key]` 读取不存在的键会抛出 `KeyError`；`key in d` 检查的是键。

### 常用方法

| 方法 | 用途 |
|---|---|
| `get(key[, default])` | 安全读取；键不存在时返回默认值，默认是 `None` |
| `keys()` / `values()` / `items()` | 获取键、值、键值对的动态视图 |
| `update(other)` | 批量添加或更新键值对 |
| `pop(key[, default])` | 删除指定键并返回值 |
| `setdefault(key[, default])` | 键不存在时插入默认值并返回值 |

### 其他方法

- `clear()`：清空字典。
- `copy()`：创建浅拷贝。
- `popitem()`：删除并返回最后插入的键值对。
- `dict.fromkeys(iterable[, value])`：类方法，根据键序列创建新字典，默认值为 `None`。

以上列出 `dict` 的完整公开方法清单。常用遍历方式：`for key, value in d.items(): ...`。`len(d)` 是内置函数。

## 七、集合 `set` 和 `frozenset`

集合无重复元素，不支持下标。`set()` 创建空集合；`{}` 创建的是空字典。

### 常用方法

| 方法 | 用途 |
|---|---|
| `add(x)` | 添加一个元素 |
| `update(iterable)` | 批量添加元素 |
| `remove(x)` | 删除元素；不存在时抛出 `KeyError` |
| `discard(x)` | 删除元素；不存在时不报错 |
| `union()` / `intersection()` | 求并集 / 交集 |
| `difference()` / `symmetric_difference()` | 求差集 / 对称差集 |

### 其他方法

| 类型 | 方法 |
|---|---|
| `set` | `clear()`、`copy()`、`difference_update()`、`intersection_update()`、`isdisjoint()`、`issubset()`、`issuperset()`、`pop()`、`symmetric_difference_update()` |
| `frozenset` | `copy()`、`isdisjoint()`、`issubset()`、`issuperset()` |

`frozenset` 还支持 `difference()`、`intersection()`、`symmetric_difference()`、`union()`，但这些已列在常用方法中。`frozenset` 不可变，不能添加或删除元素。集合的 `pop()` 返回一个任意元素，不保证是最后添加的元素。集合运算符包括 `|`、`&`、`-`、`^`。

## 八、范围和二进制序列

### `range`

`range(start, stop[, step])` 表示整数序列，不包含 `stop`，常用于循环。

- **常用方法：** `count()`、`index()`。
- **属性：** `start`、`stop`、`step`。
- `range` 的公开方法只有 `count()` 和 `index()`。

### `bytes` 和 `bytearray`

`bytes` 是不可变字节序列，`bytearray` 是可变字节序列。可用 `str.encode()` 将文本编码为字节，用 `.decode()` 将字节解码为文本。

**常用方法：** `decode()`、`find()`、`count()`、`startswith()`、`endswith()`、`split()`、`join()`、`hex()`。

**其他公开方法：**

- `bytes` 与 `bytearray` 共有：`capitalize()`、`center()`、`expandtabs()`、`index()`、`isalnum()`、`isalpha()`、`isascii()`、`isdigit()`、`islower()`、`isspace()`、`istitle()`、`isupper()`、`ljust()`、`lower()`、`lstrip()`、`maketrans()`、`partition()`、`removeprefix()`、`removesuffix()`、`replace()`、`rfind()`、`rindex()`、`rjust()`、`rpartition()`、`rsplit()`、`rstrip()`、`splitlines()`、`strip()`、`swapcase()`、`title()`、`translate()`、`upper()`。
- `bytes` 另有类方法 `bytes.fromhex()`。
- `bytearray` 另有 `append()`、`clear()`、`copy()`、`extend()`、类方法 `bytearray.fromhex()`、`insert()`、`pop()`、`remove()`、`reverse()`。

这些是 `bytes` 和 `bytearray` 的公开数据处理方法。它们操作的是字节，不等同于文本字符串方法。

### `memoryview`

`memoryview` 提供底层字节数据的视图，可避免复制数据。

- **常用方法：** `tobytes()`、`tolist()`、`release()`。
- **其他方法：** `cast()`、`hex()`、`toreadonly()`。
- **属性：** `format`、`itemsize`、`ndim`、`shape`、`strides`、`suboffsets`、`nbytes`、`readonly`、`obj`、`c_contiguous`、`f_contiguous`、`contiguous`。

## 九、真假值、可变性和类型转换

### 真假值

`False`、`None`、数值零，以及空字符串、空列表、空元组、空字典、空集合、`range(0)` 都是假值。空容器是假值，但不等于 `False`。可直接写 `if items:` 判断容器是否非空；用 `value is None` 判断空值。

### 可变性

- **可变：** `list`、`dict`、`set`、`bytearray`。
- **不可变：** 数值类型、`str`、`tuple`、`bytes`、`frozenset`、`range`。

浅拷贝只复制最外层容器；嵌套的可变对象仍可能与原对象共享。

### 常见类型转换

| 转换 | 示例 |
|---|---|
| 转整数 / 浮点 / 复数 | `int("12")`、`float("3.5")`、`complex(1, 2)` |
| 转字符串 / 布尔值 | `str(value)`、`bool(value)` |
| 转列表 / 元组 / 集合 | `list(iterable)`、`tuple(iterable)`、`set(iterable)` |
| 文本编码为字节 | `text.encode("utf-8")` |

浮点数转整数会向零截断。`eval()` 会执行字符串中的 Python 表达式或代码，不要对不可信输入使用；解析 JSON 应使用 `json.loads()`。

## 十、容器选择

| 需要 | 类型 |
|---|---|
| 有序、允许重复、需要增删改 | `list` |
| 有序、内容不需要修改 | `tuple` |
| 按键查找对应值 | `dict` |
| 去重或进行集合运算 | `set` |
| 表示固定范围的整数序列 | `range` |
| 保存文本 | `str` |
| 保存原始字节数据 | `bytes` / `bytearray` |

## 参考

- [Python 3.13 内置类型官方文档](https://docs.python.org/3.13/library/stdtypes.html)
