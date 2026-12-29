<script setup>
import {useRouter} from "vue-router";
let router = useRouter();
/* 
  回顾使用push函数进行跳转 参数的组合方式
  1.直接写路径 push("/list")
  2.传键值对参数  push({path:"/list",query:{name:"张三"}})
  3.传name参数 push({name:"list",params:{name:"张三"}})
*/
let gotoList=()=>{
  router.push({name : "list" , params : {name:"刘能"}});
}

let gotoShow=()=>{
  router.push({path : "/show" , query : {name:"赵四"}});
}


</script>

<template>
<div>
  <button @click="gotoList">跳转到list页面</button>
  <button @click="gotoShow">跳转到show页面</button>

  <router-view name="list"></router-view>
  <router-view name="show"></router-view>
</div>


</template>
