import msvcrt #built in library for Windows to capture keyboard input
import os

def clear_screen():
    os.system("cls")

sentence = "Hello World!"
hidden = ["_" if ch != " " else " " for ch in sentence]

print("Press SPACE to reveal the next character, or ESC to quit.")
print("".join(hidden))

index = 0

while index < len(sentence):
    key = msvcrt.getch()

    if key == b' ':  # spacebar
        hidden[index] = sentence[index]
        index += 1
        clear_screen()
        print("".join(hidden))
    elif key == b'\x1b':  # ESC
        break

print("\nYou did it!")