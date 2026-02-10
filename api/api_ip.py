from aiohttp import request

from config_data.config import API_IP_TOKEN
import aiohttp

BASE_URL_WITH_TOKEN='https://api.ipinfo.io/lite/'

BASE_URL='https://ipapi.co/'


async def get_info_ip(ip_address):
    async with aiohttp.ClientSession() as session:
        url = f'{BASE_URL}/{ip_address}/json'
        url_with_token = f'{BASE_URL_WITH_TOKEN}/{ip_address}?token={API_IP_TOKEN}'
        async with session.get(url) as response_1, session.get(url_with_token) as response_2:
            res_1 = await response_1.json()
            res_2 = await response_2.json()
            return [res_1, res_2]


async def get_my_ip():
    async with aiohttp.ClientSession() as session:
        url = f'{BASE_URL}/json'
        async with session.get(url) as response:
            return await response.json()



