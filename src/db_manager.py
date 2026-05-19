import os

import psycopg2
from dotenv import load_dotenv
from psycopg2 import sql
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

from src.json_reader import FileReader


class DBManager:
    """ Класс для управления базой данных """
    __host = ""
    __database = ""
    __user = ""
    __password = ""

    def __init__(self):
        load_dotenv()
        self.__host = os.getenv("DB_HOST")
        self.__database = os.getenv("DB_NAME")
        self.__user = os.getenv("DB_USER")
        self.__password = os.getenv("DB_PASSWORD")

    def _get_server_connection(self):
        """Подключение к серверу (без базы)"""
        return psycopg2.connect(
            host=self.__host, user=self.__user, password=self.__password
        )

    def create_database(self) -> bool:
        """Создать базу данных"""

        db_name = self.__database

        try:
            conn = self._get_server_connection()
            conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
            cursor = conn.cursor()

            # Проверка существования
            cursor.execute("SELECT 1 FROM pg_database WHERE datname = %s", (db_name,))
            exists = cursor.fetchone()

            if not exists:
                query = sql.SQL("CREATE DATABASE {}").format(sql.Identifier(db_name))
                cursor.execute(query)
                print(f"✅ База '{db_name}' создана")
                return True
            else:
                print(f"⚠️ База '{db_name}' уже существует")
                return False

        except Exception as e:
            print(f"❌ Ошибка создания: {e}")
            return False
        finally:
            if "cursor" in locals():
                cursor.close()
            if "conn" in locals():
                conn.close()

    def create_db_tables(self):
        """ Создание таблиц в базе данных по скрипту из файла """
        file_reader1 = FileReader()
        tables_create_script = file_reader1.get_db_script()

        conn = psycopg2.connect(
            host=self.__host,
            database=self.__database,
            user=self.__user,
            password=self.__password,
        )

        cur = conn.cursor()

        cur.execute(tables_create_script)

        conn.commit()

        cur.close()
        conn.close()

    def insert_employers(self, employers: list[dict]):
        """ Начальное заполнение таблицы работодателей(employers) """
        conn = psycopg2.connect(
            host=self.__host,
            database=self.__database,
            user=self.__user,
            password=self.__password,
        )

        cur = conn.cursor()

        for employer in employers:
            employer_id = employer["id"]
            employer_name = employer["name"]
            employer_alternate_url = employer["alternate_url"]

            if employer["trusted"] == "true":
                employer_trusted = 1
            else:
                employer_trusted = 0

            cur.execute(
                f"INSERT INTO employers(employer_id, name, alternate_url, employer_trusted) VALUES (%s, %s, %s, %s)",
                (employer_id, employer_name, employer_alternate_url, employer_trusted),
            )

        conn.commit()

        cur.close()
        conn.close()

    def insert_vacancies(self, vacancies: list[dict]):
        """ Начальное заполнение таблицы с вакансий(vacancy)"""
        conn = psycopg2.connect(
            host=self.__host,
            database=self.__database,
            user=self.__user,
            password=self.__password,
        )
        cur = conn.cursor()

        for vacancy in vacancies:
            vacancy_id = vacancy["id"]
            vacancy_name = vacancy["name"]
            vacancy_alternate_url = vacancy["alternate_url"]
            vacancy_salary_from = vacancy["salary"]["from"]
            vacancy_salary_to = vacancy["salary"]["to"]
            vacancy_salary_currency = vacancy["salary"]["currency"]
            vacancy_employer_id = vacancy["employer"]["id"]

            cur.execute(
                f"INSERT INTO vacancy(vacancy_id, employer_id, name, alternate_url, salary_from, salary_to, "
                f"salary_currency)"
                f" VALUES (%s, %s, %s, %s, %s, %s, %s)",
                (
                    vacancy_id,
                    vacancy_employer_id,
                    vacancy_name,
                    vacancy_alternate_url,
                    vacancy_salary_from,
                    vacancy_salary_to,
                    vacancy_salary_currency,
                ),
            )

        conn.commit()

        cur.close()
        conn.close()

    def get_companies_and_vacancies_count(self) -> list[dict]:
        """Получение списка компаний с количеством вакансий у каждой"""

        conn = psycopg2.connect(
            host=self.__host,
            database=self.__database,
            user=self.__user,
            password=self.__password,
        )

        cur = conn.cursor()

        cur.execute(
            "SELECT employers.name AS employer_name, count(*) AS vacancies_count FROM employers "
            "JOIN vacancy USING(employer_id)"
            "GROUP BY employers.name"
        )

        result = []
        for employer in cur.fetchall():
            employer_list = list(employer)
            employer_dict = {
                "employer": employer_list[0],
                "vacancy_count": employer_list[1],
            }

            result.append(employer_dict)
        conn.commit()

        cur.close()
        conn.close()

        return result

    def get_all_vacancies(self) -> list[dict]:
        """ Получение списка всех вакансий """
        conn = psycopg2.connect(
            host=self.__host,
            database=self.__database,
            user=self.__user,
            password=self.__password,
        )

        cur = conn.cursor()

        cur.execute(
            f"SELECT employers.name, vacancy.name, cast(vacancy.salary_from as varchar) || ' - '"
            f" || cast(vacancy.salary_to as varchar) || ' ' || vacancy.salary_currency "
            f"FROM vacancy JOIN employers USING(employer_id)"
        )
        conn.commit()

        result = []
        for vacancy in cur.fetchall():
            vacancy_list = list(vacancy)
            vacancy_dict = {
                "employer": vacancy_list[0],
                "profession": vacancy_list[1],
                "salary": vacancy_list[2],
            }

            result.append(vacancy_dict)

        cur.close()
        conn.close()

        return result

    def get_avg_salary(self) -> float:
        """ Получение средней зарплатты по всем вакансиям """
        conn = psycopg2.connect(
            host=self.__host,
            database=self.__database,
            user=self.__user,
            password=self.__password,
        )

        cur = conn.cursor()

        cur.execute(
            f"select avg(salary_from) + avg(salary_to) / 2 as avg_salary from vacancy"
        )

        result = float(cur.fetchone()[0])
        conn.commit()

        cur.close()
        conn.close()

        return result

    def get_vacancies_with_higher_salary(self):
        """ Получение вакансий с зарплатой выше средней """

        avg_salary = self.get_avg_salary()

        conn = psycopg2.connect(
            host=self.__host,
            database=self.__database,
            user=self.__user,
            password=self.__password,
        )

        cur = conn.cursor()

        cur.execute(
            f"SELECT employers.name, vacancy.name, cast(vacancy.salary_from as varchar) || ' - ' "
            f"|| cast(vacancy.salary_to as varchar) || ' ' || vacancy.salary_currency "
            f"FROM vacancy JOIN employers USING(employer_id) where salary_from + salary_to / 2 > {avg_salary}"
        )

        higher_salary_vacancies = []

        for vacancy in cur.fetchall():
            vacancy_list = list(vacancy)
            vacancy_dict = {
                "employer": vacancy_list[0],
                "profession": vacancy_list[1],
                "salary": vacancy_list[2],
            }
            higher_salary_vacancies.append(vacancy_dict)

        conn.commit()

        cur.close()
        conn.close()

        return higher_salary_vacancies

    def get_vacancies_with_keyword(self, keyword: str) -> list[dict]:
        """ Получение вакансий по ключевому слову """
        conn = psycopg2.connect(
            host=self.__host,
            database=self.__database,
            user=self.__user,
            password=self.__password,
        )
        cur = conn.cursor()

        cur.execute(
            f"select employers.name, vacancy.name, cast(vacancy.salary_from as varchar) || ' - ' "
            f"|| cast(vacancy.salary_to as varchar) || ' ' || vacancy.salary_currency "
            f"from vacancy "
            f"join employers USING(employer_id) "
            f"where vacancy.name like '%{keyword}%'"
        )

        result = []

        for vacancy in cur.fetchall():
            vacancy_list = list(vacancy)
            vacancy_dict = {
                "employer": vacancy_list[0],
                "profession": vacancy_list[1],
                "salary": vacancy_list[2],
            }
            result.append(vacancy_dict)
        conn.commit()

        cur.close()
        conn.close()

        return result
