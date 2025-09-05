from app.infrastructure.mongo.mongo_client import db
from app.application.ports.audio_repository_port import AudioRepositoryPort

class AudioRepository(AudioRepositoryPort):
    def __init__(self):
        self.collection = db.audios  # ← colección MongoDB

    async def save(self, audio_data: str) -> str:
        result = await self.collection.insert_one(audio_data.dict())
        return str(result.inserted_id)
