# MainWindow.py
from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QApplication, QMessageBox, QDialog
import sys

from UserTypePage import UserType
from LoginPage import Login
from StudentPage import Student
from FacultyPage import Faculty
from StudentClubPage import StudentClub
from FacultyClubPage import FacultyClub
from AdminPage import Admin
from ConfirmationDialog import ConfirmationDialog
from EventDialog import EventDialog

# Subclass QMainWindow to customize your application's main window
class MainWindow(QMainWindow):
    def __init__(self):
        # super() gives access further up the inheritence hierarchy
        # allowing for access to the initializer (QMainWindow constructor)
        super().__init__()

        # MainWindow.ui was created in QT Designer then loaded here
        uic.loadUi('MainWindow.ui', self)
        self.setWindowTitle("Club Management System")

        # Create the application's pages and add them to the stacked widget.
        # The stacked widget holds multiple pages but displays only one at a time.

        # Create the user selection page (Student, Faculty, or Admin).
        # UserType() loads the interface defined in UserTypePage.ui.
        self.userType = UserType()
        self.stackedWidget.addWidget(self.userType)

        # Create the login page where users enter their ID.
        # This page handles login validation through the database.
        self.login = Login()
        self.stackedWidget.addWidget(self.login)

        # Create the student dashboard page.
        # Displays the student's name, upcoming events, and club memberships.
        self.student = Student()
        self.stackedWidget.addWidget(self.student)

        # Create the advisor dashboard page
        # Displays the advisors name, upcoming events, and clubs they manage
        self.faculty = Faculty()
        self.stackedWidget.addWidget(self.faculty)

        # Create the club details page.
        # Displays club information, advisors, members, and events.
        # This same page is reused for whichever club the user selects.
        self.studentClub = StudentClub()
        self.stackedWidget.addWidget(self.studentClub)

        self.facultyClub = FacultyClub()
        self.stackedWidget.addWidget(self.facultyClub)

        # Admins manage clubs, advisors, members, and users.
        self.admin = Admin()
        self.stackedWidget.addWidget(self.admin)

        # Attribute to track the last page accessed
        self.lastPage = None


        #
        # UserType page buttons
        #

        # Connect userType buttons to function
        self.userType.studentButton.clicked.connect(
            lambda: self.go_to_login_page("Student")
        )
        self.userType.facultyButton.clicked.connect(
            lambda: self.go_to_login_page("Faculty")
        )
        self.userType.adminButton.clicked.connect(
            lambda: self.go_to_login_page("Admin")
        )


        #
        # Login page buttons
        #

        # Connect login back button to function
        self.login.backButton.clicked.connect(
            lambda: self.go_to_usertype_page()
        )

        self.login.loginButton.clicked.connect(
            lambda: self.try_login()
        )


        #
        # StudentPage buttons/connections
        #
        self.admin.logOutButton.clicked.connect(
            lambda: self.go_to_usertype_page()
        )

        self.student.logOutButton.clicked.connect(
            lambda: self.go_to_usertype_page()  
        )

        self.student.clubList.itemClicked.connect(
            lambda club: self.go_to_student_club_page(club.text(), True)
        )

        self.student.otherClubList.itemClicked.connect(
            lambda club: self.go_to_student_club_page(club.text(), False)
        )


        #
        # FacultyPage buttons/connections
        #

        self.faculty.logOutButton.clicked.connect(
            lambda: self.go_to_usertype_page()
        )

        self.faculty.clubList.itemClicked.connect(
            lambda club: self.go_to_faculty_club_page(club.text(), True)
        )

        self.faculty.otherClubList.itemClicked.connect(
            lambda club: self.go_to_faculty_club_page(club.text(), False)
        )


        #
        # StudentClub buttons/connections
        #

        self.studentClub.backToStudentButton.clicked.connect(
            lambda: self.back_to_student_page()
        )

        self.studentClub.joinButton.clicked.connect(
            lambda: self.join_club()
        )

        self.studentClub.leaveButton.clicked.connect(
            lambda: self.leave_club()
        )

        #
        # FacultyClub buttons/connections
        #

        self.facultyClub.backToFacultyButton.clicked.connect(
            lambda: self.back_to_faculty_page()
        )

        self.facultyClub.createEventButton.clicked.connect(
            lambda: self.create_event()
        )

        self.facultyClub.memberList.itemClicked.connect(
            lambda memberName: self.remove_member(memberName)
        )

    #
    # Navigation functions
    #

    def go_to_usertype_page(self):        
        self.stackedWidget.setCurrentWidget(self.userType)

    def go_to_login_page(self, newUserType):
        self.login.set_user_type(newUserType)
        self.stackedWidget.setCurrentWidget(self.login)

    def go_to_student_page(self):
        self.student.set_student_name()
        self.student.set_upcoming_events()
        self.student.set_my_clubs_list()
        self.student.set_other_clubs_list()
        self.stackedWidget.setCurrentWidget(self.student)

    def go_to_faculty_page(self):
        self.faculty.set_faculty_name()
        self.faculty.set_upcoming_events()
        self.faculty.set_my_clubs_list()
        self.faculty.set_other_clubs_list()
        self.stackedWidget.setCurrentWidget(self.faculty)

    def go_to_admin_page(self):
        self.admin.refresh()
        self.stackedWidget.setCurrentWidget(self.admin)

    def go_to_student_club_page(self, club, memberOf):
        # Setup student club page
        self.studentClub.set_club_name(club)
        self.studentClub.set_club_advisor()
        self.studentClub.set_club_description()
        self.studentClub.set_club_members()
        self.studentClub.set_club_events()
        self.studentClub.enable_buttons(memberOf) 
        self.studentClub.set_user_id(self.student.thisUserID)  # Pass the student ID to the club page

        self.stackedWidget.setCurrentWidget(self.studentClub)

    def go_to_faculty_club_page(self, club, advisorOf):
        # Setup faculty club page
        self.facultyClub.set_club_name(club) #
        self.facultyClub.set_club_advisor()
        self.facultyClub.set_club_description()
        self.facultyClub.set_club_members()
        self.facultyClub.set_club_events()
        self.facultyClub.enable_buttons(advisorOf)
        self.facultyClub.set_user_id(self.faculty.thisUserID)  # Pass the faculty ID to the club page

        self.stackedWidget.setCurrentWidget(self.facultyClub)

    def back_to_student_page(self):
        self.stackedWidget.setCurrentWidget(self.student)

    def back_to_faculty_page(self):
        self.stackedWidget.setCurrentWidget(self.faculty)

    def join_club(self):
        # Show a confirmation dialog before joining the club
        confirmation_dialog = ConfirmationDialog(f"Would you like to join the club: {self.studentClub.thisClubName}?")

        if confirmation_dialog.exec() == 1:  # User clicked "Yes"
            self.studentClub.add_member()   
            self.go_to_student_page()
        else:
            # User canceled the action, do nothing
            pass

    def leave_club(self):
        # Show a confirmation dialog before leaving the club
        confirmation_dialog = ConfirmationDialog(f"Are you sure you want to leave the club: {self.studentClub.thisClubName}?")

        if confirmation_dialog.exec() == 1:  # User clicked "Yes"
            self.studentClub.remove_member()   
            self.go_to_student_page()
        else:
            # User canceled the action, do nothing
            pass

    def remove_member(self, memberName):
        # Show a confirmation dialog before removing the member
        confirmation_dialog = ConfirmationDialog(f"Are you sure you want to remove {memberName.text()} from the club: {self.facultyClub.thisClubName}?")

        if confirmation_dialog.exec() == 1:  # User clicked "Yes"
            self.facultyClub.remove_member(memberName)   
            self.go_to_faculty_club_page(self.facultyClub.thisClubName, True)
        else:
            # User canceled the action, do nothing
            pass

    def try_login(self):
        try:
            id = self.login.check_login()
        except Exception as e:
            QMessageBox.critical(self, "Database error", str(e))
            return

        if id is None:
            QMessageBox.warning(self, "Login failed", "ID not found.")
            return

        else:
            # TODO: go to the main page for self.login.userType
            QMessageBox.information(self, "Welcome", f"Welcome, {id}!")

            if self.login.userType == "Student":
                self.student.set_user_id(id)
                self.go_to_student_page()
            elif self.login.userType == "Faculty":
                self.faculty.set_user_id(id)
                self.go_to_faculty_page()
            elif self.login.userType == "Admin":
                self.admin.set_user_id(id)
                self.go_to_admin_page()

    def create_event(self):
        dialog = EventDialog(self.facultyClub.thisClubName, self)

        if dialog.exec() == QDialog.DialogCode.Accepted:
            try:
                self.facultyClub.create_event(dialog.get_event_data())
            except Exception as e:
                QMessageBox.critical(self, "Could not create", str(e))
                return

            self.go_to_faculty_club_page(self.facultyClub.thisClubName, True)


if __name__ == '__main__':
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()
        



