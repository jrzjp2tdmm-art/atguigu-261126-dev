

### 1. 查询"01"课程比"02"课程成绩高的学生的信息及课程分数
```sql
SELECT s.s_id, s.s_name, sc1.s_score AS score_01, sc2.s_score AS score_02
FROM Student s
JOIN Score sc1 ON s.s_id = sc1.s_id AND sc1.c_id = '01'
JOIN Score sc2 ON s.s_id = sc2.s_id AND sc2.c_id = '02'
WHERE sc1.s_score > sc2.s_score;
```

### 2. 查询"01"课程比"02"课程成绩低的学生的信息及课程分数
```sql
SELECT s.s_id, s.s_name, sc1.s_score AS score_01, sc2.s_score AS score_02
FROM Student s
JOIN Score sc1 ON s.s_id = sc1.s_id AND sc1.c_id = '01'
JOIN Score sc2 ON s.s_id = sc2.s_id AND sc2.c_id = '02'
WHERE sc1.s_score < sc2.s_score;
```

### 3. 查询平均成绩大于等于60分的同学的学生编号和学生姓名和平均成绩
```sql
SELECT s.s_id, s.s_name, AVG(sc.s_score) AS average_score
FROM Student s
JOIN Score sc ON s.s_id = sc.s_id
GROUP BY s.s_id, s.s_name
HAVING AVG(sc.s_score) >= 60;
```

### 4. 查询平均成绩小于60分的同学的学生编号和学生姓名和平均成绩
```sql
SELECT s.s_id, s.s_name, AVG(sc.s_score) AS average_score
FROM Student s
LEFT JOIN Score sc ON s.s_id = sc.s_id
GROUP BY s.s_id, s.s_name
HAVING AVG(sc.s_score) < 60 OR COUNT(sc.s_id) = 0;
```

### 5. 查询所有同学的学生编号、学生姓名、选课总数、所有课程的总成绩
```sql
SELECT s.s_id, s.s_name, COUNT(sc.c_id) AS course_count, SUM(sc.s_score) AS total_score
FROM Student s
LEFT JOIN Score sc ON s.s_id = sc.s_id
GROUP BY s.s_id, s.s_name;
```

### 6. 查询"李"姓老师的数量
```sql
SELECT COUNT(*) AS teacher_count
FROM Teacher
WHERE t_name LIKE '李%';
```

### 7. 查询学过"张三"老师授课的同学的信息
```sql
SELECT DISTINCT s.s_id, s.s_name
FROM Student s
JOIN Score sc ON s.s_id = sc.s_id
JOIN Course c ON sc.c_id = c.c_id
WHERE c.t_id = '01'; -- 假设张三的 t_id 是 '01'
```

### 8. 查询没学过"张三"老师授课的同学的信息
```sql
SELECT s.s_id, s.s_name
FROM Student s
WHERE s.s_id NOT IN (
    SELECT DISTINCT s.s_id
    FROM Student s
    JOIN Score sc ON s.s_id = sc.s_id
    JOIN Course c ON sc.c_id = c.c_id
    WHERE c.t_id = '01' -- 假设张三的 t_id 是 '01'
);
```

### 9. 查询学过编号为"01"并且也学过编号为"02"的课程的同学的信息
```sql
SELECT s.s_id, s.s_name
FROM Student s
JOIN Score sc1 ON s.s_id = sc1.s_id AND sc1.c_id = '01'
JOIN Score sc2 ON s.s_id = sc2.s_id AND sc2.c_id = '02';
```

### 10. 查询学过编号为"01"但是没有学过编号为"02"的课程的同学的信息
```sql
SELECT s.s_id, s.s_name
FROM Student s
JOIN Score sc1 ON s.s_id = sc1.s_id AND sc1.c_id = '01'
WHERE s.s_id NOT IN (
    SELECT s.s_id
    FROM Student s
    JOIN Score sc2 ON s.s_id = sc2.s_id AND sc2.c_id = '02'
);
```

### 11. 查询没有学全所有课程的同学的信息
```sql
SELECT s.s_id, s.s_name
FROM Student s
WHERE (SELECT COUNT(*) FROM Course) > (
    SELECT COUNT(*)
    FROM Score sc
    WHERE sc.s_id = s.s_id
);
```

### 12. 查询至少有一门课与学号为"01"的同学所学相同的同学的信息
```sql
SELECT DISTINCT s2.s_id, s2.s_name
FROM Student s2
JOIN Score sc2 ON s2.s_id = sc2.s_id
WHERE sc2.c_id IN (
    SELECT sc1.c_id
    FROM Score sc1
    WHERE sc1.s_id = '01'
);
```

