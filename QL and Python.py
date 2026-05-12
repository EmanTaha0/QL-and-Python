

import sqlite3

# CONNECT TO DATABASE

db = sqlite3.connect("employees.db")
cursor = db.cursor()


# CREATE TABLES

cursor.execute("""
CREATE TABLE IF NOT EXISTS Employee (
    EmployeeID INTEGER PRIMARY KEY,
    Name TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Pay (
    EmployeeID INTEGER,
    Year INTEGER,
    Earnings REAL,
    PRIMARY KEY (EmployeeID, Year)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS SocialSecurityMin (
    Year INTEGER PRIMARY KEY,
    Minimum REAL
)
""")


# Employee.txt
with open("Employee.txt", "r") as f:
    f.readline()  
    for line in f:
        emp_id, name = line.strip().split(",")
        cursor.execute(
            "INSERT OR IGNORE INTO Employee (EmployeeID, Name) VALUES (?, ?)",
            (int(emp_id), name.strip())
        )

# Pay.txt
with open("Pay.txt", "r") as f:
    f.readline()
    for line in f:
        emp_id, year, earnings = line.strip().split(",")
        cursor.execute(
            "INSERT OR IGNORE INTO Pay (EmployeeID, Year, Earnings) VALUES (?, ?, ?)",
            (int(emp_id), int(year), float(earnings))
        )

# SocialSecurityMinimum.txt
with open("SocialSecurityMinimum.txt", "r") as f:
    f.readline()
    for line in f:
        year, minimum = line.strip().split(",")
        cursor.execute(
            "INSERT OR IGNORE INTO SocialSecurityMin (Year, Minimum) VALUES (?, ?)",
            (int(year), float(minimum))
        )

db.commit()





print("\nEmployeeID | Name             | Year | Earnings    | Minimum     | Qualifies")
print("-------------------------------------------------------------------------------")

cursor.execute("""
SELECT 
    Employee.EmployeeID,
    Employee.Name,
    Pay.Year,
    Pay.Earnings,
    SocialSecurityMin.Minimum
FROM Employee
JOIN Pay ON Employee.EmployeeID = Pay.EmployeeID
JOIN SocialSecurityMin ON Pay.Year = SocialSecurityMin.Year
ORDER BY Employee.EmployeeID, Pay.Year;
""")

rows = cursor.fetchall()

for emp_id, name, year, earnings, minimum in rows:
    qualifies = "Yes" if earnings >= minimum else "No"
    print(f"{emp_id:<10} | {name:<15} | {year:<4} | {earnings:<11.2f} | {minimum:<11.2f} | {qualifies}")

db.close()
