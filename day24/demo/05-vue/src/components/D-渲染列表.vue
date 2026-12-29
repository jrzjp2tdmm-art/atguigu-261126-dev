<script setup>
let arr1 = []

let arr2 = [
    {stuid : 1, name: "张三", age: 18},
    {stuid : 2, name: "李四", age: 19},
    {stuid : 3, name: "王五", age: 20},
    {stuid : 4, name: "赵六", age: 21},
    {stuid : 5, name: "赵四", age: 21}
]

</script>

<template>
  <div>

    <div v-if="arr1.length == 0">数组中没有数据</div>
    <div v-else>
        遍历数据
    </div>

    <table  cellpadding="20" cellspacing="0">
      <tr>
        <th>序号</th>
        <th>编号</th>
        <th>姓名</th>
        <th>年龄</th>
        <th colspan="2">操作</th>
      </tr>
      <tr v-for="(stu,index) in arr2" v-bind:key="stu.stuid">
        <td>{{ index }}</td>
        <td>{{ stu.stuid }}</td>
        <td>{{ stu.name }}</td>
        <td>{{ stu.age }}</td>
        <td><a href="#">编辑</a></td>
        <td><a href="#">删除</a></td>
      </tr>
    </table>
  </div>
</template>

<style scoped></style>
