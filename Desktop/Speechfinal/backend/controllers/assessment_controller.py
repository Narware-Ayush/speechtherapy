import os
from flask import jsonify
from config.config import Config
from models.assessment_model import Assessment
from NLP.nlp import run_nlp_pipeline
from db.connection import db
from werkzeug.utils import secure_filename


def handle_audio_assessment(user_id, audio_file):

    print("Missing user_id or audio file", user_id, audio_file)

    if not user_id or not audio_file:
        return jsonify({"error": "Missing user_id or audio file"}), 400

    
    if not os.path.exists(Config.UPLOAD_FOLDER):
        os.makedirs(Config.UPLOAD_FOLDER)

    filename = secure_filename(audio_file.filename)
    file_path = os.path.join(Config.UPLOAD_FOLDER, filename)
    audio_file.save(file_path)
#------------->>>>>>>>>>>> HERE WE WERE CALLING NLP PIPELINE <<<<<<<<<<<<-----------------
    overall_accuracy, fluency_score= run_nlp_pipeline.assessment_result(audio_file)

    print("bro all set hai bas bhej de")

    new_assessment = Assessment(
        user_id=user_id,
        audio_path=file_path,
        overall_accuracy=overall_accuracy,
        fluency_score=fluency_score,
    )

    db.session.add(new_assessment)
    db.session.commit()

    return jsonify({
        "message": "Assessment completed",
        "overall_accuracy": overall_accuracy,
        "fluency_score": fluency_score
    }), 200
