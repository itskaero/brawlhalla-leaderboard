from json import load, dump, loads, dumps
from os.path import exists
from requests import get
class Settings:
    '''
        Settings Object

        NOTE: this loads settings from client_settings.json
        if you want to add time stamp just write {timestamp} in messageContent

        you can pass attriv
        ---
        args
        ---

        brawlAPI : apikey of brawlhalla 
        messageContent: Text written before images are sent
        logoFile : path to logo file

        '''
    def __init__(self, **args):


        self.brawlAPI = ''
        self.messageContent = ''
        self.logoFile = ''
        self.webhookURL = ''
        self.playersBrawlIDs = []

        if exists('client_settings.json'):
            with open('client_settings.json', 'r') as f:
                d = load(f)
                for k in d:
                    if k in self.__dict__:
                        self.__dict__[k] = d[k]
        self.__dict__.update(**args)

        if isinstance(self.playersBrawlIDs, str):
            if self.playersBrawlIDs.startswith('https://') and self.playersBrawlIDs.endswith('.json'):
                with open('test.json', 'w') as f:
                    dump(loads(get(self.playersBrawlIDs).text), f)
                self.playersBrawlIDs = get(self.playersBrawlIDs).json()

        # loads settings into variables (QOL)
        
