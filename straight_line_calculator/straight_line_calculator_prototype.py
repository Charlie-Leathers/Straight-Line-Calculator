from fractions import Fraction
print('~' * 49)
print(" Welcome to Charlie's Straight Line Calculator ")
print("~" * 49)

again = "Y"

while again == "Y":
    x1 = float(input('\nWhat is the first x coordinate? '))
    y1 = float(input('\nWhat is the first y coordinate? '))
    x2 = float(input('\nWhat is the second x coordinate? '))
    y2 = float(input('\nWhat is the second y coordinate? '))
    output_format = input('\nOutput format: \n1. Decimal (2 d.p.)\n2. Fraction \n')

    while output_format not in ("1", "2"):
        output_format = input("Please select either 1 or 2: ")

    if output_format == '1':
        print("Decimal output selected. \n")
        print("~" * 49)
    if output_format == '2':
        print("Fraction output selected. \n")
        print("~" * 49)

    def format_number(n):
        if output_format == '1':
            if n.is_integer():
                return str(int(n))
            else:return f"{n:.2f}".rstrip('0').rstrip('.')
        elif output_format =='2':
            fraction = Fraction(n).limit_denominator()
            if fraction.denominator == 1:
                return str(fraction.numerator)
            else:
                return str(fraction)



    change_in_x = float(f'{x2 - x1}')
    change_in_y = float(f'{y2 - y1}')

    def format_intercept(c):
        if c == 0:
            return ""
        elif c > 0:
            return f" + {format_number(c)}"
        else:
            return f" - {format_number(abs(c))}"

    def format_slope(m):
        if m == 0:
            return ""
        elif m == 1:
            return f"x"
        elif m == -1:
            return f"-x"
        elif m > 0:
            return f"{format_number(m)}x"
        else:
            return F"-{format_number(abs(m))}x"

    if y1 != y2 and x1 != x2:
        vertical_line = False
        horizontal_line = False

    if x1 == x2 and y1 != y2:
        vertical_line = True
        horizontal_line = False
        print(f'The line is vertical. \nTherefore, the equation for the line is x = {format_number(x1)}')

    if y1 == y2 and x1 != x2:
        horizontal_line = True
        vertical_line = False
        print(f'The line is horizontal. \nTherefore, the equation for the line is y = {format_number(y1)}')

    if x1 == x2 and y1 == y2:
        vertical_line = True
        horizontal_line = True

    if vertical_line and horizontal_line:
        print('You put the same coordinate twice (They are the exact same)')

    if not vertical_line and not horizontal_line:
        m = float(f'{change_in_y / change_in_x}')
        c = float(f'{y1 - m * x1}')
        equation = f"y = {format_slope(m)}{format_intercept(c)}"
        print(f'\nThe slope of the line is {format_slope(m)}. \nThe y-intercept is (0,{format_number(c)}). \n\nTherefore, the equation for the line is {equation} \n')

    again = input("Would you like to run another calculation? (Y/N): ")
    while again not in ("Y", "N"):
        again = input("Please select either Y or N: ")

