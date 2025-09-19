import psycopg2

def load_data(data: dict):
    db_connection = None
    db_cursor = None
    try:
        db_connection = psycopg2.connect(
            dbname="etl_db", user="etl_user", password="etl_pass", host="localhost" # I know, not usable in prod.
        )
        db_cursor = db_connection.cursor()
        db_cursor.execute("""
        CREATE TABLE IF NOT EXISTS random_users (
            first_name TEXT,
            last_name TEXT,
            email TEXT,
            country TEXT
        )
        """)
        for user in data:
            db_cursor.execute(
                "INSERT INTO random_users (first_name, last_name, email, country) VALUES (%s, %s, %s, %s)",
                (user["first_name"], user["last_name"], user["email"], user["country"])
            )
        db_connection.commit()
    except Exception as e:
        print(f"Error loading data: {e}")
        if db_connection:
            db_connection.rollback()
    finally:
        if db_cursor:
            db_cursor.close()
        if db_connection:
            db_connection.close()