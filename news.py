import json
import requests



def news():
    url='https://newsapi.org/v2/top-headlines?country=us&category=business&apiKey=f8c2d3e7b6a84155b335b340e01cfdb8'
    req=requests.get(url)
    news=json.loads(req.text)

    formatted_news=[]
    for i, article in enumerate(news["articles"][:10],start=1):
        formatted_article=f"{i}.{article['title']}\n{article['description']}"
        formatted_news.append(formatted_article)
        return formatted_news
    


# print(news())