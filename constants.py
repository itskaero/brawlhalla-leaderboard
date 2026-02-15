BASE_URL = 'https://api.brawlhalla.com/{url}'
PLAYER_RANKED_URL = BASE_URL.format(url='/player/{brawlid}/ranked')
PLAYER_STATS_URL = BASE_URL.format(url='/player/{brawlid}/stats')
CLAN_URL = BASE_URL.format(url='/clan/{clanid}')
API_KEY = ''