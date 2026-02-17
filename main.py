import os
import sys
from dotenv import load_dotenv
from google import genai



load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def main():
    if len(sys.argv) > 1:
        prompt = sys.argv[1]
    else:
        prompt = (
            "Why are Boot.dev and FreeCodeCamp such great places to learn backend development? "
            "Use one paragraph maximum."
        )
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=prompt,
        )
        print(response.text)
    except Exception as e:
        print("Error calling model:", e)


if __name__ == "__main__":
    main()
