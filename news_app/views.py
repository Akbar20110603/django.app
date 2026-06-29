from django.shortcuts import render, get_object_or_404
from .models import News, Category

def index(request):
    news_list = News.objects.all()
    categs = Category.objects.all()
    pb = News.objects.filter(status='Pb')
    biznes_news = News.objects.filter(category__name__iexact='biznes')
    talim_news = News.objects.filter(category__name__iexact="ta'lim")
    tecnology = News.objects.filter(category__name__iexact='texnologiya') 
    games = News.objects.filter(category__name='Games')
    context = {
        "news": news_list,
        "categrs": categs,
        "published": pb,
        "biznes": biznes_news,
        "talim": talim_news,
        "texnologiya": tecnology,
        "games": games
    }
    return render(request, 'html/index.html', context=context)




def contact(request):
    return render(request, "pages/contact.html")



def spa(request, id):
    new_obj = get_object_or_404(News, id=id)
    context = {
        'new_obj':new_obj
    }
    return render(request, "pages/single_page.html", context=context)



def base(request):
    all_categorys = Category.objects.all()
    context = {
        'all_categorys':all_categorys
    }
    return render(request, 'base.html', context=context)

def haqida(request):
    return render(request, 'pages/about.html')



# news_app/views.py ichida:
from django.shortcuts import render, get_object_or_404
from .models import Category, News 

def category_news(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    
    news_list = News.objects.filter(category=category) 
    
    categrs = Category.objects.all()
    news = News.objects.all().order_by('-id')[:5]

    context = {
        'category': category,
        'news_list': news_list,
        'categrs': categrs,
        'news': news,
    }
    return render(request, 'pages/category.html', context)


def news_detail(request, id):
    news = get_object_or_404(News, id=id)
    context = {
        'news': news
    }
    return render(request, 'pages/news_detail.html', context)