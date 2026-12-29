<script setup>
import { ref } from 'vue'
const abc = ref('Hello World!')
</script>

<template>
  <p class="greeting">{{ abc }}</p>
</template>

<style>
.greeting {
  color: red;
  font-weight: bold;
}
</style>