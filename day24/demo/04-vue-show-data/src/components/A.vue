<script setup>
let stuName = "赵四";
let age = 20;
let getName = ()=> stuName;
</script>

<template>
  <div>
    {{ stuName }}
    <p>年龄: {{ age }}</p>
    <p>姓名: {{ getName() }}</p>
    <h1>{{ age >= 18 ? "成年" : "未成年" }}</h1>
    <h2 v-text="stuName"></h2><!-- 对应我们原来的  innerText -->
    <h2 v-html="stuName"></h2><!-- 对应我们原来的 innerHTML -->
  </div>
</template>

<style scoped>

</style>