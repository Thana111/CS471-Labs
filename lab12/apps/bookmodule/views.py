from django.http import HttpResponse
from django.shortcuts import render
from django.db.models import Q, Count, Sum, Avg, Max, Min
from .models import Book, Publisher, Author


def index(request):
    return render(request, "bookmodule/index.html")


def index2(request, val1=0):
    return HttpResponse("value1 = " + str(val1))


def list_books(request):
    return render(request, "bookmodule/list_books.html")


def viewbook(request, bookId):
    book1 = {'id': 123, 'title': 'Continuous Delivery', 'author': 'J. Humble and D. Farley'}
    book2 = {'id': 456, 'title': 'Secrets of Reverse Engineering', 'author': 'E. Eilam'}
    targetBook = None
    if book1['id'] == bookId: targetBook = book1
    if book2['id'] == bookId: targetBook = book2
    context = {'book': targetBook}
    return render(request, 'bookmodule/show.html', context)


def aboutus(request):
    return render(request, "bookmodule/aboutus.html")


def links_page(request):
    return render(request, "bookmodule/links.html")


def formatting_page(request):
    return render(request, "bookmodule/formatting.html")


def listing_page(request):
    return render(request, "bookmodule/listing.html")


def tables_page(request):
    return render(request, "bookmodule/tables.html")


def search(request):
    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')

        books = __getBooksList()
        newBooks = []
        for item in books:
            contained = False
            if isTitle and string in item['title'].lower(): contained = True
            if not contained and isAuthor and string in item['author'].lower():contained = True
            if contained: newBooks.append(item)

        return render(request, 'bookmodule/bookList.html', {'books':newBooks})

    return render(request, 'bookmodule/search.html')


def __getBooksList():
    book1 = {'id':12344321, 'title':'Continuous Delivery', 'author':'J.Humble and D. Farley'}
    book2 = {'id':56788765,'title':'Reversing: Secrets of Reverse Engineering', 'author':'E. Eilam'}
    book3 = {'id':43211234, 'title':'The Hundred-Page Machine Learning Book', 'author':'Andriy Burkov'}
    return [book1, book2, book3]


# ---------- Lab 9 ----------
# Note: Lab 9 replaces the old Book model (title/author/price/edition) with a
# new schema that adds Publisher, Author (M2M) and new Book fields
# (quantity, pubdate, rating, publisher FK, authors M2M). Because the old
# "author" (text) and "edition" fields no longer exist on Book, the old
# simple/complex/my/cheap queries (Lab 7) and the Q-operator/aggregate
# queries (Lab 8) that depended on them cannot run against this new schema,
# so they have been removed from this lab9 folder only. That work is untouched
# in the lab7/ and lab8/ folders.

def lab9_task1(request):
    # Task 1: list books with their percentage availability (quantity / total quantity * 100)
    # computed as a transient (not stored) field on each book object.
    total_qty = Book.objects.aggregate(total=Sum('quantity'))['total'] or 0
    mybooks = Book.objects.all()
    for b in mybooks:
        b.percentage = round((b.quantity / total_qty) * 100, 2) if total_qty else 0
    return render(request, 'bookmodule/lab9_task1.html', {'books': mybooks})


def lab9_task2(request):
    # Task 2: list all publishers annotated with their total book stock (sum of quantity)
    publishers = Publisher.objects.annotate(total_stock=Sum('book__quantity'))
    return render(request, 'bookmodule/lab9_task2.html', {'publishers': publishers})


def lab9_task3(request):
    # Task 3 (opposite of Task 2): oldest book managed by each publisher
    publishers = Publisher.objects.annotate(oldest_book_date=Min('book__pubdate'))
    return render(request, 'bookmodule/lab9_task3.html', {'publishers': publishers})


def lab9_task4(request):
    # Task 4: average, min, and max price of books for each publisher
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price'),
    )
    return render(request, 'bookmodule/lab9_task4.html', {'publishers': publishers})


def lab9_task5(request):
    # Task 5: publishers with a count of highly-rated books (rating >= 4), with name and quantity
    publishers = Publisher.objects.annotate(
        high_rated_count=Count('book', filter=Q(book__rating__gte=4)),
        high_rated_quantity=Sum('book__quantity', filter=Q(book__rating__gte=4)),
    )
    return render(request, 'bookmodule/lab9_task5.html', {'publishers': publishers})


def lab9_task6(request):
    # Task 6: count of books per publisher, filtered to price > 50 AND 1 <= quantity < 5
    publishers = Publisher.objects.annotate(
        filtered_count=Count(
            'book',
            filter=Q(book__price__gt=50) & Q(book__quantity__lt=5) & Q(book__quantity__gte=1)
        )
    )
    return render(request, 'bookmodule/lab9_task6.html', {'publishers': publishers})
