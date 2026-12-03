#StudentPage.py
from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QWidget
import db
from TimeFormatter import format_time

class Faculty(QWidget):
    def __init__(self):
        super().__init__()
        ui_file = Path(__file__).resolve().with_name("FacultyPage.ui")
        uic.loadUi(str(ui_file), self)

    def set_faculty_name(self):
        print(self.thisUserID)
        # query for student name

        rows = db.fetch("SELECT name FROM Faculty WHERE id = %s", (self.thisUserID,))
        name = rows[0]["name"] if rows else None

        self.nameLabel.setText(name)


    def set_upcoming_events(self):

        for i in range(5):
            nameLabel = getattr(self, f"clubName_{i}")
            dateLabel = getattr(self, f"eventDay_{i}")
            timeLabel = getattr(self, f"eventTime_{i}")

            nameLabel.setText("")
            dateLabel.setText("")
            timeLabel.setText("")

        #Large sql query to collect the 5 upcoming events/meetings
        upcoming_events = db.fetch("SELECT e.clubName, e.eventDate AS day, e.startTime, e.endTime, " \
        "'Event' AS kind, NULL AS classroom " \
        "FROM Events e " \
        "JOIN Advise m ON m.clubName = e.clubName " \
        "WHERE m.facultyID = %s " \
        "AND m.adviseYear = YEAR(CURDATE()) - (MONTH(CURDATE()) < 8) " \
        "AND TIMESTAMP(e.eventDate, e.startTime) >= NOW() " \
        "UNION ALL " \
        "SELECT mt.clubName, mt.meetingDate, mt.startTime, mt.endTime, " \
        "'Meeting', mt.classroom " \
        "FROM Meetings mt " \
        "JOIN Advise m ON m.clubName = mt.clubName " \
        "WHERE m.facultyID = %s " \
        "AND m.adviseYear = YEAR(CURDATE()) - (MONTH(CURDATE()) < 8) " \
        "AND TIMESTAMP(mt.meetingDate, mt.startTime) >= NOW() " \
        "ORDER BY day, startTime " \
        "LIMIT 5; ", (self.thisUserID, self.thisUserID))

        # loop through each record in the cursor filling the 5 upcoming event slots
        for i in range(0, len(upcoming_events)):
            nameLabel = getattr(self, f"clubName_{i}")
            dateLabel = getattr(self, f"eventDay_{i}")
            timeLabel = getattr(self, f"eventTime_{i}")

            if i < len(upcoming_events):
                row = upcoming_events[i]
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
        clubs = db.fetch("SELECT clubName " \
        "FROM Advise " \
        "WHERE FacultyID = %s " \
        "AND adviseYear = YEAR(CURDATE()) - (MONTH(CURDATE()) < 8) " \
        "ORDER BY clubName;", (self.thisUserID,),)

        for row in clubs:
            self.clubList.addItem(row["clubName"])


    def set_other_clubs_list(self):

        self.otherClubList.clear()

        rows = db.fetch("SELECT c.name AS clubName " \
        "FROM Club c " \
        "WHERE NOT EXISTS " \
        "(SELECT 1 " \
        "FROM Advise m " \
        "WHERE m.clubName = c.name " \
        "AND m.facultyID = %s " \
        "AND m.adviseYear = YEAR(CURDATE()) - (MONTH(CURDATE()) < 8)) " \
        "ORDER BY c.name;", (self.thisUserID,),)

        for row in rows:
            self.otherClubList.addItem(row["clubName"])

    def set_user_id(self, user_id):
        self.thisUserID = user_id


            


