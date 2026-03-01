from listener import Listener
from speaker import Speaker
from router import CommandRouter
from wakeword import WakeWordDetector
import time


def main():
    listener = Listener()
    speaker = Speaker()
    router = CommandRouter()
    detector = WakeWordDetector()

    is_active = True   # Assistant starts active

    speaker.speak("Aye aye Captain!")

    try:
        while True:
            text = listener.listen()

            if not text:
                continue

            if detector.detect(text):
                command = detector.remove_wakeword(text)

                if not command.strip():
                    continue

                # -------- TERMINATE COMPLETELY --------
                if command == "good night":
                    speaker.speak("Shutting down. GoodNight.")
                    break

                # -------- SLEEP MODE --------
                if command == "shutdown":
                    is_active = False
                    speaker.speak("Going to sleep.")
                    continue

                # -------- WAKE MODE --------
                if command == "wake up":
                    is_active = True
                    speaker.speak("whats up")
                    continue

                # If asleep, ignore other commands
                if not is_active:
                    continue

                # -------- NORMAL ROUTING --------
                response = router.route(command)

                if response:
                    time.sleep(0.3)
                    speaker.speak(response)

    except KeyboardInterrupt:
        speaker.speak("Terminating by keyboard interrupt.")

    finally:
        print("Assistant stopped.")


if __name__ == "__main__":
    main()