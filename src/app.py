import shutil
import os
import sys
print("welcome to kinstall")
print("install kindle homebrew with the extension .sh")
print("your kindle must be modded. the author takes no responsiblity for any damage caused. no warranty is provided.")
path = input("What is the file path to the file you would like to install on your Kindle? (must be .sh) ")
if not os.path.exists(path):
    print("Path not found.")
    sys.exit()
username = os.getlogin() 
if os.name == "posix":
    destination = f"/media/{username}/Kindle"
    print(destination)
    destination = input("Is this correct? If it is correct, just press enter. If not, enter the correct path.") or destination
else:
    print("Your device is not supported by automatic destination detection.")
    destination = input("Enter a manual destination: ")
if os.path.exists(destination):
    shutil.move(path, destination)
else:
    print("Destination not found. Try plugging in your Kindle first.")
    sys.exit()