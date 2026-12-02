#StudentPage.py
from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QWidget
import db

def format_time(td):
    minutes = int(td.total_seconds()) // 60
    hour, minute = divmod(minutes, 60)
    suffix = "AM" if hour % 24 < 12 else "PM"
    return f"{(hour % 12) or 12}:{minute:02d} {suffix}"

class Student(QWidget):
    def __init__(self):
        super().__init__()
        ui_file = Path(__file__).resolve().with_name("StudentPage.ui")
        uic.loadUi(str(ui_file), self)

    def set_student_name(self):
        print(self.thisUserID)
        # query for student name

        rows = db.fetch("SELECT name FROM Student WHERE id = %s", (self.thisUserID,))
        name = rows[0]["name"] if rows else None

        self.nameLabel.setText(name)


    def set_upcoming_events(self):

        #Large sql query to collect the 5 upcoming events/meetings
        rows = db.fetch("SELECT e.clubName, e.eventDate AS day, e.startTime, e.endTime, " \
        "'Event' AS kind, NULL AS classroom " \
        "FROM Events e " \
        "JOIN Member m ON m.clubName = e.clubName " \
        "WHERE m.studentID = %s " \
        "AND m.memberYear = YEAR(CURDATE()) - (MONTH(CURDATE()) < 8) " \
        "AND TIMESTAMP(e.eventDate, e.startTime) >= NOW() " \
        "UNION ALL " \
        "SELECT mt.clubName, mt.meetingDate, mt.startTime, mt.endTime, " \
        "'Meeting', mt.classroom " \
        "FROM Meetings mt " \
        "JOIN Member m ON m.clubName = mt.clubName " \
        "WHERE m.studentID = %s " \
        "AND m.memberYear = YEAR(CURDATE()) - (MONTH(CURDATE()) < 8) " \
        "AND TIMESTAMP(mt.meetingDate, mt.startTime) >= NOW() " \
        "ORDER BY day, startTime " \
        "LIMIT 5; ", (self.thisUserID, self.thisUserID))

        # query for the 5 next upcoming events 
        # cursor.execute("SELECT clubName, meetingDate, startTime, endTime
        #                 FROM Events
        #                 WHERE do some sort of join with Member and see which clubs this student is apart of")
        clubs = [
            ["Chess Club", "2026-12-01", "15:00", "16:00"],
            ["Book Club",  "2026-12-02", "16:00", "17:00"],
            ["Art Club",   "2026-12-03", "14:00", "15:30"],
            ["Drama Club", "2026-12-04", "15:30", "17:00"],
            ["Science Club", "2026-12-05", "13:00", "14:00"],
        ]

        # loop through each record in the cursor filling the 5 upcoming event slots
        for i in range(0, len(rows)):
            nameLabel = getattr(self, f"clubName_{i}")
            dateLabel = getattr(self, f"eventDay_{i}")
            timeLabel = getattr(self, f"eventTime_{i}")

            if i < len(rows):
                row = rows[i]
                nameLabel.setText(f"{row['clubName']} ({row['kind']})")
                dateLabel.setText(row["day"].strftime("%a, %b %d"))
                timeLabel.setText(
                    f"{format_time(row['startTime'])} - {format_time(row['endTime'])}"
                )
            else:
                # No row for this slot, so blank it out
                nameLabel.setText("")
                dateLabel.setText("")
                timeLabel.setText("")

    def set_my_clubs_list(self):

        self.clubList.clear()

        #Query to get the clubnames of a given user
        rows = db.fetch("SELECT clubName " \
        "FROM Member " \
        "WHERE studentID = %s " \
        "AND memberYear = YEAR(CURDATE()) - (MONTH(CURDATE()) < 8) " \
        "ORDER BY clubName;", (self.thisUserID,),)

        for row in rows:
            self.clubList.addItem(row["clubName"])


    def set_other_clubs_list(self):

        self.otherClubList.clear()

        rows = db.fetch("SELECT c.name AS clubName " \
        "FROM Club c " \
        "WHERE NOT EXISTS " \
        "(SELECT 1 " \
        "FROM Member m " \
        "WHERE m.clubName = c.name " \
        "AND m.studentID = %s " \
        "AND m.memberYear = YEAR(CURDATE()) - (MONTH(CURDATE()) < 8)) " \
        "ORDER BY c.name;", (self.thisUserID,),)

        for row in rows:
            self.otherClubList.addItem(row["clubName"])


            


