import requests


def test_get_todo():
    url = "https://jsonplaceholder.typicode.com/todos/1"
    resp = requests.get(url, timeout=10)

    print("状态码:", resp.status_code)
    print("返回内容:", resp.json())

    assert resp.status_code == 200
    assert resp.json()["id"] == 1