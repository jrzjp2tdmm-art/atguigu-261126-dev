# 日期时间函数

# curdate() current_date() 返回当前系统日期
select curdate() , current_date();


# curtime() current_time()  返回当前系统时间

select curtime(),current_time();

# 获取系统日期和时间   返回年月日时分秒

select now() , sysdate(),localtime() , current_timestamp();


# 获取UTC日期 时间 
select utc_date(),curdate() , utc_time(),curtime() ;

# 获取unix时间戳 

select unix_timestamp(), unix_timestamp('2001-01-01 10:30:25');  # 1797300993

# 将一个时间戳转换为时间  

select from_unixtime(978316225); # 2001-01-01 10:30:25

# 从一个日期时间中提取年月日时分秒

select year(curdate()),month(curdate()),day(curdate());

select hour(curtime()) , minute(curtime()) , second(curtime());

# datediff() 获取两个日期之间的间隔   
# 计算现在离过年放假还有多少天
select datediff('2027-01-29' , now());


# timediff() 计算多久中午下课
select timediff("11:50:00" , curtime());


# 统计员工表 查询本月过生日的员工  

select * from employee where month(empbirthday) = month(curdate());





















