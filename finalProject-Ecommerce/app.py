# app.py
from flask import Flask, render_template, request, jsonify
import sqlite3
from data_store import init_db, DEPT_ROLES
from terminal_logic import validate_procurement

app = Flask(__name__)

# Run DB initialization engine pipeline routines on load safety checks
init_db()

def get_db_connection():
    conn = sqlite3.connect('nexus_store.db')
    conn.row_factory = sqlite3.Row  # Access columns dynamically by string name indices
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    # Pull dynamic real-time inventory listings from SQLite database directly
    db_items = conn.execute('SELECT * FROM products').fetchall()
    conn.close()

    # Map raw rows array structure into clean data dictionaries for templates parsing loops
    items_list = []
    for item in db_items:
        items_list.append({
            "n": item["name"],
            "p": item["price"],
            "c": item["category"],
            "b": item["brand"],
            "s": [(item["spec1"].split(":")[0], item["spec1"].split(":")[1]),
                   (item["spec2"].split(":")[0], item["spec2"].split(":")[1])]
        })

    return render_template('main.html', items=items_list, roles=DEPT_ROLES)

@app.route('/validate', methods=['POST'])
def validate():
    data = request.get_json()
    dept = data.get('dept')
    role = data.get('role')
    brief = data.get('brief', '')
    terms = data.get('terms', False)

    # 1. Execute logical business rules validation check passes
    is_valid, validation_msg = validate_procurement(dept, role, brief, terms)

    if is_valid:
        try:
            # 2. Write structured information data vectors directly into SQLite records log system tables
            conn = get_db_connection()
            conn.execute('''
                INSERT INTO procurement_requests (department, role, brief)
                VALUES (?, ?, ?)
            ''', (dept, role, brief))
            conn.commit()
            conn.close()
            return jsonify({"success": True, "message": validation_msg})
        except Exception as err:
            return jsonify({"success": False, "message": f"Database Transaction Error Failure Trace: {str(err)}"})

    return jsonify({"success": False, "message": validation_msg})

if __name__ == '__main__':
    app.run(debug=True)
