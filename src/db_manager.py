import psycopg2


class DBManager:

    __host = 'localhost'
    __database = 'work_search'
    __user = 'postgres'
    __password = 'admin'


    def insert_employers(self, employers):
        conn = psycopg2.connect(
            host = self.__host,
            database = self.__database,
            user = self.__user,
            password = self.__password
        )

        cur = conn.cursor()

        for employer in employers:
            employer_id = employer['id']
            employer_name = employer['name']
            employer_alternate_url  = employer['alternate_url']

            if employer['trusted'] == 'true':
                employer_trusted = 1
            else:
                employer_trusted = 0

            cur.execute(f"INSERT INTO employers(employer_id, name, alternate_url, employer_trusted) VALUES (%s, %s, %s, %s)",
                        (employer_id, employer_name, employer_alternate_url, employer_trusted))

        conn.commit()


        cur.close()
        conn.close()

    def insert_vacancies(self, vacancies: list[dict]):

        conn = psycopg2.connect(
            host=self.__host,
            database=self.__database,
            user=self.__user,
            password=self.__password
        )
        cur = conn.cursor()


        for vacancy in vacancies:
            vacancy_id = vacancy['id']
            vacancy_name = vacancy['name']
            vacancy_alternate_url = vacancy['alternate_url']
            vacancy_salary_from = vacancy['salary']['from']
            vacancy_salary_to = vacancy['salary']['to']
            vacancy_salary_currency = vacancy['salary']['currency']
            vacancy_employer_id = vacancy['employer']['id']

            print(f'id:{vacancy_id}, name:{vacancy_name}, url:{vacancy_alternate_url}, salary_from:{vacancy_salary_from},'
                  f'salary_to:{vacancy_salary_to}, currency:{vacancy_salary_currency}, employer_id:{vacancy_employer_id}')

            cur.execute(f"INSERT INTO vacancy(vacancy_id, employer_id, name, alternate_url, salary_from, salary_to, salary_currency) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                        (vacancy_id, vacancy_employer_id, vacancy_name, vacancy_alternate_url, vacancy_salary_from, vacancy_salary_to, vacancy_salary_currency)
            )

        conn.commit()

        cur.close()
        conn.close()


    def get_companies_and_vacancies_count(self) -> list[dict]:
        conn = psycopg2.connect(
            host=self.__host,
            database=self.__database,
            user=self.__user,
            password=self.__password
        )

        cur = conn.cursor()

        cur.execute("SELECT employers.name AS employer_name, count(*) AS vacancies_count FROM employers "
                    "JOIN vacancy USING(employer_id)"
                    "GROUP BY employers.name")

        result = cur.fetchall()
        conn.commit()

        cur.close()
        conn.close()

        return result

    def get_all_vacancies(self):
        conn = psycopg2.connect(
            host=self.__host,
            database=self.__database,
            user=self.__user,
            password=self.__password
        )

        cur = conn.cursor()

        cur.execute(f"SELECT employers.name, vacancy.name, cast(vacancy.salary_from as varchar) || ' - ' || cast(vacancy.salary_to as varchar) || ' ' || vacancy.salary_currency "
                    f"FROM vacancy JOIN employers USING(employer_id)")
        conn.commit()

        result = cur.fetchall()

        cur.close()
        conn.close()

        return result