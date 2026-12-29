<script setup>
import {ref , onMounted , onBeforeUpdate , onUpdated} from "vue";

let msg = ref("hello world");

onMounted(()=>{
  console.log("组件挂载完成");
})

onBeforeUpdate(()=>{
  console.log("组件更新前");
  console.log(document.getElementById("s1").innerText);
})

onUpdated(()=>{
  console.log("组件更新后");
  console.log(msg.value);
})

</script>

<template>
  <div>
    <span id="s1" v-text="msg"></span>
    <input type="text" v-model="msg">
  </div>
</template>

<style scoped>

</style>