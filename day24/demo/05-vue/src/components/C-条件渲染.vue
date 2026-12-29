<script setup>
import {h, ref} from "vue";
let age = ref(17);  
</script>

<template>
  <div>
    年龄：{{ age }}
    <hr />
    <p v-if="age > 50 ">老年人</p>
    <p v-else-if="age > 40">中年人</p>
    <p v-else-if="age > 30">青年人</p>
    <p v-else-if="age >= 18">成年人</p>
    <p v-else>未成年</p>

    <hr />

    <p v-show="age > 50">老年人</p>
    <p v-show="age > 40">中年人</p>
    <p v-show="age > 30">青年人</p>
    <p v-show="age >= 18">成年人</p>
    <p v-show="age < 18">未成年</p>




  </div>
</template>

<style scoped>

</style>