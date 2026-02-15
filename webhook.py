
from datetime import datetime
from requests import post, get, delete
from settings import Settings
from json import dump

class Webhook:
    '''
    Webhook Object
    ---
    args
    ---

    url : webhookurl


    '''
    def __init__(self, settings: Settings):
        self.__settings = settings

        self.url = self.__settings.webhookURL
        self.data  = {
            
        }
        


    def send_images(self, image_paths, message_id=None):
        '''
        sends the images through webhook

        ---
        args
        ---

        image_paths : list containing path to image files
        message_id : previous message id sent 

        '''
        files = [('file{}'.format(i), open(path, 'rb')) for i, path in enumerate(image_paths)]
        timestamp = datetime.now().strftime("%A, %B %d, %Y at %I:%M %p")
        content = self.__settings.messageContent.replace('{timestamp}', timestamp, 1)
        data = {
            'content': content
        }

        if message_id:
            url = f"{self.url}/messages/{message_id}"
            delete(url)

        response = post(self.url, data=data, files=files)
        print('Status:', response.status_code)
        try:
            print('Response:', response.json())
            with open('PrevMessage.json', 'w') as f:
                dump({'data' : {'message': response.json()}}, f, indent=1)
        except Exception:
            print('Non-JSON response.')