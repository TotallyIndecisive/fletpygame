# 19-02-26[Thursday] - flet and pygame music player revision
# basic understanding project for learning purposes
# by: @TotallyIndecisive

from pygame import mixer
import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"

# Set the default volume level (60%)
volume = 0.6

def music_volume(control):
    """
    Adjusts the volume based on user input.
    
    Args:
        control (str): 'U' to increase volume, 'D' to decrease volume
    """
    global volume
    if control == 'U':
        volume += 0.1  # Increase volume by 10%
    elif control == 'D':
        volume -= 0.1  # Decrease volume by 10%
    
    # Ensure the volume is within the valid range [0, 1]
    if volume > 1:
        volume = 1
    elif volume < 0:
        volume = 0
    
    print(f"Setting volume to: {volume}")  # Debug statement to check the volume value
    mixer.music.set_volume(volume)  # Set the music volume

def init_music():
    """
    Initializes the music player by initializing the mixer and loading the music file.
    """
    mixer.init()  # Initialize the mixer module
    mixer.music.load("music.mp3")  # Load the music file
    mixer.music.set_volume(volume)  # Set the initial volume

def main():
    """
    Main function to control the music player.
    """
    init_music()  # Call the function to initialize the music player
    
    while True:
        print("\nControls: W - Play, S - Stop, P - Pause, R - Resume, E - Exit")
        print("Volume: U - Increase, D - Decrease")
        print(f"Current volume: {volume * 100}%")  # Display the current volume
        control = input(">>>").upper()  # Get user input for controlling music

        if control == 'W':
            mixer.music.play()  # Start playing music
        elif control == 'S':
            mixer.music.stop()  # Stop music
        elif control == 'P':
            mixer.music.pause()  # Pause music
        elif control == 'R':
            mixer.music.unpause()  # Resume music
        elif control == 'E':
            mixer.music.stop()  # Stop music before exiting
            print("Exiting music player. Goodbye!")
            break  # Exit the loop and end the program
        elif control in ['U', 'D']:
            music_volume(control)  # Call the function to adjust the volume based on user input
        else:
            print("Invalid input. Please try again.")  # Handle invalid input

if __name__ == "__main__":
    main()  # Run the main function to start the music player