import roman
import random
from num2words import num2words
from fractions import Fraction

class QuestionManager:
    def __init__(self, subtopic):
        print(f"Initializing QuestionManager {subtopic}")  # Debugging
        self.subtopic = subtopic

    def get_question(self):
        print(f"Subtopic: {self.subtopic}")  # Debugging print

        if self.subtopic == "NumeralsToWords":
            question, correct_answer = numerals_and_words()

        #roman numerals
        elif self.subtopic == "ReadRomanTo12":
            question, correct_answer = read_roman_to_12()
        elif self.subtopic == "ReadRomanTo100":
            question, correct_answer = read_roman_to_100()
        elif self.subtopic == "ReadRomanTo1000":
            question, correct_answer = read_roman_to_1000()
        elif self.subtopic == "ReadRomanYears":
            question, correct_answer = read_roman_years()
        #rounding
        elif self.subtopic == "RoundTo10":
            question, correct_answer = round_to_10()
        elif self.subtopic == "RoundTo100":
            question, correct_answer = round_to_100()
        elif self.subtopic == "RoundToAny":
            question, correct_answer = round_to_any()
        elif self.subtopic == "Round1dpToWhole":
            #round 1dp dec to nearest whole number
            question, correct_answer = round_1dp_to_whole()
        elif self.subtopic == "Round2dpToWhole":
            #round 2dp dec to nearest whole number
            question, correct_answer = round_2dp_to_whole()
        elif self.subtopic == "Round2dpTo1dp":
            #round 2dp dec to 1dp
            question, correct_answer = round_2dp_to_1dp()
        #addition and subtraction
        elif self.subtopic == "BondsTo20Add":
            question, correct_answer = bonds_to_20_add()
        elif self.subtopic == "BondsTo20Sub":
            question, correct_answer = bonds_to_20_sub()
        elif self.subtopic == "Add2DigitAnd1":
            question, correct_answer = add_2_digit_and_1()
        elif self.subtopic == "Sub2DigitAnd1":
            question, correct_answer = sub_2_digit_and_1()
        elif self.subtopic == "Add2DigitAnd10":
            question, correct_answer = add_2_digit_and_10()
        elif self.subtopic == "Sub2DigitAnd10":
            question, correct_answer = sub_2_digit_and_10()
        elif self.subtopic == "Add2Digits":
            question, correct_answer = add_2_digits()
        elif self.subtopic == "Sub2Digits":
            question, correct_answer = sub_2_digits()
        elif self.subtopic == "Add31Digits":
            question, correct_answer = add_3_1_digits()
        elif self.subtopic == "Add3DigitAnd1":
            question, correct_answer = add_3_digit_and_1()
        elif self.subtopic == "Sub3DigitAnd1":
            question, correct_answer = sub_3_digit_and_1()
        elif self.subtopic == "Add3DigitAnd10":
            question, correct_answer = add_3_digit_and_10()
        elif self.subtopic == "Sub3DigitAnd10":
            question, correct_answer = sub_3_digit_and_10()
        elif self.subtopic == "Add3Digits":
            question, correct_answer = add_3_digits()
        elif self.subtopic == "Sub3Digits":
            question, correct_answer = sub_3_digits()
        elif self.subtopic == "Add4Digits":
            #add numbers up to 4 digits
            question, correct_answer = add_4_digits()
        elif self.subtopic == "Sub4Digits":
            # add numbers up to 4 digits
            question, correct_answer = sub_4_digits()
        elif self.subtopic == "Add5Digits":
            #add numbers with greater than 5 digits
            question, correct_answer = add_5_digits()
        elif self.subtopic == "Sub5Digits":
            #subtract numbers with greater than 5 digits
            question, correct_answer = sub_5_digits()
        elif self.subtopic == "AddDecimals":
            question, correct_answer = add_decimals()
        elif self.subtopic == "SubDecimals":
            question, correct_answer = sub_decimals()

        #multiplication and division
        elif self.subtopic == "DoublesTo10":
            question, correct_answer = doubles_to_10()
        elif self.subtopic == "HalvesTo20":
            question, correct_answer = halves_to_10()
        elif self.subtopic == "MultiplesOf10":
            question, correct_answer = multiples_of_10()
        elif self.subtopic == "DivisionsOf10":
            question, correct_answer = divisions_of_10()
        elif self.subtopic == "MultiplesOf2":
            question, correct_answer = multiples_of_2()
        elif self.subtopic == "DivisionsOf2":
            question, correct_answer = divisions_of_2()
        elif self.subtopic == "MultiplesOf5":
            question, correct_answer = multiples_of_5()
        elif self.subtopic == "DivisionsOf5":
            question, correct_answer = divisions_of_5()
        elif self.subtopic == "MultiplesOf3":
            question, correct_answer = multiples_of_3()
        elif self.subtopic == "DivisionsOf3":
            question, correct_answer = divisions_of_3()
        elif self.subtopic == "MultiplesOf4":
            question, correct_answer = multiples_of_4()
        elif self.subtopic == "DivisionsOf4":
            question, correct_answer = divisions_of_4()
        elif self.subtopic == "MultiplesOf8":
            question, correct_answer = multiples_of_8()
        elif self.subtopic == "DivisionsOf8":
            question, correct_answer = divisions_of_8()
        elif self.subtopic == "MultiplesOf6":
            question, correct_answer = multiples_of_6()
        elif self.subtopic == "DivisionsOf6":
            question, correct_answer = divisions_of_6()
        elif self.subtopic == "MultiplesOf7":
            question, correct_answer = multiples_of_7()
        elif self.subtopic == "DivisionsOf7":
            question, correct_answer = divisions_of_7()
        elif self.subtopic == "MultiplesOf9":
            question, correct_answer = multiples_of_9()
        elif self.subtopic == "DivisionsOf9":
            question, correct_answer = divisions_of_9()
        elif self.subtopic == "MultiplesOf11":
            question, correct_answer = multiples_of_11()
        elif self.subtopic == "DivisionsOf11":
            question, correct_answer = divisions_of_11()
        elif self.subtopic == "MultiplesOf12":
            question, correct_answer = multiples_of_12()
        elif self.subtopic == "DivisionsOf12":
            question, correct_answer = divisions_of_12()

        elif self.subtopic == "Multiply10&100":
            question, correct_answer = multiply_10_100()
        elif self.subtopic == "Divide10&100":
            question, correct_answer = divide_10_100()
        elif self.subtopic == "Multiply2Digit1Digit":
            question, correct_answer = multiply_2_digit_1_digit()
        elif self.subtopic == "Multiply3Digit1Digit":
            question, correct_answer = multiply_3_digit_1_digit()
        elif self.subtopic == "Multiply4Digit12Digit":
            question, correct_answer = multiply_4_digit_1_2_digit()
        elif self.subtopic == "Divide4Digits":
            question, correct_answer = divide_4_digits()
        elif self.subtopic == "DecimalMultiplication10":
            question, correct_answer = decimal_multiplication_10()
        elif self.subtopic == "DecimalDivision10":
            question, correct_answer = decimal_division_10()
        elif self.subtopic == "Squares":
            question, correct_answer = squares()
        elif self.subtopic == "Cubes":
            question, correct_answer = cubes()
        elif self.subtopic == "DecimalMultiplication":
            question, correct_answer = decimal_multiplication()
        elif self.subtopic == "DecimalDivision":
            question, correct_answer = decimal_division()

        #fractions, decimals, percentages
        elif self.subtopic == "FractionOfNumber":
            question, correct_answer = fraction_of_number()
        elif self.subtopic == "AddFractionSameDenominatorWithin1":
            question, correct_answer = add_fraction_same_denominator_within_1()
        elif self.subtopic == "AddFractionSameDenominator":
            question, correct_answer = add_fraction_same_denominator()
        elif self.subtopic == "SubFractionSameDenominator":
            question, correct_answer = sub_fraction_same_denominator()
        elif self.subtopic == "MixedToImproper":
            question, correct_answer = mixed_to_improper()
        elif self.subtopic == "AddFractionsMultipleDenominator":
            question, correct_answer = add_fractions_multiple_denominator()
        elif self.subtopic == "SubFractionsMultipleDenominator":
            question, correct_answer = sub_fractions_multiple_denominator()
        elif self.subtopic == "Percentage2Fraction":
            question, correct_answer = percentage_2_fraction()
        elif self.subtopic == "Percentage2Decimal":
            question, correct_answer = percentage_2_decimal()
        elif self.subtopic == "SimplifyFractions":
            question, correct_answer = simplify_fractions()
        elif self.subtopic == "AddFractionDifferentDenominator":
            question, correct_answer = add_fraction_different_denominator()
        elif self.subtopic == "SubFractionDifferentDenominator":
            question, correct_answer = sub_fraction_different_denominator()
        elif self.subtopic == "MultiplyFractions":
            question, correct_answer = multiply_fractions()
        elif self.subtopic == "DivideFractions":
            question, correct_answer = divide_fractions()
        elif self.subtopic == "PercentageOfNumber":
            question, correct_answer = percentage_of_number()

        else:
            raise ValueError("Invalid topic")
        return question, correct_answer

    def validate_answer(self, user_answer, correct_answer):
        try:
            return float(user_answer) == float(correct_answer)
        except ValueError:#if string
            return str(user_answer).strip().lower() == str(correct_answer).strip().lower()


