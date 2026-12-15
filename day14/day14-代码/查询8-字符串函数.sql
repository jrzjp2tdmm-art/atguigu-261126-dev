# concat() 拼接操作

select concat('a' , 'b' , 'c'),concat('a' , 'b' , 'c' , "hello world" , "123456");

# concat_ws() 直接拼接符拼接

select concat_ws('#' , 'a' , 'b' , 'c');

# char_length() 返回字符数

select char_length('abc');
select char_length('世界你好abc666');

# length() 字节数
select length('abc');
select length('世界你好abc666');


# upper() 转大写 转小写 lower()
select upper('abc'),lower("ABC");


# reverse() 反转
select reverse('abc');


# trim() 去除首尾的空格
select char_length(trim(' a b c '));


# replace() 替换


select replace("abc abc" , "a" , "世界");

# MySQL中 不支持+号拼接字符串

# 通过 concat_ws()函数 将员工的姓名和地址进行拼接  使用拼接符：
select concat_ws(":" , empname,empaddress) from employee;


# left() 返回左边前n个字符

select 
left("赵四" , 1),
left("abcdef" , 3),
left("abcdef" , 4),
left("abcdef" , 5),
left("abcdef" , 6),
left("abcdef" , 7);

# rpad() right padding 右填充 
select rpad('张' , 3 , '*');


# 查询员工表薪资高于10000的员工 并且将姓名处理为 张**的样式  

select  rpad(left(empname,1),3,"*") , empsalary  from employee
where empsalary > 10000;

# 统计员工表每个人的姓名所占的字符数 和 字节数

select empname , char_length(empname) as '字符数' , length(empname) as '字节数' from employee;


 


# substr() substring()

select substr('abcdef' , 1 , 3);
select substr('abcdef' , 2 , 2);

select substring('abcdef' , 1 , 3);
select substring('abcdef' , 2 , 2);


# position() 获取指定内容第一次出现的位置


select position('h' in "habc def hello world");


# 查询员工表 将每个人的邮箱@符号之前 的内容提取出来  

select position("@" in empemail) from employee;

select empname,empsex,empsalary, substr(empemail , 1 , position("@" in empemail) - 1)
from employee;










SELECT TRIM('    hello   world   '); #默认是去掉前后空白符
SELECT CONCAT('[',TRIM('    hello   world   '),']'); #默认是去掉前后空白符
SELECT TRIM(BOTH '&' FROM '&&&&hello   world&&&&'); #去掉前后的&符号
SELECT TRIM(LEADING '&' FROM '&&&&hello   world&&&&'); #去掉开头的&符号
SELECT TRIM(TRAILING '&' FROM '&&&&hello   world&&&&'); #去掉结尾的&符号























