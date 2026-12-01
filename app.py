import os
import mysql.connector
from flask import Flask

app = Flask(__name__)


def get_connection():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME"),
    )


@app.route("/")
def home():
    try:
        conn = get_connection()
        cursor = conn.cursor()

        # Create sample data the first time only
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS messages ("
            "id INT AUTO_INCREMENT PRIMARY KEY, text VARCHAR(255))"
        )
        cursor.execute("SELECT COUNT(*) FROM messages")
        if cursor.fetchone()[0] == 0:
            cursor.execute(
                "INSERT INTO messages (text) VALUES "
                "('Hello from MySQL!'), ('Docker Compose is awesome'), ('Data lives in a named volume')"
            )
            conn.commit()

        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()[0]
        cursor.execute("SELECT text FROM messages")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()

        items = "".join(f"<li>{r[0]}</li>" for r in rows)
        return (
            "<meta charset='UTF-8'>"
            "<h1>Ì∞ç Python + Docker + MySQL</h1>"
            "<p>Connected to MySQL successfully!</p>"
            f"<p>MySQL version: {version}</p>"
            f"<h3>Data from the database:</h3><ul>{items}</ul>"
        )
    except Exception as e:
        return f"<meta charset='UTF-8'><h1>Connection failed</h1><p>{e}</p>", 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
