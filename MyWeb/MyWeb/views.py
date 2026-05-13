import operator
from . import counter

from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request, "index.html")

def downloads(request):
    return HttpResponse("<h1>There are not any download files!</h1>")

def dictionary(request):
    return render(request, 'index.html', {'key1': 'I am coming from python code.'})

def result(request):
    # age =  request.GET['userage']
    # name = request.GET['username']
    # message = f"Hello {name}, you are {age} years old"
    article = request.GET['article']
    sorted_dict, word_count =  counter.count(article)
    # words = article.split()
    # word_count = len(words)
    # dict_words = {}
    # for word in words:
    #     if word in dict_words:
    #         dict_words[word] += 1
    #     else:
    #         dict_words[word] = 1
    # #return render(request, 'result.html', {'name': name, 'age': age, 'message': message, 'article': article, 'word_count': word_count})
    # sorted_dict = sorted(dict_words.items(), key=operator.itemgetter(1), reverse=True)
    # return render(request,'result.html', {'article': article, 'word_count': word_count, 'dict_words': sorted_dict})
    return render(request, 'result.html',{ 'article': article, 'word_count': word_count, 'sorted_dict': sorted_dict})