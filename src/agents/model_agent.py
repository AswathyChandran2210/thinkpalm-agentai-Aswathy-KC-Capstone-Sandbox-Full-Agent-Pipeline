import os


class ModelAgent:
    def __init__(self):
        self.model_name = os.getenv('GROQ_MODEL', 'llama-3.3-70b-versatile')
        self.provider = os.getenv('GROQ_PROVIDER', 'Groq')
        self.api_key = os.getenv('GROQ_API_KEY')
