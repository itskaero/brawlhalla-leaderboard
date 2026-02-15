from settings import Settings
from constants import *
from requests import get
from typing import Union, List
class Utilities:

    def __init__(self, settings: Settings):
        self.__settings = settings
        pass

    def getBrawlIDSfromClanID(self, clanId : int,
                              raw_data: bool = False) -> Union[dict, List[int]]:
        '''
        Gets list of brawlIds from a clan Id

        ---
        args
        ---
        clanID : id of brawlhalla clan
        raw_data: bool default is False, use True if you need just raw data
        '''
        data =  get(CLAN_URL.format(brawlid=self.brawlid), params={'api_key': self.__settings.brawlAPI}).json()
        if raw_data:
            return data
        else:
            return [i['brawlhalla_id'] for i in data['clan']]