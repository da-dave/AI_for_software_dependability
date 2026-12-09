import pymongo

def manage_collection_and_insert(db_name: str, new_collection_name: str, collections_to_drop: list[str], new_document: dict, connection_string: str) -> bool:
    """
    Creates a new collection if it doesn't exist, drops specified collections,
    and inserts a document into the new collection.

    Args:
        db_name: The name of the database.
        new_collection_name: The name of the collection to create/insert into.
        collections_to_drop: A list of collection names to drop.
        new_document: A dictionary representing the document to insert.
        connection_string: The MongoDB connection string.

    Returns:
        True if all operations were successful, False otherwise.
    """
    try:
        client = pymongo.MongoClient(connection_string)
        db = client[db_name]

        # 1. Create a new collection if it doesn't exist (implicitly done on first insert,
        # but we can ensure it's ready by accessing it)
        new_collection = db[new_collection_name]
        # A simple way to ensure it exists is to check if it's empty, but MongoDB
        # collections are created on first write. We proceed to drop/insert.

        # 2. Drop existing collections
        for col_name in collections_to_drop:
            if col_name in db.list_collection_names():
                db[col_name].drop()
                print(f"Successfully dropped collection: {col_name}")
            else:
                print(f"Collection {col_name} does not exist, skipping drop.")

        # 3. Insert a new document into the newly created collection
        result = new_collection.insert_one(new_document)
        print(f"Successfully inserted document into {new_collection_name} with ID: {result.inserted_id}")

        return True

    except pymongo.errors.ConnectionError as e:
        print(f"Error connecting to MongoDB: {e}")
        return False
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return False
    finally:
        if 'client' in locals() and client:
            client.close()
