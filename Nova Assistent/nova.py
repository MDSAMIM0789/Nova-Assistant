import pyttsx3
import datetime
import wikipedia
import webbrowser
import pywhatkit
import pyautogui
import os
import psutil
import requests
import pyjokes
import smtplib
import time
import speech_recognition as sr
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# ---------------- Voice Engine Setup ---------------- #
engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
if len(voices) > 1:
    engine.setProperty("voice", voices[1].id)  # Female voice
else:
    engine.setProperty("voice", voices[0].id)  # Default voice
engine.setProperty("rate", 180)

def speak(audio):
    """Convert text to speech + print"""
    print(f"AI: {audio}")
    engine.say(audio)
    engine.runAndWait()

# ---------------- Take Command (Voice + Text fallback) ---------------- #
def take_command():
    """Listen from microphone, fallback to text input"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
            print("Recognizing...")
            query = r.recognize_google(audio, language="en-in")
            print(f"You said: {query}")
            return query.lower().strip()
        except Exception:
            print("Could not understand voice. Switching to text input...")
            return input("You (text): ").lower().strip()

def wish_me():
    """Wish user according to time"""
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning MD SAMIM")
    elif 12 <= hour < 18:
        speak("Good Afternoon MD SAMIM")
    else:
        speak("Good Evening MD SAMIM")
    speak("I am your AI Assistant. How can I help you?")

# ---------------- Email Function ---------------- #
def send_email(to, subject, body):
    try:
        from_mail = "your_email@gmail.com"       # <-- apna email id
        password = "your_password"               # <-- app password (not normal pwd)
        msg = MIMEMultipart()
        msg["From"] = from_mail
        msg["To"] = to
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(from_mail, password)
        server.sendmail(from_mail, to, msg.as_string())
        server.quit()
        speak("Email has been sent successfully.")
    except Exception as e:
        speak("Sorry, I was unable to send the email.")
        print("Error:", e)

# ---------------- Weather Function ---------------- #
def weather():
    api_key = "your_openweather_api_key"  # <-- apna OpenWeather API key
    city = "Pali"                         # <-- apna city
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    res = requests.get(url).json()
    if res.get("cod") == 200:
        temp = res["main"]["temp"]
        desc = res["weather"][0]["description"]
        speak(f"The temperature in {city} is {temp} degrees Celsius with {desc}.")
    else:
        speak("Sorry, I couldn't fetch the weather right now.")

# ---------------- WhatsApp Desktop Function ---------------- #
def send_whatsapp_message():
    try:
        speak("Please type the name or number of the contact")
        number = input("Enter name/number: ")
        speak("What should I say?")
        msg = input("Enter message: ")

        speak("Opening WhatsApp...")
        time.sleep(1)  # WhatsApp open hone ka wait

        # Search bar open karo aur contact type karo
        pyautogui.hotkey("ctrl", "f")
        time.sleep(0.3)
        pyautogui.typewrite(number)
        time.sleep(0.5)
        pyautogui.press("enter")
        time.sleep(0.5)

        # Message type karo aur bhejo
        pywhatkit.sendwhatmsg_instantly(number, msg)
        time.sleep(0.1)
        pyautogui.press("enter")

        speak("Message sent successfully using WhatsApp Desktop.")

    except Exception as e:
        speak("Sorry, I could not send the message.")
        print("Error:", e)

# ---------------- Main Program ---------------- #
if __name__ == "__main__":
    wish_me()
    while True:
        query = take_command()

        # Wikipedia Search
        if "wikipedia" in query:
            speak("Searching Wikipedia...")
            query = query.replace("wikipedia", "")
            try:
                results = wikipedia.summary(query, sentences=2)
                speak("According to Wikipedia")
                speak(results)
            except:
                speak("Sorry, I couldn't find anything on Wikipedia.")

        # Open Websites
        elif "open youtube" in query:
            webbrowser.open("https://youtube.com")
        elif "open google" in query:
            webbrowser.open("https://google.com")
        elif "open facebook" in query:
            webbrowser.open("https://facebook.com")
        elif "open instagram" in query:
            webbrowser.open("https://instagram.com")
        elif "open whatsapp" in query:
          speak("Opening WhatsApp Web...")
          webbrowser.open("https://web.whatsapp.com/")


        # Play Song on YouTube
        elif query.startswith("play "):
            song = query.replace("play", "").strip()
            speak(f"Playing {song} on YouTube")
            pywhatkit.playonyt(song)

        # Time & Date
        elif "time" in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")
        elif "date" in query:
            strDate = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Today's date is {strDate}")

        # WhatsApp Message
        elif "send whatsapp message" in query:
            send_whatsapp_message()

        # System Control
        elif "shutdown" in query:
            speak("Shutting down your computer.")
            os.system("shutdown /s /t 5")
        elif "restart" in query:
            speak("Restarting your computer.")
            os.system("shutdown /r /t 5")
        elif "sleep" in query:
            speak("Putting your computer to sleep.")
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

        # Battery Status
        elif "battery" in query:
            battery = psutil.sensors_battery()
            if battery:
                speak(f"Battery is at {battery.percent} percent.")
                if battery.power_plugged:
                    speak("Laptop is charging.")
            else:
                speak("Sorry, I couldn't fetch battery details.")

        # Jokes
        elif "joke" in query:
            joke = pyjokes.get_joke()
            speak(joke)

        # Screenshot
        elif "screenshot" in query:
            img = pyautogui.screenshot()
            filename = "screenshot.png"
            img.save(filename)
            speak(f"Screenshot taken and saved as {filename}.")

        # Exit
        elif query in ["exit", "quit", "bye"]:
            speak("Goodbye Samim! Have a nice day.")
            break

        # Unknown Command
        else:
            speak("Sorry, I didn't understand that. Can you repeat?")
