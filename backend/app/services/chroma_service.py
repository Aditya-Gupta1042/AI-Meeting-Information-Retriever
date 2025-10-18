import chromadb
import json
import logging

logger = logging.getLogger(__name__)

client = chromadb.Client()

def store_to_chroma(data: dict, doc_id: str):
    try:
        # Clean up the data - ensure it's a proper dict
        if isinstance(data, str):
            # If it's a string, try to parse it
            try:
                data = json.loads(data)
            except json.JSONDecodeError:
                # Remove any markdown code block markers if present
                data = data.replace('```json\n', '').replace('\n```', '')
                try:
                    data = json.loads(data)
                except json.JSONDecodeError:
                    logger.error("Could not parse data as JSON")
                    raise

        # Ensure we have a clean dictionary
        if not isinstance(data, dict):
            raise ValueError("Data must be a dictionary")

        logger.info(f"Storing data in Chroma for doc_id: {doc_id}")
        collection = client.get_or_create_collection("basf")
        
        # Convert to string with proper encoding
        json_str = json.dumps(data, ensure_ascii=False, indent=None)
        
        collection.add(
            ids=[doc_id],
            documents=[json_str],
            metadatas=[{"type": "meeting_details"}]
        )
        logger.info(f"Successfully stored document {doc_id} in Chroma")
    except Exception as e:
        logger.exception(f"Failed to store document {doc_id} in Chroma.\nError: {e}")
        raise


def retrieve_from_chroma(ids: list = None):
    collection = client.get_or_create_collection("basf")
    try:
        logger.info(f"Retrieving documents from Chroma with ids: {ids}")
        # Get raw results from Chroma
        results = collection.get(ids=ids) if ids else collection.get()
        
        if not results or 'documents' not in results:
            logger.warning("No documents found in Chroma or missing 'documents' key")
            return {'results': []}
        
        # Parse stored JSON strings back into dictionaries
        parsed_results = []
        for doc in results['documents']:
            try:
                # Clean up the document if it contains markdown code blocks
                if isinstance(doc, str):
                    doc = doc.replace('```json\n', '').replace('\n```', '')
                
                # Try to parse the JSON
                parsed_doc = json.loads(doc)
                
                # Validate the structure
                if isinstance(parsed_doc, dict) and all(key in parsed_doc for key in ['Summary', 'Discussion_Points', 'Decisions_Made', 'Action_Items', 'Relevant_Participants']):
                    parsed_results.append(parsed_doc)
                    logger.debug("Successfully parsed and validated document")
                else:
                    logger.warning(f"Document missing required fields, skipping: {doc}")
            except json.JSONDecodeError:
                logger.warning(f"Failed to parse document as JSON, skipping: {doc}")
                continue

        logger.info(f"Returning {len(parsed_results)} parsed results")
        return {'results': parsed_results}
    except Exception as e:
        logger.exception(f"Failed to retrieve from Chroma with ids={ids}")
        return {'results': []}