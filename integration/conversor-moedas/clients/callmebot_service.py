import requests

class Callmebot:
    def __init__(self):
        self.__base_url = 'https://api.callmebot.com/whatsapp.php'
        self.__api_key = '8335158'

    def send_message(self, message):
        response = requests.get(
            url=f'{self.__base_url}?phone=554195018760&text={message}&apikey={self.__api_key}'
        )
        return response.text

