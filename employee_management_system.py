import sqlite3

# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('employee_management.db')
cursor = conn.cursor()

# Create table (if it doesn't exist)
cursor.execute('''CREATE TABLE IF NOT EXISTS employees (
                    employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    age INTEGER,
                    department TEXT,
                    position TEXT,
                    salary REAL,
                    hire_date DATE);''')

# Function to add an employee
def add_employee(name, age, department, position, salary, hire_date):
    cursor.execute('''INSERT INTO employees (name, age, department, position, salary, hire_date)
                      VALUES (?, ?, ?, ?, ?, ?)''', 
                      (name, age, department, position, salary, hire_date))
    conn.commit()

# Function to fetch all employees
def get_all_employees():
    cursor.execute('SELECT * FROM employees')
    return cursor.fetchall()

# Function to update employee's salary
def update_salary(employee_id, new_salary):
    cursor.execute('''UPDATE employees SET salary = ? WHERE employee_id = ?''', 
                      (new_salary, employee_id))
    conn.commit()

# Function to delete an employee
def delete_employee(employee_id):
    cursor.execute('''DELETE FROM employees WHERE employee_id = ?''', (employee_id,))
    conn.commit()

# Example usage
add_employee('John Doe', 30, 'HR', 'Manager', 50000, '2025-03-26')
employees = get_all_employees()
print(employees)

update_salary(1, 55000)
delete_employee(1)
