# 查询每个人的姓名，年龄，薪资，公司的平均薪资 

# 错误结果

select empname,empage,empsalary,avg(empsalary) from employee;


# 使用子查询实现 


select empname,empage,empsalary,(select avg(empsalary) from employee) from employee;


# 在“employee”表中查询每个人姓名，年龄，地址，薪资和公司平均薪资的差值。

select 
empname,
empage,
empaddress,
(select avg(empsalary) from employee) as '平均薪资',
empsalary - (select avg(empsalary) from employee) as '薪资差值'
from employee;

# 在“employee”表中查询每个人姓名，年龄，地址，薪资和公司平均薪资的差值。
# 并显示员工薪资和公司平均薪资相差15000元以上的记录。

select empname,empage,empaddress,
(select avg(empsalary) from employee) as '平均薪资',
empsalary - (select avg(empsalary) from employee) as '薪资差值'
from employee where abs(empsalary - (select avg(empsalary) from employee)) > 15000;


# 查询比全公司的平均薪资高的男员工的姓名和薪资
select empname,empsalary from employee
where empsalary > (select avg(empsalary) from employee) and empsex = '男';



# 查询和赵四  赵云  同一个部门的员工 展示姓名薪资 和地址  


select depid,empname,empsalary,empaddress from employee where depid in (select depid from employee where empname in ('赵四' , '赵云')) order by depid;


# 查询薪资比 赵四 赵云 郭德纲 三个人都高的员工信息 展示 员工姓名 薪资 和 地址  




select max(empsalary) from employee where empname in ('赵四' , '赵云' , '郭德纲');

select empname,empsalary,empaddress from employee where empsalary > 
(select max(empsalary) from employee where empname in ('赵四' , '赵云' , '郭德纲'));

select empname,empsalary,empaddress from employee where empsalary >
all(select empsalary from employee where empname in ('赵四' , '赵云' , '郭德纲'));


select empname,empsalary,empaddress from employee where empsalary >
any(select empsalary from employee where empname in ('赵四' , '赵云' , '郭德纲'));


# 查询年龄最大的人的姓名 和 年龄  地址 

# 错误结果

select empname,empage,empaddress,max(empage) from employee;


# 使用子查询
# 先通过子查询查询出来最大的年龄是多少岁

select empname,empage,empaddress from employee where empage = (select max(empage) from employee);


# 查询薪资最低的人员信息 

select * from employee where empsalary = (select min(empsalary) from employee);

select * from employee where empsalary = (select min(empsalary) from employee) order by empid  limit 1;


# 查询员工表和部门表 按照部门统计平均薪资
# 显示部门的平均薪资比全公司的平均薪资高的  部门编号 部门名称 和 部门的平均薪资 公司的平均薪资
# 并且按照部门的平均薪资升序排列   

select employee.depid,depname,avg(empsalary) as '部门平均薪资',
(select avg(empsalary) from employee) as '公司平均薪资' from employee,department
where employee.depid = department.depid
group by employee.depid 
having avg(empsalary) > (select avg(empsalary) from employee)
order by avg(empsalary) desc;