from models import db, Department

class Departmentservice():

    @staticmethod
    def register_dept(data):

        dep_name = data.get('dep_name')
        description = data.get('description')
        dept = Department.query.filter_by(dep_name=dep_name).first()
        if dept:
            return {"error": "Department already exists."}, 500
        try:
            new_dept = Department(
                description=description,
                dep_name=dep_name
            )

            db.session.add(new_dept)
            db.session.commit()
            return {"message": "Department created successfully!"}, 201
        except Exception as e:
            db.session.rollback()
            return {"error":f"Department not created: {e}"}, 500
        
    @staticmethod
    def get_all():
        depts = Department.query.all()

        data = []
        if depts:
            for dept in depts:
                row = {'id':dept.id,
                        'dep_name':dept.dep_name,
                        'description':dept.description
                             }
                data.append(row)
                
        return {'data':data}, 200
        
    @staticmethod
    def get_by_id(id):
        dept = Department.query.get(id)
        if dept:
            data = {
                'id':dept.id,
                'dep_name':dept.dep_name,
                'description':dept.description
            }
            return {'data':data}, 200
        else:
            return {"error": "department not found"}, 404
        

    @staticmethod
    def update_dept(id,data):
        dept = Department.query.get(id)  
        
        if not dept:
            return {"error": "Department not found"}, 404

        try:
            dept_keys = ['dep_name','description']
            for key, value in data.items():
                if value is None:
                    continue
                elif key in dept_keys:
                    setattr(dept,key,value)
            
            db.session.commit()
            return {"message": "Department updated successfully"}, 200

        except Exception as e:
            db.session.rollback()
            return {"error": str(e)}, 500
        
    @staticmethod
    def delete_dept(id):
        dept = Department.query.get(id)
        if not dept:
            return {"error": "Department not found"}, 404
        
        doctors = dept.doctors

        try:
            for doc in doctors :
                user = doc.user
                db.session.delete(user)

            db.session.delete(dept)
            db.session.commit()
            return {"message": "Department deleted successfully"}, 200
        except Exception as e :
            db.session.rollback()
            return {"error": str(e)}, 500