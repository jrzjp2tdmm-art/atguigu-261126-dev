# limit 用于分页操作
# 为什么要分页？数据太多一次性全部展示不合适


# limit n 展示前n条数据

select * from employee limit 3;

# 查询员工表薪资最高的前三位员工的信息
select * from employee order by empsalary desc limit 3;


# limit n,m 从n+1条数据开始展示 展示m条
# limit (page_no - 1) * page_size , page_size
select * from employee limit 0,3;
select * from employee limit 3,3;
select * from employee limit 6,3;
select * from employee limit 9,3;

select * from employee limit 12,3;






