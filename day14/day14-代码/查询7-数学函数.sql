# 数学函数

# abs 绝对值

select abs(-123);

# ceil 向上取整
select ceil(3.3);
select ceil(3.6);
select ceil(3.9);

# floor 向下取整
select floor(3.3),floor(3.6),floor(3.9);


# round() 四舍五入

select round(3.3) , round(3.4) , round(3.5);


# rand() 随机数 默认生成0~1之间的浮点数 包括0不包括1 左闭右开

select rand(); # 0.875307323294978  0.934326104758611

select floor(rand() * 100);

select floor(rand() * 13);


# 截断小数 truncate() MySQL中也有一个关键字名为truncate 

select truncate(3.33733561321,3);

# 格式化数值 format 

select format(678526529641652641.12641656,3);


# 平方根

select sqrt(9);

# 幂运算
select pow(2,3);


# 查询员工表  统计每个员工请假一天扣多少钱
# 分别使用ceil floor round  truncate 函数计算 
# 假设一个月上班22天

select empname,empsalary,empsalary / 22 as '直接计算',
ceil(empsalary / 22) as '向上取整',
floor(empsalary / 22) as '向下取整',
truncate(empsalary / 22,2) as '截断',
round(empsalary / 22) as '四舍五入'
from employee;

# 查公司的平均薪资 并且对平均薪资分别使用ceil floor round  truncate 函数计算 

select avg(empsalary) as '直接计算' , ceil(avg(empsalary)) , floor(avg(empsalary)),
round(avg(empsalary)) , truncate(avg(empsalary) , 2) from employee;



























