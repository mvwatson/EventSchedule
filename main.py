import os
from dotenv import load_dotenv
from downloader import download_content
from ocr import extract_text_from_images
from event_parser import parse_events

load_dotenv()

def read_urls_from_file(filename):
    with open(filename, 'r') as f:
        return [line.strip() for line in f if line.strip()]

def main():
    URLS = read_urls_from_file('urllist.txt')
    all_text = []
    for url in URLS:
        content, images = download_content(url)
        all_text.append(content)
        all_text.extend(extract_text_from_images(images))
    events = parse_events(all_text)
    for event in events:
        print(event)

if __name__ == "__main__":
    main()
