from db_config import get_connection

def shift_class(
    date,
    room_id,
    old_start,
    old_end,
    new_start,
    new_end
):
    conn = get_connection()
    cur = conn.cursor()

    #Conflict check (ignore current class)

    conflict_query = """
    SELECT 1
    FROM timetable_live
    WHERE room_id = %s
      AND date = %s
      AND start_time < %s
      AND end_time   > %s
      AND NOT (start_time = %s AND end_time = %s)
    LIMIT 1;
    """

    cur.execute(conflict_query, (
        room_id, date,
        new_end, new_start,
        old_start, old_end
    ))

    if cur.fetchone():
        conn.close()
        return False, " Cannot shift: time slot already occupied."

    #Update timing

    update_query = """
    UPDATE timetable_live
    SET start_time = %s,
        end_time   = %s
    WHERE room_id = %s
      AND date = %s
      AND start_time = %s
      AND end_time = %s;
    """

    cur.execute(update_query, (
        new_start, new_end,
        room_id, date,
        old_start, old_end
    ))

    conn.commit()
    conn.close()
    return True, "Class shifted successfully."


#TEST

if __name__ == "__main__":
    ok, msg = shift_class(
        date="2026-02-10",
        room_id=1,
        old_start="16:00:00",
        old_end="17:00:00",
        new_start="09:00:00",
        new_end="10:00:00"
    )
    print(msg)
