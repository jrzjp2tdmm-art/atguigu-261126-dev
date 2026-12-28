# JSON 

## 1. 什么是 JSON
JSON：**JavaScript Object Notation**，JS 对象表示法。
是一种**轻量级、文本格式**，用来数据传输（前后端交互最常用）。

> ✅ JSON 不是 JS 对象！
> JSON 是**字符串**，是独立的数据格式，很多语言都能解析（Python/Java/Go等）。

## 2. JSON 语法规则（
1. 顶层只能是 **对象 `{}`** 或者 **数组 `[]`**
2. 键名（key）**必须使用双引号 `"`**，不能单引号、不能不加引号
3. 值支持的类型只有 6 种：
   - 字符串：`"hello"`（必须双引号）
   - 数字：`10`、`3.14`
   - 布尔：`true` / `false`（小写）
   - null：`null`（小写，不是 NULL、undefined）
   - 对象：`{...}`
   - 数组：`[...]`
4. ❌ JSON 不支持：
   - 函数 function
   - undefined
   - 注释 `//` 、`/* */`
   - 单引号字符串
   - 末尾多余逗号

✅ 合法 JSON 示例
```json
{
  "name": "张三",
  "age": 18,
  "isStudent": true,
  "hobby": ["打球", "看书"],
  "address": {
      "province" : "广东省",
    "city": "深圳",
      "zipCode" : "562312",
      ""
  },
  "remark": null
}
```

❌ 错误写法举例

```
{
  name: "张三",
  'age': 18,
  "say": function(){},
  "a": undefined,
  "list": [1,2,3,]
}
```

错误点说明：

1. `name: "张三"` → key没有双引号（非法）
2. `'age': 18` → key使用单引号（非法）
3. `"say": function(){}` → JSON不支持函数（非法）
4. `"a": undefined` → JSON不支持undefined（非法）
5. `"list": [1,2,3,]` → 数组末尾多余逗号（非法）

## 3. JSON 和 JS 对象的区别

| 对比项 | JSON                      | JS 对象                        |
| ------ | ------------------------- | ------------------------------ |
| 本质   | 字符串                    | 引用类型对象                   |
| key    | 必须双引号                | 单引号、双引号、不加引号都可以 |
| 值     | 不能函数、undefined、注释 | 可以函数、undefined、正则等    |
| 跨语言 | 所有语言通用              | 只有JS识别                     |

JS 对象字面量：

```
const obj = {
  name: "张三",
  age: 18
}
```

JSON字符串：

```
const jsonStr = '{"name":"张三","age":18}'
```

## 4. JS 中两个核心API

### JSON.stringify() 👉 JS对象 → JSON字符串（序列化）

```
const obj = { name:"张三", age:18 }
const str = JSON.stringify(obj)
console.log(str)
// 输出：{"name":"张三","age":18}
```

> 用途：传给后端、存 localStorage

### JSON.parse() 👉 JSON字符串 → JS对象（反序列化）

```
const str = '{"name":"张三","age":18}'
const obj = JSON.parse(str)
console.log(obj.name) // 张三
```

> 用途：拿到后端返回的字符串，转成对象方便取值

⚠️ 注意：`JSON.parse` 传入的字符串**必须严格符合JSON规范**，格式错直接抛异常。

## 5. 练习

```
<script>
// 1. JS对象
const user = {
  username: "lisi",
  password: "123456",
  sex: "男"
}
// 对象转JSON字符串
const json = JSON.stringify(user)
console.log('json字符串：', json)

// JSON字符串转回对象
const userObj = JSON.parse(json)
console.log('转回对象：', userObj)
console.log(userObj.username)
</script>
```

