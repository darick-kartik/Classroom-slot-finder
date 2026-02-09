from db_config import get_connection

def generate_live_timetable():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("CALL generate_today_live()")
    conn.commit()

    print("Live timetable generated automatically")

    conn.close()

if __name__ == "__main__":
    generate_live_timetable()
