#!/usr/bin/env python3
"""
Local audio transcription using OpenAI Whisper.
Usage: python transcribe.py <audio_file_or_directory> [--model turbo] [--format txt|srt|json]
"""

import argparse
import os
import sys
import json
from pathlib import Path

def transcribe_file(audio_path: Path, model_name: str = "turbo", output_format: str = "txt"):
    """Transcribe a single audio file."""
    import whisper
    
    print(f"Loading model '{model_name}'...")
    model = whisper.load_model(model_name)
    
    print(f"Transcribing: {audio_path}")
    result = model.transcribe(str(audio_path))
    
    # Determine output path
    output_path = audio_path.with_suffix(f".{output_format}")
    
    if output_format == "txt":
        with open(output_path, "w") as f:
            f.write(result["text"].strip())
    elif output_format == "json":
        with open(output_path, "w") as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
    elif output_format == "srt":
        # Generate SRT format
        srt_content = generate_srt(result["segments"])
        with open(output_path, "w") as f:
            f.write(srt_content)
    
    print(f"Saved: {output_path}")
    return result["text"]

def generate_srt(segments):
    """Convert whisper segments to SRT format."""
    srt_lines = []
    for i, seg in enumerate(segments, 1):
        start = format_timestamp(seg["start"])
        end = format_timestamp(seg["end"])
        text = seg["text"].strip()
        srt_lines.append(f"{i}\n{start} --> {end}\n{text}\n")
    return "\n".join(srt_lines)

def format_timestamp(seconds):
    """Convert seconds to SRT timestamp format."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds % 1) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"

def find_audio_files(path: Path):
    """Find all audio files in a path."""
    audio_extensions = {".mp3", ".wav", ".m4a", ".ogg", ".flac", ".webm", ".mp4", ".mpeg", ".mpga"}
    
    if path.is_file():
        if path.suffix.lower() in audio_extensions:
            return [path]
        else:
            print(f"Warning: {path} is not a recognized audio file")
            return []
    elif path.is_dir():
        files = []
        for ext in audio_extensions:
            files.extend(path.glob(f"*{ext}"))
            files.extend(path.glob(f"*{ext.upper()}"))
        return sorted(files)
    else:
        return []

def main():
    parser = argparse.ArgumentParser(description="Transcribe audio files using Whisper")
    parser.add_argument("paths", nargs="+", help="Audio files or directories to transcribe")
    parser.add_argument("--model", "-m", default="turbo", 
                       choices=["tiny", "base", "small", "medium", "large", "turbo"],
                       help="Whisper model to use (default: turbo)")
    parser.add_argument("--format", "-f", default="txt",
                       choices=["txt", "srt", "json"],
                       help="Output format (default: txt)")
    
    args = parser.parse_args()
    
    # Collect all audio files
    all_files = []
    for p in args.paths:
        path = Path(p)
        if not path.exists():
            print(f"Warning: {p} does not exist, skipping")
            continue
        all_files.extend(find_audio_files(path))
    
    if not all_files:
        print("No audio files found!")
        sys.exit(1)
    
    print(f"Found {len(all_files)} audio file(s)")
    
    # Load model once
    import whisper
    print(f"Loading model '{args.model}'...")
    model = whisper.load_model(args.model)
    
    # Transcribe each file
    for audio_file in all_files:
        print(f"\nTranscribing: {audio_file}")
        result = model.transcribe(str(audio_file))
        
        output_path = audio_file.with_suffix(f".{args.format}")
        
        if args.format == "txt":
            with open(output_path, "w") as f:
                f.write(result["text"].strip())
        elif args.format == "json":
            with open(output_path, "w") as f:
                json.dump(result, f, indent=2, ensure_ascii=False)
        elif args.format == "srt":
            srt_content = generate_srt(result["segments"])
            with open(output_path, "w") as f:
                f.write(srt_content)
        
        print(f"Saved: {output_path}")
    
    print(f"\nDone! Transcribed {len(all_files)} file(s)")

if __name__ == "__main__":
    main()
