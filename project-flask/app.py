
"""
Buildathon 2 - Flask Web Application

Run:
    python app.py

Open:
    http://127.0.0.1:8000
"""

from flask import (
    Flask,
    redirect,
    render_template,
    request,
    url_for,
    flash
)

app = Flask(__name__)
app.secret_key = "buildathon-secret-key"

# ---------- Project Data ----------

items = []


# ---------- Home Page ----------

@app.route("/")
def home():
    return render_template(
        "index.html",
        items=items
    )


# ---------- Add New Item ----------

@app.route("/add", methods=["POST"])
def add():

    item = request.form.get("item", "").strip()

    if item:
        items.append(item)
        flash("Item added successfully!", "success")
    else:
        flash("Please enter a valid item.", "error")

    return redirect(url_for("home"))


# ---------- About Page ----------

@app.route("/about")
def about():
    return render_template("about.html")


# ---------- Delete Item ----------

@app.route("/delete/<int:item_id>", methods=["POST"])
def delete(item_id):

    if 0 <= item_id < len(items):
        items.pop(item_id)
        flash("Item deleted successfully!", "success")
    else:
        flash("Item not found.", "error")

    return redirect(url_for("home"))


# ---------- Statistics Page ----------

@app.route("/stats")
def stats():

    total_items = len(items)

    return render_template(
        "stats.html",
        total_items=total_items
    )


# ---------- Run Application ----------

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=8000,
        debug=True
    )
