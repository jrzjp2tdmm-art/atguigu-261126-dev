<script setup>
let name = "赵四";
let value = "刘能"
</script>

<template>
  <div>
    <!-- ctrl + D 复制当前行 -->
    <p>{{ name }}</p>
    <input type="text" value="abc">
    <input type="text" v-bind:value="name">
    <input type="text" :value="name">
    <input type="text" :value>
  </div>
</template>

<style scoped>

</style>