<script setup>
import {ref} from "vue";
import Son from "./B-Son.vue";

let name = ref("赵四");
let age = ref(18);

let changeData = ()=>{
  name.value = "张三";
  age.value = 20;
}

</script>

<template>
  <div>
    子组件中的内容：
    <Son v-bind:name="name" v-bind:age="age"/>
    <button @click="changeData">修改数据</button>
    父组件中的内容：
    <input type="text" v-model="name" />
    <input type="text" v-model="age" />
  </div>
</template>

<style scoped>

</style>