def numerals_and_words():
    num = random.randint(1, 20)
    question = f"{num} in words is ?"
    correct_answer = num2words(num)
    return question, correct_answer


def read_roman_to_12():
    num = random.randint(1, 12)
    r = roman.toRoman(num)
    question = f"{r} in decimal is ?"
    correct_answer = num
    return question, correct_answer

def read_roman_to_100():
    num = random.randint(1, 100)
    r = roman.toRoman(num)
    question = f"{r} in decimal is ?"
    correct_answer = num
    return question, correct_answer

def read_roman_to_1000():
    num = random.randint(1, 1000)
    r = roman.toRoman(num)
    question = f"{r} in decimal is ?"
    correct_answer = num
    return question, correct_answer

def read_roman_years():
    num = random.randint(1950, 2050)
    r = roman.toRoman(num)
    question = f"What year is {r} ?"
    correct_answer = num
    return question, correct_answer

def round_to_10():
    num = random.randint(1, 100)
    question = f"Round {num} to the nearest 10"
    correct_answer = round(num, -1)
    return question, correct_answer

def round_to_100():
    num = random.randint(1, 1000)
    question = f"Round {num} to the nearest 100"
    correct_answer = round(num, -2)
    return question, correct_answer

def round_1dp_to_whole():
    num = round(random.uniform(1, 100), 1)
    question = f"Round {num} to the nearest whole number"
    correct_answer = round(num)
    return question, correct_answer

