from extensions import db
from datetime import datetime
from flask_security.core import UserMixin,RoleMixin



class User(db.Model, UserMixin):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    email = db.Column(db.String, unique=True, nullable=False)
    password = db.Column(db.String, nullable=False)

    fs_uniquifier = db.Column(db.String, unique=True, nullable=False)
    active = db.Column(db.Boolean(), default=True)
    
    roles = db.relationship('Role', secondary='user_roles', backref='bearers', lazy=True)
    @property
    def role(self):
        if self.roles:
            return self.roles[0].name
        return None

    doctor_profile = db.relationship("Doctor", backref="user", uselist=False,cascade="all, delete-orphan")
    patient_profile = db.relationship("Patient", backref="user", uselist=False, cascade="all, delete-orphan")

class Role(db.Model, RoleMixin):
    __tablename__ = 'role'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.String(255), nullable=True)

class UserRoles(db.Model):
    __tablename__ = 'user_roles'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    role_id = db.Column(db.Integer, db.ForeignKey('role.id'), nullable=False)


class Doctor(db.Model):
    __tablename__ = "doctors"

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), primary_key=True)
    
    qualification = db.Column(db.String)
    specialization = db.Column(db.String, nullable=False)
    experience  = db.Column(db.Integer)
    short_bio  = db.Column(db.String)

    department_id = db.Column(db.Integer, db.ForeignKey("departments.id"))

    appointments = db.relationship("Appointment", backref="doctor", uselist=True, cascade="all, delete-orphan")
    availabilities = db.relationship("DoctorAvailability", backref="doctor",cascade="all, delete-orphan")


class Department(db.Model):
    __tablename__ = "departments"

    id = db.Column(db.Integer, primary_key=True)
    dep_name = db.Column(db.String, unique=True)
    description = db.Column(db.String)

    doctors = db.relationship("Doctor", backref="department", cascade="all, delete-orphan", uselist=True)


class Patient(db.Model):
    __tablename__ = "patients"

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), primary_key=True)

    contact_number = db.Column(db.String, nullable=False)
    address = db.Column(db.String)
    date_of_birth = db.Column(db.Date)
    gender = db.Column(db.Enum("male", "female", "other"))

    appointments = db.relationship("Appointment", backref="patient", uselist=True, cascade="all, delete-orphan")

class DoctorAvailability(db.Model):
    __tablename__ = 'doctor_availability'

    id = db.Column(db.Integer, primary_key=True)
    schedule = db.Column(db.JSON, nullable=False) 
    #{"mon":{"morning":True, "afternoon":True}, "tue":{"morning":False, "afternoon":True}, "wed":{"morning":True, "afternoon":False}, "thu":{"morning":True, "afternoon":True}, "fri":{"morning":False, "afternoon":False}, "sat":{"morning":True, "afternoon":True}, "sun":{"morning":False, "afternoon":False}}

    doctor_id = db.Column(db.Integer, db.ForeignKey("doctors.user_id"), nullable=False)



class Appointment(db.Model):
    __tablename__ = "appointments"

    id = db.Column(db.Integer, primary_key=True)
    appointment_date = db.Column(db.Date, nullable=False)
    appointment_slot = db.Column(db.Enum("morning", "afternoon"), nullable=False)
    status = db.Column(db.Enum("booked", "completed", "cancelled"),default="booked",nullable=False)
    visit_type = db.Column(db.Enum("in_person", "online"),default="in_person")


    patient_id = db.Column(db.Integer, db.ForeignKey("patients.user_id"))
    doctor_id = db.Column(db.Integer, db.ForeignKey("doctors.user_id"))

    patient_history = db.relationship("PatientHistory", backref="appointment", uselist=False, cascade="all, delete-orphan")

class PatientHistory(db.Model):
    __tablename__ = "patient_histories"

    appointment_id = db.Column(db.Integer, db.ForeignKey("appointments.id"), primary_key=True)
    
    test_done = db.Column(db.String)      
    diagnosis = db.Column(db.String)
    prescription = db.Column(db.Text)
    medicine = db.Column(db.String)


