from requests import get, post, delete
from json import dump, load
from PIL import Image, ImageDraw, ImageFont

from os import getcwd, listdir, remove
from os.path import isfile, exists

from player import Player
from settings import Settings
from image import ImageGenerator
from leaderboard import Leaderboard
from webhook import Webhook
from utils import Utilities

from bs4 import BeautifulSoup
from io import BytesIO
from datetime import datetime
import re
'''


Setting up script


- Edit client_settings.json first according to your needs


- If you want different color schemes, you can edit line number 50.

    # image_generator = ImageGenerator(settings, headingColor=(145,138,138), entriesColor=(255,255,255), entriesBlockColor=(0,0,0))   

    and use different rgb codes to adjust color


- Add brawlIds
    Either add manually or set a  link to json online that you can edit whenever you want

- Logo File

    Use logo.png as a reference [same width and height with transparent background] to edit or create logo for ease

- Create a webhook url and customize it according to your needs

- other tidbits replace font.ttf with other font but named the same if u want
    You will have to maybe change some positioning in image.py [different between font rendering and height stuff]

You can use Utilities object
to get all brawlids of clan provided you know the clanid

VOILA

'''
settings = Settings()

def main():

    # brawlhalla ids here
    # you can use a link to json file that you can edit easily

    # brawlIds = get('url here to json file').json()
    brawlIds = settings.playersBrawlIDs
    leaderboard = Leaderboard(settings, brawlIds)
    data = leaderboard.fetch_leaderboard()

    # deletes previous images

    leaderboard_images = [getcwd() + "/" + f for f in listdir(getcwd()) if 'leaderboard' in f and isfile(getcwd() + "/" + f) and '.png'in f]
    for i in leaderboard_images:
        remove(i)
    

    image_generator = ImageGenerator(settings, background_rgb=(0, 51, 29),
        headingColor=(248, 245, 221),
        entriesColor=(3, 201, 117),
        entriesBlockColor=(8, 67, 43))   
    pages = len(brawlIds) // 20
    divisible = len(brawlIds) % 20
    count = 0

    for i in range(pages):
        players = data[20 * i: 19* i + 19]
        image_generator.generate_leaderboard_image(players, count)
        count += 1

    if divisible != 0:
        players = data[19 * pages: 19 * pages + 19]
        image_generator.generate_leaderboard_image(players, count)

    prevMessage = {}
    if exists('PrevMessage.json'):
        with open('PrevMessage.json', 'r') as f:
            prevMessage = load(f)

    leaderboard_images = [getcwd() + "/" + f for f in listdir(getcwd()) if 'leaderboard' in f and isfile(getcwd() + "/" + f) and '.png'in f]
    webhook = Webhook(settings)
    existing_message_id = prevMessage.get('data', {}).get('message', {}).get('id', None)
    
    webhook.send_images(leaderboard_images, existing_message_id)

if __name__ == "__main__":
    main()
