import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="resume_db"
)

cursor = conn.cursor()

def insert_resume(filename, skills):
    query = "INSERT INTO resumes (filename, skills) VALUES (%s, %s)"
    values = (filename, skills)
    cursor.execute(query, values)
    conn.commit()