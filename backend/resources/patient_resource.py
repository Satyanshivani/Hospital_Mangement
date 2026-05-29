from flask_restful import Resource, reqparse
from flask import request
from services import Patientservice
from resources import validate_date
from flask_security import auth_required, roles_accepted, roles_required, current_user


parser = reqparse.RequestParser()
parser.add_argument('name', type=str)
parser.add_argument('email', type=str)
parser.add_argument('password',type=str)
parser.add_argument('active',type=bool) 
parser.add_argument('contact_number',type=str)
parser.add_argument('gender',type=str)
parser.add_argument('date_of_birth',type=validate_date)
parser.add_argument('address',type=str)



class PatientResource(Resource):
    @auth_required('token')
    @roles_accepted('admin', 'doctor', 'patient')
    def get(self, id):
        return Patientservice.get_by_id(id)
    
    @auth_required('token')
    @roles_accepted('admin', 'patient')
    def put(self, id):
        data = request.get_json()
        return Patientservice.update_patient(id, data)
    
    @auth_required('token')
    @roles_accepted('admin', 'patient')
    def patch(self, id):
        data = request.get_json()

        return Patientservice.update_patient(id,data)
    
    @auth_required('token')
    @roles_required('admin')
    def delete(self,id):
        return Patientservice.delete_patient(id)

class PatientListResource(Resource):
    @auth_required('token')
    @roles_required('admin')
    def get(self):
        return Patientservice.get_all()

    @auth_required('token')
    @roles_required('admin')
    def post(self):
        data = request.get_json()
        if not data:
            return {"error": "No input data provided"}, 400
        # For admin to add patient, we can reuse AuthService register logic or implement here
        # Let's use a dedicated method in Patientservice
        return Patientservice.create_patient(data)