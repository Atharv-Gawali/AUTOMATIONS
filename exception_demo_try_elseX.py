def main():
    ans = 0
    try:
        print("enter first no")
        no1 = int(input())

        print("enter second no")
        no2 = int(input())

        ans = no1 / no2

    except ZeroDivisionError:
        print("unable to divide by 0")

    except ValueError:
        print("unable to divide with non integer value")

    else:
        print("division is:", ans)

    finally:
        print("inside finally block")

if __name__ == "__main__":
    main()