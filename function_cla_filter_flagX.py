import sys

def main():

    if (len(sys.argv) == 1):
        print("unable to proceed")
        print("use --h for getting help")
        print("use --u for getting usage of automation script")
        return

    if(len(sys.argv) == 2):
        if (sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("for divison enter two numbers separated by space")
            print(f"ex:python{sys.argv[0]} 21 7")

            return

        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print(f"usage:python{sys.argv[0]} 21 7")
            print("first argument: any integer")
            print("second argument: any integer")

            return

        else:
            print("invalid flag: use either --h or --u")

            return

    if (len(sys.argv) != 3):
        print("invalid no of arguments")
        return

    print("-"*40)
    print("----- marvellous automation system -----")
    print("-"*40)

    no1 = int(sys.argv[1])
    no2 = int(sys.argv[2])

    ans = no1 / no2

    print("division is:", ans)

    print("-"*40)
    print("-------------- THANK YOU ---------------")
    print("-"*40)

if __name__ == "__main__":
    main()