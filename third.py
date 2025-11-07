import requests



def create_post():
    """
    Выберите API, который позволяет создавать ресурсы. Например, JSONPlaceholder.
Напишите программу, которая:
· отправляет POST-запрос для создания нового поста,
· выводит ID созданного поста и его содержимое.
    """


    title = input("Введите заголовок: ")
    body = input("Введите текст: ")


    url = "https://jsonplaceholder.typicode.com/posts"
    data = {
        'title': title,
        'body': body,
        'userId': 1
    }

    try:
        response = requests.post(url, json=data)

        if response.status_code == 201:
            post = response.json()
            print(f"Пост успешно создан!")
            print(f"ID: {post['id']}")
            print(f"Заголовок: {post['title']}")
            print(f"Текст: {post['body']}")
        else:
            print(f"Ошибка: {response.status_code}")

    except Exception as e:
        print(f"Ошибка: {e}")


if __name__ == "__main__":
    create_post()