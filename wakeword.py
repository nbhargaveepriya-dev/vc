from  .config import WAKE_WORD


class WakeWordDetector:

    def __init__(self):
        # Store wake word in lowercase for consistent comparison
        self.wake_word = WAKE_WORD.lower()

    def detect(self, text):
        """
        Check if the wake word exists in the given text.
        Returns True if found, otherwise False.
        """
        if not text:
            return False

        text = text.lower()
        return self.wake_word in text

    def remove_wakeword(self, text):
        """
        Remove only the first occurrence of the wake word
        and return the cleaned command.
        """
        if not text:
            return ""

        text = text.lower()

        # Remove first occurrence only
        cleaned = text.replace(self.wake_word, "", 1)

        # Remove extra whitespace from start/end
        return cleaned.strip()