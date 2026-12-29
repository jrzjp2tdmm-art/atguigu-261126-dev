<script setup>
let f1 = () => console.log("单击事件");

let f2 = () => console.log("双击事件");

let f3 = () => console.log("获取焦点事件");

let f4 = () => console.log("失去焦点事件");

let f5 = () => console.log("改变事件");
</script>

<template>
  <div>
    <button   @click.once="f1">只能点击一次的按钮</button>
    <button @click="f1">单击事件</button>
    <button @dblclick="f2">双击事件</button>
    <input type="text" @focus="f3" />
    <input type="text" @blur="f4" />
    <input type="text" @change="f5" />
    <select @change="f5">
      <option value="1">选项1</option>
      <option value="2">选项2</option>
      <option value="3">选项3</option>
    </select>
    <a href="https://www.baidu.com" @click.prevent>百度</a>
  </div>
</template>

<style scoped></style>
