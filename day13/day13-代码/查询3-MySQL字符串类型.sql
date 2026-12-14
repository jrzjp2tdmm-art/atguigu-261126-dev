# char和varchar  

create table t_char_varchar(
	c1 char,
	c2 char(3),
	c3 varchar(3)  # 不指定宽度报错 
);


insert into t_char_varchar(c1,c2,c3) values('a' , 'abc' , 'abc');
insert into t_char_varchar(c1,c2,c3) values('ab' , 'abc' , 'abc');# 报错 
insert into t_char_varchar(c1,c2,c3) values('a' , 'abcd' , 'abc');# 报错 
insert into t_char_varchar(c1,c2,c3) values('a' , 'abc' , 'abcd');# 报错 
insert into t_char_varchar(c1,c2,c3) values('a' , 'ab' , 'ab'); 


select * from t_char_varchar;

# enum 和  set 类型

create table t_enum_set(
	gender enum('男' , '女'),
	hobby set('唱' , '跳' , 'RAP' , '篮球')
);



insert into t_enum_set values ('男' , '唱,跳,RAP');
insert into t_enum_set values ('女' , '唱,RAP');
insert into t_enum_set values ('男' , '唱');
insert into t_enum_set values ('男' , '唱,跳,RAP,篮球');


insert into t_enum_set values ('男生' , '唱,跳,RAP,篮球'); # 报错
insert into t_enum_set values ('男' , '唱歌,跳,RAP,篮球'); # 报错


# binary  和 varbinary 

create table t_binary(
	b1 binary,  # 没有指定m 默认为1
	b2 varbinary(10) #必须指定 否则报错 
);


insert into t_binary values('a' , 'a');

select * from t_binary;


# blob 和  text 

create table t_blob_text(
	b blob,
	t text
);


select * from t_blob_text;















