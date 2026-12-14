from pymongo import MongoClient
from dotenv import load_dotenv
import os

class ConectorMongoDB():

    def conectarse(self):
        load_dotenv()

        usuario= os.getenv("MONGODB_USERNAME")
        password = os.getenv("MONGODB_PASSWORD")
        cluster= os.getenv("MONGODB_CLUSTER")
        dominio= os.getenv("MONGODB_DOMAIN")
        mongo_uri = f"mongodb+srv://{usuario}:{password}@{dominio}/?retryWrites=true&w=majority&appName={cluster}"

        client = MongoClient(mongo_uri)
        return client