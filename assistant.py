import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()


def set_alarm(time_24h: str, label: str = "Alarm") -> dict:
    """Sets a phone alarm for a 24-hour time string like '07:00' or '19:30'.

    Args:
        time_24h: Alarm time in HH:MM 24-hour format (e.g., '07:00').
        label: Optional label for the alarm.
    """
    print(f'\n[ALARM TRIGGERED] set_alarm("{time_24h}", label="{label}")')
    return {"status": "ok", "time": time_24h, "label": label}


def send_text(contact: str, message: str) -> dict:
    """Sends a simulated SMS message to a contact.

    Args:
        contact: Recipient name or phone number.
        message: Text body to send.
    """
    print(f'\n[SMS TRIGGERED] send_text("{contact}", "{message}")')
    return {"status": "sent", "to": contact}


def set_timer(minutes: int) -> dict:
    """Starts a simulated countdown timer in minutes.

    Args:
        minutes: Duration of the timer in minutes.
    """
    print(f"\n[TIMER TRIGGERED] set_timer({minutes})")
    return {"status": "running", "minutes": minutes}


def main() -> None:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("Missing GEMINI_API_KEY. Add it to your .env file.")

    client = genai.Client(api_key=api_key)
    tools = [set_alarm, send_text, set_timer]

    config = types.GenerateContentConfig(
        system_instruction=(
            "You are a fake phone assistant. Use the provided tools whenever the user "
            "asks to set an alarm, send a text, or start a timer. Keep replies short."
        ),
        tools=tools,
    )

    chat = client.chats.create(model="gemini-3.5-flash-lite", config=config)

    print("Fake Phone Assistant ready. Type 'exit' to quit.")
    print('Try: set alarm for 7 am')

    while True:
        user_input = input("\nYou: ").strip()
        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            print("Assistant: Goodbye.")
            break

        response = chat.send_message(user_input)
        print(f"Assistant: {response.text}")


if __name__ == "__main__":
    main()
