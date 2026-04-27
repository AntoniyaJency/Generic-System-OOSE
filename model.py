def add_record(data):
    with open("data.txt", "a") as f:
        f.write(data + "\n")

def get_records():
    with open("data.txt", "r") as f:
        return f.read()

def delete_record(name):
    with open("data.txt", "r") as f:
        lines = f.readlines()

    with open("data.txt", "w") as f:
        for line in lines:
            if line.strip() != name:
                f.write(line)