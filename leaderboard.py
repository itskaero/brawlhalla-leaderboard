from player import Player
from settings import Settings
class Leaderboard:
    '''

    Leaderboard Object 
    ---
    args
    ---

    brawlids : list of brawlids of player

    ---
    attributes
    ---

    players : contains lists of PLAYER objects
    '''
    def __init__(self,settings: Settings,  brawlids):
        self.__settings = settings
        self.brawlids = brawlids
        self.players = []

    def fetch_leaderboard(self, region_filter=False):
        for brawlid in self.brawlids:
            player = Player(self.__settings, brawlid)
            player.fetch_info(ranked=True)
            
            self.players.append(player)

        self.players.sort(key=lambda x: x.elo, reverse=True)

        if region_filter:
            return self._group_by_region()
        return self.players

    def _group_by_region(self):
        region_rankings = {}
        for player in self.players:
            if player.region not in region_rankings:
                region_rankings[player.region] = []
            region_rankings[player.region].append(player)
        return region_rankings


