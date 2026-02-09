from db_config import get_connection

connection = get_connection()
cur = connection.cursor()

#Teacher Table


cur.execute("""
CREATE TABLE IF NOT EXISTS Teacher (
    teacher_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    department VARCHAR(50)
)
""")
connection.commit()
print("Teacher table is created")



#Teacher_Auth Table


cur.execute("""
CREATE TABLE IF NOT EXISTS Teacher_Auth (
    auth_id INT AUTO_INCREMENT PRIMARY KEY,
    teacher_id INT UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    last_update DATETIME,
    FOREIGN KEY (teacher_id) REFERENCES Teacher(teacher_id)
)
""")
connection.commit()
print("Teacher_Auth table is created")



#Password_Reset Table


cur.execute("""
CREATE TABLE IF NOT EXISTS Password_Reset (
    reset_id INT AUTO_INCREMENT PRIMARY KEY,
    teacher_id INT,
    otp VARCHAR(10),
    expiry_time DATETIME,
    used_flag BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (teacher_id) REFERENCES Teacher(teacher_id)
)
""")
connection.commit()
print("Password_Reset table is created")



#Classroom Table


cur.execute("""
CREATE TABLE IF NOT EXISTS Classroom (
    room_id INT AUTO_INCREMENT PRIMARY KEY,
    room_name VARCHAR(50) NOT NULL,
    capacity INT
)
""")
connection.commit()
print("Classroom table is created")



#Timetable_master Table


cur.execute("""
CREATE TABLE IF NOT EXISTS Timetable_master (
    tt_id INT AUTO_INCREMENT PRIMARY KEY,
    class_name VARCHAR(50),
    subject VARCHAR(50),
    day VARCHAR(20),
    start_time TIME,
    end_time TIME,
    teacher_id INT,
    room_id INT,
    FOREIGN KEY (teacher_id) REFERENCES Teacher(teacher_id),
    FOREIGN KEY (room_id) REFERENCES Classroom(room_id)
)
""")
connection.commit()
print("Timetable_master table is created")



#Timetable_live Table


cur.execute("""
CREATE TABLE IF NOT EXISTS Timetable_live (
    live_id INT AUTO_INCREMENT PRIMARY KEY,
    class_name VARCHAR(50),
    subject VARCHAR(50),
    date DATE,
    start_time TIME,
    end_time TIME,
    used_for VARCHAR(50),
    teacher_id INT,
    room_id INT,
    FOREIGN KEY (teacher_id) REFERENCES Teacher(teacher_id),
    FOREIGN KEY (room_id) REFERENCES Classroom(room_id)
)
""")
connection.commit()
print("Timetable_live table is created")

cur.execute("SHOW TABLES")
for t in cur:
    print(t)