### 13. 查询和"01"号的同学学习的课程完全相同的其他同学的信息
```sql
SELECT s2.s_id, s2.s_name
FROM Student s2
JOIN Score sc2 ON s2.s_id = sc2.s_id
GROUP BY s2.s_id
HAVING COUNT(DISTINCT sc2.c_id) = (
    SELECT COUNT(DISTINCT sc1.c_id)
    FROM Score sc1
    WHERE sc1.s_id = '01'
) AND s2.s_id != '01';
```

### 14. 查询没学过"张三"老师讲授的任一门课程的学生姓名
```sql
SELECT s.s_name
FROM Student s
WHERE s.s_id NOT IN (
    SELECT DISTINCT s.s_id
    FROM Student s
    JOIN Score sc ON s.s_id = sc.s_id
    JOIN Course c ON sc.c_id = c.c_id
    WHERE c.t_id = '01' -- 假设张三的 t_id 是 '01'
);
```

### 15. 查询两门及其以上不及格课程的同学的学号，姓名及其平均成绩
```sql
SELECT s.s_id, s.s_name, AVG(sc.s_score) AS average_score
FROM Student s
JOIN Score sc ON s.s_id = sc.s_id
WHERE sc.s_score < 60
GROUP BY s.s_id, s.s_name
HAVING COUNT(sc.c_id) >= 2;
```

### 16. 检索"01"课程分数小于60，按分数降序排列的学生信息
```sql
SELECT s.s_id, s.s_name, sc.s_score
FROM Student s
JOIN Score sc ON s.s_id = sc.s_id
WHERE sc.c_id = '01' AND sc.s_score < 60
ORDER BY sc.s_score DESC;
```

### 17. 按平均成绩从高到低显示所有学生的所有课程的成绩以及平均成绩
```sql
SELECT s.s_id, s.s_name, sc.c_id, sc.s_score, AVG(sc.s_score) OVER (PARTITION BY s.s_id) AS average_score
FROM Student s
JOIN Score sc ON s.s_id = sc.s_id
ORDER BY average_score DESC;
```

### 18. 查询各科成绩最高分、最低分和平均分
```sql
SELECT c.c_id, c.c_name,
       MAX(sc.s_score) AS max_score,
       MIN(sc.s_score) AS min_score,
       AVG(sc.s_score) AS avg_score,
       SUM(CASE WHEN sc.s_score >= 60 THEN 1 ELSE 0 END) / COUNT(*) * 100 AS pass_rate,
       SUM(CASE WHEN sc.s_score >= 70 AND sc.s_score < 80 THEN 1 ELSE 0 END) / COUNT(*) * 100 AS medium_rate,
       SUM(CASE WHEN sc.s_score >= 80 AND sc.s_score < 90 THEN 1 ELSE 0 END) / COUNT(*) * 100 AS good_rate,
       SUM(CASE WHEN sc.s_score >= 90 THEN 1 ELSE 0 END) / COUNT(*) * 100 AS excellent_rate
FROM Course c
LEFT JOIN Score sc ON c.c_id = sc.c_id
GROUP BY c.c_id, c.c_name;
```

### 19. 按各科成绩进行排序，并显示排名
```sql
SELECT s.s_id, s.s_name, sc.c_id, sc.s_score,
       RANK() OVER (PARTITION BY sc.c_id ORDER BY sc.s_score DESC) AS rank
FROM Score sc
JOIN Student s ON sc.s_id = s.s_id;
```

### 20. 查询学生的总成绩并进行排名
```sql
SELECT s.s_id, s.s_name, SUM(sc.s_score) AS total_score,
       RANK() OVER (ORDER BY SUM(sc.s_score) DESC) AS rank
FROM Student s
LEFT JOIN Score sc ON s.s_id = sc.s_id
GROUP BY s.s_id, s.s_name;
```

### 21. 查询不同老师所教不同课程平均分从高到低显示
```sql
SELECT c.t_id, c.c_name, AVG(sc.s_score) AS average_score
FROM Course c
JOIN Score sc ON c.c_id = sc.c_id
GROUP BY c.t_id, c.c_name
ORDER BY average_score DESC;
```

### 22. 查询所有课程的成绩第2名到第3名的学生信息及该课程成绩
```sql
SELECT s.s_id, s.s_name, sc.c_id, sc.s_score
FROM Score sc
JOIN Student s ON sc.s_id = s.s_id
WHERE (sc.c_id, sc.s_score) IN (
    SELECT sc.c_id, sc.s_score
    FROM Score sc
    JOIN (
        SELECT c_id, s_score, RANK() OVER (PARTITION BY c_id ORDER BY s_score DESC) AS rnk
        FROM Score
    ) ranked ON sc.c_id = ranked.c_id AND sc.s_score = ranked.s_score
    WHERE rnk IN (2, 3)
);
```

