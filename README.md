# Whisper Transcriber

Local audio transcription using OpenAI Whisper (turbo model).

## Setup

```bash
# Install dependencies
pip install openai-whisper

# Or for faster inference with whisper.cpp:
brew install whisper-cpp
```

## Usage

```bash
# Transcribe a single file
python transcribe.py audio.mp3

# Transcribe multiple files
python transcribe.py *.mp3

# Transcribe a directory
python transcribe.py ./recordings/

# Output to specific format
python transcribe.py audio.mp3 --format txt    # plain text (default)
python transcribe.py audio.mp3 --format srt    # subtitles
python transcribe.py audio.mp3 --format json   # full JSON with timestamps
```

## Output

Transcripts are saved next to the audio file:
- `audio.mp3` → `audio.txt` (or `.srt`, `.json`)

## Models

Default is `turbo` (fastest, good quality). Options:
- `tiny` - fastest, lowest quality
- `base` - fast, decent quality  
- `small` - balanced
- `medium` - slower, better quality
- `large` - slowest, best quality
- `turbo` - fast + good quality (default)

```bash
python transcribe.py audio.mp3 --model large
```
