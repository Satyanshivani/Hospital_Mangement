from models import db, Appointment
from datetime import datetime, date
from flask_security import current_user

class AppointmentService():
    @staticmethod
    def get_by_id(id):
        appointment = Appointment.query.filter_by(id=id).first()
        try:
            if appointment:
                data = {
                    "id": appointment.id,
                    "doctor_id": appointment.doctor_id,
                    "patient_id": appointment.patient_id,
                    "date": str(appointment.appointment_date),
                    "slot": appointment.appointment_slot,
                    "status": appointment.status
                }
                return {"data": data}, 200
            else:
                return {"error": "Appointment not found"}, 404
        except Exception as e:
            return {"error": f"Error retrieving appointment: {e}"}, 500

    @staticmethod
    def create_appointment(data):
        try:
            from datetime import datetime
            date_str = data.get('appointment_date')
            if isinstance(date_str, str):
                try:
                    appointment_date = datetime.strptime(date_str, "%Y-%m-%d").date()
                except ValueError:
                    return {"error": "Date must be in YYYY-MM-DD format"}, 400
            else:
                appointment_date = date_str

            appointment_slot = data.get('appointment_slot')
            patient_id = data.get('patient_id')
            doctor_id = data.get('doctor_id')
            visit_type = data.get('visit_type', 'in_person')

            new_appointment = Appointment(
                appointment_date=appointment_date,
                appointment_slot=appointment_slot,
                patient_id=patient_id,
                doctor_id=doctor_id,
                visit_type=visit_type,
                status="booked"
            )
            db.session.add(new_appointment)
            db.session.commit()
            return {"message": "Appointment created successfully"}, 201
        except Exception as e:
            db.session.rollback()
            return {"error": f"Error creating appointment: {str(e)}"}, 500
        
    @staticmethod
    def get_all():
        try:
            if current_user.role=="patient":
                appointments = Appointment.query.filter_by(patient_id=current_user.id).all()
            elif current_user.role=="doctor":
                appointments = Appointment.query.filter_by(doctor_id=current_user.id).all()
            elif current_user.role=="admin":
                appointments = Appointment.query.all()
            
            data = []
            if appointments:
                for appointment in appointments:
                    row = {
                        "id": appointment.id,
                        "doctor_id": appointment.doctor_id,
                        "patient_id": appointment.patient_id,
                        "patient_name": appointment.patient.user.name if appointment.patient else "N/A",
                        "doctor_name": appointment.doctor.user.name if appointment.doctor else "N/A",
                        "department": appointment.doctor.department.dep_name if appointment.doctor and appointment.doctor.department else "N/A",
                        "date": str(appointment.appointment_date),
                        "slot": appointment.appointment_slot,
                        "status": appointment.status
                    }
                    data.append(row)
            return {"data": data}, 200
        except Exception as e:
            return {"error": f"Error retrieving appointments: {e}"}, 500    
        
    @staticmethod
    def update_appointment(id, data):
        appointment = Appointment.query.get(id)
        if not appointment:
            return {"error": "Appointment not found"}, 404
        try:
            from datetime import datetime
            for key, value in data.items():
                if value is None:
                    continue
                if key == 'appointment_date' and isinstance(value, str):
                    try:
                        value = datetime.strptime(value, "%Y-%m-%d").date()
                    except ValueError:
                        continue
                if hasattr(appointment, key):
                    setattr(appointment, key, value)
            db.session.commit()
            return {"message": "Appointment updated successfully"}, 200
        except Exception as e:
            db.session.rollback()
            return {"error": f"Error updating appointment: {str(e)}"}, 500