from pathlib import Path
import db

BASE = Path(__file__).resolve().parent


def run_script(path):
    delimiter = ";"
    buffer = []
    for line in path.read_text().splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("--"):
            continue
        if stripped.lower().startswith("delimiter "):
            delimiter = stripped.split()[1]
            continue
        buffer.append(line)
        if stripped.endswith(delimiter):
            statement = "\n".join(buffer).rstrip()[: -len(delimiter)]
            db.execute(statement)
            buffer = []


run_script(BASE / "database.sql")
run_script(BASE / "sampleEntries.sql")