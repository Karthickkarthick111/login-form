import os


from flask import Flask, jsonify, render_template, request, redirect, url_for
import mysql.connector


app = Flask(__name__, template_folder="Temletes", static_folder="Temletes", static_url_path="")


def get_db_connection():
	return mysql.connector.connect(
		host=os.getenv("MYSQL_HOST", "localhost"),
		user=os.getenv("MYSQL_USER", "root"),
		password=os.getenv("MYSQL_PASSWORD", ""),
		database=os.getenv("MYSQL_DATABASE", "ecommerce"),
	)

@app.route("/")
def login():
    return render_template("login.html")


@app.route("/", methods=["POST"])
def login_submit():
    email = request.form.get("email", "").strip()
    password = request.form.get("password", "").strip()
    # TODO: add your authentication logic here
    return redirect(url_for("home"))


@app.route("/home")
def home():
    return render_template("home.html")


@app.route("/form")
def form():
	return render_template("form.html")


@app.route("/form", methods=["POST"])
def submit_form():
	first_name = request.form.get("first_name", "").strip()
	last_name = request.form.get("last_name", "").strip()
	email = request.form.get("email", "").strip()
	message = request.form.get("message", "").strip()
	connection = None
	cursor = None

	try:
		connection = get_db_connection()
		cursor = connection.cursor()
		cursor.execute(
			"""
			INSERT INTO products (first_name, last_name, email, message)
			VALUES (%s, %s, %s, %s)
			""",
			(first_name, last_name, email, message),
		)
		connection.commit()
		return render_template("form.html", success_message="message was sent successfully")
	except (mysql.connector.Error, RuntimeError) as error:
		return render_template("form.html", error_message=str(error)), 500
	finally:
		if cursor is not None:
			cursor.close()
		if connection is not None:
			connection.close()


@app.route("/db-check")
def db_check():
	try:
		connection = get_db_connection()
		connection.close()
		return jsonify({"message": "Connected to MySQL successfully"})
	except mysql.connector.Error as error:
		return jsonify({"message": "Database connection failed", "error": str(error)}), 500


if __name__ == "__main__":
	app.run(debug=True)
