import requests

api_id = 'your_api_id'
url = 'https://sms.ru/sms/send'

params = {
    'api_id': api_id,
    'to': '789172656091',
    'msg': 'Тестовое сообщение',
    'json': 1
}

response = requests.get(url, params=params)
print(response.json())+