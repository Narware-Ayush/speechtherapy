from db.connection import db
from datetime import datetime

class Assessment(db.Model):
    __tablename__ = "assessments"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    audio_path = db.Column(db.String(255), nullable=False)
    overall_accuracy = db.Column(db.Float, nullable=False)
    fluency_score = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
