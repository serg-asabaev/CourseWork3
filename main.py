from src.json_reader import JSONReader, FileReader
from src.data_parser import get_employers
from src.db_manager import DBManager
from src.user_interface import user_interface

json_reader1 = JSONReader()
db_manager = DBManager()
file_reader = FileReader()

if __name__ == '__main__':

    # Создание базы данных и её таблиц
    # db_manager.create_database()
    # db_manager.create_db_tables()

    # Чтение данных из файла(hh.ru выдает ошибку 403)
    # vacancies = json_reader1.read_file()
    # employers = get_employers(vacancies)

    # Начальное заполнение таблиц
    # db_manager.insert_employers(employers)
    # db_manager.insert_vacancies(vacancies)

    user_interface(db_manager)

