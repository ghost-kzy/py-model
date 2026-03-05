import requests
if __name__ == "__main__":
    with requests.get("https://www.baidu.com") as response:
        print(response.text)
