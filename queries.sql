-- 1
SELECT *
FROM employees;

-- 2
SELECT *
FROM employees
WHERE salary > 500000;

-- 3
SELECT *
FROM work_logs
WHERE hours_worked > 10;

-- 4
SELECT *
FROM vacations
WHERE vacation_type = 'Paid';

-- 5
SELECT *
FROM sick_leaves
WHERE diagnosis = 'Flu';

-- 6
SELECT department_id,
       AVG(salary)
FROM employees
GROUP BY department_id;

-- 7
SELECT department_id,
       COUNT(*)
FROM employees
GROUP BY department_id;

-- 8
SELECT employee_id,
       SUM(hours_worked)
FROM work_logs
GROUP BY employee_id;

-- 9
SELECT employee_id,
       AVG(hours_worked)
FROM work_logs
GROUP BY employee_id;

-- 10
SELECT employee_id,
       SUM(hours_worked - 8) AS overtime
FROM work_logs
WHERE hours_worked > 8
GROUP BY employee_id
HAVING SUM(hours_worked - 8) > 20;

-- 11
SELECT e.full_name,
       d.name
FROM employees e
JOIN departments d
ON e.department_id = d.id;

-- 12
SELECT e.full_name,
       w.work_date,
       w.hours_worked
FROM employees e
JOIN work_logs w
ON e.id = w.employee_id;

-- 13
SELECT e.full_name,
       v.start_date,
       v.end_date
FROM employees e
JOIN vacations v
ON e.id = v.employee_id;

-- 14
SELECT e.full_name,
       s.diagnosis
FROM employees e
JOIN sick_leaves s
ON e.id = s.employee_id;

-- 15
SELECT d.name,
       AVG(e.salary)
FROM departments d
JOIN employees e
ON d.id = e.department_id
GROUP BY d.name;

-- 16
SELECT d.name,
       COUNT(e.id)
FROM departments d
JOIN employees e
ON d.id = e.department_id
GROUP BY d.name;

-- 17
SELECT e.full_name,
       SUM(w.hours_worked)
FROM employees e
JOIN work_logs w
ON e.id = w.employee_id
GROUP BY e.full_name;

-- 18
SELECT e.full_name,
       COUNT(v.id)
FROM employees e
JOIN vacations v
ON e.id = v.employee_id
GROUP BY e.full_name;

-- 19
SELECT e.full_name,
       COUNT(s.id)
FROM employees e
JOIN sick_leaves s
ON e.id = s.employee_id
GROUP BY e.full_name;

-- 20
SELECT e.full_name,
       d.name,
       e.salary
FROM employees e
JOIN departments d
ON e.department_id = d.id;

-- 21
SELECT employee_id,
       hours_worked,
       RANK() OVER(
           ORDER BY hours_worked DESC
       )
FROM work_logs;

-- 22
SELECT employee_id,
       SUM(hours_worked)
       OVER(
           PARTITION BY employee_id
       )
FROM work_logs;

-- 23
SELECT employee_id,
       AVG(hours_worked)
       OVER(
           PARTITION BY employee_id
       )
FROM work_logs;

-- 24
SELECT employee_id,
       ROW_NUMBER()
       OVER(
           PARTITION BY employee_id
           ORDER BY work_date
       )
FROM work_logs;

-- 25
SELECT employee_id,
       SUM(hours_worked)
       OVER(
           ORDER BY work_date
       )
FROM work_logs;

-- 26
SELECT *
FROM employees
WHERE salary >
(
    SELECT AVG(salary)
    FROM employees
);

-- 27
SELECT *
FROM work_logs
WHERE hours_worked >
(
    SELECT AVG(hours_worked)
    FROM work_logs
);

-- 28
WITH overtime_stats AS (
    SELECT employee_id,
           SUM(hours_worked - 8) AS overtime
    FROM work_logs
    WHERE hours_worked > 8
    GROUP BY employee_id
)

SELECT *
FROM overtime_stats
WHERE overtime > 10;

-- 29
WITH department_salary AS (
    SELECT department_id,
           AVG(salary) AS avg_salary
    FROM employees
    GROUP BY department_id
)

SELECT *
FROM department_salary;

-- 30
WITH sick_count AS (
    SELECT employee_id,
           COUNT(*) AS sick_days
    FROM sick_leaves
    GROUP BY employee_id
)

SELECT *
FROM sick_count
ORDER BY sick_days DESC;