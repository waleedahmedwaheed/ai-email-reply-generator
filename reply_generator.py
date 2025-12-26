import os
from openai import OpenAI
from prompts import TONE_PROMPTS

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_reply(email_text: str, tone: str) -> str:
    if tone not in TONE_PROMPTS:
        raise ValueError(f"Invalid tone. Choose from {list(TONE_PROMPTS.keys())}")

    prompt = TONE_PROMPTS[tone].format(email=email_text)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    with open("sample_email.txt", "r", encoding="utf-8") as f:
        email = f.read()

    tone = "formal"  # change to: short | friendly
    reply = generate_reply(email, tone)

    print("\n📧 Original Email:\n")
    print(email)
    print("\n✍️ Generated Reply:\n")
    print(reply)
