# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId
from pymongo.errors import PyMongoError

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password):
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'

        self.client = MongoClient(
            'mongodb://%s:%s@%s:%d/%s?authSource=aac'
            % (username, password, HOST, PORT, DB)
        )

        self.database = self.client[DB]
        self.collection = self.database[COL]

    # A method to return the next available record number for use in the create method
    def get_next_record_number(self):
        return self.collection.count_documents({}) + 1
            
    # Create method to implement the C in CRUD.
    def create(self, data):
        if data is not None:
            try:
                data["record_number"] = self.get_next_record_number()
                result = self.database.animals.insert_one(data)
                return result.acknowledged
            except PyMongoError as error:
                print("Create Error:", error)
                return False
        else:
            raise Exception("Nothing to save, because data parameter is empty")

    # Read method to implement the R in CRUD.
    def read (self, user_input):
        if user_input is not None: # ensure the input isnt blank
            try:
                results = self.database.animals.find(user_input)
                return list(results)
            except PyMongoError as error:
                print("Read Error:", error)
                return []
        else:
            return []
        
    # Update method to implement the U in CRUD.
    def update (self, user_input, user_data):
        if user_input is not None and user_data is not None:
            try:
                result = self.collection.update_many(user_input, user_data)
                return result.modified_count
            except PyMongoError as error:
                print("Update Error:", error)
                return 0
        else:
            return 0
    
    # Delete method to implement the D in CRUD.
    def delete (self, user_input):
        if user_input is not None:
            try:
                result = self.collection.delete_many(user_input)
                return result.deleted_count
            except PyMongoError as error:
                print("Delete Error:", error)
                return 0
        else:
            return 0