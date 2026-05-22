import json


MEMORY_FILE = "session_memory.json"


def load_memory():

    try:

        with open(
            MEMORY_FILE,
            "r"
        ) as file:

            return json.load(file)

    except:

        return {}


def save_memory(memory):

    with open(
        MEMORY_FILE,
        "w"
    ) as file:

        json.dump(
            memory,
            file,
            indent=4
        )


def clear_memory():

    with open(
        MEMORY_FILE,
        "w"
    ) as file:

        json.dump(
            {},
            file,
            indent=4
        )