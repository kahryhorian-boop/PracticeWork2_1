
from fastapi import FastAPI
import redis, random, string, os

app = FastAPI()
r = redis.Redis(host='redis', port=6379, password=os.getenv('REDIS_PASSWORD'), decode_responses=True)


def gen_code():
    return ''.join(random.choices(string.ascii_letters+string.digits, k=6))

@app.post('/shorten')
def shorten(url: dict):
    code = gen_code()
    r.setex(code, int(os.getenv('TTL', 86400)), url['url'])
    return {'short_code': code, 'url': url['url']}

@app.get('/{code}')
def redirect(code: str):
    url = r.get(code)
    return {'url': url}

@app.get('/health')
def health():
    return {'status':'ok'}
