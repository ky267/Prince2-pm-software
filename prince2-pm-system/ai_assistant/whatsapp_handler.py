"""WhatsApp message handler with AI integration (TEST SAFE VERSION)"""

import os
from dotenv import load_dotenv

load_dotenv()

# Optional OpenAI safety (won't crash if missing)
import openai

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY


class WhatsAppAssistant:
    """Virtual WhatsApp Assistant for project management"""

    def __init__(self):
        self.system_prompt = """
        You are a PRINCE2 Project Management Virtual Assistant.
        Help manage projects:
        - budgets
        - timelines
        - procurement
        - meetings
        - reports
        Respond concisely and professionally.
        """

    def process_message(self, message_text, project_context=None):
        """Process message with AI (safe fallback included)"""

        try:
            if not OPENAI_API_KEY:
                return f"[TEST MODE] AI disabled. You said: {message_text}"

            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": message_text}
                ],
                temperature=0.7,
                max_tokens=500
            )

            return response.choices[0].message.content

        except Exception as e:
            return f"AI error: {str(e)}"


    def send_whatsapp_message(self, phone_number, message):
        """Disabled Twilio-safe sender (NO CRASH MODE)"""

        # 🔥 BYPASS MODE
        if os.getenv("TEST_MODE", "true").lower() == "true":
            print("\n📩 MOCK WHATSAPP OUTGOING MESSAGE")
            print("To:", phone_number)
            print("Message:", message)
            return "mock-message-id"

        # Real Twilio only if enabled
        try:
            from twilio.rest import Client

            client = Client(
                os.getenv("TWILIO_ACCOUNT_SID"),
                os.getenv("TWILIO_AUTH_TOKEN")
            )

            msg = client.messages.create(
                from_=f"whatsapp:{os.getenv('TWILIO_WHATSAPP_NUMBER')}",
                body=message,
                to=f"whatsapp:{phone_number}"
            )

            return msg.sid

        except Exception as e:
            print(f"Twilio error: {e}")
            return None


assistant = WhatsAppAssistant()


def handle_whatsapp_message(data):
    """Handle incoming WhatsApp message (test-safe)"""

    message_text = data.get("message_text")
    sender_phone = data.get("sender_phone")
    project_id = data.get("project_id")

    ai_response = assistant.process_message(message_text)

    assistant.send_whatsapp_message(sender_phone, ai_response)

    return {
        "status": "processed",
        "response": ai_response,
        "sender": sender_phone,
        "project_id": project_id
    }