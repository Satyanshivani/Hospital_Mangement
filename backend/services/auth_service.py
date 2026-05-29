from models import db, User,Patient
from flask_security import login_required
from flask_security.utils import verify_password, hash_password
from flask import current_app as app


class AuthService:

    @staticmethod
    def login_user(data):
        email = data.get('email')
        password = data.get('password')
        
        if not email or not password:
            return {"error": "Email and password are required"}, 400
            
        user = User.query.filter_by(email=email).first()
        if user:
            if verify_password(password, user.password):
                if not user.active:
                    return {"error": "Your account has been blacklisted. Please contact admin."}, 403
                
                token = user.get_auth_token()
                data = {
                    "user_id": user.id, 
                    "token": token,
                    "role": user.role, 
                    "name": user.name
                }
                return {"message": "Login successful", "data": data}, 200
            else:
                return {"error": "Invalid password"}, 401
        else:
            return {"error": "User not found"}, 404
        
    @staticmethod
    def register_user(data):
        email = data.get('email')
        password = data.get('password')
        name = data.get('name')
        
        if not email or not password or not name:
            return {"error": "Missing required fields (email, password, name)"}, 400
            
        user = User.query.filter_by(email=email).first()
        if user:
            return {"error": "Email already exists"}, 409
            
        try:
            import uuid
            from datetime import datetime
            dob_str = data.get('date_of_birth')
            dob = None
            if dob_str:
                try:
                    dob = datetime.strptime(dob_str, "%Y-%m-%d").date()
                except ValueError:
                    return {"error": "Date of birth must be in YYYY-MM-DD format"}, 400

            datastore = app.datastore
            user = datastore.create_user(
                email=email,
                name=name,
                password=hash_password(password),
                active=True,
                fs_uniquifier=str(uuid.uuid4())
            )

            role = datastore.find_role('patient')
            if not role:
                role = datastore.create_role(name='patient', description='patient_user')
            
            datastore.add_role_to_user(user, role)
            db.session.commit()

            patient = Patient(
                user_id=user.id,
                gender=data.get('gender'),
                contact_number=data.get('contact_number'),
                address=data.get('address'),
                date_of_birth=dob
            )
            db.session.add(patient)
            db.session.commit()
            
            return {"message": "Registration successful"}, 201
        except Exception as e:
            db.session.rollback()
            return {"error": f"User not created: {str(e)}"}, 500
        
        
        