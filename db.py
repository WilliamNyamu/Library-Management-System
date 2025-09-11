from mysql.connector import connect, Error

try:
    with connect(
        host = "127.0.0.1",
        port = 3308,
        user = "root",
        password = "my-secret-pw",
        database = "demo_db",
    ) as connection:
        print("Connection to database was successful!")
        with connection.cursor() as cursor:
            cursor.execute ("SHOW DATABASES")
            result = cursor.fetchall()
            for db in result:
                print(db)
except Error as e:
    print(e)