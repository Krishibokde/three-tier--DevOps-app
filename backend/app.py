import os
import mysql.connector
from flask import Flask, jsonify

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "mysql-db"),
        user=os.getenv("DB_USER", "app_user"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "devops_app")
    )

@app.route("/")
def home():
    return jsonify({
        "message": "Three Tier Application Backend Running"
    })

@app.route("/api/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "backend"
    })

@app.route("/api/students")
def get_students():
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()

        cursor.close()
        connection.close()

        return jsonify(students)

    except mysql.connector.Error:
        app.logger.exception("Database query failed")
        return jsonify({
            "error": "Database connection failed"
        }), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
