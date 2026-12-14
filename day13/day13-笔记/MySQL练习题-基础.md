练习题 1: 创建表并插入数据
题目：

1.创建一个 employees 表，包含以下字段：

```sql
CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    age INT,
    salary DECIMAL(10, 2),
    department VARCHAR(50)
);

INSERT INTO employees (first_name, last_name, age, salary, department)
VALUES
('John', 'Doe', 30, 60000, 'Engineering'),
('Jane', 'Smith', 25, 55000, 'Marketing'),
('Michael', 'Johnson', 35, 70000, 'Engineering'),
('Emily', 'Davis', 28, 48000, 'HR'),
('Daniel', 'Brown', 40, 80000, 'Engineering');
```



练习题 2: 查询操作
题目：

1. 查询所有员工的姓名和年龄。
2. 查询年龄大于 30 岁的员工。
3. 查询薪水在 55000 到 70000 之间的员工。
4. 查询 Engineering 部门的所有员工。

练习题 3: 排序和限制
题目：

1. 查询所有员工，按照薪水从高到低排序。
2. 查询前 3 名薪水最高的员工。
3. 查询员工中年龄最小和最大的员工。

练习题 4: 聚合函数
题目：

1. 查询员工的平均薪水。
2. 查询每个部门的员工数量。
3. 查询所有员工薪水的总和。

练习题 5: 更新和删除数据
题目：

1. 将 John Doe 的薪水调整为 65000。
2. 删除 Emily Davis 记录。






