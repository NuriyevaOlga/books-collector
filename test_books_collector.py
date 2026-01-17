# test_books_collector.py
import pytest
from books_collector import BooksCollector


@pytest.fixture
def collector():
    return BooksCollector()


class TestBooksCollector:
    """Основной класс для тестов BooksCollector."""

    # ТЕСТ 1: Проверка добавления книг
    def test_add_new_book_adds_book_with_default_rating(self, collector):
        """
        ТЕСТ 1: Проверка добавления книг.

        Что проверяем:
        - Книга добавляется в коллекцию
        - После добавления книга имеет рейтинг 1 (по умолчанию)

        Для новичка:
        Этот тест проверяет базовую функциональность - можно ли добавить книгу.
        """
        # Arrange (Подготовка): задаем имя книги для теста
        book_name = "Гарри Поттер и философский камень"

        # Act (Действие): добавляем книгу в коллектор
        collector.add_new_book(book_name)

        # Assert (Проверка): проверяем, что книга добавлена корректно
        # 1. Книга должна быть в словаре books_rating
        assert book_name in collector.get_books_rating()
        # 2. Рейтинг новой книги должен быть 1 (по умолчанию)
        assert collector.get_book_rating(book_name) == 1

    # ТЕСТ 2: Нельзя добавить одну и ту же книгу дважды
    def test_cannot_add_same_book_twice(self, collector):
        """
        ТЕСТ 2: Нельзя добавить одну и ту же книгу дважды.

        Что проверяем:
        - При первом добавлении книга добавляется
        - При втором добавлении той же книги она НЕ добавляется повторно
        - Рейтинг книги не сбрасывается до 1 при повторном добавлении

        Для новичка:
        Этот тест проверяет защиту от дублирования - важная бизнес-логика.
        """
        # Arrange: создаем книгу для теста
        book_name = "Властелин Колец: Братство Кольца"

        # Act 1: добавляем книгу первый раз и меняем рейтинг
        collector.add_new_book(book_name)
        collector.set_book_rating(book_name, 9)  # Меняем рейтинг с 1 на 9
        original_rating = collector.get_book_rating(book_name)  # Запоминаем рейтинг

        # Act 2: пытаемся добавить ту же книгу второй раз
        collector.add_new_book(book_name)

        # Assert: проверяем, что книга не добавилась повторно
        # 1. Рейтинг должен остаться 9, а не стать 1
        assert collector.get_book_rating(book_name) == 9
        # 2. Количество книг с таким именем должно быть 1 (не 2)
        books = collector.get_books_rating()
        count_of_same_books = sum(1 for name in books if name == book_name)
        assert count_of_same_books == 1

    # ТЕСТ 3: Нельзя выставить рейтинг книге, которой нет в списке
    def test_cannot_set_rating_for_unexisting_book(self, collector):
        """
        ТЕСТ 3: Нельзя выставить рейтинг книге, которой нет в списке.

        Что проверяем:
        - Попытка установить рейтинг несуществующей книге ничего не делает
        - Книга не добавляется автоматически при попытке установить рейтинг

        Для новичка:
        Проверяем граничный случай - что происходит при ошибочных данных.
        """
        # Arrange: имя несуществующей книги
        unexisting_book = "Несуществующая книга"

        # Act: пытаемся установить рейтинг несуществующей книге
        collector.set_book_rating(unexisting_book, 5)

        # Assert: проверяем, что книга не появилась в коллекции
        assert unexisting_book not in collector.get_books_rating()
        # И что получить рейтинг нельзя (вернется None)
        assert collector.get_book_rating(unexisting_book) is None

    # ТЕСТ 4: Нельзя выставить рейтинг меньше 1
    def test_cannot_set_rating_less_than_one(self, collector):
        """
        ТЕСТ 4: Нельзя выставить рейтинг меньше 1.

        Что проверяем:
        - Рейтинг 0 не устанавливается
        - Отрицательный рейтинг не устанавливается

        Для новичка:
        Проверяем нижнюю границу допустимого диапазона рейтинга.
        """
        # Arrange: добавляем книгу для теста
        book_name = "1984"
        collector.add_new_book(book_name)
        original_rating = collector.get_book_rating(book_name)  # Должен быть 1

        # Act: пытаемся установить некорректные рейтинги (меньше 1)
        collector.set_book_rating(book_name, 0)  # Граничное значение
        collector.set_book_rating(book_name, -1)  # Отрицательное значение
        collector.set_book_rating(book_name, -10)  # Сильно отрицательное

        # Assert: рейтинг должен остаться исходным (1)
        assert collector.get_book_rating(book_name) == original_rating == 1

    # ТЕСТ 5: Нельзя выставить рейтинг больше 10
    def test_cannot_set_rating_more_than_ten(self, collector):
        """
        ТЕСТ 5: Нельзя выставить рейтинг больше 10.

        Что проверяем:
        - Рейтинг 11 не устанавливается
        - Рейтинг больше 10 не устанавливается

        Для новичка:
        Проверяем верхнюю границу допустимого диапазона рейтинга.
        """
        # Arrange: добавляем книгу для теста
        book_name = "Мастер и Маргарита"
        collector.add_new_book(book_name)
        collector.set_book_rating(book_name, 8)  # Устанавливаем валидный рейтинг
        original_rating = collector.get_book_rating(book_name)  # Должен быть 8

        # Act: пытаемся установить некорректные рейтинги (больше 10)
        collector.set_book_rating(book_name, 11)  # Граничное значение
        collector.set_book_rating(book_name, 15)  # Значительно больше
        collector.set_book_rating(book_name, 100)  # Очень большое

        # Assert: рейтинг должен остаться исходным (8)
        assert collector.get_book_rating(book_name) == original_rating == 8

    # ТЕСТ 6: У не добавленной книги нет рейтинга
    def test_unadded_book_has_no_rating(self, collector):
        """
        ТЕСТ 6: У не добавленной книги нет рейтинга.

        Что проверяем:
        - Для несуществующей книги get_book_rating возвращает None
        - Книга не появляется в коллекции "сама по себе"

        Для новичка:
        Проверяем поведение метода при запросе несуществующих данных.
        """
        # Arrange: имя книги, которую мы НЕ добавляли
        unadded_book = "Книга, которой нет"

        # Act: пытаемся получить рейтинг недобавленной книги
        rating = collector.get_book_rating(unadded_book)

        # Assert: должен вернуться None
        assert rating is None
        # И книга не должна быть в коллекции
        assert unadded_book not in collector.get_books_rating()

    # ТЕСТ 7: Добавление книги в избранное
    def test_add_book_to_favorites(self, collector):
        """
        ТЕСТ 7: Добавление книги в избранное.

        Что проверяем:
        - Книгу можно добавить в избранное
        - Книга появляется в списке избранных
        - Книга остается в основном списке

        Для новичка:
        Проверяем корректную работу с дополнительными списками (избранное).
        """
        # Arrange: добавляем книгу в основную коллекцию
        book_name = "Преступление и наказание"
        collector.add_new_book(book_name)

        # Act: добавляем книгу в избранное
        collector.add_book_in_favorites(book_name)

        # Assert: проверяем, что книга в избранном
        # 1. Книга должна быть в списке избранных
        assert book_name in collector.get_list_of_favorites_books()
        # 2. Книга должна остаться в основной коллекции
        assert book_name in collector.get_books_rating()
        # 3. Список избранных должен содержать ровно 1 элемент
        assert len(collector.get_list_of_favorites_books()) == 1

    # ТЕСТ 8: Нельзя добавить книгу в избранное, если ее нет в словаре books_rating
    def test_cannot_add_unexisting_book_to_favorites(self, collector):
        """
        ТЕСТ 8: Нельзя добавить книгу в избранное, если ее нет в словаре books_rating.

        Что проверяем:
        - Нельзя добавить в избранное несуществующую книгу
        - Список избранных остается пустым

        Для новичка:
        Проверяем защиту от добавления "призрачных" книг в избранное.
        """
        # Arrange: имя несуществующей книги
        unexisting_book = "Книга-призрак"

        # Act: пытаемся добавить несуществующую книгу в избранное
        collector.add_book_in_favorites(unexisting_book)

        # Assert: список избранных должен быть пустым
        favorites = collector.get_list_of_favorites_books()
        assert len(favorites) == 0

        # Дополнительная проверка: после этого можно добавить реальную книгу
        real_book = "Реальная книга"
        collector.add_new_book(real_book)
        collector.add_book_in_favorites(real_book)
        assert real_book in collector.get_list_of_favorites_books()

    # ТЕСТ 9: Проверка удаления книги из избранного
    def test_delete_book_from_favorites(self, collector):
        """
        ТЕСТ 9: Проверка удаления книги из избранного.

        Что проверяем:
        - Книгу можно удалить из избранного
        - При удалении книга остается в основной коллекции
        - Удаление несуществующей книги из избранного не вызывает ошибок

        Для новичка:
        Проверяем корректное удаление элементов из списка.
        """
        # Arrange: добавляем книгу и помечаем как избранную
        book_name = "Война и мир"
        collector.add_new_book(book_name)
        collector.add_book_in_favorites(book_name)

        # Проверяем, что книга в избранном
        assert book_name in collector.get_list_of_favorites_books()

        # Act: удаляем книгу из избранного
        collector.delete_book_from_favorites(book_name)

        # Assert: книга должна исчезнуть из избранного
        assert book_name not in collector.get_list_of_favorites_books()
        # Но остаться в основной коллекции
        assert book_name in collector.get_books_rating()
        assert collector.get_book_rating(book_name) == 1

        # Дополнительно: удаление несуществующей книги не должно вызывать ошибку
        collector.delete_book_from_favorites("Несуществующая книга")
        # Если мы дошли сюда - ошибки нет, тест пройден

    # ДОПОЛНИТЕЛЬНЫЙ ТЕСТ: Проверка граничных значений рейтинга
    def test_set_rating_boundary_values(self, collector):
        """
        Дополнительный тест: проверка граничных значений рейтинга.

        Что проверяем:
        - Можно установить рейтинг 1 (минимальный)
        - Можно установить рейтинг 10 (максимальный)
        - Граничные значения работают корректно

        Для новичка:
        Всегда проверяйте граничные значения - они часто источник ошибок.
        """
        # Arrange: добавляем книги
        book1 = "Книга с рейтингом 1"
        book2 = "Книга с рейтингом 10"
        collector.add_new_book(book1)
        collector.add_new_book(book2)

        # Act: устанавливаем граничные значения
        collector.set_book_rating(book1, 1)  # Минимальный
        collector.set_book_rating(book2, 10)  # Максимальный

        # Assert: проверяем, что значения установились
        assert collector.get_book_rating(book1) == 1
        assert collector.get_book_rating(book2) == 10

    # ДОПОЛНИТЕЛЬНЫЙ ТЕСТ: Проверка метода get_books_with_specific_rating
    def test_get_books_with_specific_rating(self, collector):
        """
        Дополнительный тест: получение книг с определенным рейтингом.

        Что проверяем:
        - Метод возвращает правильные книги
        - Для несуществующего рейтинга возвращается пустой список
        - Некорректный рейтинг (вне 1-10) возвращает пустой список

        Для новичка:
        Проверяем метод, который фильтрует данные по условию.
        """
        # Arrange: добавляем книги с разными рейтингами
        books_data = [
            ("Книга 5 звезд", 5),
            ("Книга 8 звезд", 8),
            ("Еще книга 5 звезд", 5),
            ("Книга 3 звезды", 3)
        ]

        for name, rating in books_data:
            collector.add_new_book(name)
            collector.set_book_rating(name, rating)

        # Act & Assert: проверяем фильтрацию
        # 1. Книги с рейтингом 5
        books_with_rating_5 = collector.get_books_with_specific_rating(5)
        assert len(books_with_rating_5) == 2
        assert "Книга 5 звезд" in books_with_rating_5
        assert "Еще книга 5 звезд" in books_with_rating_5

        # 2. Книги с рейтингом 8
        books_with_rating_8 = collector.get_books_with_specific_rating(8)
        assert len(books_with_rating_8) == 1
        assert "Книга 8 звезд" in books_with_rating_8

        # 3. Книги с рейтингом 10 (таких нет)
        books_with_rating_10 = collector.get_books_with_specific_rating(10)
        assert len(books_with_rating_10) == 0

        # 4. Некорректный рейтинг (0)
        books_with_rating_0 = collector.get_books_with_specific_rating(0)
        assert len(books_with_rating_0) == 0

        # 5. Некорректный рейтинг (11)
        books_with_rating_11 = collector.get_books_with_specific_rating(11)
        assert len(books_with_rating_11) == 0