<script setup>
import { useRoute   } from 'vue-router';

let route = useRoute(); // 用于接收用户传入的参数

let getUserName = route.query.account;

</script>

<template>
  <div>
    <h1>主页，欢迎你{{ getUserName }}</h1>
  </div>
</template>

<style scoped>

</style>