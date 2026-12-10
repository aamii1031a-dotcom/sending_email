import os
import smtplib
from email.mime.text import MIMEText
import requests


def get_computer_news():
  # Fetch top 5 stories from Hacker News API
  top_ids = requests.get(
      "https://hacker-news.firebaseio.com/v0/topstories.json"
  ).json()[:5]
  news_items = []
  for item_id in top_ids:
    story = requests.get(
        f"https://hacker-news.firebaseio.com/v0/item/{item_id}.json"
    ).json()
    title = story.get("title", "No Title")
    url = story.get("url", f"https://news.ycombinator.com/item?id={item_id}")
    news_items.append(f"- {title}\n  {url}")
  return "\n\n".join(news_items)


def get_quote():
  res = requests.get("https://zenquotes.io/api/today").json()[0]
  return f"\"{res['q']}\" — {res['a']}"


def get_fact():
  res = requests.get(
      "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"
  ).json()
  return res["text"]


def send_email():
  sender = os.environ["EMAIL_USER"]
  password = os.environ["EMAIL_PASS"]

  body = f"""Good morning! Here is your daily English digest:

=== COMPUTER & TECH NEWS ===
{get_computer_news()}

=== QUOTE OF THE DAY ===
{get_quote()}

=== INTERESTING FACT ===
{get_fact()}
"""
  msg = MIMEText(body)
  msg["Subject"] = "Your Daily Tech News, Quote & Fact"
  msg["From"] = sender
  msg["To"] = sender

  with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(sender, password)
    server.send_message(msg)


if __name__ == "__main__":
  send_email()
