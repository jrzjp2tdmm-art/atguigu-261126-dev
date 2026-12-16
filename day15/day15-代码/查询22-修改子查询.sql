# 修改“employee”表中部门编号和
# “技术部”部门编号相同的员工薪资为原来薪资的1.5倍。

update employee set empsalary = empsalary * 1.5 where depid = 
(select depid from department where depname = '技术部');




# 修改“employee”表中empinfo为NULL的员工信息，
# 将他们的depid值修改为“技术部”的部门编号。

update employee set depid = (select depid from department where depname = '技术部')
where empinfo is null;



# 修改“employee”表中“赵四”的薪资值等于“于谦”的薪资值。
# 删除 修改 需要注意：外层sql和内层sql操作的是同一张表 必须使用临时表处理 否则报错 
# MySQL不允许对一张表在同一个SQL中 删除修改 以及 查询 

update employee set empsalary = (select e_salary from (select empsalary as e_salary from employee where empname = '于谦') as temp)
where empname = '赵四';



# 修改“employee”表“赵四”的薪资与他所在部门的平均薪资一样。


update employee set empsalary = (select avg_salary from (select avg(empsalary) as avg_salary from employee where depid = (select depid from employee where empname = '赵四'))as temp) where empname = '赵四';






