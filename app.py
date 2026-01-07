import os
from flask import Flask, request, render_template, redirect, flash, url_for

app = Flask(__name__)

app.config["SECRET_KEY"] = os.getenv('FLASK_SECRET_KEY',"secret_key")

def getData(name):
    isAgreed = request.form.get(name, "")
    return isAgreed.strip()

def validate(form_data):
    errorsList = []
    for key,value in form_data.items():
        if key == "Name" and not value:
            errorsList.append("Name is required")
        if key == "Email" and "@" not in value:
            errorsList.append("Email must contain '@'")
        if key == "Password" and len(value) <8:
            errorsList.append("Password must be at least 8 characters")
        if key == "ConfirmPassword":
            if not value:
                errorsList.append("Confirm password is required")
            elif value != form_data.get("Password"):
                errorsList.append("Confirm password must match password")
        if key == "Bio" and value and len(value) <20:
            errorsList.append("Bio must be at least 20 characters if provided")
        if key == "Agree" and not value:
            errorsList.append("Agree to Terms must be checked.")        
    return errorsList

@app.route("/", methods=['GET', "POST"])
def home():
    form_data = {}
    if request.method=="POST":
        form_data={
            "Name": getData('Name'),
            "Email": getData('Email'),
            "Password": getData('Password'),
            "ConfirmPassword": getData('ConfirmPassword'),
            "Bio": getData('Bio'),
            "Agree": getData('Agree'),
            }
    
        errors_list = validate(form_data)
        if not errors_list:
            flash("Success! Form submitted correctly.", "success")
            return redirect(url_for('home'))
        return render_template("form.html", title="Register", errors = errors_list, values=form_data)


    return render_template("form.html", title="Login")

if __name__ == '__main__':
    app.run(debug=True)