import os
import tempfile
from pydub import AudioSegment
import soundfile as sf
import noisereduce as nr

def clean_audio(input_path: str, output_path: str) -> None:
    import time

    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_wav:
        temp_wav_path = tmp_wav.name

    audio = AudioSegment.from_file(input_path)
    audio = audio.set_frame_rate(16000).set_channels(1)
    audio.export(temp_wav_path, format="wav")

    with sf.SoundFile(temp_wav_path) as f:
        y = f.read(dtype="float32")
        sr = f.samplerate

    noise_sample = y[:int(0.5 * sr)]

    y_denoised = nr.reduce_noise(y=y, sr=sr, y_noise=noise_sample)

    sf.write(output_path, y_denoised, sr)

    try:
        os.remove(temp_wav_path)
    except PermissionError:
        time.sleep(0.1)
        os.remove(temp_wav_path)

