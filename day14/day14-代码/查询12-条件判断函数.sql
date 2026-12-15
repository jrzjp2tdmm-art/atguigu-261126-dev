# 条件函数
# IF(value,t,f) 如果第一个表达式结果为true 则执行 t  否则执行 f
# 查询员工表 根据年龄展示成年 以及 未成年  

select empname,empage,if(empage >= 18 , '成年' , '未成年') as '年龄情况' from employee;


# IFNULL(value1,value2) 
# 查询员工表 根据员工的备注信息判断 如果备注信息为空则展示 这个人很懒 什么都没写 
# 如果不为空 则展示员工备注 

select empname,empinfo,ifnull(empinfo,'这个人很懒 什么都没写') from employee;



# CASE 
#	WHEN 条件1  THEN result1 
#	WHEN 条件2  THEN result2 … 
#	ELSE resultn END
# 相当于Java、Python中多重if 
# 查询员工表的姓名 和 年龄 根据年龄划分年龄阶段  

select empname,empage,
case
when empage > 50 then '老年人'
when empage > 40 then '中年人'
when empage > 30 then '青年人'
when empage >= 18 then '成年人'
else '未成年' end as '年龄阶段' from employee;


# CASE expr 
# WHEN 常量值1  THEN 值1  
# WHEN 常量值2  THEN 值2 …  
# ELSE 值n END
# 相当于Python中的match-case结构
# 根据员工表 部门编号 打印对应的部门名称  

select empname , empage,depid,
case depid
when 1 then '后勤部'
when 2 then '财务部'
when 3 then '技术部'
else '其他部门' end as '部门名称' from employee;





