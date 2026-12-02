import shutil
import subprocess


def find_ffmpeg():
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        return shutil.which("ffmpeg")


def run_ffmpeg(ffmpeg, args):
    result = subprocess.run(
        [ffmpeg, "-y", "-loglevel", "error", *args],
        capture_output=True,
        text=True
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or f"ffmpeg exited with code {result.returncode}")
