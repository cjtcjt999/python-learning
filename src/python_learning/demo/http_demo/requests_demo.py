import requests


def get_post():
    url = "https://jsonplaceholder.typicode.com/posts"

    params = {
        "userId": 1,
    }

    response = requests.get(
        url,
        params=params,
        timeout=10,
    )

    response.raise_for_status()

    posts = response.json()

    print(response.url)
    print(f"文章数量：{len(posts)}")

    for post in posts:
        print(post["id"], post["title"])


def create_post():
    url = "https://jsonplaceholder.typicode.com/posts"

    payload = {
        "userId": 1,
        "title": "Python Day 9",
        "body": "今天学习 HTTP 和 RESTful API",
    }

    response = requests.post(
        url,
        json=payload,
        timeout=10,
    )

    response.raise_for_status()

    print(response.status_code)
    print(response.json())


if __name__ == "__main__":
    create_post()
