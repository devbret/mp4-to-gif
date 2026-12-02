import argparse
import logging
from pathlib import Path

from .batch import convert_videos, find_videos
from .config import load_env, setting
from .ffmpeg import find_ffmpeg
from .log import DEFAULT_LOG_FILE, configure_logging


def parse_args(env):
    parser = argparse.ArgumentParser(
        description="Batch-convert the .mp4 files in a directory into palette-optimized .gif animations."
    )
    parser.add_argument("input_dir", nargs="?", default=setting(env, "INPUT_DIR", "input"),
                        help="directory containing .mp4 files (default: %(default)s)")
    parser.add_argument("output_dir", nargs="?", default=setting(env, "OUTPUT_DIR", "output"),
                        help="directory to write .gif files to, created if missing (default: %(default)s)")
    parser.add_argument("--fps", type=float, default=setting(env, "FPS", 12),
                        help="frame rate of the output GIFs (default: %(default)s)")
    parser.add_argument("--width", type=int, default=setting(env, "WIDTH") or None,
                        help="output width in pixels, height scales to match (default: source size)")
    parser.add_argument("--force", action="store_true",
                        default=str(setting(env, "FORCE", "")).strip().lower() in ("1", "true", "yes"),
                        help="re-convert files whose .gif already exists")
    parser.add_argument("--log-file",
                        default=setting(env, "LOG_FILE") or str(DEFAULT_LOG_FILE),
                        help="file that collects the logs of every run (default: %(default)s)")
    args = parser.parse_args()

    if not args.input_dir or not args.output_dir:
        parser.error("input_dir and output_dir are required, either as arguments or as INPUT_DIR/OUTPUT_DIR in a .env file")

    return args


def main():
    args = parse_args(load_env())

    configure_logging(args.log_file)

    input_dir = Path(args.input_dir)
    output_dir = Path(args.output_dir)

    logging.info(f"Run started: input={input_dir} output={output_dir} fps={args.fps} width={args.width or 'source'} force={args.force}")

    if not input_dir.is_dir():
        logging.error(f"Input directory does not exist: {input_dir}")
        return 1

    ffmpeg = find_ffmpeg()
    if not ffmpeg:
        logging.error("ffmpeg not found: run `pip install -r requirements.txt` or install ffmpeg system-wide")
        return 1

    output_dir.mkdir(parents=True, exist_ok=True)

    videos = find_videos(input_dir)
    if not videos:
        logging.warning(f"No .mp4 files found in {input_dir}")
        return 0

    logging.info(f"Found {len(videos)} .mp4 file(s) in {input_dir}")

    converted, skipped, failed = convert_videos(ffmpeg, videos, output_dir, args.fps, args.width, args.force)

    logging.info(f"Done: {converted} converted, {skipped} skipped, {failed} failed")
    return 1 if failed else 0
