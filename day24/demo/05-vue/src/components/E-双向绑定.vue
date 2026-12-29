<script setup>
import { ref } from "vue"   ;


let msg = ref("hello world");

let changeMsg = () => {
  msg.value = "数据已经改变";
};
</script>   

<template>
  <div>
    <h1>{{ msg }}</h1>
    单向绑定：<input type="text" v-bind:value="msg"/><br />
    双向绑定：<input type="text" v-model="msg"/><br />
    <button @click="changeMsg">改变数据</button>
  </div>
</template>

<style scoped></style>
