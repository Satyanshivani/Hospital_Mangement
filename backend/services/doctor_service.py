from models import db, Doctor,User,Department
from flask import current_app as app
from flask_security import hash_password

class Doctorservice():
    @staticmethod
    def register_doc(data):

        name = data.get('name')
        email = data.get('email')
        password = data.get('password')
        qualification = data.get('qualification')
        specialization = data.get('specialization')
        experience = data.get('experience')
        short_bio = data.get('short_bio')
        department_id = data.get('department_id')

        try:
            existing_user = User.query.filter_by(email=email).first()
            if existing_user:
                return {"error": "Doctor with this email already exists."}, 500
            
            dept= Department.query.filter_by(id=department_id).first()
            if not dept:
                return {"error": "Department not found"}, 404
            
            import uuid
            datastore = app.datastore

            new_user = datastore.create_user(
                email=email,
                name=name,
                password=hash_password(password),
                active = True,
                fs_uniquifier=str(uuid.uuid4())
            )

            role = datastore.find_role('doctor')
            if role:
                datastore.add_role_to_user(new_user, role)

            db.session.commit()

            new_doctor = Doctor(
                user_id = new_user.id,
                qualification=qualification,
                specialization=specialization,
                experience=experience,
                short_bio=short_bio,
                department_id=dept.id
            )

            db.session.add(new_doctor)
            db.session.commit()
            return {"message": "Doctor created successfully"},201
        
        except Exception as e:
            return {"error":f"Doctor not created: {e}"}, 500
        
    @staticmethod
    def get_all():
        docs = Doctor.query.all()
        
        data = []
        if docs:
            for doc in docs:
                row = {
                    'user_id': doc.user_id,
                    'name': doc.user.name,
                    'email': doc.user.email,
                    'active': doc.user.active,
                    'qualification':doc.qualification,
                    'specialization':doc.specialization,
                    'experience': doc.experience,
                    'short_bio':doc.short_bio,
                    'department_id':doc.department_id
                }
                data.append(row)

        return {'data': data}, 200
        
    @staticmethod
    def get_by_id(id):
        doc = Doctor.query.get(id)
        if doc:
            data = {
                'user_id': doc.user_id,
                'name': doc.user.name,
                'qualification':doc.qualification,
                'specialization':doc.specialization,
                'experience': doc.experience,
                'short_bio':doc.short_bio,
                'department_id':doc.department_id
            }
            return {'data':data}, 200
        else:
            return {"error": "Doctor not found"}, 404
        
    @staticmethod
    def update_doctor(id, data):
        # 1. Find the doctor by the ID from the URL
        user =User.query.get(id)
        doc = Doctor.query.get(id)
        if not doc:
            return {"error": "Doctor not found"}, 404
        
        try:
            user_keys = ['name','email','password','active']
            doc_keys = ['qualification','specialization','experience','short_bio']
            for key, value in data.items():
                if value is None:
                    continue
                if key in user_keys:
                    if key == 'password':
                        user.password = hash_password(value)
                    else:
                        setattr(user,key,value)
                elif key in doc_keys:
                    setattr(doc,key,value)
                    
                elif user.role == 'admin' and key == 'active':
                    user.active = value


            db.session.commit()
            return {"message": "Doctor updated successfully"}, 200

        except Exception as e:
            db.session.rollback()
            return {"error": str(e)}, 500
    
    @staticmethod
    def delete_doc(id):
        user = User.query.get(id)
        if not user:
            return {"error": "User not found"}, 404
        db.session.delete(user)
        db.session.commit()
        return {"message": "Doctor deleted successfully"}, 200
    
