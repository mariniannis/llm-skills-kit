---
name: editing-media
description: Edits and produces images, video and audio with free command-line tools (ffmpeg, ImageMagick, sox) or the user's editor - cutting, resizing, cropping, compressing, converting formats, subtitles, colour and loudness correction, thumbnails, batch processing - non-destructively, always keeping the originals. Use when the user wants to edit, convert, compress, trim, merge, resize, caption or batch-process photos, videos, podcasts or music, prepare media for social networks or the web, "editează video", "micșorează pozele", "adaugă subtitrare".
license: MIT
compatibility: Best with ffmpeg and ImageMagick installed locally; otherwise produces step-by-step instructions for the user's editor.
metadata:
  author: "Rozi"
  category: creation
  version: "1.0.0"
  portable: "any-llm"
  last-reviewed: "2026-12-01"
---

# Editing media

Media editing goes wrong in three ways: overwriting the original, silently losing quality, and publishing something you didn't have the right to publish. This skill avoids all three.

## Procedure

1. **Clarify the target**: where will it be used (Instagram reel, website hero, podcast feed, TV), which size, format, length, file-size limit.
2. **Inspect the input** before editing: `ffprobe -hide_banner input.mp4` or `magick identify input.jpg`. Note resolution, duration, codec, frame rate, colour space.
3. **Work on copies.** Write outputs to a new folder (`out/`); never overwrite originals.
4. **Build the command or steps**, explain each flag in one line, and run it on one file first.
5. **Check the result**: open it, compare size and quality, listen to the whole audio level, check subtitles sync at start, middle and end.
6. **Batch** only after one file is approved; use a loop that skips existing outputs.

## Recipes (ffmpeg / ImageMagick)

| Task | Command |
|---|---|
| Trim video without re-encoding | `ffmpeg -ss 00:00:05 -to 00:00:20 -i in.mp4 -c copy out/clip.mp4` |
| Web-friendly MP4 | `ffmpeg -i in.mov -c:v libx264 -crf 23 -preset medium -c:a aac -b:a 128k -movflags +faststart out/web.mp4` |
| Vertical 9:16 for reels | `ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -c:a copy out/reel.mp4` |
| Burn in subtitles | `ffmpeg -i in.mp4 -vf subtitles=subs.srt out/subbed.mp4` |
| Normalize podcast loudness | `ffmpeg -i in.wav -af loudnorm=I=-16:TP=-1.5:LRA=11 out/podcast.wav` |
| Extract a thumbnail | `ffmpeg -ss 00:00:03 -i in.mp4 -frames:v 1 out/thumb.jpg` |
| Resize photos for the web | `magick in.jpg -resize 1600x1600\> -strip -quality 82 out/in.webp` |
| Batch resize a folder | `for f in *.jpg; do magick "$f" -resize 1600x1600\> -strip -quality 82 "out/${f%.jpg}.webp"; done` |

`-strip` removes metadata, including GPS location; see below.

## Text in images and AI-generated media

If image or video generation tools are available, state which tool made what, keep prompts and seeds for reproducibility, and label AI-generated or heavily altered media where it could mislead.

## Privacy & security

- **Metadata leaks location:** photos often contain GPS coordinates, device and time. Strip metadata (`-strip`, `exiftool -all=`) before publishing.
- **Consent:** blur or remove faces, licence plates, screens and documents of people who didn't agree to appear, especially children.
- **Rights:** use only media, music and fonts the user owns or has a licence for; note licences of stock assets.
- **No deceptive edits** of real people (fake statements, non-consensual imagery). Refuse and explain.
- Process private media locally; don't upload it to online converters without the user's agreement.

## Self-check

- [ ] Target platform specs known; input inspected
- [ ] Originals untouched; outputs in a separate folder
- [ ] Result checked (quality, size, sync, loudness)
- [ ] Metadata stripped; consent and rights considered
