# year 类型

create table t_year(
	y1 year
);

insert into t_year values(2021);
insert into t_year values(85);
insert into t_year values(22);
insert into t_year values(69);
insert into t_year values(0);
insert into t_year values('0');


select * from t_year;


# datettime 和  timestamp类型  

create table t_dt(
	d1 datetime,
	d2 timestamp	
);

insert into t_dt values('2021-01-01 10:30:15','2021-01-01 10:30:15'); #推荐
insert into t_dt values('20210101103015','20210101103015');
insert into t_dt values('2021&01&01 10#30#15','2021&01&01 10#30#15');
insert into t_dt values('2021%01%01 10%30%15','2021%01%01 10%30%15');
insert into t_dt values(now(),now());

select now();

select * from t_dt;


# 观察datetime 和 timestamp 在不同的时区 有转换的差异
# timestamp会根据当前所在的时区进行自动的转换 为 datetime不会转换


drop table t_dt;

create table t_dt(
	d1 datetime,
	d2 timestamp
);

insert into t_dt value(now(),now());

select * from t_dt;

# 修改时区

set time_zone = '+00:00';   # 东八区  +08:00
set time_zone = '+08:00';   # 东八区  +08:00

# 查询时区  必须在变量名之前加上两个@
select @@time_zone;

# 计算本地时间和UTC标准时间差多少  格林尼治时间

select timediff(now(),utc_timestamp);



































