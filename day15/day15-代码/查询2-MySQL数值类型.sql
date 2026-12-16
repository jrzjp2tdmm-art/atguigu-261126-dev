# int 类型 
# 在实际工作中 很多人也习惯性的将表名前边加上t_  这个不是必须的
create table t_int(
	i1 int,
	i2 int(3) unsigned zerofill
);


insert into t_int(i1,i2) values(1,2000);
insert into t_int(i1,i2) values(1,20000);
insert into t_int(i1,i2) values(125623,2);


select * from t_int;


# bit 类型 
create table t_bit(
	b1 bit,
	b2 bit(8)
);

insert into t_bit values(1,1);

select * from t_bit;  # 1  0001 navicat 工具进行了处理  

insert into t_bit values(1,'a'); # 97  大写A 65 


# double  类型

create table t_double(
	d1 double,
	d2 double(5,2)
);


insert into t_double values(2.5,2.5);
insert into t_double values(2.5,222.555);
insert into t_double values(2.5,999.555);
insert into t_double values(2.5,999.554);
insert into t_double values(2.5,999.556);

select * from t_double;


# decimal类型  

create table t_decimal(

	d1 decimal,  #默认为(10,0)
	d2 decimal(5,2)
) ;


insert into t_decimal values(1.5,2.5);
insert into t_decimal values(1.4,2.5);

select * from t_decimal;
















