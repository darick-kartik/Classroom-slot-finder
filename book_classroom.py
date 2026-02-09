from db_config import get_connection

def book_classroom(
    class_name,
    subject,
    date,
    start_time,
    end_time,
    used_for,
    teacher_id,
    room_id
):
    conn = get_connection()
    cur = conn.cursor()

    #Conflict check

    conflict_query = """
    SELECT 1
    FROM timetable_live
    WHERE room_id = %s
      AND date = %s
      AND start_time < %s
      AND end_time   > %s
    LIMIT 1;
    """

    cur.execute(conflict_query, (room_id, date, end_time, start_time))
    conflict = cur.fetchone()

    if conflict:
        conn.close()
        return False, "Room already booked for this time slot."

    # Insert booking

    insert_query = """
    INSERT INTO timetable_live
    (class_name, subject, date, start_time, end_time, used_for, teacher_id, room_id)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s);
    """

    cur.execute(insert_query, (
        class_name,
        subject,
        date,
        start_time,
        end_time,
        used_for,
        teacher_id,
        room_id
    ))

    conn.commit()
    conn.close()

    return True, "Classroom booked successfully."


#TEST

if __name__ == "__main__":
    success, message = book_classroom(
        class_name="CSE-3A",
        subject="DBMS",
        date="2026-02-11",
        start_time="14:00:00",
        end_time="15:00:00",
        used_for="Extra Lecture",
        teacher_id=1,
        room_id=1
    )

    print(message)
