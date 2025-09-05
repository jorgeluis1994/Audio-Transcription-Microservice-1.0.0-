# app/infrastructure/assemblyai_adapter.py
import os
import tempfile
import time
import requests
from typing import BinaryIO
from app.domain.ports import AudioToTextPort
from app.infrastructure.audio_cleaner import clean_audio

class AssemblyAIAdapter(AudioToTextPort):
    def __init__(self):
        self.api_key = os.getenv("ASSEMBLYAI_API_KEY")
        self.headers = {
            "authorization": self.api_key,
            "content-type": "application/json"
        }
        
    def transcribe_audio(self, file: BinaryIO, filename: str) -> str:
            ext = os.path.splitext(filename)[1]
            if ext.lower() not in [".mp3", ".wav", ".m4a"]:
                ext = ".mp3"

            with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as temp:
                file.seek(0)
                temp.write(file.read())
                temp_path  = temp.name
                # cleaned_path = temp_path .replace(ext, "_clean.wav")

            try:
                
                # clean_audio(temp_path, cleaned_path)
                
                with open(temp_path, "rb") as audio_file:
                    upload_headers = {
                        "authorization": self.api_key,
                        "content-type": "application/octet-stream"
                    }
                    response = requests.post(
                        "https://api.assemblyai.com/v2/upload",
                        headers=upload_headers,
                        data=audio_file
                    )
                response.raise_for_status()
                audio_url = response.json()["upload_url"]

                response = requests.post(
                    "https://api.assemblyai.com/v2/transcript",
                    headers=self.headers,
                    json={
                        "audio_url": audio_url,
                        "speech_model": "universal",  # si el audio es en español
                        "language_code": "es", 
                    }
                )
                response.raise_for_status()
                transcript_id = response.json()["id"]

                while True:
                    status_resp = requests.get(
                        f"https://api.assemblyai.com/v2/transcript/{transcript_id}",
                        headers=self.headers
                    )
                    status_resp.raise_for_status()
                    status_data = status_resp.json()

                    if status_data["status"] == "completed":
                        return status_data.get("text", "")
                    elif status_data["status"] == "error":
                        raise Exception(f"AssemblyAI error: {status_data['error']}")
                    else:
                        time.sleep(3)

            finally:
                os.remove(temp_path)
                
        


    

