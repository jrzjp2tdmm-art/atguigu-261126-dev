<script setup>
</script>

<template>

<div>
    <router-link to="/">Home</router-link>
    <router-link to="/list">List</router-link>
    <router-link to="/add">Add</router-link>
    <router-link to="/update">Update</router-link>
    <router-link to="/showAll">Show All</router-link>
    <hr />
    <!-- router-view 用于展示内容的 -->
     <router-view></router-view>
<!--  只能展示对应名称的view内容
    <div style="width : 100% ; height : 10px ;background-color:lightgray;"></div>
    <router-view name="homeView"></router-view>

    <div style="width : 100% ; height : 10px ;background-color:lightgray;"></div>
    <router-view name="listView"></router-view> -->

    <!-- <div style="width : 100% ; height : 10px ;background-color:lightgray;"></div>
    <router-view name="addView"></router-view> -->

    <!-- <div style="width : 100% ; height : 10px ;background-color:lightgray;"></div>
    <router-view name="updateView"></router-view> -->
  </div>

</template>
