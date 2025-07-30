import chromadb
import json
from chromadb import PersistentClient

# client = PersistentClient(path="chroma_storage")

client = chromadb.Client()

def store_to_chroma(data: dict, doc_id: str):
    
    # print(doc_id, data)
    try:
        collection = client.get_or_create_collection("basf")
        collection.add(
            ids=[doc_id],
            documents=[json.dumps(data)],
            metadatas=[{"type": "meeting_details"}]
        )
        
        print("Succesfully stored in Chroma")
    except Exception as e:
        print(e)


def retrieve_from_chroma(ids: list = None):
    # client = get_chroma_client()
    collection = client.get_collection("basf")
    if ids:
        return collection.get(ids=ids)
    return collection.get()



# res = retrieve_from_chroma()
# print(res)