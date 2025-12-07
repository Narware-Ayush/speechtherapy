from sqlalchemy.dialects.postgresql import JSON
from db.connection import db
from datetime import datetime

class Sentence(db.Model):
    __tablename__ = "sentences_bank" 


    sentence_id = db.Column(db.Integer, primary_key=True)
    sentence_text = db.Column(db.String(500), nullable=False)
    phonemes = db.Column(JSON, nullable=False) 
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
