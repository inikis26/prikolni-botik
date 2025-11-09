import vk_api
from random import choice, randrange
from vk_api.longpoll import VkLongPoll, VkEventType
from dotenv import load_dotenv
import os

TOKEN = os.getenv('tok')
vk_session = vk_api.VkApi(token=TOKEN)
longpool = VkLongPoll(vk_session)
vk = vk_session.get_api()

vars = ['kamen', 'nozhnisi', 'bymaga', 'pirivet']

for event in longpool.listen():
    if event.type == VkEventType.MESSAGE_NEW and event.to_me and event.text.lower() in vars:
        if event.from_user:
            user = event.text.lower()
            bot = choice(vars)
            if user == 'pirivet':
                bot = 'nisheta privet)))00))'
            vk.messages.send(user_id=event.user_id, message=bot, random_id=randrange(1, 1000000))
            out = ''
            if bot == 'nozhnisi':
                if user == 'nozhnisi':
                    out = 'reZyltat: nichia'
                elif user == 'bumaga':
                    out = 'reZyltat: botik vigral'
                else:
                    out = 'reZyltat: pobeda za igrok'

                    
            elif bot == 'bymaga':
                if user == 'bymaga':
                    out = 'reZyltat: nichia'
                elif user == 'kamen':
                    out = 'reZyltat: b0t'
                else:
                    out = 'reZyltat: igr0k'

            else:
                if user == 'kamen':
                    out = 'reZyltat: nichia'
                elif user == 'kamen':
                    out = 'reZyltat: b0t'
                else:
                    out = 'reZyltat: igr0k'
            vk.messages.send(user_id=event.user_id, message=out, random_id=randrange(1, 1000000))

