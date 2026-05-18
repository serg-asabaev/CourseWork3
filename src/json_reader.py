import json


class JSONReader:

    __file_path = 'data/hh_data.json'

    def read_file(self) -> list[dict] :

        with open(self.__file_path, "r", encoding="utf-8") as f:
            vacancies_data = json.load(f)

        return vacancies_data['items']