def round_2dp_to_whole():
    num = round(random.uniform(1, 100), 2)
    question = f"Round {num} to the nearest whole number"
    correct_answer = round(num)
    return question, correct_answer

def round_2dp_to_1dp():
    num = round(random.uniform(1, 100), 2)
    question = f"Round {num} to 1 decimal place"
    correct_answer = round(num, 1)
    return question, correct_answer

def round_to_any():
    num = random.randint(1, 1000)
    r = random.randint(1, 3)
    question = f"Round {num} to the nearest {10**r}"
    correct_answer = round(num, -r)
    return question, correct_answer

def bonds_to_20_add():
    r = random.randint(1, 2)
    if r == 1:
        num1 = random.randint(1, 10)
        num2 = 10 - num1
    else:
        num1 = random.randint(1, 20)
        num2 = 20 - num1
    question = f"{num1} + {num2} = ?"
    correct_answer = num1 + num2
    return question, correct_answer

def bonds_to_20_sub():
    r = random.randint(1, 2)
    if r == 1:
        num1 = random.randint(1, 10)
        num2 = 10 - num1
        question = f"10 - {num1} = ?"
    else:
        num1 = random.randint(1, 20)
        num2 = 20 - num1
        question = f"20 - {num1} = ?"
    correct_answer = num2
    return question, correct_answer

def add_2_digit_and_1():
    num1 = random.randint(10, 99)
    num2 = random.randint(1, 9)
    question = f"{num1} + {num2} = ?"
    correct_answer = num1 + num2
    return question, correct_answer

def sub_2_digit_and_1():
    num1 = random.randint(10, 99)
    num2 = random.randint(1, 9)
    question = f"{num1} - {num2} = ?"
    correct_answer = num1 - num2
    return question, correct_answer

