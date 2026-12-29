<script setup>
import {useRouter} from "vue-router";

let router = useRouter();

let showList = () => {
    router.push("/list");
}
</script>

<template>
<div> 
<router-link to="/">home页面</router-link>
<router-link to="/list">list页面</router-link>
<button @click="showList">跳转到list页面</button>

<hr />

<router-view></router-view>
  

</div>


</template>
