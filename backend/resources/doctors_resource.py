from flask_restful import Resource, reqparse
from flask import request
from services import Doctorservice
from flask_security import auth_required, roles_accepted, roles_required, current_user


parser = reqparse.RequestParser()
parser.add_argument('name', type=str, required=True)
parser.add_argument('email', type=str, required=True)
parser.add_argument('password', type=str)
parser.add_argument('active', type=bool)

parser.add_argument('qualification', type=str)
parser.add_argument('specialization', type=str)
parser.add_argument('experience', type=int)
parser.add_argument('short_bio', type=str)
parser.add_argument('department_id', type=int)

parser.add_argument('id',type=int)

service = Doctorservice         

class DoctorResource(Resource):
    @auth_required('token')
    def get(self, id):
        return Doctorservice.get_by_id(id)

    @auth_required('token')
    @roles_accepted('admin', 'doctor')
    def put(self, id):
        data = request.get_json()
        return Doctorservice.update_doctor(id, data)

    @auth_required('token')
    @roles_accepted('admin', 'doctor')
    def patch(self, id):
        data = request.get_json()
        return Doctorservice.update_doctor(id, data)

    @auth_required('token')
    @roles_required('admin')
    def delete(self, id):
        return Doctorservice.delete_doc(id)


class DoctorListResource(Resource):
    @auth_required('token')
    def get(self):
        return Doctorservice.get_all()

    @auth_required('token')
    @roles_required('admin')
    def post(self):
        data = request.get_json()
        if not data:
            return {"error": "No input data provided"}, 400
        return Doctorservice.register_doc(data)