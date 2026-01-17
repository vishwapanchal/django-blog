from django.shortcuts import render

posts = [
    {
        'author':'Vishwa',
        'title':"blog post 1",
        'content':'LOL Post',
        'date_posted':'21-09-25'
    },
     {
        'author':'Harsh',
        'title':"blog post 2",
        'content':'LOL Post 2',
        'date_posted':'21-09-26'
    }
]
def home(request):
    context = {
        'posts': posts
    }
    return render(request,"blog/home.html",context)

def about(request):
    return render(request,"blog/about.html",{'title':'About Me'})
