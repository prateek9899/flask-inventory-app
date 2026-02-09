from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import (
    LoginManager, UserMixin,
    login_user, login_required,
    logout_user, current_user
)
import sqlite3, os
from datetime import datetime

app = Flask(__name__)
app.secret_key = "secret123"

# ---------- DATABASE ----------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# ---------- LOGIN MANAGER ----------
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

class User(UserMixin):
    def __init__(self, id, username):
        self.id = id
        self.username = username

@login_manager.user_loader
def load_user(user_id):
    conn = get_db()
    user = conn.execute(
        "SELECT * FROM users WHERE id=?",
        (user_id,)
    ).fetchone()
    conn.close()
    return User(user["id"], user["username"]) if user else None

# ---------- ROUTES ----------

@app.route("/")
def home():
    return render_template("home.html")

# ---------- LOGIN ----------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE username=?",
            (u,)
        ).fetchone()
        conn.close()

        if user:
            stored_password = user["password"]
            # supports both old plain text and new hashed passwords
            if stored_password == p or check_password_hash(stored_password, p):
                login_user(User(user["id"], user["username"]))
                return redirect("/dashboard")

        flash("Invalid username or password")

    return render_template("login.html")

# ---------- SIGNUP ----------
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        password = generate_password_hash(request.form["password"])

        conn = get_db()
        conn.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password)
        )
        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")

# ---------- LOGOUT ----------
@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect("/login")

# ---------- DASHBOARD ----------
@app.route("/dashboard")
@login_required
def dashboard():
    search = request.args.get("search", "")
    conn = get_db()

    if search:
        items = conn.execute(
            """SELECT * FROM inventory
               WHERE user_id=? AND name LIKE ?
               ORDER BY updated_at DESC""",
            (current_user.id, f"%{search}%")
        ).fetchall()
    else:
        items = conn.execute(
            """SELECT * FROM inventory
               WHERE user_id=?
               ORDER BY updated_at DESC""",
            (current_user.id,)
        ).fetchall()

    total_items = len(items)
    total_qty = sum(i["quantity"] for i in items)
    last_updated = items[0]["updated_at"] if items else "N/A"

    conn.close()

    return render_template(
        "dashboard.html",
        items=items,
        total_items=total_items,
        total_qty=total_qty,
        last_updated=last_updated,
        search=search
    )

# ---------- ADD ITEM ----------
@app.route("/add", methods=["POST"])
@login_required
def add_item():
    name = request.form["name"]
    qty = request.form["quantity"]

    conn = get_db()
    conn.execute(
        """INSERT INTO inventory (name, quantity, user_id, updated_at)
           VALUES (?, ?, ?, ?)""",
        (
            name,
            int(qty),
            current_user.id,
            datetime.now().strftime("%Y-%m-%d %H:%M")
        )
    )
    conn.commit()
    conn.close()

    return redirect("/dashboard")

# ---------- INLINE QUANTITY UPDATE ----------
@app.route("/update-qty/<int:id>", methods=["POST"])
@login_required
def update_quantity(id):
    qty = request.form["quantity"]

    conn = get_db()
    conn.execute(
        """UPDATE inventory
           SET quantity=?, updated_at=?
           WHERE id=? AND user_id=?""",
        (
            int(qty),
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            id,
            current_user.id
        )
    )
    conn.commit()
    conn.close()

    return redirect("/dashboard")

# ---------- EDIT PAGE ----------
@app.route("/edit/<int:id>")
@login_required
def edit_item(id):
    conn = get_db()
    item = conn.execute(
        "SELECT * FROM inventory WHERE id=? AND user_id=?",
        (id, current_user.id)
    ).fetchone()
    conn.close()
    return render_template("edit.html", item=item)

# ---------- FULL UPDATE ----------
@app.route("/update/<int:id>", methods=["POST"])
@login_required
def update_item(id):
    qty = request.form["quantity"]

    conn = get_db()
    conn.execute(
        """UPDATE inventory
           SET quantity=?, updated_at=?
           WHERE id=? AND user_id=?""",
        (
            int(qty),
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            id,
            current_user.id
        )
    )
    conn.commit()
    conn.close()

    return redirect("/dashboard")



# ---------- DELETE ----------
@app.route("/delete/<int:id>", methods=["POST"])
@login_required
def delete_item(id):
    conn = get_db()
    conn.execute(
        "DELETE FROM inventory WHERE id=? AND user_id=?",
        (id, current_user.id)
    )
    conn.commit()
    conn.close()

    return redirect("/dashboard")

# ---------- RUN ----------
if __name__ == "__main__":
    app.run(debug=True)
