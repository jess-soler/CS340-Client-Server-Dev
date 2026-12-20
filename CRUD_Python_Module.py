# CRUD_Python_Module.py
# Jessica Soler

from pymongo import MongoClient 
from bson.objectid import ObjectId
from pymongo.errors import PyMongoError

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # Pass the aacuser username and password when creating an instance
        #
        
        # 
        # Connection Variables 
        # 
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        
        # 
        # Initialize Connection 
        # 
        # The aacuser account was created in the admin database
        self.client = MongoClient(
            host=HOST,
            port=PORT,
            username=username,
            password=password,
            authSource='admin'
        )
        self.database = self.client[DB]
        self.collection = self.database[COL]
          
    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        # check that data is a dictionary
        if isinstance(data, dict):
            try: 
                self.database.animals.insert_one(data)
                return True
            except PyMongoError:
                return False
        else:
            return False
            
    # Create method to implement the R in CRUD.
    def read(self, query):
        try:
            cursor = self.database.animals.find(query)
            return list(cursor)
        except PyMongoError:
            return []
        
    # Create method to implement the U in CRUD.
    def update(self, query, changes):
        # update one matching document and return the number modified
        result = self.collection.update_one(query, changes)
        return result.modified_count
    
    # Create method to implement the D in CRUD.
    def delete(self, query):
        # delete one matching documenta nd return the number removed
        result = self.collection.delete_one(query)
        return result.deleted_count