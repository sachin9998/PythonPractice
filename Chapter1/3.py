import pyttsx3

# Initialize the engine
engine = pyttsx3.init()

# Use the speak method
engine.say("Hello! I am speaking from Python.")

# Flush the buffer and actually play the sound
engine.runAndWait()

