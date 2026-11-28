import os
import subprocess
import tempfile
import time
import wave
from pathlib import Path

import numpy as np
import whisper


INPUT_PATH = Path(os.environ.get("AUDIO_PATH", Path.home() / "Music"))
VAULT_PATH = Path(__file__).resolve().parents[2]
OUT_TXT = VAULT_PATH / "+" / "_output" / "quick_transcribe.txt"
MODEL_NAME = "medium"


def to_wav(file: Path) -> Path:
    output = Path(tempfile.gettempdir()) / f"{file.stem}.wav"

    subprocess.run(
        ["ffmpeg", "-y", "-i", str(file), "-ac", "1", "-ar", "16000", "-vn", str(output)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    return output


def is_valid(wav_path: Path) -> bool:
    try:
        with wave.open(str(wav_path)) as wav:
            frames = wav.readframes(frame_count := wav.getnframes())
            return frame_count / wav.getframerate() >= 0.2 and not np.all(
                np.frombuffer(frames, np.int16) == 0
            )
    except Exception:
        return False


def transcribe(file: Path, model) -> str | None:
    wav_path = to_wav(file)

    if not is_valid(wav_path):
        return None

    try:
        return model.transcribe(str(wav_path), fp16=False)["text"].strip()
    except Exception as e:
        print(f"❌ {file.name}: {e}")
        return None


def main():
    extensions = {".mp3", ".wav", ".ogg", ".opus", ".m4a", ".mp4", ".flac", ".mov", ".mkv"}

    files = sorted(
        [f for f in INPUT_PATH.rglob("*") if f.suffix.lower() in extensions],
        key=lambda f: (str(f.parent), f.name.lower())
    )

    OUT_TXT.parent.mkdir(parents=True, exist_ok=True)

    print(f"Loading Whisper model '{MODEL_NAME}'...")
    model = whisper.load_model(MODEL_NAME)
    print("Model loaded successfully.")

    with open(OUT_TXT, "a", encoding="utf-8") as out:
        for file in files:
            start = time.time()
            text = transcribe(file, model)

            if text:
                timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
                elapsed = time.time() - start

                block = f"""[{timestamp}] - [{file.name}]
{text}
⏱ Time: {elapsed:.1f}s

"""

                print(block)
                out.write(block)

    print(f"✅ Transcriptions added to: {OUT_TXT}")


if __name__ == "__main__":
    main()
