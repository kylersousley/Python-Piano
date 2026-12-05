import sys
import termios
import tty

import numpy as np
import pygame

pygame.mixer.init(frequency=44100, channels=1)

NOTES = {
    "a": "C", "w": "C#", "s": "D", "e": "D#",
    "d": "E", "f": "F", "t": "F#", "g": "G",
    "z": "G#", "h": "A", "u": "A#", "j": "B",
    "k": "C",
}

def tone(freq, seconds=1.0):
    t = np.arange(int(44100 * seconds)) / 44100
    wave = np.sin(2 * np.pi * freq * t)
    wave *= np.exp(-3 * t)
    samples = (wave * 32767).astype(np.int16)
    return pygame.sndarray.make_sound(samples)

sounds = {}
for n, key in enumerate(NOTES):
    sounds[key] = tone(261.63 * 2 ** (n / 12))
    
def getch():
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    tty.setraw(fd)
    key = sys.stdin.read(1)
    termios.tcsetattr(fd, termios.TCSADRAIN, old)
    return key

if __name__ == "__main__":
    print("Play with A to K, quit with Q")
    while (key := getch()) != "q":
        if key in sounds:
            sounds[key].play()
            print(f"{key} -> {NOTES[key]}")

