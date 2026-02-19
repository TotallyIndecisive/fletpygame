# 19-02-26[Thursday] - flet and pygame music player
# UI design for the music player using flet
# by: @TotallyIndecisive

import flet as ft
from pygame import mixer
import os

volume = 0.6  # Default volume level (0.0 to 1.0)

def music_intilialser():
    mixer.init()
    mixer.music.load("music.mp3")  # Load your music file here


def volume_control(control):
    global volume
    if control == "U":
        volume += 0.1
        if volume > 1.0:
            volume = 1.0
        mixer.music.set_volume(volume)
    elif control == "D":
        volume -= 0.1
        if volume <= 0.0:
            mixer.music.pause()  # Unload music if volume is set to 0
            volume = 0.0
            print("Music has been paused! Increase the volume to resume.") # check again!
        mixer.music.set_volume(volume)



def main():
    print("Welcome to the Music Player!")
    print("Press 'W'-Play | 'P'-Pause | 'R'-Resume | 'S'-Stop | 'U'-Volume Up | 'D'-Volume Down | 'Q'-Quit")
    print(f"Current Volume: {volume * 100:.1f}%")
    
    while True:
        control = input(">>> ").upper()
        if control == "W":
            mixer.music.play()
        elif control == "P":
            mixer.music.pause()
        elif control == "R":
            mixer.music.unpause()
        elif control == "S":
            mixer.music.stop()
        elif control in ["U", "D"]:
            volume_control(control)
            print(f"Current Volume: {volume * 100:.1f}%")
        elif control == "Q":
            print("Exiting the Music Player. Goodbye!")
            break
        else:
            print("Invalid input! Please try again.")

if __name__ == "__main__":
    music_intilialser()  # Initialize the music player
    main()  # Start the main loop for user input