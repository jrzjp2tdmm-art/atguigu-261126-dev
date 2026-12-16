# exists 关键字 表示判断子查询是否有结果 如果有则执行外层的查询 如果没有结果 则不执行外层的查询 
# 这里为内层子查询和外层查询没有关联的情况
# 查询“employee”表中是否存在员工信息为NULL的员工，
# 如果存在，查询“department”表的部门编号、部门名称。

select depid,depname from department where exists(select * from employee where empinfo is null);
select depid,depname from department where exists(select now());


# 查询“employee”表中是否存在员工年龄大于60的员工，
# 如果存在，查询“department”表的部门编号、部门名称。

select depid ,depname from department where exists (select * from employee where empage > 60);


# 查询“employee”表中是否存在员工信息为NULL的员工，
# 如果不存在，查询“department”表的部门编号、部门名称。

select depid,depname from department where not exists(select * from employee where empinfo is null);

# 查询“employee”表中是否存在员工年龄大于60的员工，
# 如果不存在，查询“department”表的部门编号、部门名称。

select depid ,depname from department where not exists (select * from employee where empage > 60);



#如果EXISTS关键字后面的参数是一个关联子查询，
#即子查询的WHERE条件中包含与外层查询表的关联条件，
#那么此时将对外层查询表做循环，即在筛选外层查询表的每一条记录时，
#都看这条记录是否满足子查询的条件，如果满足就保留，否则就丢弃这行记录。


# 查询员工表中是否存在年龄大于30的员工 如果存在 则查询这些人的对应的部门编号和部门名称 


select d.depid,d.depname from department as d where 
exists(select 1 from employee as e where d.depid = e.depid and e.empage > 30);


select * from employee where empage > 50;
select 1 from employee where empage > 50;
select empname from employee where empage > 50;



# 查询每个部门的员工总薪资  返回部门名称和对应的总薪资

select depname,sum(empsalary) from employee,department
where employee.depid = department.depid group by employee.depid;

# 将子查询作为一张临时表使用  与外层查询进行关联  


# 第一步 先将每个部门的总薪资查出来 


select depname , temp.avg_salary from department , 
(select depid,sum(empsalary) as avg_salary from employee group by depid) as temp
where department.depid = temp.depid ;










