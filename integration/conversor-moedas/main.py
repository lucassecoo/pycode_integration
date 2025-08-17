from clients.conversor_service import CoinConversorService
from clients.callmebot_service import Callmebot

conversor_service = CoinConversorService()
conversion = conversor_service.converter('USD', 'BRL')

wpp_service = Callmebot()
wpp_service.send_message(message=f'Cotação do dolar: {conversion}')