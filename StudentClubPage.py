#ClubPage.py
from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QWidget

import db

class StudentClub(QWidget):
    def __init__(self):
        super().__init__()
        ui_file = Path(__file__).resolve().with_name("StudentClubPage.ui")
        uic.loadUi(str(ui_file), self)

        self.thisUserID = None  # Initialize the thisUserID attribute
        self.thisClubName = None  # Initialize the thisClubName attribute

    def set_user_id(self, user_id):
        self.thisUserID = user_id

    def set_club_name(self, clubName):
        self.clubNameLabel.setText(f"Club Name: {clubName}")
        self.thisClubName = clubName

    def set_club_advisor(self):

        # query for club advisor
        # cursor.executute("SELECT clubName
        #                   FROM Advise
        #                   WHERE clubName = clubName")
        advisor = "Dr. Lucia"

        self.advisorLabel.setText(f"Advisor: {advisor}")

    def set_club_description(self):

        # query for club advisor
        # cursor.executute("SELECT clubDescription
        #                   FROM Club
        #                   WHERE name = clubName")

        description = "This is the club of all clubs. You might even say this is one of the clubs of all time."

        self.clubDescriptionLabel.setText(description)

    def set_club_members(self):

        self.memberList.clear()
        
        # query for all members of a club
        
        members = [
            "Draven McConathy",
            "Ezlin Gibson",
            "Ophelia Wise",
            "Callum Gordon",
            "Craig Blake",
            "Leonie Bolton",
            "Amanda Hampton",
            "Derek Morrow",
            "Kane Pugh",
            "Zion Randall"
        ]

        for row in members:
            self.memberList.addItem(row)

    def set_club_events(self):

        self.eventList.clear()

        # query for all club events including the event date, start time, end time

        events = [
            ["2026-12-01", "15:00", "16:00"],
            ["2026-12-02", "16:00", "17:00"],
            ["2026-12-03", "14:00", "15:30"],
            ["2026-12-04", "15:30", "17:00"],
            ["2026-12-05", "13:00", "14:00"],
        ]

        for row in events:
            item = f"Date: {row[0]} - Duration: {row[1]} - {row[2]}"
            self.eventList.addItem(item)
        
    def enable_buttons(self, memberOf):

        if memberOf:
            self.joinButton.setEnabled(False)
            self.leaveButton.setEnabled(True)
        else:
            self.joinButton.setEnabled(True)
            self.leaveButton.setEnabled(False)

    def add_member(self):
        # Add the student to the Member table for the current year

        db.execute("INSERT INTO Member (studentID, clubName, memberYear) VALUES (%s, %s, YEAR(CURDATE()) - (MONTH(CURDATE()) < 8));", (self.thisUserID, self.thisClubName))

    def remove_member(self):
        # Remove the student from the Member table for the current year

        db.execute("DELETE FROM Member WHERE studentID = %s AND clubName = %s AND memberYear = YEAR(CURDATE()) - (MONTH(CURDATE()) < 8);", (self.thisUserID, self.thisClubName))