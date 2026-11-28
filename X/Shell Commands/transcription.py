import os
import subprocess
import tempfile
import time
import wave
from pathlib import Path

import numpy as np
import whisper


AUDIO_PATH = Path(os.environ.get("AUDIO_PATH", Path.home() / "Music"))
PERSON = "Speaker"  # Name associated with the audio files.
MODEL = "medium"    # Whisper model: tiny, base, small, medium, or large.


def list_audio_files(folder: Path):
    extensions = {".mp3", ".wav", ".ogg", ".opus", ".m4a", ".mp4", ".flac"}
    return [p for p in folder.rglob("*") if p.suffix.lower() in extensions]


def has_audio_stream(path: Path) -> bool:
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "a",
             "-show_entries", "stream=codec_type", "-of", "default=nw=1",
             str(path)],
            capture_output=True, text=True
        )
        return "codec_type=audio" in result.stdout
    except Exception:
        return False


def convert_to_wav(audio_file: Path) -> Path:
    temp_file = Path(tempfile.gettempdir()) / f"{audio_file.stem}.wav"
    cmd = [
        "ffmpeg", "-y", "-i", str(audio_file),
        "-ac", "1", "-ar", "16000",
        "-vn",
        str(temp_file)
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return temp_file


def is_valid_wav(wav_path: Path) -> bool:
    try:
        with wave.open(str(wav_path), "rb") as wav:
            frame_count = wav.getnframes()
            rate = wav.getframerate()
            duration = frame_count / float(rate)

            if duration < 0.2:
                return False

            audio = np.frombuffer(wav.readframes(frame_count), dtype=np.int16)
            if np.all(audio == 0):
                return False

        return True

    except Exception:
        return False


def transcribe_audio(audio_path, model):
    wav_temp = convert_to_wav(audio_path)

    if not is_valid_wav(wav_temp):
        return None

    try:
        start = time.time()
        result = model.transcribe(str(wav_temp), fp16=False)
        return result["text"].strip()
    except Exception:
        return None


def process_all_audio():
    audio_folder = AUDIO_PATH
    model_name = MODEL

    audio_files = list_audio_files(audio_folder)
    total = len(audio_files)

    model = whisper.load_model(model_name)

    groups = {}
    for audio in audio_files:
        rel = audio.parent.relative_to(audio_folder)
        groups.setdefault(str(rel), []).append(audio)

    counter = 0

    for folder, files in sorted(groups.items()):
        ordered_files = sorted(files, key=lambda a: a.name.lower())

        print(f"- 🔊 {PERSON} \n")

        for audio in ordered_files:
            counter += 1
            text = transcribe_audio(audio, model)

            if text:
                print(f"- audio {audio.name}")
                print(f"   - {text}")


if __name__ == "__main__":
    process_all_audio()
