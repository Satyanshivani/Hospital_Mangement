import json
from models import db, DoctorAvailability

class AvailService():
    @staticmethod
    def create_availability(data):
        try:
            doctor_id = data.get('doctor_id')
            schedule = data.get('schedule')
            # accept schedule as JSON string or object
            if isinstance(schedule, str):
                try:
                    schedule = json.loads(schedule)
                except Exception:
                    # keep original string if it isn't valid JSON
                    pass
            availability = DoctorAvailability.query.filter_by(doctor_id=doctor_id).first()
            if availability:
                availability.schedule = schedule
                db.session.commit()
                return {"message": "Doctor availability updated successfully"}, 200
            
            availability = DoctorAvailability(
                doctor_id=doctor_id,
                schedule=schedule
            )
            db.session.add(availability)
            db.session.commit()
            return {"message": "Doctor availability created successfully"}, 201
        except Exception as e:
            db.session.rollback()
            return {"error": f"Error creating doctor availability: {e}"}, 500

    @staticmethod
    def get_availability(doctor_id):
        try:
            availability = DoctorAvailability.query.filter_by(doctor_id=doctor_id).first()
            if availability:
                data = {
                    "id": availability.id,
                    "doctor_id": availability.doctor_id,
                    "schedule": availability.schedule
                }
                return {"data": data}, 200
            else:
                return {"error": "Doctor availability not found"}, 404
        except Exception as e:
            return {"error": f"Error retrieving doctor availability: {e}"}, 500
        
    @staticmethod
    def update_availability(data):
        try:
            doctor_id = data.get('doctor_id')
            schedule = data.get('schedule')
            # accept schedule as JSON string or object
            if isinstance(schedule, str):
                try:
                    schedule = json.loads(schedule)
                except Exception:
                    pass
            availability = DoctorAvailability.query.filter_by(doctor_id=doctor_id).first()
            if not availability:
                return {"error": "Doctor availability not found"}, 404
            
            availability.schedule = schedule
            db.session.commit()
            return {"message": "Doctor availability updated successfully"}, 200
        except Exception as e:
            db.session.rollback()
            return {"error": f"Error updating doctor availability: {e}"}, 500
        
    @staticmethod
    def delete_availability(doctor_id):
        try:
            availability = DoctorAvailability.query.filter_by(doctor_id=doctor_id).first()
            if not availability:
                return {"error": "Doctor availability not found"}, 404
            
            db.session.delete(availability)
            db.session.commit()
            return {"message": "Doctor availability deleted successfully"}, 200
        except Exception as e:
            db.session.rollback()
            return {"error": f"Error deleting doctor availability: {e}"}, 500