def add_2_digit_and_10():
    num1 = random.randint(10, 99)
    num2 = random.choice([10, 20, 30, 40, 50, 60, 70, 80, 90])
    question = f"{num1} + {num2} = ?"
    correct_answer = num1 + num2
    return question, correct_answer

def sub_2_digit_and_10():
    num1 = random.randint(10, 99)
    num2 = random.choice([10, 20, 30, 40, 50, 60, 70, 80, 90])
    while num1<num2:
        num1 = random.randint(10, 99)
        num2 = random.choice([10, 20, 30, 40, 50, 60, 70, 80, 90])
    question = f"{num1} - {num2} = ?"
    correct_answer = num1 - num2
    return question, correct_answer

def add_2_digits():
    num1 = random.randint(10, 99)
    num2 = random.randint(10, 99)
    question = f"{num1} + {num2} = ?"
    correct_answer = num1 + num2
    return question, correct_answer

def sub_2_digits():
    num1 = random.randint(10, 99)
    num2 = random.randint(10, 99)
    while num1<num2:
        num1 = random.randint(10, 99)
        num2 = random.randint(10, 99)
    question = f"{num1} - {num2} = ?"
    correct_answer = num1 - num2
    return question, correct_answer

def add_3_1_digits():
    num1 = random.randint(1,9)
    num2 = random.randint(1, 9)
    num3 = random.randint(1, 9)
    question = f"{num1} + {num2}  + {num3} = ?"
    correct_answer = num1 + num2 + num3
    return question, correct_answer

def add_3_digit_and_1():
    num1 = random.randint(100, 999)
    num2 = random.randint(1, 9)
    question = f"{num1} + {num2} = ?"
    correct_answer = num1 + num2
    return question, correct_answer

def sub_3_digit_and_1():
    num1 = random.randint(100, 999)
    num2 = random.randint(1, 9)
    question = f"{num1} - {num2} = ?"
    correct_answer = num1 - num2
    return question, correct_answer

def add_3_digit_and_10():
    num1 = random.randint(100, 999)
    num2 = random.choice([10, 20, 30, 40, 50, 60, 70, 80, 90])
    question = f"{num1} + {num2} = ?"
    correct_answer = num1 + num2
    return question, correct_answer

def sub_3_digit_and_10():
    num1 = random.randint(100, 999)
    num2 = random.choice([10, 20, 30, 40, 50, 60, 70, 80, 90])
    question = f"{num1} - {num2} = ?"
    correct_answer = num1 - num2
    return question, correct_answer

def add_3_digits():
    num1 = random.randint(100, 999)
    num2 = random.randint(100, 999)
    question = f"{num1} + {num2} = ?"
    correct_answer = num1 + num2
    return question, correct_answer

def sub_3_digits():
    num1 = random.randint(100, 999)
    num2 = random.randint(100, 999)
    while num1<num2:
        num1 = random.randint(100, 999)
        num2 = random.randint(100, 999)
    question = f"{num1} - {num2} = ?"
    correct_answer = num1 - num2
    return question, correct_answer

def add_4_digits():
    num1 = random.randint(100, 9999)
    num2 = random.randint(100, 9999)
    question = f"{num1} + {num2} = ?"
    correct_answer = num1 + num2
    return question, correct_answer

def sub_4_digits():
    num1 = random.randint(100, 9999)
    num2 = random.randint(100, 9999)
    while num1<num2:
        num1 = random.randint(100, 9999)
        num2 = random.randint(100, 9999)
    question = f"{num1} - {num2} = ?"
    correct_answer = num1 - num2
    return question, correct_answer

def add_5_digits():
    num1 = random.randint(1000, 999999)
    num2 = random.randint(1000, 999999)
    question = f"{num1} + {num2} = ?"
    correct_answer = num1 + num2
    return question, correct_answer

def sub_5_digits():
    num1 = random.randint(1000, 999999)
    num2 = random.randint(1000, 999999)
    while num1<num2:
        num1 = random.randint(1000, 999999)
        num2 = random.randint(1000, 999999)
    question = f"{num1} - {num2} = ?"
    correct_answer = num1 - num2
    return question, correct_answer

