from flask_restful import Resource, reqparse
from flask import request
from resources import validate_date
from services import AppointmentService
from flask_security import auth_required,roles_required,roles_accepted

parser = reqparse.RequestParser()

parser.add_argument("appointment_date", type=validate_date)
parser.add_argument("appointment_slot", type=str)
parser.add_argument("status", type=str)
parser.add_argument("visit_type", type=str)
parser.add_argument("doctor_id", type=int)
parser.add_argument("patient_id",type=int)
service = AppointmentService

class AppointmentResource(Resource):
    @auth_required('token')
    @roles_accepted('admin', "doctor", "patient")
    def get(self, id):
        return service.get_by_id(id)
    
    @auth_required('token')
    @roles_accepted("admin", "doctor", "patient")
    def patch(self, id):
        data = request.get_json()
        return service.update_appointment(id, data)

class AppointmentListResource(Resource):
    @auth_required('token')
    @roles_accepted("admin", "doctor", "patient")
    def get(self):
        return service.get_all()
    
    @auth_required('token')
    @roles_accepted("patient", "admin") # Allow admin to book too if needed
    def post(self):
        data = request.get_json()
        if not data:
            return {"error": "No input data provided"}, 400
        return service.create_appointment(data)
