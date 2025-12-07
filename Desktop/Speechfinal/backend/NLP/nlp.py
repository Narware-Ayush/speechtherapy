class run_nlp_pipeline:
     def __init__(self, audio_path=None):
        
        self.audio_path = audio_path

     def assessment_result(self):
        """
        Process the audio and return:
        - overall_accuracy: float
        - fluency_score: float
        """
        overall_accuracy = 82.7
        fluency_score = 76.4

        return overall_accuracy, fluency_score
     
     def get_assessment_sentence():
        """ call here to nlp pipeline to gen sentence which user want to read"""
        sentence = "The quick brown fox jumps over the lazy dog."
        print("NLP Pipeline: Generated sentence for assessment.")
       
        return sentence
    
    