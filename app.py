from flask import Flask, render_template, abort
from data.doctors import doctors

app = Flask(__name__)


# ==================================================
# Helper Functions
# ==================================================

def get_doctor_by_id(doctor_id):
    """
    Returns doctor dictionary if found,
    otherwise returns None.
    """
    return next(
        (doctor for doctor in doctors if doctor["id"] == doctor_id),
        None
    )


# ==================================================
# Routes
# ==================================================

@app.route("/")
def home():
    """
    Landing Page
    """
    featured_doctors = doctors[:3]

    return render_template(
        "index.html",
        featured_doctors=featured_doctors
    )


@app.route("/doctors")
def doctors_page():
    """
    Doctors Listing Page
    """
    return render_template(
        "doctors.html",
        doctors=doctors
    )

@app.route("/specialities")
def specialities():
    return render_template("specialities.html")

@app.route("/hospitals")
def hospitals():
    return render_template("hospitals.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/my-appointments")
def my_appointments():
    return render_template("my_appointments.html")

@app.route("/doctor/<int:doctor_id>")
def doctor_profile(doctor_id):
    """
    Doctor Profile Page
    """
    doctor = get_doctor_by_id(doctor_id)

    if not doctor:
        abort(404)

    return render_template(
        "doctor_profile.html",
        doctor=doctor
    )


@app.route("/appointment/<int:doctor_id>")
def appointment_page(doctor_id):
    """
    Appointment Booking Page
    """
    doctor = get_doctor_by_id(doctor_id)

    if not doctor:
        abort(404)

    return render_template(
        "appointment.html",
        doctor=doctor
    )


@app.route("/confirmation")
def confirmation_page():
    """
    Appointment Confirmation Page
    """
    return render_template(
        "confirmation.html"
    )


# ==================================================
# Error Handlers
# ==================================================

@app.errorhandler(404)
def page_not_found(error):
    return (
        render_template("404.html"),
        404
    )


# ==================================================
# Application Entry Point
# ==================================================

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )