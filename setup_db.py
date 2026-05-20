import sqlite3
import os
from datetime import date

# --- ส่วนที่เพิ่มเข้ามา: บังคับหาพาร์ท (Path) ปัจจุบันของไฟล์นี้ ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, 'Smart_Office.db')

def init_db():
    # ใช้ db_path แทนการพิมพ์ชื่อไฟล์เฉยๆ
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # --- 1. สร้าง 5 ตาราง ---
    cursor.execute('''CREATE TABLE IF NOT EXISTS Departments (Dept_ID INTEGER PRIMARY KEY AUTOINCREMENT, Dept_Name TEXT NOT NULL UNIQUE)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS Employees (Emp_ID INTEGER PRIMARY KEY AUTOINCREMENT, Emp_Name TEXT NOT NULL, Dept_ID INTEGER, FOREIGN KEY (Dept_ID) REFERENCES Departments(Dept_ID))''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS Rooms (Room_ID INTEGER PRIMARY KEY AUTOINCREMENT, Room_Number TEXT NOT NULL UNIQUE, Floor INTEGER NOT NULL)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS Assets (Asset_ID INTEGER PRIMARY KEY AUTOINCREMENT, Asset_Name TEXT NOT NULL, Room_ID INTEGER, Status TEXT DEFAULT 'Active', FOREIGN KEY (Room_ID) REFERENCES Rooms(Room_ID))''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS Maintenance_Requests (Request_ID INTEGER PRIMARY KEY AUTOINCREMENT, Asset_ID INTEGER, Emp_ID INTEGER, Issue_Description TEXT NOT NULL, Request_Date DATE DEFAULT (date('now')), Status TEXT DEFAULT 'Pending', FOREIGN KEY (Asset_ID) REFERENCES Assets(Asset_ID), FOREIGN KEY (Emp_ID) REFERENCES Employees(Emp_ID))''')

    # --- 2. เพิ่มข้อมูลจำลอง (Mock Data) ---
    
    # Departments (10 records)
    departments = [('HR',), ('IT',), ('Marketing',), ('Finance',), ('Operations',), ('Sales',), ('Customer Support',), ('Legal',), ('R&D',), ('Management',)]
    cursor.executemany('INSERT OR IGNORE INTO Departments (Dept_Name) VALUES (?)', departments)

    # Employees (15 records)
    employees = [('Somchai', 1), ('Somsri', 2), ('Mana', 3), ('Manee', 4), ('Piti', 5), ('Chujai', 6), ('Veera', 7), ('Suda', 8), ('Wichai', 9), ('Sunee', 10), ('Kanya', 2), ('Niran', 2), ('Anong', 3), ('Mongkol', 5), ('Ratana', 1)]
    cursor.executemany('INSERT OR IGNORE INTO Employees (Emp_Name, Dept_ID) VALUES (?, ?)', employees)

    # Rooms (10 records)
    rooms = [('101', 1), ('102', 1), ('201', 2), ('202', 2), ('301', 3), ('302', 3), ('401', 4), ('402', 4), ('501', 5), ('Meeting Room A', 1)]
    cursor.executemany('INSERT OR IGNORE INTO Rooms (Room_Number, Floor) VALUES (?, ?)', rooms)

    # Assets (15 records)
    assets = [('Projector Epson', 10), ('Air Conditioner 18000 BTU', 1), ('Air Conditioner 18000 BTU', 2), ('Laser Printer Brother', 3), ('Desktop PC Dell', 3), ('Desktop PC Dell', 4), ('Water Dispenser', 5), ('Coffee Machine', 5), ('Whiteboard', 10), ('Cisco Router', 4), ('Network Switch', 4), ('Smart TV 55 inch', 10), ('Ergonomic Chair', 1), ('Office Desk', 1), ('Paper Shredder', 2)]
    cursor.executemany('INSERT OR IGNORE INTO Assets (Asset_Name, Room_ID) VALUES (?, ?)', assets)

    # Maintenance Requests (12 records)
    requests = [
        (1, 1, 'Projector lamp is broken, no display.', '2026-05-18', 'Pending'),
        (2, 2, 'Air con is leaking water onto the floor.', '2026-05-19', 'Pending'),
        (4, 3, 'Printer paper jam error, cannot clear.', '2026-05-17', 'Completed'),
        (10, 2, 'Internet dropping frequently on this router.', '2026-05-19', 'Pending'),
        (7, 5, 'Hot water side is not heating.', '2026-05-15', 'Completed'),
        (8, 1, 'Coffee machine needs descaling, warning light is on.', '2026-05-18', 'Pending'),
        (12, 10, 'Remote control for TV is unresponsive.', '2026-05-19', 'Pending'),
        (3, 4, 'Air con not blowing cold air.', '2026-05-16', 'Completed'),
        (5, 11, 'PC randomly shuts down.', '2026-05-19', 'Pending'),
        (13, 1, 'Wheel on the chair is broken.', '2026-05-19', 'Pending'),
        (15, 6, 'Shredder is making a loud grinding noise.', '2026-05-18', 'Pending'),
        (9, 2, 'Whiteboard wheels are locked and stuck.', '2026-05-10', 'Completed')
    ]
    cursor.executemany('INSERT OR IGNORE INTO Maintenance_Requests (Asset_ID, Emp_ID, Issue_Description, Request_Date, Status) VALUES (?, ?, ?, ?, ?)', requests)

    conn.commit()
    conn.close()
    print(f"สำเร็จ! สร้างไฟล์ฐานข้อมูลไว้ที่: {db_path}")

if __name__ == '__main__':
    init_db()