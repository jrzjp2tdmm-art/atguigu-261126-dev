# 查询员工表 每个人的姓名，薪资，公司的平均薪资

select empname,empsalary , (select avg(empsalary) from employee) from employee;

# 查询员工表 每个人的姓名，薪资，每个部门的平均薪资

select empname,empsalary , (select avg(empsalary) from employee group by depid) from employee;


select depid,empname,empsalary,avg(empsalary) over(partition by depid) as '部门平均薪资' from employee;


# 查询员工表 每个人的姓名 薪资 
# 分别以部门为单位根据薪资进行排序 分别使用三种函数排序 


select depid,empname,empsalary,
row_number() over(partition by depid order by empsalary) as 'row_number',
rank() over(partition by depid order by empsalary) as 'rank',
dense_rank() over(partition by depid order by empsalary) as 'dense_rank'
from employee;


# 使用window关键字优化SQL 
select depid,empname,empsalary,
row_number() over w as 'row_number',
rank() over w as 'rank',
dense_rank() over w  as 'dense_rank'
from employee window w as (partition by depid order by empsalary);









