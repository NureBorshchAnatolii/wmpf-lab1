# wmpf-lab1
## 1 Мета роботи
Розробити веб сайт на мові пайтон використовуючи фреймворк django

## 2 Хід роботи
### Ріень 1
Створіть Django-модель "Категорія" з полями "Назва" та "Опис". Забезпечте можливість призначення статті до конкретної категорії.

```
class Category(models.Model):
    name = models.CharField(max_length=255, verbose_name="Назва")
    description = models.TextField(verbose_name="Опис", blank=True)
```

### Ріень 2
Створіть Django-модель "Коментар" з полями "Автор", "Текст" та "Дата коментування". Забезпечте можливість додавання коментарів до статей.

```
class Comment(models.Model):
    author = models.CharField(max_length=255, verbose_name="Автор")
    text = models.TextField(verbose_name="Текст коментаря")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Дата коментування")

    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name="comments",
        verbose_name="Стаття"
    )
```

### Ріень 3

Додайте пагінацію для списку статей, щоб користувач міг легко переглядати багато статей на одній сторінці.

```
def article_list(request):
    query = request.GET.get('q') 
    articles = Article.objects.all().order_by('-id')

    if query:
        articles = articles.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )

    paginator = Paginator(articles, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'blog/article_list.html', {'page_obj': page_obj, 'query': query})
```

### Ріень 4

Реалізуйте можливість пошуку статей за ключовими словами. Додайте функціонал пошуку до веб-інтерфейсу.

```
def article_list(request):
    query = request.GET.get('q') 
    articles = Article.objects.all().order_by('-id')

    if query:
        articles = articles.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )

    paginator = Paginator(articles, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'blog/article_list.html', {'page_obj': page_obj, 'query': query})
```

## 3 Висновки
У ході виконання було розроблено веб сайт з використанням фреймворку django