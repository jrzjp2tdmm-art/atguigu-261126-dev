
alter table t_teacher rename to teacher;

# 查看表结构

desc teacher;

# 添加主键
alter table teacher add primary key(tid);


# 删除主键 删除主键之后 非空属性将保留
alter table teacher drop primary key;


# 添加唯一约束
alter table teacher add unique key(phone);

# 删除索引  即删除唯一约束
alter table teacher drop index phone;

# 查看表中的索引
show index from teacher;


# 修改 非空 默认值和自增
desc teacher;
alter table teacher add primary key(tid);

# 如果主键是存在自动递增属性的 不能直接删除 必须先撤销自动递增 然后再删除
alter table teacher drop primary key;

# 将tid设置为主键 并且设置自动递增属性  
alter table teacher modify tid int primary key auto_increment;

# 取消了自动递增属性
alter table teacher modify tid int;



# 添加检查约束
alter table teacher add check(salary < 50000);

# 删除检查约束
alter table teacher drop check teacher_chk_1;


# 建立外键
# 注意：关联的列类型必须一致 如果已经存在数据  并且不能存在无法关联的情况 
alter table emp add foreign key (depid) references dep(depid);


# 删除外键 emp_ibfk_1
alter table emp drop foreign key emp_ibfk_1;

 








