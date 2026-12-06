# Ski Resort Database
**Course:** CSC6302 – Database Principles  
**Project version:** v1.0.0.0  
**Author:** Paullenne Matthews

## Overview

Phase 1 of the ski resort project. This project combines a MySQL ski resort database with a Python application. The database stores customers, guardians, waivers, activities, passes, tickets, rentals, and trails.

The Python application follows three layers:

- **SkiResortApplication:** communicates with the user.
- **SkiResortBusinessLogic:** manages application rules and workflows.
- **SkiResortDAL:** connects to MySQL and executes SQL statements or stored procedures.

## Repository Structure

```text
SkiResort/
├── database/
│   ├── ski_resort_database.sql
│   └── PMatthews_Programming_Project_5_Simple.sql
├── SourceCode/
│   ├── SkiResortApplication.py
│   ├── SkiResortBusinessLogic.py
│   └── SkiResortDAL.py
├── Tests/
│   ├── test_application.py
│   ├── test_business_logic.py
│   └── test_dal.py
├── DesignDocuments/
│   ├── ActivityDiagrams/
│   ├── ClassDiagrams/
│   └── SequenceDiagrams/
└── README.md
```

Add the Python and test files to the repository when they have been created. Adjust the names above if your actual filenames differ.

## SQL Files

### `ski_resort_database.sql`

Creates the `ski_resort` database, creates its tables, and inserts initial data.

### `PMatthews_Programming_Project_5_Simple.sql`

Adds the Project 5 functions and stored procedures to the existing database. It includes functions to count pass and ticket purchases and check whether a trail is open. It also includes procedures to insert a trail, record family purchases, and generate sales and trail reports.

**Run order:** Run the database creation script first. Then run the Project 5 script.

## Python Application Workflows

### `module5_database_script.py`
The application is intended to support these workflows:

1. Add a new trail.
2. Sell season passes to a group of customers.
3. Sell single-activity tickets to a group of customers.
4. Generate a pass and ticket sales report.
5. Generate a daily trail report showing trail status.

## Unit Testing

The `Tests` folder is intended to contain tests written with Python's built-in `unittest` framework.

Run tests from the repository's root folder:

```bash
python -m unittest discover -s Tests -v
```

Mock-based unit tests can test application behavior without modifying the real database. Use a separate integration test to verify the actual MySQL connection and execution of a query or stored procedure.

## Setup

1. Install Python and MySQL Server.
2. Start the MySQL Server.
3. Install MySQL Connector/Python:

   ```bash
   python -m pip install mysql-connector-python
   ```

4. Open MySQL Workbench or a MySQL terminal.
5. Run `ski_resort_database.sql`.
6. Run `PMatthews_Programming_Project_5_Simple.sql`.
7. Add the three Python files to `SourceCode`.
8. Configure the database connection in the application. Do not upload database passwords to GitHub.
9. Run the application from the repository root:

   ```bash
   python SourceCode/SkiResortApplication.py
   ```

## Development Environment Versions

Fill in the exact versions used on your computer before submitting.

| Software |

| Operating System |
| Python |
| MySQL Server |
| MySQL Connector/Python |

Check versions with:

```bash
python --version
python -m pip show mysql-connector-python
```

For MySQL, run:

```sql
SELECT VERSION();
```

