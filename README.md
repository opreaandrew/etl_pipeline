## ETL Pipeline Project

This project demonstrates a simple ETL (Extract, Transform, Load) pipeline in Python, using public user data and a PostgreSQL database. The pipeline is composed of three main steps:

### 1. Extract
Fetches random user data from the public API `https://randomuser.me/api/?results=5` using the `requests` library. Error handling is implemented to catch network and response issues.

### 2. Transform
Processes the raw API response, extracting relevant fields: first name, last name, email, and country. Handles possible data mismatches and missing fields.

### 3. Load
Inserts the transformed user data into a PostgreSQL table called `random_users`. The table is created if it does not exist. All database operations are wrapped in error handling to ensure failures are reported and connections are closed properly.

## How to Run

### 1. Start PostgreSQL with Docker

Run the following command to start a local PostgreSQL instance:

```bash
docker run --name etl-postgres -e POSTGRES_USER=etl_user -e POSTGRES_PASSWORD=etl_pass -e POSTGRES_DB=etl_db -p 5432:5432 -d postgres
```

### 2. Run the ETL Pipeline

Make sure you have Python 3 and the required packages installed (`requests`, `psycopg2`). Then execute:

```bash
python main.py
```

### 3. Inspect the Loaded Data

To view the data loaded into the database, run:

```bash
docker exec -it etl-postgres psql -U etl_user -d etl_db -c "SELECT * FROM random_users;"
```

### 4. Destroy the PostgreSQL Database

To stop and remove the database container:

```bash
docker rm -f etl-postgres
```

## What I Learned

- How to structure a basic ETL pipeline in Python, separating extraction, transformation, and loading logic.
- How to handle errors gracefully at each stage to avoid silent failures and ensure resources are cleaned up.
- How to use Docker to quickly provision a local PostgreSQL database for development and testing.
- How to interact with PostgreSQL from Python using `psycopg2`, including table creation and batch inserts.
- How to parse and normalize JSON data from a public API, handling possible schema mismatches.