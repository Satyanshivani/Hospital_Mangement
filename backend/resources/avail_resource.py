from flask_restful import Resource, reqparse  
from flask import request
from services import AvailService
from resources import validate_date
from flask_security import auth_required, roles_accepted,roles_required


parser = reqparse.RequestParser()
parser.add_argument('doctor_id', type=int, )
parser.add_argument('schedule', type=str)

service = AvailService

class AvailListResource(Resource):

    @auth_required('token')
    @roles_accepted('doctor', 'admin', "patient")
    def post(self):
        data = request.get_json()

        return service.create_availability(data)

class AvailResource(Resource):
    @auth_required('token')
    @roles_accepted('doctor', 'admin', "patient")
    def get(self, doctor_id):
        if not doctor_id:
            return {"error": "doctor_id query parameter is required"}, 400
        
        return service.get_availability(doctor_id)
    
    @auth_required('token')
    @roles_accepted('doctor', 'admin')
    def patch(self, doctor_id):
        data = request.get_json()
        data['doctor_id'] = doctor_id

        return service.update_availability(data)

    @auth_required('token')
    @roles_required('admin')
    def delete(self, doctor_id):
        return service.delete_availability(doctor_id)