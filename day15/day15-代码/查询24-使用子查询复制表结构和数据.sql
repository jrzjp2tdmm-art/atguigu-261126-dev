# 复制表结构
create table dep like department;

create table emp like employee;

# 使用子查询快速添加数据
insert into dep (select * from department);

insert into emp(select * from employee where empid > 5);

# 同时复制表结构和数据

create table new_emp as (select * from employee);