### 23. 统计各科成绩各分数段人数
```sql
SELECT c.c_id, c.c_name,
       SUM(CASE WHEN sc.s_score BETWEEN 85 AND 100 THEN 1 ELSE 0 END) AS '100-85',
       SUM(CASE WHEN sc.s_score BETWEEN 70 AND 84 THEN 1 ELSE 0 END) AS '85-70',
       SUM(CASE WHEN sc.s_score BETWEEN 60 AND 69 THEN 1 ELSE 0 END) AS '70-60',
       SUM(CASE WHEN sc.s_score < 60 THEN 1 ELSE 0 END) AS '0-60',
       COUNT(sc.s_score) AS total_count
FROM Course c
LEFT JOIN Score sc ON c.c_id = sc.c_id
GROUP BY c.c_id, c.c_name;
```

### 24. 查询学生平均成绩及其名次
```sql
SELECT s.s_id, s.s_name, AVG(sc.s_score) AS average_score,
       RANK() OVER (ORDER BY AVG(sc.s_score) DESC) AS rank
FROM Student s
LEFT JOIN Score sc ON s.s_id = sc.s_id
GROUP BY s.s_id, s.s_name;
```

### 25. 查询各科成绩前三名的记录
```sql
SELECT s.s_id, s.s_name, sc.c_id, sc.s_score
FROM Score sc
JOIN Student s ON sc.s_id = s.s_id
WHERE (sc.c_id, sc.s_score) IN (
    SELECT sc.c_id, sc.s_score
    FROM Score sc
    JOIN (
        SELECT c_id, s_score, RANK() OVER (PARTITION BY c_id ORDER BY s_score DESC) AS rnk
        FROM Score
    ) ranked ON sc.c_id = ranked.c_id AND sc.s_score = ranked.s_score
    WHERE rnk <= 3
);
```

### 26. 查询每门课程被选修的学生数
```sql
SELECT c.c_id, c.c_name, COUNT(DISTINCT sc.s_id) AS student_count
FROM Course c
LEFT JOIN Score sc ON c.c_id = sc.c_id
GROUP BY c.c_id, c.c_name;
```

### 27. 查询出只有两门课程的全部学生的学号和姓名
```sql
SELECT s.s_id, s.s_name
FROM Student s
JOIN Score sc ON s.s_id = sc.s_id
GROUP BY s.s_id, s.s_name
HAVING COUNT(sc.c_id) = 2;
```

### 28. 查询男生、女生人数
```sql
SELECT s_sex, COUNT(*) AS count
FROM Student
GROUP BY s_sex;
```

### 29. 查询名字中含有"风"字的学生信息
```sql
SELECT *
FROM Student
WHERE s_name LIKE '%风%';
```

### 30. 查询同名同性学生名单，并统计同名人数
```sql
SELECT s_name, s_sex, COUNT(*) AS name_count
FROM Student
GROUP BY s_name, s_sex
HAVING COUNT(*) > 1;
```

### 31. 查询1990年出生的学生名单
```sql
SELECT *
FROM Student
WHERE s_birth LIKE '1990%';
```

### 32. 查询每门课程的平均成绩，结果按平均成绩降序排列
```sql
SELECT c.c_id, c.c_name, AVG(sc.s_score) AS average_score
FROM Course c
LEFT JOIN Score sc ON c.c_id = sc.c_id
GROUP BY c.c_id, c.c_name
ORDER BY average_score DESC;
```

### 33. 查询平均成绩大于等于85的所有学生的学号、姓名和平均成绩
```sql
SELECT s.s_id, s.s_name, AVG(sc.s_score) AS average_score
FROM Student s
JOIN Score sc ON s.s_id = sc.s_id
GROUP BY s.s_id, s.s_name
HAVING AVG(sc.s_score) >= 85;
```

### 34. 查询课程名称为"数学"，且分数低于60的学生姓名和分数
```sql
SELECT s.s_name, sc.s_score
FROM Student s
JOIN Score sc ON s.s_id = sc.s_id
JOIN Course c ON sc.c_id = c.c_id
WHERE c.c_name = '数学' AND sc.s_score < 60;
```

### 35. 查询所有学生的课程及分数情况
```sql
SELECT s.s_id, s.s_name, sc.c_id, sc.s_score
FROM Student s
LEFT JOIN Score sc ON s.s_id = sc.s_id;
```

### 36. 查询任何一门课程成绩在70分以上的姓名、课程名称和分数
```sql
SELECT s.s_name, c.c_name, sc.s_score
FROM Student s
JOIN Score sc ON s.s_id = sc.s_id
JOIN Course c ON sc.c_id = c.c_id
WHERE sc.s_score > 70;
```

