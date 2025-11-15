import random
import hashlib
from datetime import datetime, date, timedelta
import os

PROMPTS = [
    "What made you smile today?",
    "What are you grateful for today?",
    "What’s something new you learned recently?",
    "Describe a moment that made you proud.",
    "What are your goals for tomorrow?",
    "If today had a theme song, what would it be?",
    "Who made a positive impact on your day?",
    "What’s one thing you wish you could improve?"
]

QUOTES = [
    "You are your choices. – Seneca",
    "Every day may not be good, but there’s something good in every day.",
    "Life is short it is up to you to make it sweet.” — Sarah Louise",
    "Happiness is not by chance, but by choice. – Jim Rohn",
    "You don’t have to be perfect to be amazing.",
    "Difficult roads often lead to beautiful destinations."
]

JOURNAL_FILE = "journal_entries.txt"
PASSWORD_FILE = "password.txt"
CUSTOM_PROMPTS_FILE = "custom_prompts.txt"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def set_password():
    print("\n🔒 Set up your new journal password:")
    pwd = input("Enter a password: ")
    confirm = input("Confirm password: ")
    if pwd != confirm:
        print("❌ Passwords do not match. Try again.")
        return set_password()
    hashed = hash_password(pwd)
    with open(PASSWORD_FILE, "w") as f:
        f.write(hashed)
    print("✅ Password has been set successfully!\n")
    return pwd

def check_password():
    if not os.path.exists(PASSWORD_FILE):
        return set_password()
    with open(PASSWORD_FILE, "r") as f:
        saved_hash = f.read().strip()
    print("🔐 Please enter your journal password:")
    pwd = input("Password: ")
    if hash_password(pwd) == saved_hash:
        print("✅ Access granted!\n")
        return pwd
    print("❌ Incorrect password. Exiting for safety.")
    return None

def load_custom_prompts():
    if not os.path.exists(CUSTOM_PROMPTS_FILE):
        return []
    with open(CUSTOM_PROMPTS_FILE, "r") as f:
        return [line.strip() for line in f if line.strip()]

def save_custom_prompts(prompts):
    with open(CUSTOM_PROMPTS_FILE, "w") as f:
        for p in prompts:
            f.write(p + "\n")

def add_custom_prompt():
    prompt = input("Enter your custom prompt: ")
    prompts = load_custom_prompts()
    prompts.append(prompt)
    save_custom_prompts(prompts)
    print("✅ Custom prompt added.\n")

def choose_prompt():
    combined = PROMPTS + load_custom_prompts()
    return random.choice(combined)

def get_inspirational_quote():
    return random.choice(QUOTES)

def load_journal():
    if not os.path.exists(JOURNAL_FILE):
        return []
    entries = []
    with open(JOURNAL_FILE, "r") as f:
        content = f.read().strip().split("\n---\n")
        for block in content:
            parts = {}
            for line in block.split("\n"):
                if ": " in line:
                    key, value = line.split(": ", 1)
                    parts[key.lower()] = value
            if parts:
                entries.append(parts)
    return entries

def save_journal(entries):
    with open(JOURNAL_FILE, "w") as f:
        for e in entries:
            f.write(f"Date: {e['date']}\n")
            f.write(f"Mood: {e['mood']}\n")
            f.write(f"Prompt: {e['prompt']}\n")
            f.write(f"Gratitude: {e['gratitude']}\n")
            f.write(f"Entry: {e['entry']}\n")
            f.write("\n---\n")

def check_reminder(entries):
    today_str = date.today().strftime("%Y-%m-%d")
    if not entries or entries[-1].get('date') != today_str:
        print("🔔 Reminder: Don't forget to write in your journal today!\n")

