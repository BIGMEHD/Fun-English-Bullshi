import random
import time
import sys
import pygame  # pip install pygame
from colorama import Fore, Style, init  # pip install colorama
import threading

# Initialize colorama
init(autoreset=True)

# Fun messages in English
fun_messages = [
    "You're super cool today 😎",
    "Coffee's ready, but still sleepy 😴",
    "A stress-free day? Not happening 😂",
    "Pizza time! Forget everything 🍕",
    "Life is serious, let's laugh together 😆",
    "When a banana eats your phone 🍌😂",
    "Smile 😁, life gets funnier",
    "Never stop having fun 😜"
]

# Emoji and animation symbols
loading_icons = ["😜", "😎", "😂", "🍕", "🤪", "😁", "😆", "🍿", "✨", "💥"]

# Sound files (put them in the same folder)
sound_files = ["ding.mp3", "pop.mp3", "fun.mp3"]

# Colors with light/dark effects
colors = [
    Fore.RED, Fore.LIGHTRED_EX,
    Fore.GREEN, Fore.LIGHTGREEN_EX,
    Fore.YELLOW, Fore.LIGHTYELLOW_EX,
    Fore.CYAN, Fore.LIGHTCYAN_EX,
    Fore.MAGENTA, Fore.LIGHTMAGENTA_EX,
    Fore.BLUE, Fore.LIGHTBLUE_EX,
]

# Initialize pygame mixer for sound
pygame.mixer.init()

# Function to play random sounds in background
def play_sound():
    while True:
        sound_file = random.choice(sound_files)
        pygame.mixer.music.load(sound_file)
        pygame.mixer.music.play()
        # Wait a bit before next sound
        time.sleep(random.uniform(0.5, 2.5))

# Start sound thread
sound_thread = threading.Thread(target=play_sound, daemon=True)
sound_thread.start()

print("🌟 Happy life ma cauh! Press Ctrl+C to exit.\n")

try:
    while True:
        # Short loading animation
        for i in range(5):
            icon = random.choice(loading_icons)
            sys.stdout.write(f"\r{icon} Preparing your fun message...")
            sys.stdout.flush()
            time.sleep(0.15)
        
        # Random message and color
        message = random.choice(fun_messages)
        color = random.choice(colors)
        
        # Message bouncing (right->left->right)
        width = 60
        display_message = f"🎊 {message} "
        
        # Right to left
        for pos in range(width, -len(display_message), -1):
            sys.stdout.write("\r" + " " * pos + color + display_message)
            sys.stdout.flush()
            time.sleep(0.02)
        # Left to right (boomerang effect)
        for pos in range(-len(display_message), width):
            sys.stdout.write("\r" + " " * pos + color + display_message)
            sys.stdout.flush()
            time.sleep(0.02)
        
        print()  # New line after message
        time.sleep(0.3)

except KeyboardInterrupt:
    print("\n👋 Super crazy fun program stopped. Hope you laughed a lot! 🌈")
