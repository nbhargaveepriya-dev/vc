from .listener import Listener
from .speaker import Speaker
from .router import CommandRouter
from .wakeword import WakeWordDetector
import time

class Assistant:

    def __init__(self):
        self.listener = Listener()
        self.speaker = Speaker()
        self.router = CommandRouter()
        self.detector = WakeWordDetector()

        self.is_active = True
        self.running = True

    def start(self):

        self.speaker.speak("Assistant online")

        while self.running:

            text = self.listener.listen()

            if not text:
                continue

            if self.detector.detect(text):

                command = self.detector.remove_wakeword(text)

                if command == "good night":
                    self.speaker.speak("Shutting down.")
                    self.running = False
                    break

                if command == "sleep":
                    self.is_active = False
                    self.speaker.speak("Going to sleep")
                    continue

                if command == "wake up":
                    self.is_active = True
                    self.speaker.speak("I'm back")
                    continue

                if not self.is_active:
                    continue

                response = self.router.route(command)

                if response:
                    time.sleep(0.3)
                    self.speaker.speak(response)