from requests import get, post, delete
from constants import *
from settings import Settings
from time import sleep
class Player:
    '''
        Brawlhalla Player object

        ---
        attributes
        ---

        brawlid : brawlid
        name: name of player
        elo: ranked elo of the player only 1v1
        tier : rank [diamond, platinum, valhallan, gold, tin, bronze]
        region : region user plays on
        legends : most commonly played legends
        raw_data : raw data of the player fetched from brawl id
        '''
    def __init__(self, settings : Settings, brawlid : int):
        self.__settings = settings
        self.brawlid = brawlid
        self.name = ''
        self.elo = 0
        self.tier = ''
        self.win_rate = 0
        self.region = ''
        self.legends = []
        self.raw_data = {}

    def fetch_info(self, ranked: bool = False):
        '''
        fetches player info, 
        ----
        args
        ----

        ranked : bool 
        true if you want to fetch ranked stats
        '''
        if not ranked:
            player_data = get(PLAYER_STATS_URL.format(brawlid=self.brawlid), params={'api_key': self.__settings.brawlAPI}).json()
            sleep(0.5)
        else:
            player_data = get(PLAYER_RANKED_URL.format(brawlid=self.brawlid), params={'api_key': self.__settings.brawlAPI}).json()
            sleep(1)

        self.raw_data = player_data
        if 'name' not in self.raw_data:
            print(player_data)
        if player_data['name']:
            self.name = player_data['name']
            self.elo = player_data['rating']
            self.tier = player_data['tier']
            self.win_rate = round((player_data['wins'] / player_data['games']) * 100, 2)
            self.region = player_data['region']
            self.legends = [legend['legend_name_key'] for legend in sorted(player_data['legends'], key=lambda x: x['rating'], reverse=True)][:3]
        else:
            self.name = player_data['name']
            self.elo = 0
            self.tier = ''
            self.win_rate = 0
            self.region = ''
            self.legends = []
