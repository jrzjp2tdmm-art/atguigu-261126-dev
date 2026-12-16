# 查询员工表和部门表 按照部门统计平均薪资
# 显示部门的平均薪资比全公司的平均薪资高的  部门编号 部门名称 和 部门的平均薪资 公司的平均薪资
# 并且按照部门的平均薪资升序排列   

select employee.depid,depname,avg(empsalary) as '部门平均薪资',
(select avg(empsalary) from employee) as '公司平均薪资' from employee,department
where employee.depid = department.depid
group by employee.depid 
having avg(empsalary) > (select avg(empsalary) from employee)
order by avg(empsalary) desc;


# 在“employee”表中查询每个人姓名，年龄，地址，薪资和公司平均薪资的差值。
# 并显示员工薪资和公司平均薪资相差15000元以上的记录。

select empname,empage,empaddress,
(select avg(empsalary) from employee) as '平均薪资',
empsalary - (select avg(empsalary) from employee) as '薪资差值'
from employee where abs(empsalary - (select avg(empsalary) from employee)) > 15000;


with temp as (select avg(empsalary) as avg_salary from employee)
select empname,empage,empaddress, t.avg_salary,empsalary - t.avg_salary
from employee,temp as t where abs(empsalary - t.avg_salary) > 15000;


# 统计每个部门的人数 展示部门编号 名称 和 部门人数  

with temp as (
	select depid,count(1) as emp_count from employee group by depid
)
select d.depid,d.depname,t.emp_count from department as d inner join temp as t on d.depid = t.depid;














