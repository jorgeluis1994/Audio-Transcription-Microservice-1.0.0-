from app.application.ports.audio_repository_port import AudioRepositoryPort
from app.domain.ports import AudioToTextPort
from typing import BinaryIO
class TranscribeAudioUseCase:
    def __init__(self, transcriber: AudioToTextPort,
                #   repository:AudioRepositoryPort
                 ):
        self.transcriber = transcriber
        # self.repository = repository

    async def execute(self, file: BinaryIO, filename: str) -> str:
        # 1. Transcribir audio
        texto = self.transcriber.transcribe_audio(file, filename)

        # 2. Analizar texto (llamado síncrono)
        # resultado =  await self.transcriber.analyze_transcription(texto)
        
        #Guardar info en base de datos mongo 
        # insertInfo=await self.repository.save({
        #     "filename": filename,
        #     "texto": texto,
        #     "analisis": resultado
        # })
        return texto

