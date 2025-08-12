from flask import Flask, render_template, redirect, url_for, flash
from forms import LeaveApplicationForm

app = Flask(__name__)
app.config["SECRET_KEY"] = "your_secret_key_here"  

@app.route("/", methods=["GET", "POST"])
def leave_application():
    form = LeaveApplicationForm()
    if form.validate_on_submit():
        duration = (form.end_date.data - form.start_date.data).days + 1
        flash(f"{form.name.data}, your leave request is submitted for {duration} day(s).", "success")
        return redirect(url_for("leave_application"))
    return render_template("leave.html", form=form)

if __name__ == "__main__":
    app.run(debug=False)
