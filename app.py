from fastapi import FastAPI
from pydantic import BaseModel
import requests, os
from bs4 import BeautifulSoup

app = FastAPI(title='Website Analyzer Bot')
BOT = os.getenv('TELEGRAM_BOT_TOKEN', '')
CHAT = os.getenv('TELEGRAM_CHAT_ID', '')

class RequestIn(BaseModel):
    url: str
    notify: bool = False

def send_telegram(message: str):
    if not BOT or not CHAT:
        return {'sent': False, 'reason': 'telegram not configured'}
    r = requests.post(f'https://api.telegram.org/bot{BOT}/sendMessage', json={'chat_id': CHAT, 'text': message}, timeout=15)
    return {'sent': r.ok, 'status_code': r.status_code}

@app.post('/analyze')
def analyze(body: RequestIn):
    r = requests.get(body.url, timeout=20, headers={'User-Agent': 'website-analyzer-bot/1.0'})
    soup = BeautifulSoup(r.text, 'html.parser')
    title = soup.title.string.strip() if soup.title and soup.title.string else ''
    meta = ''
    tag = soup.find('meta', attrs={'name': 'description'})
    if tag:
        meta = tag.get('content', '')
    links = [a.get('href') for a in soup.find_all('a', href=True)[:20]]
    score = int(bool(title)) + int(bool(meta)) + int(len(links) >= 5)
    result = {
        'url': body.url,
        'status_code': r.status_code,
        'title': title,
        'meta_description': meta,
        'link_count_sampled': len(links),
        'sample_links': links,
        'score': score,
        'decision': 'healthy' if score >= 2 and r.ok else 'needs-review',
    }
    if body.notify:
        result['telegram'] = send_telegram(f"{body.url} => {result['decision']} (score={score})")
    return result
