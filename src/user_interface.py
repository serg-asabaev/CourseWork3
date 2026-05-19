from datetime import datetime

from src.db_manager import DBManager


def get_greeting():
    """ Получение приветствия по времени суток """
    time = datetime.now().time()

    if 5 <= time.hour < 10:
        greeting = "Доброе утро!"
    elif 10 <= time.hour < 17:
        greeting = "Добрый день!"
    elif 17 <= time.hour < 22:
        greeting = "Добрый вечер!"
    else:
        greeting = "Доброй ночи!"

    return greeting


def print_vacancies(vacancies):
    """Вывод вакансий для пользователя"""

    print("Вакансии по вашему запросу: ")

    for vacancy in vacancies:
        company = vacancy["employer"]
        profession = vacancy["profession"]
        salary = vacancy["salary"]
        print(f"Вакансия: {profession}, компания: {company}, з/п: {salary}")


def user_interface(db_manager: DBManager):
    """Функция взаимодействия с пользователем"""

    print(get_greeting())

    while True:
        user_answer = int(
            input(
                "Введите номер пункта меню, чтобы получить нужную информацию.\n"
                "1. Список компаний с количеством вакансий по каждой\n"
                "2. Список всех вакансий.\n"
                "3. Средняя з/п по всем вакансиям.\n"
                "4. Вакансии с з/п выше средней.\n"
                "5. Поиск вакансий по ключевому слову.\n"
                "0. Выход\n\nНомер пункта:"
            )
        )

        if user_answer == 0:
            break
        elif user_answer == 1:
            companies_and_vacancies_count = (
                db_manager.get_companies_and_vacancies_count()
            )

            for company in companies_and_vacancies_count:
                company_name = company["employer"]
                vacancies_count = company["vacancy_count"]
                print(f"{company_name} - {vacancies_count} вакансий")

            print("\n")
        elif user_answer == 2:
            all_vacancies = db_manager.get_all_vacancies()
            print_vacancies(all_vacancies)
        elif user_answer == 3:
            avg_salary = db_manager.get_avg_salary()
            print(f"Средняя зарплата по всем вакансиям: {avg_salary} рублей\n")
        elif user_answer == 4:
            higher_salary_vacancies = db_manager.get_vacancies_with_higher_salary()
            print_vacancies(higher_salary_vacancies)
        elif user_answer == 5:
            keyword = input("Введите ключевое слово для поиска: ")
            vacancies_with_keyword = db_manager.get_vacancies_with_keyword(keyword)
            print_vacancies(vacancies_with_keyword)
        else:
            print("Неверно введен номер пункта, попробуйте снова!\n")

        exit_answer = input("Хотите остаться?(да/нет): ")

        if exit_answer.lower() == "нет":
            break

    print("До свидания!")
