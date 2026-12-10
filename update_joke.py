import json
import re
import urllib.request


def get_from_jokeapi():
  url = "https://jokeapi.dev"
  req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
  with urllib.request.urlopen(req, timeout=10) as res:
    data = json.loads(res.read().decode("utf-8"))
    if data.get("error"):
      raise ValueError("JokeAPI returned an error")
    if data["type"] == "single":
      return data["joke"]
    return f"{data['setup']}\n\n*{data['delivery']}*"


def get_from_official_joke_api():
  url = "https://appspot.com"
  req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
  with urllib.request.urlopen(req, timeout=10) as res:
    data = json.loads(res.read().decode("utf-8"))
    joke_data = data[0] if isinstance(data, list) else data
    return f"{joke_data['setup']}\n\n*{joke_data['punchline']}*"


def fetch_joke():
  # 1. Try JokeAPI first
  try:
    return get_from_jokeapi()
  except Exception as e:
    print(f"JokeAPI failed ({e}), trying fallback...")

  # 2. Fallback to Official Joke API
  try:
    return get_from_official_joke_api()
  except Exception as e:
    print(f"Official Joke API failed ({e}), using backup joke...")

  # 3. Last-resort hardcoded fallback so the script never crashes
  return "There are 10 types of people in the world: those who understand binary, and those who don't."


joke = fetch_joke()

with open("README.md", "r", encoding="utf-8") as f:
  content = f.read()

new_content = re.sub(
    r"<!-- JOKE:START -->.*<!-- JOKE:END -->",
    f"<!-- JOKE:START -->\n{joke}\n<!-- JOKE:END -->",
    content,
    flags=re.DOTALL,
)

with open("README.md", "w", encoding="utf-8") as f:
  f.write(new_content)
