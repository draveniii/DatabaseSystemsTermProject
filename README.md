To set up the database: 
1. Be on UKY internet/VPN
2. Fill out db_config.json with relevent info
    Ex:
    {
    "host": "mysql.cs.uky.edu",
    "port": 3306,
    "user": "linkblue",
    "password": "password",
    "database": "database"
    }
3. run: python DatabaseSetup.py #NOTE: inserts premade entries as well

To run the python program:
python MainWindow.py


Required software and libraries:
PyQt6
mysql-connector-python
