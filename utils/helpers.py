import time


def generate_unique_id():
    return int(time.time() * 1000)