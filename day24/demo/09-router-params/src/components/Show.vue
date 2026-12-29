<script setup>
import {useRoute } from "vue-router";
import {ref} from "vue";

let route = useRoute();
let getName = ref(route.query.name);

</script>

<template>
  <div>
    Show页面，  路由传递过来的参数是：{{getName}}
  </div>
</template>

<style scoped>

</style>