
# 查看当前数据库包含的表
show tables;


# 查询表数据
select * from student;

# 添加数据
insert into student(sid,sname,sex) values (1001, '赵四' , '男');
insert into student(sid,sname,sex) values (1002, '大拿' , '男');
insert into student(sid,sname,sex) values (1003, '小宝' , '男');
insert into student(sid,sname,sex) values (1004, '富贵' , '男');

# 删除表
drop table student;

# 删除数据库
drop database ai1126; 


create table `table`(
	tid int,
	tname varchar(20)
);


select * from `table`;

# *表示所有列
select * from student;

# 查询学生表 名字信息
# as用于取别名 可以给列 给表 取别名
select sname as '学生姓名',sex as '学生性别' from student;

# as关键字是可选的 但是推荐书写
select sname  '学生姓名',sex  '学生性别' from student;

# 也可以使用双引号包括别名
select sname  "学生 姓名",sex  "学生性别" from student;

# 也可以直接书写别名 
select sname  学生姓名,sex  学生性别 from student;


# 表示不能包含空格
create database test stu; #报错  标识符不符合规范


# 给表取别名 不要加单引号或者双引号 也不要加空格 直接写别名即可 
select * from student as s;
select s.sname as '学生姓名' ,s.sex from student as s;


-- 单行注释
--没有空格 不是注释 


/*
	多行注释1
	多行注释1
	多行注释1
	多行注释1

*/




