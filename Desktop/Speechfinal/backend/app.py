from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from routes.assessment_routes import assessment_bp
from config.config import Config
from db.connection import db 
from routes.sentence_routes import sentence_bp 

app = Flask(__name__)
CORS(app,origins=["http://localhost:5173"])


app.config["JWT_SECRET_KEY"] = Config.SECRET_KEY
app.config["SQLALCHEMY_DATABASE_URI"] = Config. SQLALCHEMY_DATABASE_URI
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


db.init_app(app)  
jwt = JWTManager(app)



app.register_blueprint(assessment_bp, url_prefix="/api/assessment/")
app.register_blueprint(sentence_bp, url_prefix="/api")


with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(port=5000, debug=True)


