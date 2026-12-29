import requests


def get_posts_by_user_id(user_id: int) -> list[dict]:
    url = "https://jsonplaceholder.typicode.com/posts"
    params = {"userId": user_id}
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    if response.status_code == 204 or not response.content:
        return []
    content = response.json()
    if not isinstance(content, list):
        raise TypeError("Expected a list of posts")
    print(f"文章总数: {len(content)}")
    for post in content:
        print(post["id"], post["title"])
    return content


def filter_posts_by_keyword(posts, keyword):
    keyword = keyword.lower()
    for post in posts:
        if keyword in post["title"].lower():
            yield post


def create_post(
    user_id: int,
    title: str,
    body: str,
) -> dict:
    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {
        "userId": user_id,
        "title": title,
        "body": body,
    }
    response = requests.post(url, json=payload, timeout=10)
    response.raise_for_status()
    if response.status_code == 204 or not response.content:
        return {}
    content = response.json()
    if not isinstance(content, dict) or "id" not in content:
        raise ValueError("返回的文章数据格式错误")
    print(f"创建文章成功，文章ID: {content['id']}")
    return content


def update_post_title(
    post_id: int,
    title: str,
) -> dict:
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    payload = {
        "title": title,
    }
    response = requests.patch(url, json=payload, timeout=10)
    response.raise_for_status()
    if response.status_code == 204 or not response.content:
        return {}
    content = response.json()
    if not isinstance(content, dict) or "id" not in content:
        raise ValueError("返回的文章数据格式错误")
    print(f"更新文章成功，文章ID: {content['id']}")
    return content


def delete_post(post_id: int) -> bool:
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = requests.delete(url, timeout=10)
    response.raise_for_status()
    if response.status_code in (200, 204):
        print(f"删除文章成功，文章ID: {post_id}")
        return True

    if response.status_code == 202:
        print("删除请求已受理，等待处理")
        return False
    print(f"删除文章失败，文章ID: {post_id}")
    return False


def main():
    try:
        posts = get_posts_by_user_id(1)

        result = filter_posts_by_keyword(posts, "qui")

        for post in result:
            print(post["title"])

    except requests.Timeout:
        print("请求超时，请稍后重试")

    except requests.ConnectionError:
        print("网络连接失败")

    except requests.HTTPError as e:
        print(f"HTTP 请求失败：{e}")

    except requests.exceptions.JSONDecodeError:
        print("响应内容不是合法 JSON")

    except requests.RequestException as e:
        print(f"请求异常：{e}")

    except ValueError as e:
        print(f"数据格式错误：{e}")


if __name__ == "__main__":
    main()
