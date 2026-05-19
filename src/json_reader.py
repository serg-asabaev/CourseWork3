import json
import os

class JSONReader:

    __file_path = 'data/hh_data.json'

    def read_file(self) -> list[dict] :

        with open(self.__file_path, "r", encoding="utf-8") as f:
            vacancies_data = json.load(f)

        return vacancies_data['items']

class FileReader:

    __file_path = 'data/db_create_script.txt'

    def get_db_script(self):

        with open(self.__file_path, "r", encoding="utf-8") as f:
            db_script = f.read()

        return db_script
