#AdminPage.py
from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox, QInputDialog
from datetime import date
import db
from TimeFormatter import format_time
from ConfirmationDialog import ConfirmationDialog

class Admin(QWidget):
    def __init__(self):
        super().__init__()
        ui_file = Path(__file__).resolve().with_name("AdminPage.ui")
        uic.loadUi(str(ui_file), self)

        # pull the current school year and parse up to august
        today = date.today()
        if today.month >= 8:
            schoolYear = today.year
        else:
            schoolYear = today.year - 1
        self.yearSpin.setValue(schoolYear)

        # Buttons on this page
        # (Log Out and clicking a club change pages, so MainWindow connects those)
        self.yearSpin.valueChanged.connect(
            lambda: self.set_club_table()
        )
        self.createClubButton.clicked.connect(
            lambda: self.create_club()
        )
        self.userTypeCombo.currentIndexChanged.connect(
            lambda: self.set_user_table()
        )
        self.userSearchEdit.textChanged.connect(
            lambda: self.set_user_table()
        )
        self.addUserButton.clicked.connect(
            lambda: self.add_user()
        )
        self.deleteUserButton.clicked.connect(
            lambda: self.delete_user()
        )


    # Called by MainWindow every time the admin page is shown
    def refresh(self):
        self.set_upcoming_events()
        self.set_club_table()
        self.set_user_table()

    def set_user_id(self, user_id):
        self.thisUserID = user_id

    # Runs an INSERT or DELETE. If MySQL rejects it, show the error instead of crashing.
    def run_sql(self, sql, params):
        try:
            db.execute(sql, params)
        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))


    #
    # Upcoming events
    #

    # Same as the student page, but shows every club
    def set_upcoming_events(self):
        events = db.fetch("SELECT clubName, eventDate AS day, startTime, endTime, 'Event' AS kind " \
        "FROM Events " \
        "WHERE TIMESTAMP(eventDate, startTime) >= NOW() " \
        "UNION ALL " \
        "SELECT clubName, meetingDate, startTime, endTime, 'Meeting' " \
        "FROM Meetings " \
        "WHERE TIMESTAMP(meetingDate, startTime) >= NOW() " \
        "ORDER BY day, startTime " \
        "LIMIT 5;")

        for i in range(5):
            nameLabel = getattr(self, f"clubName_{i}")
            dateLabel = getattr(self, f"eventDay_{i}")
            timeLabel = getattr(self, f"eventTime_{i}")

            if i < len(events):
                event = events[i]
                nameLabel.setText(event["clubName"] + " (" + event["kind"] + ")")
                dateLabel.setText(event["day"].strftime("%a, %b %d"))
                timeLabel.setText(format_time(event["startTime"]) + " - " + format_time(event["endTime"]))
            else:
                # no event for this card so clear it
                nameLabel.setText("")
                dateLabel.setText("")
                timeLabel.setText("")


    #
    # Manage Clubs tab
    #

    # Show every club and its advisor for the year in the year box
    def set_club_table(self):
        clubs = db.fetch("SELECT c.name AS clubName, f.name AS advisor " \
        "FROM Club c " \
        "LEFT JOIN Advise a ON a.clubName = c.name AND a.adviseYear = %s " \
        "LEFT JOIN Faculty f ON f.id = a.facultyID " \
        "ORDER BY c.name;", (self.yearSpin.value(),))

        self.clubTable.setRowCount(len(clubs))
        for i in range(len(clubs)):
            advisor = clubs[i]["advisor"]
            if advisor is None:
                advisor = "(no advisor)"
            self.clubTable.setItem(i, 0, QTableWidgetItem(clubs[i]["clubName"]))
            self.clubTable.setItem(i, 1, QTableWidgetItem(advisor))

    def create_club(self):
        name, ok = QInputDialog.getText(self, "Create Club", "Club name:")
        if not ok or name == "":
            return

        description, ok = QInputDialog.getText(self, "Create Club", "Description:")
        if not ok:
            return

        self.run_sql("INSERT INTO Club (name, clubDescription) VALUES (%s, %s);", (name, description))
        self.set_club_table()


    #
    # Club page admin buttons
    # (MainWindow will call these with the club that is open)
    #

    def delete_club(self, clubName):
        dialog = ConfirmationDialog("Delete " + clubName + " and everything in it?")
        if dialog.exec() != 1:
            return

        # delete everything that uses the club first, then the club
        self.run_sql("DELETE FROM Member WHERE clubName = %s;", (clubName,))
        self.run_sql("DELETE FROM Advise WHERE clubName = %s;", (clubName,))
        self.run_sql("DELETE FROM Events WHERE clubName = %s;", (clubName,))
        self.run_sql("DELETE FROM Meetings WHERE clubName = %s;", (clubName,))
        self.run_sql("DELETE FROM Club WHERE name = %s;", (clubName,))

    def assign_advisor(self, clubName, year):
        # make a dropdown list like "200000001 - Dr. Margaret Holloway"
        faculty = db.fetch("SELECT id, name FROM Faculty ORDER BY name;")
        choices = []
        for f in faculty:
            choices.append(f["id"] + " - " + f["name"])

        choice, ok = QInputDialog.getItem(self, "Assign Advisor", "Advisor:", choices, 0, False)
        if not ok:
            return
        facultyID = choice[:9]   # the first 9 characters are the ID

        # a club can only have one advisor per year, so remove the old one first
        self.run_sql("DELETE FROM Advise WHERE clubName = %s AND adviseYear = %s;", (clubName, year))
        self.run_sql("INSERT INTO Advise (facultyID, clubName, adviseYear) VALUES (%s, %s, %s);",
                     (facultyID, clubName, year))

    def add_student(self, clubName, year):
        studentID, ok = QInputDialog.getText(self, "Add Student", "Student ID:")
        if not ok or studentID == "":
            return

        self.run_sql("INSERT INTO Member (studentID, clubName, memberYear) VALUES (%s, %s, %s);",
                     (studentID, clubName, year))

    def remove_student(self, clubName, year):
        # make a dropdown list of the club's members
        members = db.fetch("SELECT s.id, s.name " \
        "FROM Student s " \
        "JOIN Member m ON s.id = m.studentID " \
        "WHERE m.clubName = %s AND m.memberYear = %s " \
        "ORDER BY s.name;", (clubName, year))

        if len(members) == 0:
            QMessageBox.information(self, "Remove Student", "This club has no members.")
            return

        choices = []
        for m in members:
            choices.append(m["id"] + " - " + m["name"])

        choice, ok = QInputDialog.getItem(self, "Remove Student", "Student:", choices, 0, False)
        if not ok:
            return
        studentID = choice[:9]

        self.run_sql("DELETE FROM Member WHERE studentID = %s AND clubName = %s AND memberYear = %s;",
                     (studentID, clubName, year))


    #
    # Manage Users tab
    #

    # Shows the Students or Faculty table, filtered by the search box
    def set_user_table(self):
        if self.userTypeCombo.currentText() == "Students":
            table = "Student"
        else:
            table = "Faculty"

        # % means "anything", so this finds names or IDs that contain the search text
        search = "%" + self.userSearchEdit.text() + "%"

        users = db.fetch("SELECT id, name FROM " + table + " " \
        "WHERE id LIKE %s OR name LIKE %s " \
        "ORDER BY name;", (search, search))

        self.userTable.setRowCount(len(users))
        for i in range(len(users)):
            self.userTable.setItem(i, 0, QTableWidgetItem(users[i]["id"]))
            self.userTable.setItem(i, 1, QTableWidgetItem(users[i]["name"]))

    def add_user(self):
        if self.userTypeCombo.currentText() == "Students":
            table = "Student"
        else:
            table = "Faculty"

        userID, ok = QInputDialog.getText(self, "Add User", "ID (9 digits):")
        if not ok or userID == "":
            return

        name, ok = QInputDialog.getText(self, "Add User", "Name:")
        if not ok or name == "":
            return

        self.run_sql("INSERT INTO " + table + " (id, name) VALUES (%s, %s);", (userID, name))
        self.set_user_table()

    def delete_user(self):
        row = self.userTable.currentRow()
        if row == -1:
            QMessageBox.information(self, "Delete User", "Click a user first.")
            return

        userID = self.userTable.item(row, 0).text()
        name = self.userTable.item(row, 1).text()

        dialog = ConfirmationDialog("Delete " + name + "?")
        if dialog.exec() != 1:
            return

        # delete their club records first, then the user
        if self.userTypeCombo.currentText() == "Students":
            self.run_sql("DELETE FROM Member WHERE studentID = %s;", (userID,))
            self.run_sql("DELETE FROM Student WHERE id = %s;", (userID,))
        else:
            self.run_sql("DELETE FROM Advise WHERE facultyID = %s;", (userID,))
            self.run_sql("DELETE FROM Faculty WHERE id = %s;", (userID,))

        self.set_user_table()
        self.set_club_table()
