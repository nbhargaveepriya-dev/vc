import speech_recognition as sr
import numpy as np
import time 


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
    def detect_double_clap(self):
        # This is a placeholder for double clap detection logic.it decects claps based on audio energy levels and timing. with in 2 seconds


        clap_count = 0
        start_time = time.time()

        with self.mic as source:
            while time.time() - start_time < 3:

                audio = self.recognizer.listen(source, phrase_time_limit=0.3)

                data = np.frombuffer(audio.frame_data, dtype=np.int16)
                volume = np.linalg.norm(data)

                print("Volume:", volume)   # DEBUG LINE

                if volume > 3000:   # lowered threshold
                    print("Clap detected!")
                    clap_count += 1
                    time.sleep(0.3)

                if clap_count >= 2:
                    return True

        return False
