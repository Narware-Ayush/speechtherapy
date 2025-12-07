from flask import Blueprint
from controllers.sentence_controller import SentenceController

sentence_bp = Blueprint("sentence_bp", __name__)

@sentence_bp.get("/sentences")
def fetch_sentences():
    return SentenceController.get_sentences()
