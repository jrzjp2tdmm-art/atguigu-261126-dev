# 修改数据
# update 表名 set 列名 = 值 ,列名 = 值 …… [where condition];
# 不加条件 所有人的薪资都修改为 8888
update employee set empsalary = 8888;


# 修改赵四的薪资涨薪1000  

update employee set empsalary = empsalary + 1000 where empname = '赵四';



# 将赵四的薪资 涨薪为原来的1.5倍 
update employee set empsalary = empsalary * 1.5 where empname = '赵四';


select * from employee;


# 将赵四的薪资改为6666 性别改为女 地址改为北京 邮箱改为  zhaosi@163.com 
update employee set empsalary = 6666 , empsex = '女' , 
empaddress = '北京' , empemail = 'zhaosi@163.com' where empname = '赵四';












