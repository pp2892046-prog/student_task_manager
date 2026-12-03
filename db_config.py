import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(
            
        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "4DaREiQs5o9cRc2.root",
        password = "Itlcsw0ZXLa3l3ur",
        database = "student_task_manager",
        port = 4000
   
   )
    return connection