def add_decimals():
    num1 = round(random.uniform(1, 10), 2)
    num2 = round(random.uniform(1, 10), 2)
    question = f"{num1} + {num2} = ?"
    correct_answer = num1 + num2
    return question, correct_answer

def sub_decimals():
    num1 = random.randint(1, 10)
    num2 = round(random.uniform(1, 10), 2)
    while num1<num2:
        num1 = random.randint(1, 10)
        num2 = round(random.uniform(1, 10), 2)
    question = f"{num1} - {num2} = ?"
    correct_answer = num1 - num2
    return question, correct_answer

#multiplication and division
def doubles_to_10():
    num = random.randint(1, 5)
    question = f"Double {num} = ?"
    correct_answer = num * 2
    return question, correct_answer

def halves_to_10():
    num = random.choice([2, 4, 6, 8, 10])
    question = f"Half of {num} = ?"
    correct_answer = num / 2
    return question, correct_answer

def multiples_of_10():
    num = random.randint(1, 12)
    question = f"{num} x 10 = ?"
    correct_answer = num * 10
    return question, correct_answer

def divisions_of_10():
    num = random.randint(1, 12)
    question = f"{num * 10} ÷ 10 = ?"
    correct_answer = num
    return question, correct_answer

def multiples_of_2():
    num = random.randint(1, 12)
    question = f"{num} x 2 = ?"
    correct_answer = num * 2
    return question, correct_answer

def divisions_of_2():
    num = random.randint(1, 12)
    question = f"{num * 2} ÷ 2 = ?"
    correct_answer = num
    return question, correct_answer

def multiples_of_5():
    num = random.randint(1, 12)
    question = f"{num} x 5 = ?"
    correct_answer = num * 5
    return question, correct_answer

def divisions_of_5():
    num = random.randint(1, 12)
    question = f"{num * 5} ÷ 5 = ?"
    correct_answer = num
    return question, correct_answer

def multiples_of_3():
    num = random.randint(1, 12)
    question = f"{num} x 3 = ?"
    correct_answer = num * 3
    return question, correct_answer

def divisions_of_3():
    num = random.randint(1, 12)
    question = f"{num * 3} ÷ 3 = ?"
    correct_answer = num
    return question, correct_answer

def multiples_of_4():
    num = random.randint(1, 12)
    question = f"{num} x 4 = ?"
    correct_answer = num * 4
    return question, correct_answer

def divisions_of_4():
    num = random.randint(1, 12)
    question = f"{num * 4} ÷ 4 = ?"
    correct_answer = num
    return question, correct_answer

def multiples_of_8():
    num = random.randint(1, 12)
    question = f"{num} x 8 = ?"
    correct_answer = num * 8
    return question, correct_answer

def divisions_of_8():
    num = random.randint(1, 12)
    question = f"{num * 8} ÷ 8 = ?"
    correct_answer = num
    return question, correct_answer

def multiples_of_6():
    num = random.randint(1, 12)
    question = f"{num} x 6 = ?"
    correct_answer = num * 6
    return question, correct_answer

def divisions_of_6():
    num = random.randint(1, 12)
    question = f"{num * 6} ÷ 6 = ?"
    correct_answer = num
    return question, correct_answer

def multiples_of_7():
    num = random.randint(1, 12)
    question = f"{num} x 7 = ?"
    correct_answer = num * 7
    return question, correct_answer

def divisions_of_7():
    num = random.randint(1, 12)
    question = f"{num * 7} ÷ 7 = ?"
    correct_answer = num
    return question, correct_answer

def multiples_of_9():
    num = random.randint(1, 12)
    question = f"{num} x 9 = ?"
    correct_answer = num * 9
    return question, correct_answer

def divisions_of_9():
    num = random.randint(1, 12)
    question = f"{num * 9} ÷ 9 = ?"
    correct_answer = num
    return question, correct_answer

def multiples_of_11():
    num = random.randint(1, 12)
    question = f"{num} x 11 = ?"
    correct_answer = num * 11
    return question, correct_answer

def divisions_of_11():
    num = random.randint(1, 12)
    question = f"{num * 11} ÷ 11 = ?"
    correct_answer = num
    return question, correct_answer