def add_entry():
    print("\n✨ Welcome to your Mood + Prompt Journal ✨")
    print(f"\n💡 Inspirational Quote:\n  {get_inspirational_quote()}")
    prompt = choose_prompt()
    print("🪞 Today's Prompt:\n", prompt)
    prompt1=input()
    input("\n(Press Enter to continue)\n")
    mood = input("🌈 How are you feeling today? ")
    gratitude = input("🙏 What are you grateful for today? ")
    entry_text = input("🖋 Write your journal entry:\n")
    entry = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "mood": mood,
        "prompt": prompt,
        "gratitude": gratitude,
        "entry": entry_text
    }
    entries = load_journal()
    entries.append(entry)
    save_journal(entries)
    print("\n✅ Your entry has been saved!\n")
    calculate_achievements(entries)

def view_entries():
    entries = load_journal()
    if not entries:
        print("\n📭 No entries yet. Start journaling today!\n")
        return
    print("\n📖 Your Past Entries:\n")
    for i, e in enumerate(entries, 1):
        print(f"{i}. {e['date']} — Mood: {e['mood']}")
        print(f"   Prompt: {e['prompt']}")
        print(f"   Gratitude: {e['gratitude']}")
        print(f"   Entry: {e['entry']}\n")

def mood_summary():
    entries = load_journal()
    if not entries:
        print("\n😶 No data yet to summarize.\n")
        return
    mood_count = {}
    for e in entries:
        mood = e['mood'].lower()
        mood_count[mood] = mood_count.get(mood, 0) + 1
    print("\n📊 Mood Summary:")
    for mood, count in mood_count.items():
        print(f" - {mood.capitalize()}: {count} time(s)")
    print()

def gratitude_summary():
    entries = load_journal()
    if not entries:
        print("\n💤 No gratitude notes yet.\n")
        return
    print("\n🌟 Gratitude Highlights:")
    for i, e in enumerate(entries, 1):
        print(f"{i}. {e['gratitude']} ({e['date']})")

def calculate_achievements(entries):
    if not entries:
        return
    dates = sorted({e["date"] for e in entries})
    days = len(dates)
    streak = 0
    max_streak = 0
    last_date = None

    for d in dates:
        cur_date = datetime.strptime(d, "%Y-%m-%d").date()
        if last_date and (cur_date - last_date).days == 1:
            streak += 1
        else:
            streak = 1
        max_streak = max(max_streak, streak)
        last_date = cur_date

    if days >= 7:
        print("🏅 Achievement: 1 week of journaling!")
    if max_streak >= 5:
        print(f"🔥 Achievement: {max_streak} day streak!")
    if days == 1:
        print("🎉 Achievement: First Entry!")
    print(f"Total entries: {len(entries)}\n")

def positive_week_review():
    entries = load_journal()
    if not entries:
        print("\n📭 No entries found to review.\n")
        return

    today = datetime.now().date()
    week_ago = today - timedelta(days=7)

    recent_entries = [e for e in entries if week_ago <= datetime.strptime(e["date"], "%Y-%m-%d").date() <= today]

    if not recent_entries:
        print("\n📭 No entries in the past week to review.\n")
        return

    print("\n🌈 Positive Things You Did This Week:\n")
    for e in recent_entries:
        print(f" - {e['entry'].strip()}")

def main():
    password = check_password()
    if not password:
        return

    entries = load_journal()
    check_reminder(entries)
    while True:
        print("========== Mood + Prompt Journal ==========")
        print("1. Write a new journal entry")
        print("2. View past entries")
        print("3. View mood summary")
        print("4. View gratitude highlights")
        print("5. Add a custom prompt")
        print("6. View achievements")
        print("7. View positive things you did this week")
        print("8. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            add_entry()
        elif choice == "2":
            view_entries()
        elif choice == "3":
            mood_summary()
        elif choice == "4":
            gratitude_summary()
        elif choice == "5":
            add_custom_prompt()
        elif choice == "6":
            calculate_achievements(entries)
        elif choice == "7":
            positive_week_review()
        elif choice == "8":
            print("\n👋 Goodbye! Keep journaling daily.\n")
            break
        else:
            print("❌ Invalid choice, try again.\n")

if __name__ == "__main__":
    main()
