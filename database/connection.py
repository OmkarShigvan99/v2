import psycopg2

def getConnection():
    try:
        conn = psycopg2.connect(
            host="localhost", database="postgres", user="postgres", port="5432"
        )
        
        yield conn
        
        print("Database connected...")
    except Exception as e:
        print(f"Error connecting to the database: {e}")
        raise e
