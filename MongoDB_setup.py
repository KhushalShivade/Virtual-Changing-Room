import pymongo

def create_mongodb_connection():
    """
    Create a connection to the MongoDB database for storing clothes images.
    This function does not affect any existing files in the project.
    """
    # Replace 'your_connection_string' with your actual MongoDB connection string
    connection_string = "mongodb://localhost:27017/"
    
    # Create a MongoClient to the running MongoDB instance
    client = pymongo.MongoClient(connection_string)
    
    # Create a new database called 'clothes_images'
    db = client['clothes_images']
    
    # Create a collection called 'images' to store image data
    images_collection = db['images']
    
    print("MongoDB connection established and database 'clothes_images' created with collection 'images'.")

if __name__ == "__main__":
    create_mongodb_connection()
