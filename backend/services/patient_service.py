# from models import db, Patient,User
# from flask_security import hash_password

# class Patientservice():
#     @staticmethod
#     def get_by_id(id):
#         patient = Patient.query.get(id)
#         try:
#             if patient:
#                 data = {
#                     "id": patient.user_id,
#                     "name": patient.user.name,
#                     "email": patient.user.email,
#                     "contact_number": patient.contact_number,
#                     "gender": patient.gender,
#                     "date_of_birth": str(patient.date_of_birth),
#                     "address": patient.address
#                 }
#                 return {"data": data}, 200
#             else:
#                 return {"error": "Patient not found"}, 404
#         except Exception as e:
#             return {"error": f"Error retrieving patient: {e}"}, 500
        
#     @staticmethod
#     def get_all():
#         try:
#             patients = Patient.query.all()
#             if patients:
#                 data = []
#                 for patient in patients:
#                     row = {
#                         "id": patient.user_id,
#                         "name": patient.user.name,
#                         "email": patient.user.email,
#                         "contact_number": patient.contact_number,
#                         "gender": patient.gender,
#                         "date_of_birth": str(patient.date_of_birth),
#                         "address": patient.address
#                     }
#                     data.append(row)
#                 return {"data": data}, 200
#             else:
#                 return {"error": "No patients found"}, 404
#         except Exception as e:
#             return {"error": f"Error retrieving patients: {e}"}, 500
    
#     @staticmethod
#     def update_patient(id, data):
#         user = User.query.get(id)
#         patient = Patient.query.get(id)
#         if not patient:
#             return {"error": "Patient not found"}, 404
        
#         try:
#             user_keys = ['name','email','password','active']
#             patient_keys = ['contact_number','gender','date_of_birth','address']
#             for key, value in data.items():
#                 if value is None:
#                     continue
#                 if key in user_keys:
#                     if key == 'password':
#                         user.password = hash_password(value)
#                     else:
#                         setattr(user,key,value)
#                 elif key in patient_keys:
#                     setattr(patient,key,value)

#             db.session.commit()
#             return {"message": "Patient updated successfully"}, 200
#         except Exception as e:
#             db.session.rollback()
#             return {"error": f"Error updating patient: {e}"}, 500
    
#     @staticmethod
#     def delete_patient(id):
#         patient = Patient.query.get(id)
#         user = User.query.get(id)
#         if not patient:
#             return {"error": "Patient not found"}, 404
        
#         try:
#             db.session.delete(patient)
#             db.session.delete(user)
#             db.session.commit()
#             return {"message": "Patient deleted successfully"}, 200
#         except Exception as e:
#             db.session.rollback()
#             return {"error": f"Error deleting patient: {e}"}, 500


from models import db, Patient, User
from flask_security import hash_password

class Patientservice():
    @staticmethod
    def get_by_id(id):
        patient = Patient.query.get(id)
        try:
            if patient:
                data = {
                    "user_id": patient.user_id,
                    "name": patient.user.name,
                    "email": patient.user.email,
                    "contact_number": patient.contact_number,
                    "gender": patient.gender,
                    "date_of_birth": str(patient.date_of_birth),
                    "address": patient.address,
                    "active": patient.user.active
                }
                return {"data": data}, 200
            else:
                return {"error": "Patient not found"}, 404
        except Exception as e:
            return {"error": f"Error retrieving patient: {e}"}, 500
        
    @staticmethod
    def get_all():
        try:
            patients = Patient.query.all()
            data = []
            if patients:
                for patient in patients:
                    row = {
                        "user_id": patient.user_id,
                        "name": patient.user.name,
                        "email": patient.user.email,
                        "contact_number": patient.contact_number,
                        "gender": patient.gender,
                        "date_of_birth": str(patient.date_of_birth),
                        "address": patient.address,
                        "active": patient.user.active
                    }
                    data.append(row)
            return {"data": data}, 200
        except Exception as e:
            return {"error": f"Error retrieving patients: {e}"}, 500
    
    @staticmethod
    def create_patient(data):
        email = data.get('email')
        password = data.get('password')
        name = data.get('name')
        
        if not email or not password or not name:
            return {"error": "Missing required fields (email, password, name)"}, 400
            
        user = User.query.filter_by(email=email).first()
        if user:
            return {"error": "User with this email already exists"}, 409
            
        try:
            from flask import current_app as app
            from flask_security import hash_password
            from datetime import datetime
            
            dob_str = data.get('date_of_birth')
            dob = None
            if dob_str:
                try:
                    dob = datetime.strptime(dob_str, "%Y-%m-%d").date()
                except ValueError:
                    return {"error": "Date of birth must be in YYYY-MM-DD format"}, 400

            import uuid
            datastore = app.datastore
            new_user = datastore.create_user(
                email=email,
                name=name,
                password=hash_password(password),
                active=True,
                fs_uniquifier=str(uuid.uuid4())
            )

            role = datastore.find_role('patient')
            if not role:
                role = datastore.create_role(name='patient', description='patient_user')
            
            datastore.add_role_to_user(new_user, role)
            db.session.commit()

            new_patient = Patient(
                user_id=new_user.id,
                gender=data.get('gender'),
                contact_number=data.get('contact_number'),
                address=data.get('address'),
                date_of_birth=dob
            )
            db.session.add(new_patient)
            db.session.commit()
            
            return {"message": "Patient created successfully", "user_id": new_user.id}, 201
        except Exception as e:
            db.session.rollback()
            return {"error": f"Error creating patient: {str(e)}"}, 500

    @staticmethod
    def update_patient(id, data):
        user = User.query.get(id)
        patient = Patient.query.get(id)
        if not patient:
            return {"error": "Patient not found"}, 404
        
        try:
            from datetime import datetime
            user_keys = ['name','email','password','active']
            patient_keys = ['contact_number','gender','date_of_birth','address']
            
            for key, value in data.items():
                if value is None:
                    continue
                if key in user_keys:
                    if key == 'password':
                        from flask_security import hash_password
                        user.password = hash_password(value)
                    else:
                        setattr(user, key, value)
                elif key in patient_keys:
                    if key == 'date_of_birth' and isinstance(value, str):
                        try:
                            value = datetime.strptime(value, "%Y-%m-%d").date()
                        except ValueError:
                            continue # or return error
                    setattr(patient, key, value)

            db.session.commit()
            return {"message": "Patient updated successfully"}, 200
        except Exception as e:
            db.session.rollback()
            return {"error": f"Error updating patient: {str(e)}"}, 500
    
    @staticmethod
    def delete_patient(id):
        patient = Patient.query.get(id)
        user = User.query.get(id)
        if not patient:
            return {"error": "Patient not found"}, 404
        
        try:
            db.session.delete(patient)
            db.session.delete(user)
            db.session.commit()
            return {"message": "Patient deleted successfully"}, 200
        except Exception as e:
            db.session.rollback()
            return {"error": f"Error deleting patient: {e}"}, 500