from src.json_reader import JSONReader, FileReader
from src.data_parser import get_employers
from src.db_manager import DBManager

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

    companies_and_vacancies_count = db_manager.get_companies_and_vacancies_count()
    print(companies_and_vacancies_count)

    all_vacancies = db_manager.get_all_vacancies()
    print(all_vacancies)

    avg_salary = db_manager.get_avg_salary()
    print(avg_salary)

    higher_salary_vacancies = db_manager.get_vacancies_with_higher_salary()
    print(higher_salary_vacancies)

    vacancies_with_keyword = db_manager.get_vacancies_with_keyword('инженер')
    print(vacancies_with_keyword)