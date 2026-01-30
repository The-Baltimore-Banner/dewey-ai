import os

class EmbeddingService:
    DIMENSIONS = int(os.getenv("EMBEDDING_DIMENSIONS", "3072"))
    
    def __init__(self, endpoint, deployment, model_name, api_key):
        self.endpoint = endpoint
        self.deployment = deployment
        self.model_name = model_name
        self.api_key = api_key


    
