import os
from pymongo import MongoClient
from dotenv import load_dotenv
from flask import Flask, request, render_template, redirect, url_for
from bson import ObjectId

load_dotenv()

app = Flask(__name__, template_folder="Frontend", static_folder="Frontend")
client = MongoClient(os.getenv("MONGO_URI"))
db1 = client["contact_db"]
contacts_collection = db1["contacts"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        message = request.form["message"]

        data = {
            "name": name,
            "email": email,
            "phone": phone,
            "message": message
        }

        contacts_collection.insert_one(data)
        return redirect(url_for("view"))
    return render_template("contact.html")

@app.route("/view")
def view():

    contacts = contacts_collection.find()

    return render_template("view.html", contacts=contacts)

@app.route("/edit/<id>", methods=["GET", "POST"])
def edit(id):

    contact_data = contacts_collection.find_one({
        "_id": ObjectId(id)
    })

    if contact_data is None:
        return "Record Not Found"
    if request.method == "POST":

        updated_data = {
            "name": request.form["name"],
            "email": request.form["email"],
            "phone": request.form["phone"],
            "message": request.form["message"]
        }

        contacts_collection.update_one(
            {"_id": ObjectId(id)},
            {"$set": updated_data}
        )

        return redirect(url_for("view"))
    return render_template("edit.html", contact=contact_data)

@app.route("/delete/<id>", methods=["POST"])
def delete(id):

    contacts_collection.delete_one({
        "_id": ObjectId(id)
    })

    return redirect(url_for("view"))


if __name__ == "__main__":
    client.admin.command("ping")
    print("MongoDB Connected Successfully!")
    print("API running on port: 5000")
    app.run(host="127.0.0.1", port=5000, debug=True)