#ClubPage.py
from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QWidget

from TimeFormatter import format_time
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

        # query for club advisor for the current year
        advisor = db.fetch("SELECT f.name "
                           "FROM Faculty f "
                           "JOIN Advise a ON f.id = a.facultyID "
                           "WHERE a.clubName = %s "
                           "AND a.adviseYear = YEAR(CURDATE()) - (MONTH(CURDATE()) < 8)", (self.thisClubName,))

        self.advisorLabel.setText(f"Advisor: {advisor[0]['name'] if advisor else 'No advisor found'}")

    def set_club_description(self):

        # query for club description
        description = db.fetch("SELECT clubDescription "
                           "FROM Club "
                           "WHERE name = %s", (self.thisClubName,))

        self.clubDescriptionLabel.setText(description[0]['clubDescription'] if description else "No description found")

    def set_club_members(self):

        self.memberList.clear()
        
        # query for all members of a club
        members = db.fetch("SELECT s.name "
                   "FROM Student s "
                   "JOIN Member m "
                   "ON s.id = m.studentID "
                   "WHERE m.clubName = %s "
                   "AND m.memberYear = YEAR(CURDATE()) - (MONTH(CURDATE()) < 8);", (self.thisClubName,))

        for member in members:
            self.memberList.addItem(member['name'])

    def set_club_events(self):

        self.eventList.clear()

        # query for all club events including the event date, start time, end time

        events = db.fetch("SELECT eventDate, startTime, endTime " \
                   "FROM Events " \
                   "WHERE clubName = %s " \
                   "AND TIMESTAMP(eventDate, startTime) >= NOW() " \
                   "UNION ALL " \
                   "SELECT meetingDate AS eventDate, startTime, endTime " \
                    "FROM Meetings " \
                    "WHERE clubName = %s " \
                   "AND TIMESTAMP(meetingDate, startTime) >= NOW() " \
                   "ORDER BY eventDate, startTime;", (self.thisClubName, self.thisClubName))

        for event in events:
            item = f"Date: {event['eventDate'].strftime('%a, %b %d')} - Duration: {format_time(event['startTime'])} - {format_time(event['endTime'])}"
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