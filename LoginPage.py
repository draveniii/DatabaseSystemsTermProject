# LoginPage
from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QWidget
import db

# Admins are decided by the team, not stored in the database
ADMIN_IDS = ["000000001"]

class Login(QWidget):
    def __init__(self):
        super().__init__()
        ui_file = Path(__file__).resolve().with_name("LoginPage.ui")
        uic.loadUi(str(ui_file), self)

        self.userType = None

    def set_user_type(self, newUserType):
        self.userType = newUserType
        self.label_2.setText(self.userType)

    # Returns the user's name if the ID is valid for the chosen user type, otherwise None
    def check_login(self):
        userID = self.lineEdit.text().strip()

        if self.userType == "Admin":
            if userID in ADMIN_IDS:
                return "Admin"
            return None

        if self.userType == "Student":
            rows = db.fetch("SELECT name FROM Student WHERE id = %s", (userID,))
        else:
            rows = db.fetch("SELECT name FROM Faculty WHERE id = %s", (userID,))

        if rows:
            return rows[0]["name"]
        return None
