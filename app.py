# 1. นำเข้าสิ่งที่จำเป็นจาก Flask
from flask import Flask, render_template, request, redirect, url_for

# 2. สร้าง instance ของ Flask application
app = Flask(__name__)

# 3. สร้างฐานข้อมูลจำลอง (ในชีวิตจริงอาจจะเป็น Database จริงๆ)
# ใน Monolith ทุกส่วนของโค้ดจะเข้าถึงข้อมูลนี้ได้โดยตรง
todos = [
    {"id": 1, "task": "เรียนรู้ Python Monolith", "done": True},
    {"id": 2, "task": "สร้าง To-Do List App", "done": False}
]
# ตัวนับ ID เพื่อให้ไม่ซ้ำกัน
next_id = 3 

# =======================================================
#               ส่วนจัดการ Routing และ Logic
# =======================================================

# 4. สร้าง Route สำหรับหน้าแรก (Read)
@app.route('/')
def index():
    # ฟังก์ชันนี้จะดึงข้อมูล todos ทั้งหมดแล้วส่งไปแสดงผลที่หน้า index.html
    return render_template('index.html', todos=todos)

# 5. สร้าง Route สำหรับการเพิ่ม To-Do (Create)
@app.route('/add', methods=['POST'])
def add_todo():
    global next_id # บอกว่าจะใช้ตัวแปร next_id จากข้างนอก
    
    # รับข้อมูลจากฟอร์มที่ผู้ใช้กรอกเข้ามา
    task_name = request.form.get('task')
    
    if task_name: # ตรวจสอบว่าผู้ใช้กรอกข้อความมาหรือไม่
        new_todo = {
            "id": next_id,
            "task": task_name,
            "done": False
        }
        todos.append(new_todo)
        next_id += 1
        
    # หลังจากเพิ่มเสร็จ ให้วิ่งกลับไปที่หน้าแรก
    return redirect(url_for('index'))

# 6. สร้าง Route สำหรับการลบ To-Do (Delete)
@app.route('/delete/<int:todo_id>')
def delete_todo(todo_id):
    global todos
    # หา task ที่มี id ตรงกับที่ส่งมาแล้วลบออกจาก list
    todos = [todo for todo in todos if todo['id'] != todo_id]
    
    # หลังจากลบเสร็จ ให้วิ่งกลับไปที่หน้าแรก
    return redirect(url_for('index'))

# 7. ทำให้แอปพลิเคชันรันเมื่อสั่ง `python app.py`
if __name__ == '__main__':
    app.run(port=5000, debug=True)