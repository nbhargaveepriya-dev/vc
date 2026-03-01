import pyttsx3


class Speaker:

    def __init__(self):
        self.rate = 170

    def speak(self, text):
        if not text:
            return

        try:
            engine = pyttsx3.init('sapi5')   # reinitialize each time
            engine.setProperty("rate", self.rate)

            voices = engine.getProperty("voices")
            if voices:
                engine.setProperty("voice", voices[0].id)

            engine.say(text)
            engine.runAndWait()
            engine.stop()

        except Exception as e:
            print("TTS ERROR:", e)