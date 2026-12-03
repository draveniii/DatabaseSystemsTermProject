import json
from pathlib import Path
import db

DATABASE_FILE = "database.sql"
DATABASE_ENTRIES = "sampleEntries.sql"

with open(DATABASE_FILE, "r") as file:
    sqlStatements = file.read()

db.execute(sqlStatements)

file.close()

with open(DATABASE_ENTRIES, "r") as file2:
    sqlEntries = file2.read()

db.execute(sqlEntries)

file2.close()

