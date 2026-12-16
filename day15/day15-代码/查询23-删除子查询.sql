# 从“employee”表中删除“后勤部”的员工记录。

delete from employee where depid = (select depid from department where depname = '后勤部');


# 从“employee”表中删除和“刘德华”同一个部门的员工记录。
#子查询 “刘德华”的部门编号

delete from employee where depid = (select depid from (select depid from employee where empname = '刘德华')as temp)
;



