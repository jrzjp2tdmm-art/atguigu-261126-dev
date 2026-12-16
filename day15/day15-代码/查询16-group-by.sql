# SELECT 常量;

select 1;
select 'abc';

# SELECT 表达式;

select 1 + 2;

# SELECT 函数;

select now();

# SELECT * 
# SELECT 字段列表
# SELECT DISTINCT 字段列表 去重复

# 查询员工表中的人都是什么年龄的
select distinct empage from employee;

# 查询员工表中的员工都是什么性别的

select distinct empsex from employee;

# 查询员工表的员工都是哪些部门的  
select distinct depid from employee;

# 对员工表姓名以及年龄去重 只有姓名和年龄都相同才认为是重复的 
select distinct empname,empage from employee;



# group by 分组 通常(99%~100%)结合聚合函数使用
# avg() sum() count() max() min()


# 统计员工表的平均薪资

select round(avg(empsalary),2) from employee;

# 统计员工表每个部门的平均薪资 

select depid,avg(empsalary) from employee  group by depid; 

# 分组以后通常要进行一些聚合性的操作 所以 不会查看某一条记录的信息了
# 统计员工表每个部门的平均薪资 展示部门编号 部门名称以及平均薪资

select employee.depid,depname,round(avg(empsalary)) from employee,department
where employee.depid = department.depid group by employee.depid;

# 查询每一个部门的平均薪资，显示部门编号，部门的名称，该部门的平均薪资
# 要求，如果没有员工的部门，平均薪资不显示null，显示0

select department.depid,depname,ifnull(avg(empsalary),'没有员工不进行统计') from employee right join department
on employee.depid = department.depid group by employee.depid;


# 按照性别分组 统计男员工 以及 女员工的 平均薪资 

select empsex,round(avg(empsalary)) from employee group by empsex;



# 按照性别分组 统计男员工 以及 女员工的 平均年龄  

select empsex,round(avg(empage)) from employee group by empsex;

#是否可以按照多个字段分组统计
#按照不同的部门，分别统计男和女的员工人数


select depid,empsex , count(1) from employee group by depid,empsex order by depid;





















