import os
from pathlib import Path


def load_env(path=Path(".env")):
    env = {}
    if path.is_file():
        for line in path.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            env[key.strip()] = value.strip().strip('"').strip("'")
    return env


def setting(env, key, default=None):
    return os.environ.get(key, env.get(key, default))
