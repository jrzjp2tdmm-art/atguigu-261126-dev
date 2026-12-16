

# 创建表

create table teacher(
	tid int,
	tname varchar(20),
	salary double,
	weight double(5,2),
	birthday date,
	gender enum('男' , '女'),
	blood enum('A' , 'B' , 'AB' ,'O'),
	tel char(11)
);

# 修改表名

alter table teacher rename to t_teacher;


# 删除字段
alter table t_teacher drop column weight;

desc t_teacher; # 查看表结构


# 添加字段
alter table t_teacher add weight double;
alter table t_teacher add weight double first;
alter table t_teacher add weight double after salary;


# 修改字段名称和类型 

alter table t_teacher change tel phone varchar(20);


# 修改类型
alter table t_teacher modify phone char(11);





















