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
| 集合 | `set`、`frozenset` | 无重复的可哈希元素；`set` 可变，`frozenset` 不可变 |
| 映射 | `dict` | 键值对；键唯一且必须可哈希 |
| 空值 | `NoneType` | `None` 表示无值或尚无结果 |
| 特殊值 | `Ellipsis`、`NotImplemented` | 分别写作 `...` 和 `NotImplemented`，用于特殊场景 |

Python 还包含迭代器、生成器、函数、方法、类、模块、异常、切片对象等运行时对象类型。可用 `type(value)` 查看具体类型，用 `isinstance(value, Type)` 判断类型或其子类。`==` 比较值，`is` 判断是否为同一个对象。

## 二、数值类型

### `int`

整数精度不受固定机器位数限制。常见运算：`+`、`-`、`*`、`/`、`//`、`%`、`**`；整数还支持位运算 `&`、`|`、`^`、`~`、`<<`、`>>`。

| 方法 | 用途 |
|---|---|
| `bit_length()` | 返回绝对值的二进制位数，不包含符号位和前导零 |
| `bit_count()` | 统计绝对值二进制表示中 `1` 的数量（Python 3.10+） |
| `as_integer_ratio()` | 返回表示该整数的分子、分母 |
| `is_integer()` | 恒返回 `True`（Python 3.12+） |
| `to_bytes()` / `int.from_bytes()` | 整数与字节序列之间转换；`from_bytes()` 是类方法 |

### `float`

浮点数通常是近似表示，例如 `0.1 + 0.2` 可能得到 `0.30000000000000004`。

| 方法 | 用途 |
|---|---|
| `is_integer()` | 判断浮点数是否为整数值；无穷大和 `NaN` 返回 `False` |
| `as_integer_ratio()` | 返回与该有限浮点值完全相等的分子、分母；无穷大和 `NaN` 不支持 |
| `hex()` / `float.fromhex()` | 浮点数与十六进制字符串之间转换；`fromhex()` 是类方法 |

### `complex` 和 `bool`

| 类型 | 特点 | 常用属性 / 方法 | 注意 |
|---|---|---|---|
| `complex` | 复数用 `j` 表示虚部，如 `1 + 2j` | `.real`、`.imag`、`conjugate()` | 实部和虚部都是浮点数 |
| `bool` | 只有 `True`、`False`，是 `int` 的子类 | 没有新增的布尔专属方法 | 条件判断优先使用 `and`、`or`、`not`；`~True` / `~False` 自 Python 3.12 起弃用，Python 3.16 起将报错 |

### 常见运算结果类型（`int` / `float`）

| 运算 | 结果类型 | 示例或边界 |
|---|---|---|
| `int` 与 `int` 的 `+`、`-`、`*`、`//`、`%` | `int` | `7 // 2` 得到 `3` |
| `/` | `float` | `4 / 2` 得到 `2.0` |
| `+`、`-`、`*`、`//`、`%` 中有 `float` 参与 | `float` | `2 + 3.0` 得到 `5.0`；`10.0 // 3` 得到 `3.0` |
| `int ** int`，指数非负 | `int` | `2 ** 3` 得到 `8` |
| `int ** int`，指数为负 | `float` | 非零底数如 `2 ** -1` 得到 `0.5`；`0 ** -1` 抛出 `ZeroDivisionError` |
| 幂运算有 `float` 参与 | 通常为 `float` | 负底数配非整数指数时可能得到 `complex`，如 `(-9) ** 0.5` |

以上假设运算正常完成，并仅讨论 `int` 和 `float`。整数除以零会抛出 `ZeroDivisionError`；复数运算另有规则。

### 常用数值函数

| 函数 | 用途 |
|---|---|
| `abs(x)` | 取绝对值 |
| `round(number[, ndigits])` | 按指定精度舍入；中间值取偶数，如 `round(2.5) == 2`、`round(3.5) == 4` |
| `pow(x, y)` / `divmod(x, y)` | 求幂 / 同时得到商和余数 |
| `min()` / `max()` / `sum()` | 求最小值 / 最大值 / 求和 |

需要精确十进制计算时，可使用 `decimal.Decimal`，并从字符串创建（如 `Decimal("0.1")`）；需要精确分数时可使用 `fractions.Fraction`。

## 三、字符串 `str`

字符串不可变，支持下标、切片、拼接 `+`、重复 `*`、成员判断 `in`。切片 `s[start:stop:step]` 包含起点、不包含终点。字符串方法返回新结果，不会原地修改字符串。

