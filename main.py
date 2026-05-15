import random
import pandas as pd
import matplotlib.pyplot as plt

from faker import Faker
from sqlalchemy import create_engine
from sqlalchemy import text

DB_USER = "postgres"
DB_PASSWORD = "8525"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "work_analytics"

engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

with engine.begin() as conn:
    conn.execute(text("TRUNCATE TABLE sick_leaves RESTART IDENTITY CASCADE;"))
    conn.execute(text("TRUNCATE TABLE vacations RESTART IDENTITY CASCADE;"))
    conn.execute(text("TRUNCATE TABLE work_logs RESTART IDENTITY CASCADE;"))
    conn.execute(text("TRUNCATE TABLE employees RESTART IDENTITY CASCADE;"))
    conn.execute(text("TRUNCATE TABLE departments RESTART IDENTITY CASCADE;"))

fake = Faker()

departments_data = [
    {"id": 1, "name": "HR"},
    {"id": 2, "name": "IT"},
    {"id": 3, "name": "Finance"},
    {"id": 4, "name": "Marketing"},
    {"id": 5, "name": "Sales"}
]

departments_df = pd.DataFrame(departments_data)

positions = [
    "Manager",
    "Developer",
    "Analyst",
    "Designer",
    "HR Specialist"
]

employees = []

for i in range(200):
    employees.append({
        "full_name": fake.name(),
        "position": random.choice(positions),
        "salary": random.randint(200000, 800000),
        "hire_date": fake.date_between(
            start_date='-5y',
            end_date='today'
        ),
        "department_id": random.randint(1, 5)
    })

employees_df = pd.DataFrame(employees)

work_logs = []

for i in range(1000):

    check_in_hour = random.randint(8, 10)
    check_out_hour = random.randint(17, 22)

    hours_worked = check_out_hour - check_in_hour

    work_logs.append({
        "employee_id": random.randint(1, 200),
        "work_date": fake.date_this_year(),
        "check_in": f"{check_in_hour}:00",
        "check_out": f"{check_out_hour}:00",
        "hours_worked": hours_worked
    })

work_logs_df = pd.DataFrame(work_logs)

vacations = []

vacation_types = [
    "Paid",
    "Unpaid",
    "Study"
]

for i in range(100):

    start_date = fake.date_this_year()
    end_date = fake.date_this_year()

    vacations.append({
        "employee_id": random.randint(1, 200),
        "start_date": start_date,
        "end_date": end_date,
        "vacation_type": random.choice(vacation_types)
    })

vacations_df = pd.DataFrame(vacations)

diagnoses = [
    "Flu",
    "Cold",
    "Stress",
    "Headache",
    "Infection"
]

sick_leaves = []

for i in range(100):

    sick_leaves.append({
        "employee_id": random.randint(1, 200),
        "start_date": fake.date_this_year(),
        "end_date": fake.date_this_year(),
        "diagnosis": random.choice(diagnoses)
    })

sick_leaves_df = pd.DataFrame(sick_leaves)

departments_df.to_sql(
    "departments",
    engine,
    if_exists="append",
    index=False
)

employees_df.to_sql(
    "employees",
    engine,
    if_exists="append",
    index=False
)

work_logs_df.to_sql(
    "work_logs",
    engine,
    if_exists="append",
    index=False
)

vacations_df.to_sql(
    "vacations",
    engine,
    if_exists="append",
    index=False
)

sick_leaves_df.to_sql(
    "sick_leaves",
    engine,
    if_exists="append",
    index=False
)

print("Данные успешно загружены!")

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# -------------------------
# 1. Переработки
# -------------------------

overtime_query = """
SELECT
    employee_id,
    SUM(hours_worked - 8) AS overtime_hours
FROM work_logs
WHERE hours_worked > 8
GROUP BY employee_id
ORDER BY overtime_hours DESC
LIMIT 10;
"""

overtime_df = pd.read_sql(overtime_query, engine)

overtime_df = overtime_df.sort_values("overtime_hours", ascending=False)

axes[0].bar(
    overtime_df["employee_id"].astype(str),
    overtime_df["overtime_hours"]
)
axes[0].set_title("Переработки")
axes[0].set_xlabel("ID")
axes[0].set_ylabel("Часы")
axes[0].tick_params(axis='x', rotation=45)

# -------------------------
# 2. Больничные
# -------------------------

sick_query = """
SELECT
    employee_id,
    COUNT(*) AS sick_days
FROM sick_leaves
GROUP BY employee_id
ORDER BY sick_days DESC
LIMIT 10;
"""

sick_df = pd.read_sql(sick_query, engine)

sick_df = sick_df.sort_values("sick_days", ascending=False)

axes[1].bar(
    sick_df["employee_id"].astype(str),
    sick_df["sick_days"]
)
axes[1].set_title("Больничные")
axes[1].set_xlabel("ID")
axes[1].set_ylabel("Дни")
axes[1].tick_params(axis='x', rotation=45)

# -------------------------
# 3. Отпуска
# -------------------------

vacation_query = """
SELECT
    employee_id,
    COUNT(*) AS vacation_count
FROM vacations
GROUP BY employee_id
ORDER BY vacation_count DESC
LIMIT 10;
"""

vacation_df = pd.read_sql(vacation_query, engine)

vacation_df = vacation_df.sort_values("vacation_count", ascending=False)

axes[2].bar(
    vacation_df["employee_id"].astype(str),
    vacation_df["vacation_count"]
)
axes[2].set_title("Отпуска")
axes[2].set_xlabel("ID")
axes[2].set_ylabel("Кол-во")
axes[2].tick_params(axis='x', rotation=45)

# -------------------------
# Общий layout
# -------------------------

plt.suptitle("HR Analytics Dashboard", fontsize=16)
plt.tight_layout()
plt.show()