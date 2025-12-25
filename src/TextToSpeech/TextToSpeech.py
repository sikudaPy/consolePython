from gtts import gTTS
import os
import sys

def say(text):
  tts = gTTS(text=text, lang='en')
  tts.save("geeks.mp3")

  if sys.platform == "win32":
      print("Write file geeks.mp3")
  elif sys.platform.startswith("linux"):
      os.system("mpg321 geeks.mp3")
  elif sys.platform == "darwin":
      print("Write file geeks.mp3")
      # macOS-specific code
  else:
      print(f"Running on an unsupported OS: {sys.platform}")

say("Hello, Geeks for Geeks!")