def multiples_of_12():
    num = random.randint(1, 12)
    question = f"{num} x 12 = ?"
    correct_answer = num * 12
    return question, correct_answer

def divisions_of_12():
    num = random.randint(1, 12)
    question = f"{num * 12} ÷ 12 = ?"
    correct_answer = num
    return question, correct_answer

def multiply_10_100():
    num1 = random.randint(1, 12)
    num2 = random.choice([10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120])
    question = f"{num1} x {num2} = ?"
    correct_answer = num1 * num2
    return question, correct_answer

def divide_10_100():
    num1 = random.randint(1, 12)
    num2 = random.choice([10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120])
    question = f"{num1 * num2} ÷ {num1} = ?"
    correct_answer = num2
    return question, correct_answer

def multiply_2_digit_1_digit():
    num1 = random.randint(10, 99)
    num2 = random.randint(1, 9)
    question = f"{num1} x {num2} = ?"
    correct_answer = num1 * num2
    return question, correct_answer

def multiply_3_digit_1_digit():
    num1 = random.randint(100, 999)
    num2 = random.randint(1, 9)
    question = f"{num1} x {num2} = ?"
    correct_answer = num1 * num2
    return question, correct_answer

def multiply_4_digit_1_2_digit():
    num1 = random.randint(1000, 9999)
    num2 = random.randint(1, 99)
    question = f"{num1} x {num2} = ?"
    correct_answer = num1 * num2
    return question, correct_answer

def divide_4_digits():
    num1 = random.randint(1,9)
    num2 = random.randint(100, 9999)*num1
    while num2>9999:
        num1 = random.randint(1, 9)
        num2 = random.randint(100, 9999)*num1
    question = f"{num2} ÷ {num1} = ?"
    correct_answer = num2 // num1
    return question, correct_answer

def decimal_multiplication_10():
    num1 = round(random.uniform(1, 10), random.choice([1, 2]))
    num2 = random.choice([10, 100, 1000])
    question = f"{num1} x {num2} = ?"
    correct_answer = num1 * num2
    return question, correct_answer

def decimal_division_10():
    num1 = random.randint(10, 1000)
    divisor = random.choice([10, 100, 1000])
    while num1 % divisor == 0:
        num1 = random.randint(10, 1000)
        divisor = random.choice([10, 100, 1000])
    question = f"{num1} ÷ {divisor} = ?"
    correct_answer = num1 / divisor
    return question, correct_answer

def squares():
    num = random.randint(1, 12)
    question = f"{num}² = ?"
    correct_answer = num ** 2
    return question, correct_answer

def cubes():
    num = random.randint(1, 12)
    question = f"{num}³ = ?"
    correct_answer = num ** 3
    return question, correct_answer

def decimal_multiplication():
    num1 = round(random.uniform(1, 10), 2)
    num2 = random.randint(1, 9)
    question = f"{num1} x {num2} = ?"
    correct_answer = round(num1 * num2, 2)
    return question, correct_answer

def decimal_division():
    num1 = round(random.uniform(1, 1000), random.choice(1,2))
    num2 = random.choice([i for i in range(2, 100) if i % 10 != 0])
    while (num1 * num2) % 1 != 0:
        num2 = random.choice([i for i in range(2, 100) if i % 10 != 0])
    question = f"{num1*num2} ÷ {num2} = ?"
    correct_answer = num1
    return question, correct_answer

def fraction_of_number():
    fractions = [(1, 2), (1, 4), (1, 3), (3, 4)]
    fraction = random.choice(fractions)
    num = random.randint(1, 50) * fraction[1]
    question = f"What is {fraction[0]}/{fraction[1]} of {num}?"
    correct_answer = (fraction[0] * num) // fraction[1]
    return question, correct_answer

def add_fraction_same_denominator_within_1():
    den = random.randint(2, 20)
    num1 = random.randint(1, den - 2)
    num2 = random.randint(1, den - num1)
    question = f"{num1}/{den} + {num2}/{den} = ?"
    correct_answer = str(num1+num2)+"/"+str(den)
    return question, correct_answer

def add_fraction_same_denominator():
    den = random.randint(2, 20)
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    question = f"{num1}/{den} + {num2}/{den} = ?"
    correct_answer = str(num1+num2)+"/"+str(den)
    return question, correct_answer

