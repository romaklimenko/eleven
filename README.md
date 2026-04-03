# Eleven

Generate speech audio files from text using the [ElevenLabs](https://elevenlabs.io) API.

Each line in a text file becomes a separate MP3 file — perfect for dragging individual clips onto a video timeline in DaVinci Resolve or any other editor.

## Setup

Requires [uv](https://docs.astral.sh/uv/) and an ElevenLabs API key.

```bash
uv sync
```

Create a `.env` file in the project root:

```env
ELEVENLABS_API_KEY=your-api-key
ELEVENLABS_VOICE_ID=your-voice-id
```

## Usage

Place your text file in the `text/` directory, then run:

```bash
uv run eleven text/intro.txt
```

This reads each non-empty line from the file and generates a numbered MP3 for it:

```
speech/
  intro/
    202604022030/
      001.mp3    <- "Welcome to the channel"
      002.mp3    <- "Today we are going to talk about..."
      003.mp3    <- "Let's get started"
```

The output folder includes a timestamp (`YYYYMMDDHHMM`) so you can regenerate without overwriting previous runs.

## Voice Settings

All voice parameters are configurable via `.env`. Defaults are shown below:

| Variable | Default | Range | Description |
|---|---|---|---|
| `ELEVENLABS_MODEL_ID` | `eleven_multilingual_v2` | — | TTS model to use |
| `ELEVENLABS_OUTPUT_FORMAT` | `mp3_44100_128` | — | Audio format and bitrate |
| `ELEVENLABS_STABILITY` | `0.5` | 0.0 – 1.0 | How consistent the voice sounds across takes. High = steady, predictable delivery. Low = more variation in tone and pacing (more natural but less controlled) |
| `ELEVENLABS_SIMILARITY_BOOST` | `0.75` | 0.0 – 1.0 | How closely the output matches the original voice sample. Higher values are more faithful but can amplify artifacts |
| `ELEVENLABS_STYLE` | `0.0` | 0.0 – 1.0 | Expressiveness / energy of delivery. 0 = neutral, 1 = dramatic. Small values (0.2–0.3) add subtle confidence without sounding over the top |
| `ELEVENLABS_SPEED` | `1.0` | 0.7 – 1.2 | Speech speed. Below 1.0 = slower, above = faster |

### Suggested presets

**Confident narration** (e.g. YouTube voiceover):
```env
ELEVENLABS_STABILITY=0.65
ELEVENLABS_SIMILARITY_BOOST=0.75
ELEVENLABS_STYLE=0.25
ELEVENLABS_SPEED=1.0
```

**Calm and neutral** (e.g. tutorial, documentation):
```env
ELEVENLABS_STABILITY=0.7
ELEVENLABS_SIMILARITY_BOOST=0.8
ELEVENLABS_STYLE=0.0
ELEVENLABS_SPEED=0.95
```

**Energetic** (e.g. promo, trailer):
```env
ELEVENLABS_STABILITY=0.4
ELEVENLABS_SIMILARITY_BOOST=0.7
ELEVENLABS_STYLE=0.5
ELEVENLABS_SPEED=1.1
```

## License

MIT
