import sys

def main():

    if (len(sys.argv) == 1):
        print("unable to proceed")
        print("use --h for getting help")
        print("use --u for getting usage of automation script")
        return

    if (len(sys.argv) != 3):
        print("invalid no of arguments")
        return

    no1 = int(sys.argv[1])
    no2 = int(sys.argv[2])

    ans = no1 / no2

    print("division is:", ans)

if __name__ == "__main__":
    main()