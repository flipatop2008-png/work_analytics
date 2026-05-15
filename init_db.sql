CREATE TABLE departments (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100)
);

CREATE TABLE employees (
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(100),
    position VARCHAR(100),
    salary NUMERIC(10,2),
    hire_date DATE,
    department_id INTEGER REFERENCES departments(id)
);

CREATE TABLE work_logs (
    id SERIAL PRIMARY KEY,
    employee_id INTEGER REFERENCES employees(id),
    work_date DATE,
    check_in TIME,
    check_out TIME,
    hours_worked NUMERIC(4,2)
);

CREATE TABLE vacations (
    id SERIAL PRIMARY KEY,
    employee_id INTEGER REFERENCES employees(id),
    start_date DATE,
    end_date DATE,
    vacation_type VARCHAR(50)
);

CREATE TABLE sick_leaves (
    id SERIAL PRIMARY KEY,
    employee_id INTEGER REFERENCES employees(id),
    start_date DATE,
    end_date DATE,
    diagnosis VARCHAR(100)
);