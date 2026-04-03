import os
import sys
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from elevenlabs import ElevenLabs, VoiceSettings


def get_env(key: str, default: str | None = None) -> str:
    value = os.getenv(key, default)
    if value is None:
        print(f"Error: {key} is not set in .env")
        sys.exit(1)
    return value


def main():
    load_dotenv()

    if len(sys.argv) < 2:
        print("Usage: eleven <text-file>")
        print("Example: eleven text/foobar.txt")
        sys.exit(1)

    text_file = Path(sys.argv[1])
    if not text_file.exists():
        print(f"Error: file not found: {text_file}")
        sys.exit(1)

    api_key = get_env("ELEVENLABS_API_KEY")
    voice_id = get_env("ELEVENLABS_VOICE_ID")
    model_id = get_env("ELEVENLABS_MODEL_ID", "eleven_multilingual_v2")
    output_format = get_env("ELEVENLABS_OUTPUT_FORMAT", "mp3_44100_128")

    stability = float(get_env("ELEVENLABS_STABILITY", "0.5"))
    similarity_boost = float(get_env("ELEVENLABS_SIMILARITY_BOOST", "0.75"))
    style = float(get_env("ELEVENLABS_STYLE", "0.0"))
    speed = float(get_env("ELEVENLABS_SPEED", "1.0"))

    lines = [
        line.strip()
        for line in text_file.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    if not lines:
        print("Error: text file is empty or contains only blank lines")
        sys.exit(1)

    timestamp = datetime.now().strftime("%Y%m%d%H%M")
    output_dir = Path("speech") / text_file.stem / timestamp
    output_dir.mkdir(parents=True, exist_ok=True)

    pad_width = len(str(len(lines)))
    if pad_width < 3:
        pad_width = 3

    client = ElevenLabs(api_key=api_key)
    voice_settings = VoiceSettings(
        stability=stability,
        similarity_boost=similarity_boost,
        style=style,
        speed=speed,
    )

    print(f"Generating {len(lines)} audio files -> {output_dir}")

    for i, line in enumerate(lines, start=1):
        filename = f"{str(i).zfill(pad_width)}.mp3"
        filepath = output_dir / filename

        audio = client.text_to_speech.convert(
            text=line,
            voice_id=voice_id,
            model_id=model_id,
            output_format=output_format,
            voice_settings=voice_settings,
        )

        with open(filepath, "wb") as f:
            for chunk in audio:
                f.write(chunk)

        print(
            f"  [{str(i).zfill(pad_width)}/{str(len(lines)).zfill(pad_width)}] {filename} <- {line[:60]}"
        )

    print(f"Done! {len(lines)} files saved to {output_dir}")
