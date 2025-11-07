import requests
import os


def get_weather(api_key, city_name):
    """
Используйте API OpenWeather для получения данных о погоде.
Напишите программу, которая:
· принимает название города от пользователя,
· отправляет GET-запрос к API и выводит текущую температуру и описание погоды.
    """
    base_url = "http://api.openweathermap.org/data/2.5/weather"

    params = {
        'q': city_name,
        'appid': api_key,
        'units': 'metric',
        'lang': 'ru'
    }

    try:
        response = requests.get(base_url, params=params)

        if response.status_code == 200:
            data = response.json()
            temp = data['main']['temp']
            description = data['weather'][0]['description']

            print(f"Погода в городе {city_name}:")
            print(f"   Температура: {temp}°C")
            print(f"   Описание: {description.capitalize()}")

        elif response.status_code == 404:
            print(f"Город '{city_name}' не найден!")
        else:
            print(f"Ошибка API: {response.status_code}")

    except Exception as e:
        print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    API_KEY = os.getenv('API_KEY')

    while True:

        city_name = input("Введите название города: ").strip()

        if not city_name:
            continue
        get_weather(API_KEY, city_name)
