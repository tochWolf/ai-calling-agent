from typing import Optional, Dict, Any
from pymongo import MongoClient
from pymongo.collection import Collection

from modules.config import settings


class ConversationStore:
    def __init__(self):
        if settings.MONGO_URI:
            client = MongoClient(settings.MONGO_URI)
            self.collection: Collection = client[settings.MONGO_DB_NAME][settings.MONGO_COLLECTION]
        else:
            self.collection = None

    def save_exchange(self, session_id: str, user_text: str, assistant_text: Optional[str], metadata: Dict[str, Any]):
        if not self.collection:
            return

        document = {
            "session_id": session_id,
            "user_text": user_text,
            "assistant_text": assistant_text,
            "metadata": metadata,
        }
        self.collection.insert_one(document)
