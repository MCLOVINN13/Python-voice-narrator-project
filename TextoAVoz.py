"""
Narrador de texto a voz python con pyttsx3
"""

import pyttsx3 # pip install pyttsx3

texto = input("  Texto para convertir a voz: ")

motor = pyttsx3.init()
motor.say(texto)
motor.runAndWait()