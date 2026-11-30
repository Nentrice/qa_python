# qa_python

## Реализованные тесты (`tests.py`)

* `test_add_new_book_add_two_books` — проверка успешного добавления двух новых книг в словарь.
* `test_add_new_book_with_invalid_name_not_added` — параметризованная проверка отклонения книг с пустым названием или длиной более 40 символов.
* `test_set_book_genre_with_genre` — проверка установки существующего жанра для добавленной книги.
* `test_get_book_genre_new_book_without_genre` — проверка, что у новой добавленной книги жанр по умолчанию пустой.
* `test_get_books_with_specific_genre_valid_genre` — проверка получения списка книг по заданному жанру.
* `test_get_books_genre_returns_dict` — проверка получения актуального словаря со всеми добавленными книгами и их жанрами.
* `test_get_books_for_children_without_age_rating_book_returned` — параметризованная проверка попадания книг без возрастного рейтинга в детский список.
* `test_get_books_for_children_with_age_rating_book_not_returned` — параметризованная проверка исключения книг с возрастным рейтингом из детского списка.
* `test_add_book_in_favorites` — проверка добавления книги в избранное и получения списка избранных книг (`get_list_of_favorites_books`).
* `test_delete_book_from_favorites` — проверка удаления книги из списка избранного.
* `test_get_list_of_favorites_books_returns_list` — проверка получения актуального списка избранных книг.