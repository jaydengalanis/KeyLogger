import sys
import logging
import platform
from enum import (
    Enum,
    auto,
)

from datetime import datetime
from dataclasses import dataclass

from pathlib import Path

from pynput import keyboard
from pynput.keyboard import Key, KeyCode

class keyType(Enum):
    CHAR = auto()
    SPECIAL = auto()
    UNKNOWN = auto()

# def show(key):
#     try:
#         print("You pressed {}".format(key.char))
#     except AttributeError:
#         print("You pressed {}".format(key))

# def release(key):
#     if key == keyboard.Key.esc:
#         return False
    
# with keyboard.Listener(on_press=show,on_release=release) as listner:
#     listner.join()


@dataclass
class KeyLoggingConfig:
    log_dir: Path = Path.cwd() / ".keylogger_logs"
    logfile_prefix: str = "keylog"
    max_log_limit_size_mb: float = 5.0
    toggle_key: Key = Key.f9
    enable_window_tracking: bool = True
    log_special_keys: bool = True

    def __post_init__(self):
        self.log_dir.mkdir(exist_ok=True, parents=True)


#TODO Add KeyEvent Class -- Takes in current data and parses them into human-readable data
class KeyEvent:
    




config = KeyLoggingConfig()
print(f"Log PWD: {config.log_dir}")
print(f"Log PWD Exists? {config.log_dir.exists()}")



