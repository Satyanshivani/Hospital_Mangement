
from .utils import validate_date
from flask import Blueprint
from flask_restful import Api

api_bp = Blueprint('api', __name__, url_prefix='/api')

api = Api(api_bp)

from .auth_resource import LoginResource, RegisterResource
from .department_resource import DepartmentResource,DepartmentListResource
from .doctors_resource import DoctorResource,DoctorListResource
from .patient_resource import PatientListResource, PatientResource
from .avail_resource import AvailResource, AvailListResource
from .appointment_resource import AppointmentResource, AppointmentListResource
from .treatment_resource import TreatmentResource, TreatmentListResource

api.add_resource(LoginResource, '/login')
api.add_resource(RegisterResource, '/register')

api.add_resource(DepartmentResource, '/department/<int:id>')
api.add_resource(DepartmentListResource, '/department')

api.add_resource(DoctorResource, '/doctor/<int:id>') 
api.add_resource(DoctorListResource, '/doctor')

api.add_resource(PatientResource, '/patient/<int:id>')
api.add_resource(PatientListResource, '/patient')

api.add_resource(AvailResource, '/availability/<int:doctor_id>')
api.add_resource(AvailListResource, '/availability')

api.add_resource(AppointmentResource, '/appointment/<int:id>')
api.add_resource(AppointmentListResource, '/appointment')


api.add_resource(TreatmentResource, '/treatment/<int:id>')
api.add_resource(TreatmentListResource, '/treatment')