def sub_fraction_same_denominator():
    den = random.randint(2, 20)
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    while num1<num2:
        num1 = random.randint(1, 10)
        num2 = random.randint(1, 10)
    question = f"{num1}/{den} - {num2}/{den} = ?"
    correct_answer  = str(Fraction(num1-num2, den))
    return question, correct_answer

def mixed_to_improper():
    whole = random.randint(1, 10)
    num = random.randint(1, 10)
    den = random.randint(num+1, 20)
    question = f"{whole} {num}/{den} = ?"
    correct_answer = str(Fraction(whole*den+num, den))
    return question, correct_answer

def add_fractions_multiple_denominator():
    num1 = random.randint(1, 10)
    den1 = random.randint(2, 20)
    num2 = random.randint(1, 10)
    den2 = den1*(random.randint(2, 5))
    question = f"{num1}/{den1} + {num2}/{den2} = ?"
    correct_answer = str(Fraction(num1,den1)+Fraction(num2,den2))
    return question, correct_answer

def sub_fractions_multiple_denominator():
    num1 = random.randint(1, 10)
    den1 = random.randint(2, 20)
    num2 = random.randint(1, 10)
    den2 = den1*(random.randint(2, 5))
    while Fraction(num1,den1)<Fraction(num2,den2):
        num1 = random.randint(1, 10)
        den1 = random.randint(2, 20)
        num2 = random.randint(1, 10)
        den2 = den1*(random.randint(2, 5))
    question = f"{num1}/{den1} - {num2}/{den2} = ?"
    correct_answer = str(Fraction(num1,den1)-Fraction(num2,den2))
    return question, correct_answer


def percentage_2_fraction():
    percent = random.randint(1, 100)
    question = f"{percent}% as a fraction = ?"
    correct_answer = str(Fraction(percent, 100))
    return question, correct_answer

def percentage_2_decimal():
    percent = random.randint(1, 100)
    question = f"{percent}% as a decimal = ?"
    correct_answer = percent / 100
    return question, correct_answer

def simplify_fractions():
    num = random.randint(1, 20)
    den = random.randint(2, 20)
    correct_answer = Fraction(num, den)
    while den == num or str(correct_answer)==str(num/den):
        num = random.randint(1, 20)
        den = random.randint(1, 20)
        correct_answer = Fraction(num, den)
    question = f"Simplify {num}/{den}"
    return question, str(correct_answer)

def add_fraction_different_denominator():
    num1 = Fraction(random.randint(1, 10), random.randint(2, 20))
    num2 = Fraction(random.randint(1, 10), random.randint(2, 20))
    question = f"{num1} + {num2} = ?"
    correct_answer = num1 + num2
    return question, str(correct_answer)

def sub_fraction_different_denominator():
    num1 = Fraction(random.randint(1, 10), random.randint(2, 20))
    num2 = Fraction(random.randint(1, 10), random.randint(2, 20))
    while num1 < num2:
        num1 = Fraction(random.randint(1, 10), random.randint(2, 20))
        num2 = Fraction(random.randint(1, 10), random.randint(2, 20))
    question = f"{num1} - {num2} = ?"
    correct_answer = num1 - num2
    return question, str(correct_answer)

def multiply_fractions():
    num1 = Fraction(random.randint(1, 5), random.randint(2, 10))
    num2 = Fraction(random.randint(1, 5), random.randint(2, 10))
    question = f"{num1} x {num2} = ?"
    correct_answer = num1 * num2
    return question, str(correct_answer)

def divide_fractions():
    num1 = Fraction(random.randint(1, 5), random.randint(2, 10))
    num2 = Fraction(random.randint(1, 5), random.randint(2, 10))
    while num2 == 0:
        num2 = Fraction(random.randint(1, 5), random.randint(2, 10))
    question = f"{num1} ÷ {num2} = ?"
    correct_answer = num1 / num2
    return question, str(correct_answer)

def percentage_of_number():
    percent = random.randint(1, 100)
    num = random.randint(1, 100)
    correct_answer = (percent/100) * num
    if not correct_answer.is_integer():
        correct_answer = (percent / 100) * num
    question = f"{percent}% of {num} = ?"
    return question, correct_answer







