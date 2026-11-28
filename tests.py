import pytest
from main import BooksCollector

@pytest.fixture(scope='function')
def collector():
    return BooksCollector()

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()
    @pytest.mark.parametrize('name', ['', 'q' * 41])
    def test_add_new_book_with_invalid_name_not_added(self, collector, name):
        collector.add_new_book(name)
        assert len(collector.get_books_genre()) == 0

    def test_set_book_genre_with_genre(self, collector):
        collector.add_new_book('Вторжение пришельцев')
        collector.set_book_genre('Вторжение пришельцев', 'Фантастика')
        assert collector.get_book_genre('Вторжение пришельцев') == 'Фантастика'

    def test_get_book_genre_new_book_without_genre(self, collector):
        collector.add_new_book('Вторжение пришельцев')
        assert collector.get_book_genre('Вторжение пришельцев') == ''

    def test_get_books_with_specific_genre_valid_genre(self, collector):
        collector.add_new_book('Вторжение пришельцев')
        collector.set_book_genre('Вторжение пришельцев', 'Фантастика')
        collector.add_new_book('1+1')
        collector.set_book_genre('1+1', 'Комедии')
        assert collector.get_books_with_specific_genre('Комедии') == ['1+1']

    def test_get_books_genre_returns_dict(self, collector):
        collector.add_new_book('Вторжение пришельцев')
        collector.set_book_genre('Вторжение пришельцев', 'Фантастика')
        assert collector.get_books_genre() == {'Вторжение пришельцев': 'Фантастика'}

    @pytest.mark.parametrize('book, genre', [
        ['Ну погоди!', 'Мультфильмы'],
        ['Вторжение пришельцев', 'Фантастика'],
        ['1+1', 'Комедии']
    ])
    def test_get_books_for_children_without_age_rating_book_returned(self, collector, book, genre):
        collector.add_new_book(book)
        collector.set_book_genre(book, genre)
        assert collector.get_books_for_children() == [book]

    @pytest.mark.parametrize('book, genre', [
        ['Ходячие мертвецы', 'Ужасы'],
        ['Достать ножи', 'Детективы'],
    ])
    def test_get_books_for_children_with_age_rating_book_not_returned(self, collector, book, genre):
        collector.add_new_book(book)
        collector.set_book_genre(book, genre)
        assert collector.get_books_for_children() == []

    def test_add_book_in_favorites(self, collector):
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_book_in_favorites('Гордость и предубеждение и зомби')
        assert collector.get_list_of_favorites_books() == ['Гордость и предубеждение и зомби']

    def test_delete_book_from_favorites(self, collector):
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_book_in_favorites('Гордость и предубеждение и зомби')
        collector.delete_book_from_favorites('Гордость и предубеждение и зомби')
        assert len(collector.get_list_of_favorites_books()) == 0

    def test_get_list_of_favorites_books_returns_list(self, collector):
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_book_in_favorites('Гордость и предубеждение и зомби')
        assert collector.get_list_of_favorites_books() == ['Гордость и предубеждение и зомби']
