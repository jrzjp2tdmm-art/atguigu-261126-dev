<script setup>
import {useRoute } from "vue-router";
import {onMounted, ref} from "vue";

let route = useRoute();

let getName = ref(route.params.name);

</script>

<template>
  <div>
    List页面，路由传递过来的参数是：{{getName}}
  </div>
</template>

<style scoped>

</style>