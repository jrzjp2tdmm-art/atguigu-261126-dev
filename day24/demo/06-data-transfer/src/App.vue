<script setup>
import Son from "./components/C-Son.vue";

let getName =(name) =>{
  console.log("子组件传递过来的数据：", name);
}

</script>

<template>

  <Son @sendName="getName"></Son>

</template>