### 常用方法

| 方法 | 用途 |
|---|---|
| `lower()` / `upper()` | 转小写 / 大写 |
| `strip()` / `lstrip()` / `rstrip()` | 去除两端 / 左侧 / 右侧空白；传入 `chars` 时，删除的是这些字符的任意组合，不是一个完整前缀或后缀 |
| `split()` | 按分隔符切分为列表 |
| `sep.join(iterable)` | 用分隔符连接字符串序列 |
| `replace(old, new[, count])` | 替换子串 |
| `find(sub)` / `index(sub)` | 查找子串；未找到时分别返回 `-1` / 抛出 `ValueError` |
| `count(sub)` | 统计子串出现次数 |
| `startswith()` / `endswith()` | 判断前缀 / 后缀 |
| `removeprefix()` / `removesuffix()` | 删除匹配的前缀 / 后缀（Python 3.9+） |
| `capitalize()` / `title()` | `capitalize()` 将首字符转为标题形式并把其余字符转小写；`title()` 将各词首字符转为大写形式、其余字符转小写 |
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

列表有序、可变、允许重复，支持下标、切片和切片赋值。`a[:]` 或 `a.copy()` 创建浅拷贝；嵌套对象不会递归复制。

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
| `clear()` | 清空列表 |
| `copy()` | 创建浅拷贝 |
| `reverse()` | 原地反转元素顺序 |

`sort()` 原地排序，元素之间必须可比较；排序、反转和其他不取出元素的修改方法返回 `None`，`pop()` 则会返回被删除的元素。`sorted(a)` 是内置函数，会返回新列表，不改变 `a`。`len()`、`min()`、`max()`、`sum()`、`enumerate()` 也是内置函数，不是列表方法。

## 五、元组 `tuple`

元组有序、允许重复、不可改变元素绑定。单元素元组要写成 `(value,)`。元组中的列表等可变对象，其内部内容仍可修改。

| 方法 | 用途 |
|---|---|
| `count(x)` | 统计元素出现次数 |
| `index(x)` | 返回首次出现的下标；找不到会抛出 `ValueError` |

`count()` 和 `index()` 是元组的公开数据方法。元组不支持原地增删改；若需要改变内容，应创建新元组或改用列表。

## 六、字典 `dict`

字典保存键值对，键唯一且必须可哈希。`d[key]` 读取不存在的键会抛出 `KeyError`；`key in d` 检查的是键。

### 常用方法

| 方法 | 用途 |
|---|---|
| `get(key[, default])` | 读取键；键不存在时返回默认值（默认 `None`），不抛 `KeyError`；值本身为 `None` 时需用其他方式区分 |
| `keys()` / `values()` / `items()` | 返回动态视图；字典变化会反映到视图中 |
| `update(other)` | 批量添加或更新键值对 |
| `pop(key[, default])` | 删除指定键并返回值；缺键且未给默认值时抛 `KeyError` |
| `setdefault(key[, default])` | 键存在时返回其值；不存在时插入默认值并返回 |
| `clear()` / `copy()` | 清空字典 / 创建浅拷贝 |
| `popitem()` | 删除并返回最后插入的键值对；字典为空时抛 `KeyError` |
| `dict.fromkeys(iterable[, value])` | 类方法；用可迭代对象中的元素创建新字典，值默认为 `None` |

`fromkeys()` 对所有键使用同一个 `value` 对象；若值是可变对象（如列表），修改其中一个值会影响所有键。需要独立值时用字典推导式。常用遍历方式：`for key, value in d.items(): ...`。`len(d)` 是内置函数。

## 七、集合 `set` 和 `frozenset`

集合无重复元素，不支持下标。`set()` 创建空集合；`{}` 创建的是空字典。

### 常用方法

| 方法 | `set` | `frozenset` | 用途 |
|---|:---:|:---:|---|
| `add()` / `update()` | ✓ | — | 添加一个 / 多个元素 |
| `remove()` / `discard()` | ✓ | — | 删除元素；不存在时前者报 `KeyError`，后者忽略 |
| `pop()` / `clear()` | ✓ | — | 移除并返回任意元素 / 清空集合 |
| `copy()` | ✓ | ✓ | 创建浅拷贝（`frozenset` 不可变） |
| `union()` / `intersection()` | ✓ | ✓ | 并集 / 交集 |
| `difference()` / `symmetric_difference()` | ✓ | ✓ | 差集 / 对称差集 |
| `isdisjoint()` | ✓ | ✓ | 判断是否没有共同元素 |
| `issubset()` / `issuperset()` | ✓ | ✓ | 判断子集 / 超集关系 |
| `difference_update()` / `intersection_update()` | ✓ | — | 原地更新为差集 / 交集 |
| `symmetric_difference_update()` | ✓ | — | 原地更新为对称差集 |

