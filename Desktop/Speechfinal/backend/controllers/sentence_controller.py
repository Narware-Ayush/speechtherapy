from flask import jsonify
from models.sentence_model import Sentence
from NLP.nlp import run_nlp_pipeline

class SentenceController:

    @staticmethod
    def get_sentences():
        """
        Fetch all sentences from sentences_bank and return only sentence_text
        """
        print("Fetching sentences from the database...")
        sentences = run_nlp_pipeline.get_assessment_sentence()
        
        return jsonify(sentences), 200

