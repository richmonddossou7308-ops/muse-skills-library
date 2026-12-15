#!/usr/bin/env python3
"""Transcribe video audio with word-level timestamps using faster-whisper."""
import argparse
import json
import os
import sys
import subprocess


def extract_audio(video_path, output_wav):
    """Extract 16kHz mono WAV from video using ffmpeg."""
    os.makedirs(os.path.dirname(output_wav) or ".", exist_ok=True)
    cmd = [
        "ffmpeg", "-y", "-i", video_path,
        "-vn", "-acodec", "pcm_s16le", "-ar", "16000", "-ac", "1",
        output_wav,
    ]
    print(f"Extracting audio to {output_wav}...")
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    if not os.path.exists(output_wav) or os.path.getsize(output_wav) < 1000:
        print(f"ERROR: Audio extraction failed", file=sys.stderr)
        sys.exit(1)
    size_mb = os.path.getsize(output_wav) / (1024 * 1024)
    print(f"Audio extracted: {size_mb:.1f} MB")
    return output_wav


def transcribe(audio_path, model_name="base.en", language=None):
    """Transcribe audio with word-level timestamps."""
    try:
        import faster_whisper
    except ImportError:
        print("Installing faster-whisper...")
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "--break-system-packages",
             "faster-whisper"],
            check=True, timeout=300
        )
        import faster_whisper

    print(f"Loading Whisper model ({model_name})...")
    model = faster_whisper.WhisperModel(model_name, device="cpu", compute_type="int8")

    print("Transcribing with word-level timestamps...")
    segments, info = model.transcribe(
        audio_path,
        language=language,
        word_timestamps=True,
        beam_size=5,
        vad_filter=True,
        vad_parameters=dict(min_silence_duration_ms=300),
    )

    results = []
    for seg in segments:
        words = []
        for w in seg.words:
            words.append({
                "word": w.word,
                "start": round(w.start, 2),
                "end": round(w.end, 2),
                "prob": round(w.probability, 3),
            })
        results.append({
            "id": seg.id,
            "start": round(seg.start, 2),
            "end": round(seg.end, 2),
            "text": seg.text.strip(),
            "words": words,
        })
        print(f"[{seg.start:6.1f} - {seg.end:6.1f}] {seg.text.strip()}")

    return results


def main():
    parser = argparse.ArgumentParser(description="Transcribe video with Whisper")
    parser.add_argument("--input", required=True, help="Input video file")
    parser.add_argument("--output-dir", required=True, help="Output directory")
    parser.add_argument("--model", default="base.en", help="Whisper model (default: base.en)")
    parser.add_argument("--language", default=None, help="Language code (default: auto-detect)")
    args = parser.parse_args()

    os.makedirs(args.output_dir, exist_ok=True)

    wav_path = os.path.join(args.output_dir, "audio.wav")
    transcript_path = os.path.join(args.output_dir, "transcript.json")

    extract_audio(args.input, wav_path)
    transcript = transcribe(wav_path, args.model, args.language)

    with open(transcript_path, "w") as f:
        json.dump(transcript, f, indent=2)

    print(f"\nTranscript saved: {transcript_path}")
    print(f"Segments: {len(transcript)}")


if __name__ == "__main__":
    main()