集合无重复元素，不记录元素位置或插入顺序，因此不能按下标访问。集合方法（如 `intersection()`）可接受可迭代对象；对应运算符（如 `&`）要求两侧是集合类型。集合的 `pop()` 返回任意元素，不保证是最后添加的元素。常见运算符：并集 `|`、交集 `&`、差集 `-`、对称差集 `^`。

## 八、范围和二进制序列

### `range`

| 项目 | 内容 |
|---|---|
| 创建 | `range(stop)` 或 `range(start, stop[, step])` |
| 特点 | 表示整数序列，不包含 `stop`；常用于循环，按需生成数值，不预先创建完整列表 |
| 属性 | `start`、`stop`、`step` |
| 方法 | `count()`、`index()`；这是 `range` 的公开数据方法 |

### `bytes` 和 `bytearray`

| 类型 | 特点 | 常见用途 |
|---|---|---|
| `bytes` | 不可变字节序列 | 保存不应原地修改的二进制数据 |
| `bytearray` | 可变字节序列 | 需要原地修改的二进制数据 |

文本可用 `text.encode("utf-8")` 编码为字节；字节可用 `data.decode("utf-8")` 解码为文本。常用方法包括 `decode()`、`find()`、`count()`、`startswith()`、`endswith()`、`split()`、`join()`、`hex()`。

**其他公开方法：**

- `bytes` 与 `bytearray` 共有：`capitalize()`、`center()`、`expandtabs()`、`index()`、`isalnum()`、`isalpha()`、`isascii()`、`isdigit()`、`islower()`、`isspace()`、`istitle()`、`isupper()`、`ljust()`、`lower()`、`lstrip()`、`maketrans()`、`partition()`、`removeprefix()`、`removesuffix()`、`replace()`、`rfind()`、`rindex()`、`rjust()`、`rpartition()`、`rsplit()`、`rstrip()`、`splitlines()`、`strip()`、`swapcase()`、`title()`、`translate()`、`upper()`。
- `bytes` 另有类方法 `bytes.fromhex()`。
- `bytearray` 另有 `append()`、`clear()`、`copy()`、`extend()`、类方法 `bytearray.fromhex()`、`insert()`、`pop()`、`remove()`、`reverse()`。

这些是 `bytes` 和 `bytearray` 的常见公开数据处理方法。它们操作的是字节，不等同于文本字符串方法。

### `memoryview`

| 项目 | 内容 |
|---|---|
| 用途 | 访问支持缓冲区协议对象的底层数据，避免复制整块数据 |
| 常用方法 | `tobytes()`、`tolist()`、`release()`、`cast()`、`hex()`、`toreadonly()` |
| 常见属性 | `format`、`itemsize`、`ndim`、`shape`、`strides`、`suboffsets`、`nbytes`、`readonly`、`obj`、`c_contiguous`、`f_contiguous`、`contiguous` |

## 九、真假值、可变性和类型转换

### 真假值和可变性

| 项目 | 内容 |
|---|---|
| 假值 | `False`、`None`、数值零（`0`、`0.0`、`0j`），以及空字符串、列表、元组、字典、集合、`frozenset`、字节序列、`memoryview` 和 `range` |
| 判断容器是否非空 | `if items:`；空容器是假值，但不等于 `False` |
| 判断空值 | 用 `value is None`；若要区分键缺失和键值为 `None`，用 `key in d` |
| 可变类型 | `list`、`dict`、`set`、`bytearray` |
| 不可变类型 | 数值类型、`str`、`tuple`、`bytes`、`frozenset`、`range` |

浅拷贝只复制最外层容器；嵌套的可变对象仍可能与原对象共享。

### 常见类型转换

| 转换 | 示例 | 注意 |
|---|---|---|
| 转整数 / 浮点 / 复数 | `int("12")`、`float("3.5")`、`complex(1, 2)` | 不符合格式的字符串会抛出 `ValueError` |
| 转字符串 / 布尔值 | `str(value)`、`bool(value)` | `bool()` 按真假值规则判断，不是检查对象是否等于 `True` |
| 转列表 / 元组 / 集合 | `list(iterable)`、`tuple(iterable)`、`set(iterable)` | `set()` 要求元素可哈希，并会去重 |
| 文本编码为字节 | `text.encode("utf-8")` | 字节解码用 `data.decode("utf-8")` |

