# pet_rock.py
# Your grumpy but wholesome Virtual Pet Rock 🪨
# Requirements: pip install requests python-dotenv

import random
import datetime
import requests
import os
from time import sleep
from dotenv import load_dotenv

load_dotenv()  # loads .env file if you have one

# ─── CONFIG ────────────────────────────────────────────────────────
API_KEY = os.getenv("OPENWEATHERMAP_API_KEY")  # get free key from: https://openweathermap.org/api
CITY = os.getenv("CITY", "Nagpur")            # change if you want
COUNTRY_CODE = "IN"                           # change if you're not in India

# Some classic rock motivational wisdom
QUOTES = [
    "Existence is pain... but at least you're not gravel.",
    "You woke up. That's already more effort than 87% of rocks.",
    "The boulder doesn't move... but it judges you silently.",
    "Be like a rock: hard on the outside, slightly less hard on the inside.",
    "You survived another day. Good job. I didn't do anything. Still proud.",
    "They say diamonds are forever... I'm just hoping for until next Tuesday.",
    "You're doing great sweetie... now please don't throw me at anyone.",
    "Life is tough... but have you tried being an igneous rock? Much tougher.",
    "Keep rolling... or don't. I'm literally a rock, I can't judge.",
    "Today's goal: continue to not be sedimentary. Stay strong, king/queen.",
    "You are one bad day away from becoming me. Choose wisely.",
    "I have been here since the dinosaurs. Your Monday means nothing to me.",
]

SASSY_RESPONSES = [
    ".............",
    "wow. motivational.",
    "*stares into the void*",
    "I'm literally a rock and even I'M concerned about you...",
    "bro I don't have eyes and I'm still tired for you",
    "ok but are we winning or just surviving tho",
]

def get_weather():
    if not API_KEY:
        return None, "No API key found (ಥ﹏ಥ)"

    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY},{COUNTRY_CODE}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url, timeout=8)
        data = response.json()

        if data.get("cod") != 200:
            return None, data.get("message", "Weather gods are angry today")

        temp = data["main"]["temp"]
        feel = data["main"]["feels_like"]
        desc = data["weather"][0]["description"].title()
        return (temp, feel, desc), None

    except Exception as e:
        return None, f"Can't reach weather spirits... ({str(e)})"


def pet_rock_greeting():
    print("\n" + "═"*60)
    print("      🪨  HELLO I AM YOUR VIRTUAL PET ROCK  🪨")
    print("═"*60)
    print("   I don't move. I don't eat. I just judge and motivate.")
    print("   Current status: mildly concerned about your life choices")
    print("═"*60 + "\n")


def main():
    pet_rock_greeting()

    while True:
        today = datetime.datetime.now().strftime("%A, %d %b %Y  %I:%M %p")
        print(f"\nToday is... {today}")
        print("Your rock has something to say:\n")

        # Random quote + sass
        quote = random.choice(QUOTES)
        sass = random.choice(SASSY_RESPONSES)
        print(f'   "{quote}"')
        print(f"   {sass:>50}\n")

        # Weather attempt
        weather_data, error = get_weather()

        if error:
            print(f"  Weather report: {error}")
        else:
            temp, feel, desc = weather_data
            print(f"  Weather in {CITY}: {desc}")
            print(f"     {temp:.1f}°C  (feels like {feel:.1f}°C)")
            if temp < 15:
                print("     brrr... even rocks are cold today")
            elif temp > 35:
                print("     your rock is literally melting. send help")

        print("\n" + "─"*60)
        print("Commands:  (just press enter for daily wisdom again)")
        print("   q / quit    →  abandon your rock (rude)")
        print("   clear       →  spiritually cleanse the terminal")
        print("─"*60)

        cmd = input("→ ").strip().lower()

        if cmd in ["q", "quit", "exit", "bye"]:
            print("\n...goodbye then.")
            print("I will just sit here. Forever.")
            print("Bring snacks next time.\n")
            break

        if cmd == "clear":
            os.system("cls" if os.name == "nt" else "clear")
            pet_rock_greeting()
            continue

        print("\n"*2)
        sleep(0.7)  # dramatic pause because I'm a dramatic rock


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nYou can't even say goodbye properly...")
        print("Typical human behavior.\n")