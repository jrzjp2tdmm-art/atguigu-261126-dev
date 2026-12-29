<script setup>
import { defineProps } from 'vue'

defineProps({
  name: String,
  age : Number
})

</script>

<template>
  <div>
    <p>姓名：{{name}}</p>
    <p>年龄：{{age}}</p>
  </div>
</template>

<style scoped>

</style>