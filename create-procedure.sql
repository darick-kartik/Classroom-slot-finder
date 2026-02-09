DELIMITER $$

CREATE PROCEDURE generate_today_live()
BEGIN
    DECLARE today_day VARCHAR(20);

    SET today_day = DAYNAME(CURDATE());

    -- delete past + today's regular lectures
    DELETE FROM timetable_live
    WHERE date <= CURDATE()
    AND used_for = 'Lecture';

    -- insert today's regular lectures
    INSERT INTO timetable_live
    (class_name, subject, date, start_time, end_time, used_for, teacher_id, room_id)
    SELECT
        class_name,
        subject,
        CURDATE(),
        start_time,
        end_time,
        'Lecture',
        teacher_id,
        room_id
    FROM timetable_master
    WHERE day = today_day;
END$$

DELIMITER ;
