#AdminPage.py
from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox, QInputDialog
import mysql.connector
from datetime import date
import db
from TimeFormatter import format_time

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

        # Buttons/inputs that stay on this page are connected here.
        # (Log Out and clicking a club change pages, so MainWindow connects those.)

        # Refill the club table whenever the year changes
        # (connected after setValue above, so setting the starting year doesn't trigger it)
        self.yearSpin.valueChanged.connect(
            lambda: self.set_club_table()
        )

        # TODO: createClubButton clicked    -> create_club
        # TODO: userTypeCombo changed       -> set_user_table
        # TODO: userSearchEdit text changed -> set_user_table
        # TODO: addUserButton clicked       -> add_user
        # TODO: deleteUserButton clicked    -> delete_user


    # Called by MainWindow every time the admin page is shown
    def refresh(self):
        self.set_upcoming_events()
        self.set_club_table()
        self.set_user_table()

    # Called by MainWindow at login to store the admin's ID (same as the other pages)
    def set_user_id(self, user_id):
        self.thisUserID = user_id


    #
    # Top section
    #

    # Fill the 5 upcoming cards (clubName_i, eventDay_i, eventTime_i)
    # Same as the student version, but for ALL clubs instead of one student's clubs
    def set_upcoming_events(self):
        # Next 5 events/meetings across all clubs (no member/advise join like the student
        # and faculty versions, since the admin sees everything)
        upcoming_events = db.fetch("SELECT e.clubName, e.eventDate AS day, e.startTime, e.endTime, " \
        "'Event' AS kind, NULL AS classroom " \
        "FROM Events e " \
        "WHERE TIMESTAMP(e.eventDate, e.startTime) >= NOW() " \
        "UNION ALL " \
        "SELECT mt.clubName, mt.meetingDate, mt.startTime, mt.endTime, " \
        "'Meeting', mt.classroom " \
        "FROM Meetings mt " \
        "WHERE TIMESTAMP(mt.meetingDate, mt.startTime) >= NOW() " \
        "ORDER BY day, startTime " \
        "LIMIT 5; ")

        # Always loop over all 5 cards so empty ones get blanked out
        for i in range(5):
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


    #
    # Manage Clubs tab
    #

    # Fill clubTable with every club and its advisor for the year in yearSpin  (3c)
    def set_club_table(self):
        pass

    # Popup asks for a name and description, then inserts the club  (3a)
    def create_club(self):
        pass


    #
    # Club page admin buttons
    # MainWindow connects the club page's admin buttons to these and passes in
    # the club that is currently open.
    #

    # Confirm, then delete the club and everything that references it
    def delete_club(self, clubName):
        pass

    # Pick a faculty member from a dropdown and make them the advisor for the year  (2a)
    def assign_advisor(self, clubName, year):
        pass

    # Popup asks for a student ID, then adds them to the club for the year
    def add_student(self, clubName, year):
        pass

    # Pick one of the club's members from a dropdown, then remove them for the year
    def remove_student(self, clubName, year):
        pass


    #
    # Manage Users tab
    #

    # Fill userTable with Students or Faculty (userTypeCombo),
    # filtered by the text in userSearchEdit (matches name or ID)
    def set_user_table(self):
        pass

    # Popups ask for an ID and name, then insert into Student or Faculty
    def add_user(self):
        pass

    # Confirm, then delete the selected user (and their Member/Advise rows first)
    def delete_user(self):
        pass
