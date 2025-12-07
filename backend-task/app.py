import os
import psycopg2
from dotenv import load_dotenv
from flask import Flask, request, jsonify
from flask_cors import CORS

insert = """
    CREATE OR REPLACE FUNCTION tasks_ins(
        p_status TEXT,
        p_due_datetime TIMESTAMPTZ,
        p_title TEXT,
        p_description TEXT DEFAULT NULL
    ) RETURNS VOID
    LANGUAGE plpgsql AS $$
    BEGIN
        INSERT INTO tasks (status, description, due_datetime, title)
        VALUES (p_status, p_description, p_due_datetime, p_title);
    END;
    $$;
    """

# loads env storing database_url
load_dotenv()

app = Flask(__name__)
CORS(app)
url = os.getenv("DATABASE_URL")
connection = psycopg2.connect(url)

# creates the function on first launch
try:
    with connection.cursor() as cursor:
        cursor.execute(
            insert
        )
    connection.commit()
    print("Function successfully inserted")

except Exception as e:
    connection.rollback()
    print(f"Error creating fucntion: {e}")

# API's endpoint for creating a new task
@app.route("/api/createtask", methods=["POST"])

def task():
    # parses JSON for python to use it
    data = request.get_json()

    title = data.get("title")
    status = data.get("status")
    due_datetime = data.get("due_datetime")
    description = data.get("description")

    # check if requried fields are empty
    match (title, status, due_datetime):
        case ("", _, _):
            return jsonify({"error": "title is required"}), 400
        case (_, "", _):
            return jsonify({"error": "status is required"}), 400
        case (_, _, ""):
            return jsonify({"error": "due date/time is required"}), 400
        # if all fields are not empty it continues
        case (_):
            pass            
    
    # check for correct status
    match (status):
        case ("Pending" | "In Progress" | "Completed"):       
            pass
        case (_):
            return jsonify({"error": "Status must be Pending, In Progress or Completed"}), 400         

    try:
        with connection.cursor() as cursor:
            # insert task into the database using function
            cursor.execute(
                """
                SELECT tasks_ins(%s,%s, %s,%s);
                """,
                (
                    status,
                    due_datetime,
                    title,
                    description
                )
            )

        connection.commit()

    except Exception as e:
        # If server error roll back the database
        connection.rollback()
        return jsonify({"error": str(e)}), 500

    # task data for API
    task = {
        "title": title,
        "description": description,
        "status": status,
        "due_datetime": due_datetime
    }

    # successful creation
    return jsonify({
        "message": "Task created successfully",
        "task": task
    }), 201

if __name__ == "__main__":
    # Run the Flask development server
    app.run(debug=True)