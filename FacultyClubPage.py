#ClubPage.py
from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QWidget

from TimeFormatter import format_time
import db

class FacultyClub(QWidget):
    def __init__(self):
        super().__init__()
        ui_file = Path(__file__).resolve().with_name("FacultyClubPage.ui")
        uic.loadUi(str(ui_file), self)

        self.thisUserID = None  # Initialize the thisUserID attribute
        self.thisClubName = None  # Initialize the thisClubName attribute
        self.memberIdDict = {}  # Initialize the memberIdDict attribute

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
                           "WHERE a.clubName = %s " \
                           "AND a.adviseYear = YEAR(CURDATE()) - (MONTH(CURDATE()) < 8)", (self.thisClubName,))

        self.advisorLabel.setText(f"Advisor: {advisor[0]['name'] if advisor else 'No advisor found'}")

    def set_club_description(self):

        # query for club description
        description = db.fetch("SELECT clubDescription "
                           "FROM Club "
                           "WHERE name = %s", (self.thisClubName,))
        description = description[0]['clubDescription'] if description else "No description found"

        self.clubDescriptionLabel.setText(description)

    def set_club_members(self):

        self.memberList.clear()
        self.memberIdDict.clear()  # Clear the memberIdDict before populating it

        # query for all members of a club
        members = db.fetch("SELECT s.id, s.name " \
                   "FROM Student s " \
                   "JOIN Member m " \
                   "ON s.id = m.studentID " \
                   "WHERE m.clubName = %s " \
                   "AND m.memberYear = YEAR(CURDATE()) - (MONTH(CURDATE()) < 8);", (self.thisClubName,))
        
        for member in members:
            self.memberList.addItem(f"{member['name']}")
            self.memberIdDict[member['name']] = member['id']

    def set_club_events(self):

        self.eventList.clear()

        # query for all events and meetings of a club
        events = db.fetch("SELECT eventDate AS day, startTime, endTime, " \
                   "'Event' AS kind, NULL AS classroom " \
                   "FROM Events " \
                   "WHERE clubName = %s " \
                   "AND TIMESTAMP(eventDate, startTime) >= NOW() " \
                   "UNION ALL " \
                   "SELECT meetingDate, startTime, endTime, " \
                   "'Meeting', classroom " \
                   "FROM Meetings " \
                   "WHERE clubName = %s " \
                   "AND TIMESTAMP(meetingDate, startTime) >= NOW() " \
                   "ORDER BY day, startTime;", (self.thisClubName, self.thisClubName))
        
        for event in events:
            item = f"Date: {event['day'].strftime('%a, %b %d')} - Duration: {format_time(event['startTime'])} - {format_time(event['endTime'])}"
            self.eventList.addItem(item)
        
    def enable_buttons(self, advisorOf):

        if advisorOf:
            self.createEventButton.setEnabled(True)
        else:
            self.createEventButton.setEnabled(False)

    def remove_member(self, memberName):
        # Remove the student from the Member table for the current year
        studentID = self.memberIdDict.get(memberName.text())
        if not studentID:
            return # If the member name is not found in the dictionary, do nothing
        
        db.execute("DELETE " \
                   "FROM Member " \
                   "WHERE studentID = %s " \
                   "AND clubName = %s " \
                   "AND memberYear = YEAR(CURDATE()) - (MONTH(CURDATE()) < 8);", (studentID, self.thisClubName))

    def create_event(self, data):
        if data["type"] == "Meeting":
            sql = "INSERT INTO Meetings " \
            "(meetingDate, startTime, clubName, endTime, classroom, meetingDescription) " \
            "VALUES (%s, %s, %s, %s, %s, %s)"
            params = (data["date"], data["start"], self.thisClubName,
                    data["end"], data["classroom"], data["description"])
        else:
            sql = "INSERT INTO Events " \
            "(eventDate, startTime, clubName, endTime, eventDescription) " \
            "VALUES (%s, %s, %s, %s, %s)"
            params = (data["date"], data["start"], self.thisClubName,
                    data["end"], data["description"])
        print("Executing insertion.")
        db.execute(sql, params)


            

