import requests

url = "https://api.wepro.uz/sandbox/dishes"

response = requests.get(url)

print("Код ответа:", response.status_code)

data = response.json()

print("Количество блюд:", data["count"])

for dish in data["dishes"]:
    print("Название:", dish["name"])
    print("Цена:", dish["price"])

    if dish["isAvailable"]:
        print("Блюдо доступно")
        print("----------------")