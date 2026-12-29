<script setup type="module">
import {defineEmits} from 'vue'

let emit = defineEmits(['sendName'])

let fun1 = ()=>{
    emit("sendName" , "赵四");
}

</script>

<template>
  <div>
    <button @click="fun1">点击向父组件传递数据</button>
  </div>
</template>

<style scoped>

</style>