from extensions import db
from flask_security.datastore import SQLAlchemyUserDatastore
from flask_security.utils import hash_password


def database_creation(app):
    with app.app_context():
        db.create_all()
        datastore: SQLAlchemyUserDatastore = app.datastore

        admin_role = datastore.find_or_create_role(name='admin', description='super_user')
        patient_role = datastore.find_or_create_role(name='patient', description='patient_user')
        doctor_role = datastore.find_or_create_role(name='doctor', description='doctor_user')


        if not datastore.find_user(email='admin@gmail.com'):
            import uuid
            admin_user = datastore.create_user(
                email='admin@gmail.com',
                name='Admin_1',
                password=hash_password("pass"),
                fs_uniquifier=str(uuid.uuid4())
            )

        db.session.commit()

        admin_user = datastore.find_user(email='admin@gmail.com')

        admin_role = datastore.find_role('admin')

        datastore.add_role_to_user(admin_user, admin_role)
    
        
        try:
            db.session.commit()
        except:
            db.session.rollback()