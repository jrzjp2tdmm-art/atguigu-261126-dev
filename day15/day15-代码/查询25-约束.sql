
# 指定数据库和表名 查看表级约束

SELECT * FROM information_schema.table_constraints WHERE  table_schema = 'ai1126' AND table_name = 'city';


create table student(
	sid int  unsigned zerofill primary key auto_increment comment '学生编号',
	sname varchar(20) not null comment '学生姓名',
	sgender char(1) not null default '男' comment '学生性别',
	sage int not null comment '学生年龄',
	id_card varchar(20) not null comment '身份证号',
	unique key(id_card),
	check(sage >= 18) 
);

CREATE TABLE `person` (
  `pid` int NOT NULL AUTO_INCREMENT COMMENT '人员编号',
  `pname` varchar(255) COLLATE utf8mb4_general_ci NOT NULL COMMENT '人员姓名',
  `psex` char(1) COLLATE utf8mb4_general_ci NOT NULL DEFAULT '男' COMMENT '人员性别',
  `page` int NOT NULL COMMENT '人员年龄',
  PRIMARY KEY (`pid`),
  CONSTRAINT `person_chk_1` CHECK ((`page` >= 18))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci
show create table person;

CREATE TABLE `employee` (
  `empid` int NOT NULL AUTO_INCREMENT COMMENT '员工编号',
  `empname` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '员工名称',
  `empage` int DEFAULT NULL COMMENT '员工年龄',
  `empaddress` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '员工地址',
  `empsex` char(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '员工性别',
  `empbirthday` date DEFAULT NULL COMMENT '员工生日',
  `empsalary` double DEFAULT NULL COMMENT '员工绩效',
  `depid` int DEFAULT NULL COMMENT '部门编号',
  `empemail` varchar(50) COLLATE utf8mb4_general_ci NOT NULL COMMENT '员工邮箱',
  `empinfo` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '员工备注',
  PRIMARY KEY (`empid`) USING BTREE
) ENGINE=InnoDB AUTO_INCREMENT=19 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci ROW_FORMAT=DYNAMIC;

