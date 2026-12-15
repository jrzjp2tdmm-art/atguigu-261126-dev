# 添加
# 主键：primary key 唯一并且非空 
# auto_increment 自增属性 这一列不填写 将自动增长1 
# comment 注释
create table city(
	cid int primary key auto_increment comment '城市编号',
	cname varchar(20) not null 
);


# 方式1
insert into city(cname,cid) values('深圳',1);

# 方式2
insert into city values(2,'东莞');

# 方式3 主键列具备自动增长属性 所以主键列可以不填写 这种方式必须把非主键列列名全部书写  
insert into city(cname) values('惠州');

# 方式4 一条SQL添加多条数据 可以与以上三种方式组合使用

insert into city(cname) values('珠海') ,('汕头'),('汕尾'),('云浮'); 



select * from city;


# 删除数据
# delet from 表名 [where condition];
# 删除操作条件可选 但是要注意 如果不加条件 则删除表中所有数据 

delete from department;

# 删除员工表中 性别为男的员工 

delete from employee where empsex = '男';

select * from employee;


# 删除员工表 薪资大于10000 并且城市为深圳 的员工

delete from employee where empsalary > 10000 and empaddress = '深圳';


# 删除员工编号大于7的员工
delete from employee where empid  > 7;

# delete  删除数据可以加条件 保留表结构  不会清空主键序号(主键序号会保留下来)  可以回滚
# truncate 删除数据不能加条件 保留表结构 清空主键序号 不能回滚 (drop之后新建一个一摸一样的表)
# drop 删除表结构和表数据 不可回滚
# drop > truncate > delete 

select * from city;

delete from city where cid = 7;

insert into city(cname) values('澳门');


truncate table city;

drop table city;







