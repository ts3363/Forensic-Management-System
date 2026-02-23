import mysql.connector
from mysql.connector import errorcode

db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'akmal',
}

def verify():
    try:
        conn = mysql.connector.connect(**db_config)
        print("Successfully connected to MySQL server.")
        
        cursor = conn.cursor()
        cursor.execute("SHOW DATABASES")
        databases = [db[0] for db in cursor.fetchall()]
        
        if 'forensics' in databases:
            print("Found 'forensics' database.")
            conn.database = 'forensics'
            cursor.execute("SHOW TABLES")
            tables = [t[0] for t in cursor.fetchall()]
            print(f"Tables in 'forensics': {tables}")
            
            required_tables = ['users', 'accesslogs', 'cases', 'evidence']
            for table in required_tables:
                if table in tables:
                    print(f"Table '{table}' exists.")
                else:
                    print(f"Table '{table}' is MISSING.")
        else:
            print("Database 'forensics' NOT FOUND.")
            
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("Something is wrong with your user name or password")
        elif err.errno == errorcode.ER_BAD_DB_ERROR:
            print("Database does not exist")
        else:
            print(err)

if __name__ == "__main__":
    verify()
