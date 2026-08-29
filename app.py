from flask import Flask, render_template, request
import pymysql

app = Flask(__name__)

db = pymysql.connect(
    host="awspr.csloeik8yepf.us-east-1.rds.amazonaws.com",
    user="admin",
    password="Admin-1234",
    database="studentdb",
    cursorclass=pymysql.cursors.DictCursor
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register", methods=["POST"])
def register():

    name = request.form["name"]
    email = request.form["email"]
    course = request.form["course"]

    cursor = db.cursor()

    sql = """
    INSERT INTO students(name,email,course)
    VALUES(%s,%s,%s)
    """

    cursor.execute(sql, (name, email, course))
    db.commit()

    return render_template(
        "success.html",
        name=name,
        email=email,
        course=course
    )

@app.route("/students")
def students():
    cursor = db.cursor()

    cursor.execute("SELECT * FROM students ORDER BY id DESC")

    data = cursor.fetchall()

    return render_template("students.html", students=data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
