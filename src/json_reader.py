import json


class JSONReader:
    """ Класс для чтения json-файла вакансиями"""
    __file_path = "data/hh_data.json"

    def read_file(self) -> list[dict]:
        """ Чтение файла с вакансиями """
        with open(self.__file_path, "r", encoding="utf-8") as f:
            vacancies_data = json.load(f)

        return vacancies_data["items"]


class FileReader:
    """ Класс для чтения файлов """
    __file_path = "data/db_create_script.txt"

    def get_db_script(self):
        """ Получение скрипта для создания таблиц в базе данных из файла"""

        with open(self.__file_path, "r", encoding="utf-8") as f:
            db_script = f.read()

        return db_script
