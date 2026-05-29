from models import db, PatientHistory

class TreatmentService():
    @staticmethod
    def create_treatment(data):
        try:
            appointment_id = data.get('appointment_id')
            test_done = data.get('test_done')
            diagnosis = data.get('diagnosis')
            prescription = data.get('prescription')
            medicine = data.get('medicine')

            appointment = PatientHistory.query.filter_by(appointment_id=appointment_id).first()
            if appointment:
                return {"error": "Treatment for this appointment already exists"}, 400
            

            treatment = PatientHistory(
                appointment_id=appointment_id,
                test_done=test_done,
                diagnosis=diagnosis,    
                prescription=prescription,
                medicine=medicine
            )
            db.session.add(treatment)
            db.session.commit()
            return {"message": "Treatment created successfully"}, 201
        except Exception as e:
            db.session.rollback()
            return {"error": f"Error creating treatment: {e}"}, 500
        
    @staticmethod        
    def get_by_id(id):
        treatment = PatientHistory.query.filter_by(appointment_id=id).first()
        try:
            if treatment:
                data = {
                    "appointment_id": treatment.appointment_id,
                    "test_done": treatment.test_done,
                    "diagnosis": treatment.diagnosis,
                    "prescription": treatment.prescription,
                    "medicine": treatment.medicine
                }
                return {"data": data}, 200
            else:
                return {"error": "Treatment not found"}, 404
        except Exception as e:
            return {"error": f"Error retrieving treatment: {e}"}, 500
    
    
    @staticmethod
    def update_treatment(id, data):
        treatment = PatientHistory.query.filter_by(appointment_id=id).first()
        if not treatment:
            return {"error": "Treatment not found"}, 404
        
        try:
            treatment_keys = ['test_done', 'diagnosis', 'prescription', 'medicine']
            for key, value in data.items():
                if value is None:
                    continue
                if key in treatment_keys:
                    setattr(treatment, key, value)

            db.session.commit()
            return {"message": "Treatment updated successfully"}, 200
        except Exception as e:
            db.session.rollback()
            return {"error": f"Error updating treatment: {e}"}, 500
        
    @staticmethod
    def delete_treatment(id):
        treatment = PatientHistory.query.filter_by(appointment_id=id).first()
        if not treatment:
            return {"error": "Treatment not found"}, 404
        
        try:
            db.session.delete(treatment)
            db.session.commit()
            return {"message": "Treatment deleted successfully"}, 200
        except Exception as e:
            db.session.rollback()
            return {"error": f"Error deleting treatment: {e}"}, 500
    @staticmethod
    def get_all():
        try:
            treatments = PatientHistory.query.all()
            data = []
            if treatments:
                for treatment in treatments:
                    data.append({
                        "appointment_id": treatment.appointment_id,
                        "test_done": treatment.test_done,
                        "diagnosis": treatment.diagnosis,
                        "prescription": treatment.prescription,
                        "medicine": treatment.medicine
                    })
            return {"data": data}, 200
        except Exception as e:
            return {"error": f"Error retrieving treatments: {e}"}, 500
    