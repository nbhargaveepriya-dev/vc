import datetime
import pyjokes
import pywhatkit
import wikipedia
import webbrowser
import os

# Ensure English results from Wikipedia
wikipedia.set_lang("en")


def get_time():
    try:
        now = datetime.datetime.now().strftime("%I:%M %p").lstrip("0")
        return f"The current time is {now}."
    except Exception:
        return "I encountered an error retrieving the time."


def get_date():
    try:
        today = datetime.datetime.now()
        formatted_date = today.strftime("%A, %B %d, %Y").replace(" 0", " ")
        return f"Today is {formatted_date}."
    except Exception:
        return "I was unable to check the date."


def get_joke():
    try:
        joke = pyjokes.get_joke()
        return joke
    except Exception:
        return "I couldn't think of a joke right now."


def play_music(song):
    try:
        if not song:
            return "What song would you like me to play?"

        pywhatkit.playonyt(song)
        return f"Playing {song} on YouTube."
    except Exception:
        return "There was an issue connecting to YouTube. Please check your internet connection."


def get_wikipedia_summary(person):
    try:
        if not person:
            return "Who would you like me to search for?"

        summary = wikipedia.summary(person, sentences=2)
        summary = summary.replace("\n", " ").strip()
        return summary

    except wikipedia.exceptions.DisambiguationError:
        return "There are multiple results for that name. Please be more specific."

    except wikipedia.exceptions.PageError:
        return f"I couldn't find any information about {person}."

    except Exception:
        return "I'm having trouble connecting to Wikipedia."


def open_chrome():
    try:
        webbrowser.open("https://www.google.com")
        return "Opening Chrome."
    except:
        return "I couldn't open Chrome."
    
def stop_music():
    try:
        # Force close Chrome (all instances)
        os.system("taskkill /im chrome.exe /f")
        return "Stopping music and closing Chrome."
    except Exception:
        return "I couldn't stop the music."