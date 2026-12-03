# EventDialog.py
from PyQt6.QtCore import QDate, QTime
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QFormLayout, QLineEdit, QDateEdit, QTimeEdit,
    QDialogButtonBox, QMessageBox, QComboBox, QPlainTextEdit, QLabel
)


class EventDialog(QDialog):
    """Pop-up for faculty to create an Event or a Meeting for a club."""

    def __init__(self, clubName="", parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"Create Event/Meeting - {clubName}" if clubName else "Create Event/Meeting")
        self.setModal(True)  # blocks the main window until closed
        self.setMinimumWidth(350)

        # --- Input widgets ---
        self.typeCombo = QComboBox()
        self.typeCombo.addItems(["Event", "Meeting"])

        self.dateEdit = QDateEdit(QDate.currentDate())
        self.dateEdit.setCalendarPopup(True)               # click to get a calendar
        self.dateEdit.setMinimumDate(QDate.currentDate())  # no past dates
        self.dateEdit.setDisplayFormat("MMM d, yyyy")

        self.startEdit = QTimeEdit(QTime(15, 0))
        self.startEdit.setDisplayFormat("h:mm AP")

        self.endEdit = QTimeEdit(QTime(16, 0))
        self.endEdit.setDisplayFormat("h:mm AP")

        # Only used for meetings (Meetings.classroom)
        self.classroomLabel = QLabel("Classroom:")
        self.classroomEdit = QLineEdit()
        self.classroomEdit.setPlaceholderText("e.g. Room 204")

        self.descriptionEdit = QPlainTextEdit()
        self.descriptionEdit.setPlaceholderText("Description")
        self.descriptionEdit.setFixedHeight(90)

        # --- Layout ---
        form = QFormLayout()
        form.addRow("Type:", self.typeCombo)
        form.addRow("Date:", self.dateEdit)
        form.addRow("Start time:", self.startEdit)
        form.addRow("End time:", self.endEdit)
        form.addRow(self.classroomLabel, self.classroomEdit)
        form.addRow("Description:", self.descriptionEdit)

        # Standard Create/Cancel buttons
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.button(QDialogButtonBox.StandardButton.Ok).setText("Create")
        buttons.accepted.connect(self.validate_and_accept)
        buttons.rejected.connect(self.reject)

        layout = QVBoxLayout()
        layout.addLayout(form)
        layout.addWidget(buttons)
        self.setLayout(layout)

        # Show/hide the classroom row depending on the selected type
        self.typeCombo.currentTextChanged.connect(self.update_type_fields)
        self.update_type_fields()

    def update_type_fields(self):
        isMeeting = self.typeCombo.currentText() == "Meeting"
        self.classroomLabel.setVisible(isMeeting)
        self.classroomEdit.setVisible(isMeeting)
        self.adjustSize()

    def validate_and_accept(self):
        # Only close the dialog (accept) if the input makes sense
        if self.endEdit.time() <= self.startEdit.time():
            QMessageBox.warning(self, "Invalid times", "End time must be after the start time.")
            return

        if self.typeCombo.currentText() == "Meeting" and not self.classroomEdit.text().strip():
            QMessageBox.warning(self, "Missing classroom", "Please enter a classroom for the meeting.")
            return

        if not self.descriptionEdit.toPlainText().strip():
            QMessageBox.warning(self, "Missing description", "Please enter a description.")
            return

        self.accept()

    def get_event_data(self):
        isMeeting = self.typeCombo.currentText() == "Meeting"
        return {
            "type": self.typeCombo.currentText(),   # "Event" or "Meeting"
            "date": self.dateEdit.date().toString("yyyy-MM-dd"),
            "start": self.startEdit.time().toString("HH:mm:ss"),
            "end": self.endEdit.time().toString("HH:mm:ss"),
            "classroom": self.classroomEdit.text().strip() if isMeeting else None,
            "description": self.descriptionEdit.toPlainText().strip(),
        }