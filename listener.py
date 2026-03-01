import speech_recognition as sr


class Listener:

    def __init__(self):
        self.recognizer = sr.Recognizer()

        # Force correct microphone index (try 1 first)
        self.mic = sr.Microphone(device_index=1)

        # Adjust once at startup
        with self.mic as source:
            print("Calibrating microphone...")
            self.recognizer.adjust_for_ambient_noise(source, duration=1)

        self.recognizer.pause_threshold = 0.8

    def listen(self):
        try:
            with self.mic as source:
                print("Listening...")
                audio = self.recognizer.listen(source)

            print("Recognizing...")
            text = self.recognizer.recognize_google(audio)

            print("You said:", text)
            return text.lower()

        except sr.UnknownValueError:
            print("Speech not understood.")
            return ""

        except sr.RequestError as e:
            print("API unavailable:", e)
            return ""

        except Exception as e:
            print("Error:", e)
            return ""