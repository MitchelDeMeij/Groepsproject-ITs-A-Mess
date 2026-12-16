import psycopg2

try:
    conn = psycopg2.connect(
        databasename="",
        username="",
        password="",
        host=""
    )
    print("succesfully connected")
    conn.close()
except Exception as error:
    print("error")