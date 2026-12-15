# 查询员工表数据
select * from employee;

# 内连接 表A  inner join 表B on 两表关联条件 
# 内连接 取交集 
# 将部门表和员工表联合查询

select * from employee inner join department on employee.depid = department.depid;
 

select empid,empname,empsex,employee.depid,depname from employee inner join department on employee.depid = department.depid;

select empid,empname,empsex,e.depid,depname from employee as e inner join department as d 
on e.depid = d.depid;

# 等值连接  取交集 

select * from employee,department where employee.depid = department.depid;

select empid,empname,employee.depid,depname from employee,department where employee.depid = department.depid;


# 左连接 
# 表A   left join 表B on 关联条件
# 展示左表所有行 取交集 右表未匹配的 以null填充  

select * from employee left join department on employee.depid = department.depid;
select * from department left join  employee on employee.depid = department.depid;


# 右连接
# 表A right join 表B  on 关联条件
# 展示右表所有行 取交集 左表未匹配的 以null填充

select * from employee right join department on employee.depid = department.depid;
select * from department right join  employee on employee.depid = department.depid;


# 自连接 
# 将一张表 当做两张表使用 关联查询 

select * from course;

select * from course as c1 , course as c2 where c1.cid = c2.profession;

select c1.profession,c2.cname from course as c1 , course as c2 where c1.cid = c2.profession;

# union 和 union all 

# union用于获取多个DQL语句的并集

# 查询员工表所有女员工的信息 
# 查询员工表 所有年龄小于30岁的人员信息

select * from employee where empsex = '女'
union
select * from employee where empage < 30;

# 对于union 和 union all 都要求 多个DQL语句查询的列数量必须是一致
# 否则报错 通常也是相同的列(即使不报错)  


select empname,empage from employee where empsex = '女'
union
select empname,empage from employee where empage < 30;


select empage,empaddress from employee where empsex = '女'
union
select empname,empage from employee where empage < 40;

# union 会去除重复记录

select empname,empage from employee where empsex = '女'
union
select empname,empage from employee where empage < 40;


# union all 不会去除重复的记录


select empname,empage from employee where empsex = '女'
union all
select empname,empage from employee where empage < 40;



