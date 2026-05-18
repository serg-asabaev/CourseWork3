from src.json_reader import JSONReader
from src.data_parser import get_employers
from src.db_manager import DBManager

json_reader1 = JSONReader()
db_manager = DBManager()




if __name__ == '__main__':

    # Чтение данных из файла(hh.ru выдает ошибку 403)
    vacancies = json_reader1.read_file()
    employers = get_employers(vacancies)

    # Начальное заполнение таблиц
    # db_manager.insert_employers(employers)
    # db_manager.insert_vacancies(vacancies)

    companies_and_vacancies_count = db_manager.get_companies_and_vacancies_count()

    print(companies_and_vacancies_count)

    all_vacancies = db_manager.get_all_vacancies()
    print(all_vacancies)

