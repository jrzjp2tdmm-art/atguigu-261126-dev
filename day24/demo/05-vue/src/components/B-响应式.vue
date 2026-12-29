<script setup>
import {ref , reactive} from "vue";

let count = ref(0); // ref可以包括基本以及引用数据类型 
let num = reactive(0); // 不推荐使用reactive包括基本数据类型

let changeCount=()=>{
  count.value++;
  console.log(count.value);
}


let changeNum=()=>{
    num++;
    console.log(num);
}


let obj1 = reactive({name : "赵四" , age : 18});

let changeObj1=()=>{
    obj1.name = "刘能";
    obj1.age = 20;
    console.log(obj1);
}



</script>

<template>
  <div>
    {{ count }}
   
    <button @click="changeCount">点击改变count</button>
    <hr />
     {{ num }}
    <button @click="changeNum">点击改变num</button>
    <hr />
    名字：{{ obj1.name }}  年龄：{{ obj1.age }}
    <button @click="changeObj1">点击改变obj1</button>
  </div>
</template>

<style scoped>

</style>