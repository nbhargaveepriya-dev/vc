from assistant_core.utils import get_time, get_date, get_joke, open_chrome, play_music, get_wikipedia_summary, stop_music

class CommandRouter:

    def route(self, command):
        command = command.lower()
        if  "hi" in command or "hello" in command:
            return "HELOOOOO"
        if "joke" in command:
            return get_joke()
        
        elif "stop music" in command:
            return stop_music()

        elif "play" in command:
            song = command.split("play", 1)[1].strip()
            if song:
                return play_music(song)
            return "Please tell me the song name."

        elif "who is" in command:
            person = command.split("who is", 1)[1].strip()
            if person:
                return get_wikipedia_summary(person)
            return "Please tell me the person's name."

        elif "date" in command and "time" in command:
            return get_date() + " and " + get_time()

        elif "time" in command:
            return get_time()

        elif "date" in command:
            return get_date()
        elif "open chrome" in command:
            return open_chrome()


        else:
            return "Sorry, I didn't understand that command." 