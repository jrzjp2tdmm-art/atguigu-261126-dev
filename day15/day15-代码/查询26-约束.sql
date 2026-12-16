# 复合主键 

create table t1(
	id1 int ,
	id2 int,
	primary key(id1,id2)
);


# 复合唯一约束


create table t2(
	id1 int ,
	id2 int ,
	unique key(id1,id2)
);


# 外键约束


show create table employee;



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
  PRIMARY KEY (`empid`) USING BTREE,
  KEY `fk_1` (`depid`),
  CONSTRAINT `fk_1` FOREIGN KEY (`depid`) REFERENCES `department` (`depid`) ON DELETE SET NULL ON UPDATE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=19 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci ROW_FORMAT=DYNAMIC

























