# 查询账户表

select * from account;

# 开启事务 表示后续执行的DML语句为手动提交 会暂存在缓存中

start transaction;

update account set accmoney = accmoney - 500 where accid = 1;

update account set accmoney = accmone + 500 where accid = 2;

# 不管最终是提交还是回滚 事务都将结束
# 提交事务 持久化
commit;

# 回滚事务 撤销操作 回滚到事务执行之前的状态 
rollback;



# 事务是存在隔离级别的 一共有四个 默认的隔离级别为 REPEATABLE-READ 

select @@transaction_isolation;

set transaction_isolation = 'READ-UNCOMMITTED';
set transaction_isolation = 'READ-COMMITTED';
set transaction_isolation = 'REPEATABLE-READ';
set transaction_isolation = 'SERIALIZABLE';

# READ-UNCOMMITTED 当前事务可以读取到其他事务未提交的数据 会产生脏读 不可重复读 幻读
# READ-COMMITTED 当前事务可以读取到其他事务已提交的数据 会产生 不可重复读 幻读
# REPEATABLE-READ 当前事务可以保证可重复读 在一个事务中同一个DQL语句多次执行结果一致
# SERIALIZABLE 串行化 多个事务并发操作(DML)同一个表 会排队执行


# A事务隔离级别设置为 SERIALIZABLE
# A读B读 不排队
# A读B写 排队
# A写B读 不排队
# A写B写 排队