### 37. 查询不及格的课程
```sql
SELECT DISTINCT c.c_id, c.c_name
FROM Course c
JOIN Score sc ON c.c_id = sc.c_id
WHERE sc.s_score < 60;
```

### 38. 查询课程编号为01且课程成绩在80分以上的学生的学号和姓名
```sql
SELECT s.s_id, s.s_name
FROM Student s
JOIN Score sc ON s.s_id = sc.s_id
WHERE sc.c_id = '01' AND sc.s_score > 80;
```

### 39. 求每门课程的学生人数
```sql
SELECT c.c_id, c.c_name, COUNT(DISTINCT sc.s_id) AS student_count
FROM Course c
LEFT JOIN Score sc ON c.c_id = sc.c_id
GROUP BY c.c_id, c.c_name;
```

### 40. 查询选修"张三"老师所授课程的学生中，成绩最高的学生信息及其成绩
```sql
SELECT s.s_id, s.s_name, MAX(sc.s_score) AS max_score
FROM Student s
JOIN Score sc ON s.s_id = sc.s_id
JOIN Course c ON sc.c_id = c.c_id
WHERE c.t_id = '01' -- 假设张三的 t_id 是 '01'
GROUP BY s.s_id, s.s_name
ORDER BY max_score DESC
LIMIT 1;
```

### 41. 查询不同课程成绩相同的学生的学生编号、课程编号、学生成绩
```sql
SELECT sc1.s_id, sc1.c_id, sc1.s_score
FROM Score sc1
JOIN Score sc2 ON sc1.c_id = sc2.c_id AND sc1.s_score = sc2.s_score AND sc1.s_id != sc2.s_id;
```

### 42. 查询每门功成绩最好的前两名
```sql
SELECT s.s_id, s.s_name, sc.c_id, sc.s_score
FROM Score sc
JOIN Student s ON sc.s_id = s.s_id
WHERE (sc.c_id, sc.s_score) IN (
    SELECT sc.c_id, sc.s_score
    FROM Score sc
    JOIN (
        SELECT c_id, s_score, RANK() OVER (PARTITION BY c_id ORDER BY s_score DESC) AS rnk
        FROM Score
    ) ranked ON sc.c_id = ranked.c_id AND sc.s_score = ranked.s_score
    WHERE rnk <= 2
);
```

### 43. 统计每门课程的学生选修人数（超过5人的课程才统计）
```sql
SELECT c.c_id, c.c_name, COUNT(DISTINCT sc.s_id) AS student_count
FROM Course c
LEFT JOIN Score sc ON c.c_id = sc.c_id
GROUP BY c.c_id, c.c_name
HAVING student_count > 5
ORDER BY student_count DESC, c.c_id ASC;
```

### 44. 检索至少选修两门课程的学生学号
```sql
SELECT s.s_id
FROM Student s
JOIN Score sc ON s.s_id = sc.s_id
GROUP BY s.s_id
HAVING COUNT(sc.c_id) >= 2;
```

### 45. 查询选修了全部课程的学生信息
```sql
SELECT s.s_id, s.s_name
FROM Student s
WHERE (SELECT COUNT(*) FROM Course) = (
    SELECT COUNT(*)
    FROM Score sc
    WHERE sc.s_id = s.s_id
);
```

### 46. 查询各学生的年龄
```sql
SELECT s.s_id, s.s_name, YEAR(CURDATE()) - YEAR(s.s_birth) AS age
FROM Student s;
```

### 47. 查询本周过生日的学生
```sql
SELECT *
FROM Student
WHERE MONTH(s_birth) = MONTH(CURDATE()) AND DAY(s_birth) BETWEEN DAY(CURDATE()) AND DAY(CURDATE() + INTERVAL 6 DAY);
```

### 48. 查询下周过生日的学生
```sql
SELECT *
FROM Student
WHERE MONTH(s_birth) = MONTH(CURDATE() + INTERVAL 7 DAY) AND DAY(s_birth) BETWEEN DAY(CURDATE() + INTERVAL 7 DAY) AND DAY(CURDATE() + INTERVAL 13 DAY);
```

### 49. 查询本月过生日的学生
```sql
SELECT *
FROM Student
WHERE MONTH(s_birth) = MONTH(CURDATE());
```

### 50. 查询下月过生日的学生
```sql
SELECT *
FROM Student
WHERE MONTH(s_birth) = MONTH(CURDATE() + INTERVAL 1 MONTH);
```

以上是针对每个问题的SQL查询语句。请根据您的数据库环境和数据进行测试和调整。