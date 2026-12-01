#StudentPage.py
from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QWidget

class Student(QWidget):
    def __init__(self):
        super().__init__()
        ui_file = Path(__file__).resolve().with_name("StudentPage.ui")
        uic.loadUi(str(ui_file), self)

    def set_upcoming_events(self):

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
        for i in range(0, len(clubs)):
            nameLabel = getattr(self, f"clubName_{i}")
            dateLabel = getattr(self, f"eventDay_{i}")
            timeLabel = getattr(self, f"eventTime_{i}")

            nameLabel.setText(clubs[i][0])
            dateLabel.setText(clubs[i][1])
            timeLabel.setText(f"{clubs[i][2]} - {clubs[i][3]}")

    def set_my_clubs_list(self):

        self.clubList.clear()

        # query for clubs this student is a member of
        # cursor.execute("SELECT m.clubName, f.name AS advisor
        #                 FROM Member AS m
        #                 JOIN Advise AS a ON a.clubName = m.clubName
        #                 JOIN Faculty AS f ON f.id = a.facultyID
        #                 WHERE m.studentID = ?;")
        clubs = [
            ["Chess Club", "Dr. Morgan"],
            ["Book Club", "Professor Chen"],
            ["Art Club", "Dr. Rivera"],
            ["Drama Club", "Professor Brooks"],
            ["Science Club", "Dr. Patel"],
        ]

        for row in clubs:
            self.clubList.addItem(f"{row[0]} - {row[1]}")
            

    def set_other_clubs_list(self):

        self.otherClubList.clear()

        # query for clubs this student is NOT a member of
        #cursor.execute("SELECT a.clubName, f.name AS advisor
        #               FROM Advise AS a
        #                JOIN Faculty AS f ON f.id = a.facultyID
        #                WHERE NOT EXISTS (
        #                SELECT 1
        #                FROM Member AS m
        #                WHERE m.clubName = a.clubName
        #               AND m.studentID = ?)

        otherClubs = [
            ["Robotics Club", "Dr. Lucia"],
            ["DnD Club", "Professor Jason"],
        ]

        for row in otherClubs:
            self.otherClubList.addItem(f"{row[0]} - {row[1]}")


            


