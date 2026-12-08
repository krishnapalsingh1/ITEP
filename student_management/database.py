
import pickle

def load_data():

    try:
        with open("students.dat", "rb") as f:
            Students = pickle.load(f)

    except FileNotFoundError:
        Students = []

    return Students


def save_data(Students):

    with open("students.dat", "wb") as f:
        pickle.dump(Students, f)
