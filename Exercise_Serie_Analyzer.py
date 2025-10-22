def input_series():
    while True:
        result = ""
        check = True
        numbers = (input("Enter at least three positive numbers and put a space between a number and a number."))
        new_numbers = numbers.split(" ")
        if len(new_numbers) >= 3:
            for num in new_numbers:
                if not num.isdigit():
                    print("contains a word")
                    check = False
                    break
                elif float(num) > 0:
                    result += num + " "
                else:
                    print("negative number")
                    check = False
            if check:
                return result
user_numbers = input_series()




def menu():
    print("""
    1. input a new series\n
    2. Display the series (original order)\n
    3. Display the series (reversed order)\n
    4. Display the series (sorted low --> high)\n
    5. Display the Max value\n
    6. Display the Min value\n
    7. Display the Average value\n
    8. Display the Number of elements\n
    9. Display the Sum of the series\n
    0. Exit
    """)


def choose_an_option():

    while True:
        number = int(input("Type a number between 1 and 10, then press Enter."))
        match number:
            case 1:
                number = input_series()
            case 2:
                print(user_numbers)
            case 3:
                print(user_numbers[::-1])
            case 4:
                help_variable = []
                result = ""
                for num in user_numbers:
                    if num.isdigit():
                        help_variable.append(num)
                help_variable = sorted(help_variable)
                for char in help_variable:
                    result += char
                print(result)
            case 5:
                help_variable5 = ""
                for num in user_numbers:
                    if num.isdigit():
                        help_variable5 += num
                new_list = []
                for num in help_variable5:
                    new_list.append(num)
                print(max(new_list))
            case 6:
                help_variable6 = ""
                for num in user_numbers:
                    if num.isdigit():
                        help_variable6 += num
                new_list = []
                for num in help_variable6:
                    new_list.append(num)
                print(min(new_list))
            case 7:
                sum1 = 0
                help_variable7 = ""
                for num in user_numbers:
                    if num.isdigit():
                        help_variable7 += num
                for num in help_variable7:
                    sum1 += int(num)
                print(sum1 / len(help_variable7))
            case 8:
                help_variable8 = ""
                for num in user_numbers:
                    if num.isdigit():
                        help_variable8 += num
                print(len(help_variable8))
            case 9:
                sum9 = 0
                help_variable9 = ""
                for num in user_numbers:
                    if num.isdigit():
                        help_variable9 += num
                for num in help_variable9:
                    sum9 += int(num)
                print(sum9)
            case 0:
                print("Exit")
                break

def main():
    menu()
    choose_an_option()
main()