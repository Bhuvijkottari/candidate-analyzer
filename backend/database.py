from pymongo import MongoClient

client = MongoClient(
    "mongodb://localhost:27017"
)

db = client.candidate_analyzer

candidates = db.candidates