
def get_employers(json_data: list[dict])-> list[dict]:

    employers = []

    for vacancy in json_data:
        employer = vacancy['employer']

        if employer not in employers:
            employers.append(employer)

    return employers