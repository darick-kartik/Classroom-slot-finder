from db_config import get_connection

def find_free_classrooms(date, start_time, end_time):
    conn = get_connection()
    cur = conn.cursor()

    query = """
    SELECT c.room_id, c.room_name, c.capacity
    FROM classroom c
    WHERE c.room_id NOT IN (
        SELECT tl.room_id
        FROM timetable_live tl
        WHERE tl.date = %s
          AND tl.start_time < %s
          AND tl.end_time   > %s
    );
    """

    cur.execute(query, (date, end_time, start_time))
    results = cur.fetchall()

    conn.close()
    return results


if __name__ == "__main__":
    
    # example test
    date = input("Enter date (YYYY-MM-DD): ")
    start_time = input("Enter start time (HH:MM:SS): ")
    end_time = input("Enter end time (HH:MM:SS): ")

    free_rooms = find_free_classrooms(date, start_time, end_time)

    if not free_rooms:
        print("No classrooms are free for this slot.")
    else:
        print("Free Classrooms:")
        for r in free_rooms:
            print(f"Room: {r[1]} | Capacity: {r[2]}")
