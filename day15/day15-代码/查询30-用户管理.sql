# 查看所有的用户

select * from mysql.user;

# 删除用户
drop user dana;

drop user admin;

drop user zhaosi;


# 创建用户
create user 'zhaosi';

create user 'dana' identified by '123456';

# 授权
grant select ,insert ,update on ai1126.emp to 'dana';

grant select ,insert ,update on ai1126.* to 'dana';

# 撤销权限
revoke insert on ai1126.emp from 'dana';
revoke insert on ai1126.* from 'dana';

