from flask import Blueprint, request
from controllers.assessment_controller import handle_audio_assessment
from flask_jwt_extended import jwt_required,get_jwt_identity
assessment_bp = Blueprint("assessment_bp", __name__)

@assessment_bp.route("/upload", methods=["POST","OPTIONS"])
def upload_audio():
    print("Received request to /upload")
    user_id = request.form.get("user_id")
    audio_file = request.files.get("audio")
    
    return handle_audio_assessment(user_id, audio_file)

