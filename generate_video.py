#!/usr/bin/env python3
"""
Free AI Animated Video Generator
----------------------------------
Turns a plain-text script into a video of YOUR character actually talking:
real word-accurate lip-sync (Rhubarb Lip Sync), blinking, a subtle idle bob,
gesture animation, and AI-generated anime-style scene backgrounds -- all free,
no API keys, fully automatable.

Usage:
    python generate_video.py --script scripts/example_script.txt --out output/final_video.mp4
"""

import argparse
import asyncio
import json
import math
import random
import re
import shutil
import subprocess
import sys
import time
from io import BytesIO
from pathlib import Path
from urllib.parse import quote

import requests
import edge_tts
from PIL import Image, ImageDraw, ImageFilter

DEFAULT_VOICE = "en-US-AriaNeural"
CANVAS_W, CANVAS_H = 1920, 1080
FPS = 25
