# order by 升序排序 对于排序的列只能为数值列 



# 查询按照员工表信息 按照年龄升序排序
# asc 为默认效果 升序  如果需要降序desc
select * from employee order by empage;
select * from employee order by empage asc;


# 降序 order by 列名 desc 

# 查询按照员工表信息 按照年龄降序排序
select * from employee order by empage desc;


# 查询员工信息 按照薪资降序排序 

select * from employee order by empsalary desc;


