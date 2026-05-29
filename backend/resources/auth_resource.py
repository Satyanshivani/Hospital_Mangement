from flask_restful import Resource, reqparse
from flask import request
from services import AuthService
from resources import validate_date


parser = reqparse.RequestParser()
parser.add_argument('email', type=str)
parser.add_argument('password', type=str)
parser.add_argument('name',type=str)
parser.add_argument('contact_number',type=str)
parser.add_argument('address',type=str)
parser.add_argument('date_of_birth',type=validate_date)
service = AuthService

class LoginResource(Resource):
    def post(self):
        data = request.get_json()
        if not data:
            return {"error": "No input data provided"}, 400
        return service.login_user(data)


class RegisterResource(Resource):
    def post(self):
        data = request.get_json()
        if not data:
            return {"error": "No input data provided"}, 400
        return service.register_user(data)