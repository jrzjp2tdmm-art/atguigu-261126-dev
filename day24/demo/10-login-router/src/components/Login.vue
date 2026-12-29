<script setup>
import {ref} from 'vue'
import {useRouter} from 'vue-router'

let username = ref('')
let password = ref('')

// 创建router对象 用于跳转页面  
let router = useRouter(); 

let login = ()=>{
    if (username.value == "admin" && password.value == "1234"){
       router.push({path : "/home" , query:{account : username.value}});
       sessionStorage.setItem("userName" ,username.value);
    }else{
        alert("用户名或者密码错误")
    }
}


</script>

<template>
  <div>
    账号：<input type="text" v-model="username"><br/>
    密码：<input type="password" v-model="password"><br />
    <button @click="login">登录</button>
  </div>
</template>

<style scoped>

</style>