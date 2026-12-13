from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="books.index"),
    path('index2/<int:val1>/', views.index2, name="books.index2"),
    path('list_books/', views.list_books, name="books.list_books"),
    path('aboutus/', views.aboutus, name="books.aboutus"),
    path('html5/links', views.links_page, name="books.links"),
    path('html5/text/formatting', views.formatting_page, name="books.formatting"),
    path('html5/listing', views.listing_page, name="books.listing"),
    path('html5/tables', views.tables_page, name="books.tables"),
    path('<int:bookId>/', views.viewbook, name="books.view_one_book"),
    path('search', views.search),
    path('simple/query', views.simple_query, name="books.simple_query"),
    path('complex/query', views.complex_query, name="books.complex_query"),
    path('my/query', views.my_new_query, name="books.my_query"),
    path('cheap/query', views.cheap_books, name="books.cheap_query"),

    # Lab 10 Part 1 - CRUD without Django forms
    path('lab9_part1/listbooks', views.lab9_part1_listbooks, name="books.lab9_part1_listbooks"),
    path('lab9_part1/addbook', views.lab9_part1_addbook, name="books.lab9_part1_addbook"),
    path('lab9_part1/editbook/<int:id>', views.lab9_part1_editbook, name="books.lab9_part1_editbook"),
    path('lab9_part1/deletebook/<int:id>', views.lab9_part1_deletebook, name="books.lab9_part1_deletebook"),

    # Lab 10 Part 2 - CRUD with Django forms
    path('lab9_part2/listbooks', views.lab9_part2_listbooks, name="books.lab9_part2_listbooks"),
    path('lab9_part2/addbook', views.lab9_part2_addbook, name="books.lab9_part2_addbook"),
    path('lab9_part2/editbook/<int:id>', views.lab9_part2_editbook, name="books.lab9_part2_editbook"),
    path('lab9_part2/deletebook/<int:id>', views.lab9_part2_deletebook, name="books.lab9_part2_deletebook"),
]
