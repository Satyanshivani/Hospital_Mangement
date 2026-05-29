from flask_restful import Resource, reqparse
from flask import request
from resources import validate_date
from services import TreatmentService
from flask_security import auth_required,roles_required,roles_accepted

parser = reqparse.RequestParser()
parser.add_argument('test_done', type=str)
parser.add_argument('diagnosis', type=str)
parser.add_argument('prescription', type=str)
parser.add_argument('medicine', type=str)
parser.add_argument('appointment_id', type=str)


service = TreatmentService()

class TreatmentResource(Resource):
    @auth_required('token')
    @roles_accepted('admin', 'doctor', 'patient')
    def get(self, id):
        return service.get_by_id(id)
    
    @auth_required('token')
    @roles_required('doctor')
    def put(self, id):
        data = parser.parse_args()

        return service.update_treatment(id, data)
    
    @auth_required('token')
    @roles_accepted('doctor')
    def patch(self, id):
        data = request.get_json()

        return service.update_treatment(id, data)

    @auth_required('token')
    @roles_required('admin')
    def delete(self, id):
        return service.delete_treatment(id)
    
class TreatmentListResource(Resource):
    
    @auth_required('token')
    @roles_accepted('admin', 'doctor', 'patient')
    def get(self):
        return service.get_all()

    @auth_required('token')
    @roles_required('doctor')
    def post(self):
        data = parser.parse_args()

        return service.create_treatment(data)

