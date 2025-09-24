import requests
from bs4 import BeautifulSoup
from PIL import Image
from io import BytesIO

def download_content(url):
    response = requests.get(url)
    content = response.text
    images = []
    soup = BeautifulSoup(content, 'html.parser')
    for img_tag in soup.find_all('img'):
        img_url = img_tag.get('src')
        if img_url:
            try:
                img_resp = requests.get(img_url)
                img = Image.open(BytesIO(img_resp.content))
                images.append(img)
            except Exception:
                pass
    return content, images
