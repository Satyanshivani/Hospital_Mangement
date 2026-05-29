from flask import Flask
from config import LocalDevelopmentConfig
from flask_security import SQLAlchemyUserDatastore
from models import User, Role, db
from flask_cors import CORS



def create_app():
    
    app = Flask(__name__)

    app.config.from_object(LocalDevelopmentConfig)
    CORS(app)

    db.init_app(app)
    from extensions import security
    datastore = SQLAlchemyUserDatastore(db, User, Role)
    security.init_app(app, datastore)
    
    app.datastore = datastore

    from scripts import database_creation
    database_creation(app)
    from resources import api_bp
    app.register_blueprint(api_bp)
    
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