浮点数转整数会向零截断。`eval()` 会执行字符串中的 Python 表达式或代码，不要对不可信输入使用；解析 JSON 应使用 `json.loads()`。

## 十、常见类型对照与选择

| 类型 | 有序 / 可按位置访问 | 可变 | 是否允许重复 | 主要用途 |
|---|---|---|---|---|
| `list` | 有序 / 可 | 是 | 是 | 需要按位置访问、增删改的一组数据 |
| `tuple` | 有序 / 可 | 否（元素绑定不可改） | 是 | 固定结构的数据；可哈希时可作字典键或集合元素 |
| `set` | 不记录位置 / 不可 | 是 | 否 | 去重、成员判断、集合运算 |
| `frozenset` | 不记录位置 / 不可 | 否 | 否 | 需要不可变集合，或作为字典键 / 集合元素 |
| `dict` | 保持插入顺序 / 按键访问 | 是 | 键唯一 | 按键查找和关联键值对 |
| `range` | 有序 / 可按位置访问 | 否 | 数值序列 | 表示整数范围，常用于循环 |
| `str` | 有序 / 可按位置访问 | 否 | 可有重复字符 | 保存文本 |
| `bytes` / `bytearray` | 有序 / 可按位置访问 | 前者否、后者是 | 可有重复字节 | 保存二进制数据 |

## 十一、常用容器方法速查

下面按“哪个容器支持这个方法”查找。此表汇总常用方法；每种类型的具体用法和边界条件见前文。方法名称相同，不代表行为完全相同。

| 方法 | `list` 列表 | `tuple` 元组 | `set` 集合 | `dict` 字典 |
|---|:---:|:---:|:---:|:---:|
| `append()` | ✓ | — | — | — |
| `extend()` | ✓ | — | — | — |
| `insert()` | ✓ | — | — | — |
| `add()` | — | — | ✓ | — |
| `get()` | — | — | — | ✓ |
| `keys()` / `values()` / `items()` | — | — | — | ✓ |
| `index()` / `count()` | ✓ | ✓ | — | — |
| `remove()` | ✓ | — | ✓ | — |
| `discard()` | — | — | ✓ | — |
| `pop()` | ✓ | — | ✓ | ✓ |
| `update()` | — | — | ✓ | ✓ |
| `clear()` / `copy()` | ✓ | — | ✓ | ✓ |
| `sort()` / `reverse()` | ✓ | — | — | — |
| `difference()` / `intersection()` / `union()` | — | — | ✓ | — |
| `symmetric_difference()` | — | — | ✓ | — |
| `issubset()` / `issuperset()` / `isdisjoint()` | — | — | ✓ | — |
| `setdefault()` / `popitem()` | — | — | — | ✓ |
| `fromkeys()` | — | — | — | ✓（`dict` 类方法） |

### 容易混淆的方法

- **`pop()`：** 列表按下标删除并返回元素，省略下标时取末尾；集合删除并返回一个任意元素；字典按键删除并返回对应值。三者参数含义不同。
- **`remove()`：** 列表按值删除第一个匹配项，找不到会抛出 `ValueError`；集合按元素删除，元素不存在会抛出 `KeyError`。集合的 `discard()` 在元素不存在时也不会报错。
- **`update()`：** 集合用它批量加入元素；字典用它批量添加或覆盖键值对。
- **`clear()` / `copy()`：** 列表、集合和字典都有这两个方法；元组没有修改类方法，也没有 `copy()` 方法。
- **`get()`：** 只有字典提供 `get(key, default)`，用于读取可能不存在的键。缺少键时返回默认值（默认是 `None`），不会像 `d[key]` 那样抛出 `KeyError`。
- **`fromkeys()`：** 写作 `dict.fromkeys(iterable, value)`，用于创建新字典；它是字典类方法。

**快速记忆：** 列表和元组按位置；集合管成员、去重和集合运算；字典按键关联和查找值。字典没有通用的 `set()` 方法，新增或修改键值使用 `d[key] = value`。

## 参考

- [Python 3.13 内置类型官方文档](https://docs.python.org/3.13/library/stdtypes.html)
