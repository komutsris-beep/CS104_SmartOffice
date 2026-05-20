from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

# ตั้งค่าให้ Flask หาไฟล์ฐานข้อมูลเจอเสมอ ไม่ว่าจะรันจากที่ไหน
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, 'Smart_Office.db')

def get_db_connection():
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row # ให้ดึงข้อมูลมาเป็นชื่อคอลัมน์ได้เลย
    return conn

# หน้าแรก Dashboard (ดึงข้อมูล 3 ตารางมา JOIN กัน)
@app.route('/')
def dashboard():
    conn = get_db_connection()
    # SQL JOIN: ดึงใบแจ้งซ่อม + ชื่ออุปกรณ์ + ชื่อพนักงาน + ชื่อห้อง
    query = '''
        SELECT 
            r.Request_ID, 
            a.Asset_Name, 
            rm.Room_Number, 
            e.Emp_Name, 
            r.Issue_Description, 
            r.Request_Date, 
            r.Status
        FROM Maintenance_Requests r
        JOIN Assets a ON r.Asset_ID = a.Asset_ID
        JOIN Employees e ON r.Emp_ID = e.Emp_ID
        JOIN Rooms rm ON a.Room_ID = rm.Room_ID
        ORDER BY r.Request_ID DESC
    '''
    requests_data = conn.execute(query).fetchall()
    conn.close()
    
    return render_template('dashboard.html', requests=requests_data)
# --- ส่วนที่เพิ่มใหม่: ระบบเพิ่มใบแจ้งซ่อม (Create) ---
@app.route('/add', methods=['GET', 'POST'])
def add_request():
    conn = get_db_connection()
    
    # ถ้ามีการกดปุ่ม Submit ฟอร์ม (ส่งข้อมูลมา)
    if request.method == 'POST':
        asset_id = request.form['asset_id']
        emp_id = request.form['emp_id']
        issue = request.form['issue_description']
        
        # บันทึกข้อมูลลงฐานข้อมูล (วันที่และสถานะจะถูกตั้งค่าอัตโนมัติ)
        conn.execute('''
            INSERT INTO Maintenance_Requests (Asset_ID, Emp_ID, Issue_Description)
            VALUES (?, ?, ?)
        ''', (asset_id, emp_id, issue))
        conn.commit()
        conn.close()
        
        # บันทึกเสร็จให้เด้งกลับไปหน้า Dashboard
        return redirect(url_for('dashboard'))
    
    # ถ้าเปิดหน้าเว็บเฉยๆ (GET) ให้ดึงรายชื่ออุปกรณ์และพนักงานไปทำ Dropdown
    assets = conn.execute('''
        SELECT a.Asset_ID, a.Asset_Name, r.Room_Number 
        FROM Assets a JOIN Rooms r ON a.Room_ID = r.Room_ID
    ''').fetchall()
    
    employees = conn.execute('SELECT Emp_ID, Emp_Name FROM Employees').fetchall()
    conn.close()
    
    return render_template('add_request.html', assets=assets, employees=employees)
# --- U: Update (เปลี่ยนสถานะเป็น ซ่อมเสร็จแล้ว) ---
@app.route('/complete/<int:req_id>')
def complete_request(req_id):
    conn = get_db_connection()
    conn.execute('''
        UPDATE Maintenance_Requests 
        SET Status = 'Completed' 
        WHERE Request_ID = ?
    ''', (req_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('dashboard'))

# --- D: Delete (ลบใบแจ้งซ่อม) ---
@app.route('/delete/<int:req_id>')
def delete_request(req_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM Maintenance_Requests WHERE Request_ID = ?', (req_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('dashboard'))    
if __name__ == '__main__':
    # รันเซิร์ฟเวอร์เว็บ
    app.run(debug=True)