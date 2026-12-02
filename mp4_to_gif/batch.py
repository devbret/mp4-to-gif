import logging

from .converter import convert_mp4_to_gif


def find_videos(input_dir):
    return sorted(p for p in input_dir.iterdir()
                  if p.is_file() and p.suffix.lower() == ".mp4")


def convert_videos(ffmpeg, videos, output_dir, fps, width, force):
    converted = skipped = failed = 0
    for video in videos:
        output_path = output_dir / (video.stem + ".gif")

        if output_path.exists() and not force:
            logging.info(f"Skipping {video.name}: {output_path} already exists (use --force to overwrite)")
            skipped += 1
            continue

        try:
            logging.info(f"Processing file: {video}")
            convert_mp4_to_gif(ffmpeg, video, output_path, fps, width)
            logging.info(f"Successfully converted {video} to {output_path}")
            converted += 1
        except Exception as e:
            logging.error(f"Failed to convert {video} - Error: {e}")
            failed += 1

    return converted, skipped, failed
