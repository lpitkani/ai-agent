from functions.run_python import run_python_file


def test():

    result = ("I'M JUST A ROBOT")
    print(result)

    result = run_python_file("calculator", "main.py")
    print(result)

    result = run_python_file("calculator", "tests.py")
    print(result)

    result = run_python_file("calculator", "../main.py")
    print(result)

    result = run_python_file("calculator", "nonexistent.py")
    print(result)


if __name__ == "__main__":
    test()
    print("I'M JUST A ROBOT")
