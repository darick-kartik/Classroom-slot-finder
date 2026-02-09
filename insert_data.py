from db_config import get_connection

connection = get_connection()
cur=connection.cursor()

#Inserting into Teacher

cur.execute("""
INSERT INTO teacher (name, email, department)
VALUES
('Amit Sharma', 'amit@college.edu', 'CSE'),
('Neha Verma', 'neha@college.edu', 'ECE')
""")
connection.commit()
print("Teacher data is inserted")

#Inserting into Classroom

cur.execute("""
INSERT INTO classroom (room_name, capacity)
VALUES
('CSE-101', 60),
('CSE-102', 50),
('ECE-201', 55)
""")
connection.commit()
print("Classroom data is inserted")


#Inerting into timetable_master
cur.execute("""
INSERT INTO timetable_master 
(class_name, subject, day, start_time, end_time, teacher_id, room_id)
VALUES
('CSE-3A', 'DBMS', 'Monday', '10:00:00', '11:00:00', 1, 1),
('CSE-3A', 'OS', 'Monday', '11:00:00', '12:00:00', 1, 2),
('ECE-2B', 'Signals', 'Monday', '10:00:00', '11:00:00', 2, 3)
""")

connection.commit()
print("Timetable_master data inserted")


#Inserting into timetable_live


cur.execute("""
INSERT INTO timetable_live
(class_name, subject, date, start_time, end_time, used_for, teacher_id, room_id)
VALUES
('CSE-3A', 'DBMS', '2026-02-10', '10:00:00', '11:00:00', 'Lecture', 1, 1),
('ECE-2B', 'Signals', '2026-02-10', '10:00:00', '11:00:00', 'Lecture', 2, 3)
""")

connection.commit()
print("Timetable_live data is inserted")

connection.close()
