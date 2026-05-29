from flask_restful import Resource, reqparse
from flask import request
from services import Departmentservice
from flask_security import auth_required,roles_required,roles_accepted

parser = reqparse.RequestParser()
parser.add_argument('dep_name', type=str)
parser.add_argument('description', type=str)

service = Departmentservice

class DepartmentResource(Resource):
    @auth_required('token')
    @roles_accepted('admin', 'doctor', 'patient')
    def get(self,id):
        return service.get_by_id(id)
    
    @auth_required('token')
    @roles_required('admin')
    def put(self,id):
        data = request.get_json()

        return service.update_dept(id, data)
    
    @auth_required('token')
    @roles_required('admin')
    def patch(self,id):
        data = request.get_json()

        return service.update_dept(id, data)
    
    @auth_required('token')
    @roles_required('admin')
    def delete(self,id):
        return service.delete_dept(id)

    
class DepartmentListResource(Resource):
    @auth_required('token')
    @roles_accepted('admin', 'doctor', 'patient')
    def get(self):
        return service.get_all()

    @auth_required('token')
    @roles_required('admin')
    def post(self):
        data = request.get_json()

        return service.register_dept(data)