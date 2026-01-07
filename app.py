from flask import Flask, request, render_template, redirect, url_for, flash

app = Flask(__name__)
app.config['SECRET_KEY'] = '36bdd884c6c409b33e9564bfa600648178acb4e43a74e4930851111465b0fbf1'


def valid_data(form_info):
    errors=[]
    if not form_info["name"]:
        errors.append("Name is Required!!")
    if "@" not in form_info["email"]:
        errors.append("Email is Wrong!")
    if len(form_info["password"])<8:
        errors.append("Password should be at least 8 char")
    if form_info["password"] != form_info["confirm_password"]:
        errors.append("Not the same password!")
    if form_info["bio"] and len(form_info["bio"]) < 20:
        errors.append("Bio must be at least 20 characters.")
    if not form_info['terms']:
        errors.append("You have to AGREE")
    return errors


@app.route("/", methods=["GET", "POST"])
def formpost():
    errors=[] #Always exists to avoids template errors
    form_info={} #So the template doesn’t crash on GET
    if request.method == "POST":
        form_info= {
            "name": request.form.get("name", "").strip(),
            "email": request.form.get("email", "").strip(),
            "password": request.form.get("password", ""),
            "confirm_password": request.form.get("confirm_password", ""),
            "bio": request.form.get("bio", "").strip(),
            "terms": request.form.get("terms")
        }
        errors=valid_data(form_info)
        if errors:
            return render_template("index.html",errors=errors,form_info=form_info)
        flash("Done, Thank u")
        return redirect(url_for("formpost"))
    return render_template("index.html", errors=errors, form_info=form_info)


if __name__ == "__main__":
    app.run(debug=True)
