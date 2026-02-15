from requests import get, post, delete
from json import dump, load
from PIL import Image, ImageDraw, ImageFont
from os import getcwd, listdir
from os.path import isfile, exists
from settings import Settings
class ImageGenerator:
    '''
        ImageGenerator Object

        ---
        args
        ---

        settings: Settings object
        background_rgb : tuple containing Red, Green, Blue values
        headingColor: tuple containing Red, Green, Blue values
        entriesColor : tuple containing Red, Green, Blue values
        entriesBlockColor : tuple containing Red, Green, Blue values


        ---
        information
        ---


        Backgrund color is image main background color
        headingColor is top row color of text (Win ratio, ELO, Player) text
        entriesColor is each player color [entries] (player name, his elo, his win ratio)
        entriesBlockColor is color of the block on which entries are written 

        '''
    def __init__(self, settings : Settings, background_rgb : tuple = (32, 32,32), headingColor : tuple = (222,212, 254), entriesColor : tuple = (222,212, 254), entriesBlockColor : tuple = (26,37,37)):
        
        self.__settings = settings

        self.font_path = getcwd()+"/font.ttf"
        self.logoFile = self.__settings.logoFile
        self.img = Image.new('RGBA', (1235,1700), background_rgb)
        self.DrawObject = ImageDraw.Draw(self.img)
        self.colors = {
            'backgroundRGB' : background_rgb,
            'headingColor' : (222,212,254),
            'entriesColor' : (222,212,254),
            'entriesBlockColor' : (26, 37, 37)
        }
        self._generate_basic()

    def _generate_basic(self):
        
        font = ImageFont.truetype(self.font_path, size=37)
        texts = {
            31 : 'Player'
            ,  427: 'ELO'
            , 633 : 'Win Ratio '
            ,  981 : 'Legends' 
            }
        for text in texts:
            self.DrawObject.text((text, 380), str(texts[text]), font=font, fill=self.colors['headingColor'])
        img_ = Image.open(self.logoFile).convert("RGBA")
        self.img.paste(img_, (0,0), img_)    


    def generate_leaderboard_image(self, player_list: list, number: int):
        '''
        generate leaderboard images

        ---
        args
        ---

        player_list : list containing Player object
        number: leaderboard file number

        '''
        self.img = Image.new('RGBA', (1235,1700), self.colors['backgroundRGB'])
        self.DrawObject = ImageDraw.Draw(self.img)
        
        self._generate_basic()
        for i, player in enumerate(player_list):
            self._draw_player_info(player, i)

        self.img.save(f'leaderboard{number}.png')

    def _draw_player_info(self, player, index):
        print('Drawing player: ', player.__dict__)
        font = ImageFont.truetype(self.font_path, size=25)
        self.DrawObject.rounded_rectangle((23, 450 + (65 * index), self.img.width - 40, 450 + (65 * index) + 55), 10, self.colors['entriesBlockColor'])
        text_dict = {'name': 33, 'elo': 379, 'win_rate': 637}
        new = Image.new('RGBA', (150, 55))
        if player.region.lower() != '':
            region_img = Image.open(getcwd() + f"/flags/{player.region.lower()}.png").convert('RGBA').resize((25, 25))
        else:
            region_img = Image.open(getcwd() + f"/flags/empty.png").convert('RGBA').resize((25, 25))
        for key in text_dict:
            text = player.name[:15] if key == 'name' else getattr(player, key.lower())
            self.DrawObject.text((40 + text_dict[key], 450 + (65 * index + 15)), str(text), font=font, fill=self.colors['entriesColor'])

        rank = player.tier.split(' ')[0].lower()
        if rank != '':
            rank_img = Image.open(getcwd() + f"/ranks/{rank}.png").convert('RGBA').resize((25, 25))
        else:
            rank_img = Image.open(getcwd() + f"/ranks/empty.png").convert('RGBA').resize((25, 25))
        self.img.paste(rank_img, (330, 465 + (65 * index)), rank_img)

        for c, legend in enumerate(player.legends):
            print(legend)
            im = Image.open(getcwd() + f"/legends/{legend}.png").convert('RGBA').resize((35, 35))
            new.paste(im, (35 * c + 10, 10), im)

        self.img.paste(new, (990, 450 + (65 * index)), new)
        self.img.paste(region_img, (40, 450 + (65 * index + 15)), region_img)