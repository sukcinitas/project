from functions.get_file_content import get_file_content

def main():
    print("Result for lorem")
    print(len(get_file_content("calculator", "lorem.txt")))

    print("Result for calculator main")
    print(get_file_content("calculator", "main.py"))

    print("Result for 'pkg' calculator")
    print(get_file_content("calculator", "pkg/calculator.py"))

    print("Result for '/bin/cat' directory:")
    print(get_file_content("calculator", "/bin/cat"))

    print("Result for does not exist")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))

if __name__ == "__main__":
    main()