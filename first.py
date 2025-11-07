import requests
import json


def get_posts():
    """
    Выберите публичный API. Например, JSONPlaceholder.
Напишите скрипт, который:
· отправляет GET-запрос к /posts,
· извлекает и выводит заголовки и тела первых 5 постов.
    """
    try:

        response = requests.get('https://jsonplaceholder.typicode.com/posts')

        response.raise_for_status()

        posts = response.json()

        print(f"Всего постов: {len(posts)}")
        print("=" * 50)

        for i, post in enumerate(posts[:5], 1):
            print(f"Пост #{i}")
            print(f"ID: {post['id']}")
            print(f"User ID: {post['userId']}")
            print(f"Заголовок: {post['title']}")
            print(f"Текст: {post['body']}")
            print("-" * 50)

    except requests.exceptions.RequestException as e:
        print(f"Ошибка при выполнении запроса: {e}")
    except json.JSONDecodeError as e:
        print(f"Ошибка при парсинге JSON: {e}")
    except KeyError as e:
        print(f"Отсутствует ожидаемое поле в ответе: {e}")
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")


if __name__ == "__main__":
    get_posts()
