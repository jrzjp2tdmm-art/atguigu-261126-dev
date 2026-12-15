# having 用于分组之后对数据进行筛选过滤 
# having本质和where作用相同 只不过用于在不同的位置
# 总结：分组之后还需要过滤 只能用having 不能用where 


# 查询员工表年龄大于30的员工信息

select * from employee where empage > 30;
select * from employee having empage > 30;


# 查询每一个部门的员工平均薪资，显示部门编号，部门的名称，该部门的平均薪资
# 要求，如果没有员工的部门，平均薪资不显示null，显示0
# 最后只显示平均薪资高于20000的部门信息

select department.depid,depname,ifnull(avg(empsalary),0) from department left join employee
on department.depid = employee.depid group by department.depid
having avg(empsalary) > 20000;

# 查询每一个部门员工的人数
# 查询每一个部门的男和女员工的人数
# 查询员工表男女员工的总年龄 


# 查询每一个部门平均薪资超过7000的男和女员工的人数，
# 显示部门编号，部门的名称，性别，人数，平均薪资
# 只显示人数大于1人的信息

select department.depid,depname,empsex,count(1) ,avg(empsalary) from 
department , employee where department.depid = employee.depid 
group by department.depid,empsex having count(1) > 1 ;
