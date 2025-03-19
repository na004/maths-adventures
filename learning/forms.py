# forms.py
from django import forms
from .models import Topic
from users.models import SchoolClass
TOPICS = [
    ('Addition', 'Addition'),
    ('Subtraction', 'Subtraction'),
    ('Division', 'Division'),
    ('Multiplication', 'Multiplication')
    # Add more topics
]
YEAR = [
    (1, 'Year 1'),
    (2, 'Year 2'),
    (3, 'Year 3'),
    (4, 'Year 4'),
    (5, 'Year 5'),
    (6, 'Year 6')
]
DIFFICULTIES = [
    (1, 'Easy'),
    (1, 'Medium'),
    (3, 'Hard')
]

SUBTOPICS = [
    ('NumeralsToWords', 'Write numbers as words'),
    ('ReadRomanTo12', 'Read Roman numerals to 12'),
    ('ReadRomanTo100', 'Read Roman numerals to 100'),
    ('ReadRomanTo1000', 'Read Roman numerals to 1000'),
    ('ReadRomanYears', 'Recognise years in Roman numerals'),
    ('RoundTo10', 'Round numbers to the nearest 10'),
    ('RoundTo100', 'Round numbers to the nearest 100'),
    ('RoundToAny', 'Round numbers to any place'),
    ('Round1dpToWhole', 'Round decimals (1dp) to whole numbers'),
    ('Round2dpToWhole', 'Round decimals (2dp) to whole numbers'),
    ('Round2dpTo1dp', 'Round decimals (2dp) to 1dp'),
    ('BondsTo20Add', 'Addition bonds to 20'),
    ('BondsTo20Sub', 'Subtraction bonds to 20'),
    ('Add2DigitAnd1', 'Add a 2-digit number and a 1-digit number'),
    ('Sub2DigitAnd1', 'Subtract a 2-digit number and a 1-digit number'),
    ('Add2DigitAnd10', 'Add a 2-digit number and 10'),
    ('Sub2DigitAnd10', 'Subtract 10 from a 2-digit number'),
    ('Add2Digits', 'Add two 2-digit numbers'),
    ('Sub2Digits', 'Subtract two 2-digit numbers'),
    ('Add31Digits', 'Add a 3 1-digit numbers'),
    ('Add3DigitAnd1', 'Add a 3-digit number and a 1-digit number'),
    ('Sub3DigitAnd1', 'Subtract a 1-digit number from a 3-digit number'),
    ('Add3DigitAnd10', 'Add a 3-digit number and 10'),
    ('Sub3DigitAnd10', 'Subtract 10 from a 3-digit number'),
    ('Add3Digits', 'Add 3-digit numbers'),
    ('Sub3Digits', 'Subtract 3-digit numbers'),
    ('Add4Digits', 'Add numbers up to 4 digits'),
    ('Sub4Digits', 'Subtract numbers up to 4 digits'),
    ('Add5Digits', 'Add numbers greater than 4 digits'),
    ('Sub5Digits', 'Subtract numbers greater than 4 digits'),
    ('AddDecimals', 'Add decimal numbers'),
    ('SubDecimals', 'Subtract decimal numbers'),
    ('DoublesTo10', 'Find doubles up to 10'),
    ('HalvesTo20', 'Find halves from 20'),
    ('MultiplesOf10', 'Find multiples of 10'),
    ('DivisionsOf10', 'Divide numbers by 10'),
    ('MultiplesOf2', 'Find multiples of 2'),
    ('DivisionsOf2', 'Divide numbers by 2'),
    ('MultiplesOf5', 'Find multiples of 5'),
    ('DivisionsOf5', 'Divide numbers by 5'),
    ('MultiplesOf3', 'Find multiples of 3'),
    ('DivisionsOf3', 'Divide numbers by 3'),
    ('MultiplesOf4', 'Find multiples of 4'),
    ('DivisionsOf4', 'Divide numbers by 4'),
    ('MultiplesOf8', 'Find multiples of 8'),
    ('DivisionsOf8', 'Divide numbers by 8'),
    ('MultiplesOf6', 'Find multiples of 6'),
    ('DivisionsOf6', 'Divide numbers by 6'),
    ('MultiplesOf7', 'Find multiples of 7'),
    ('DivisionsOf7', 'Divide numbers by 7'),
    ('MultiplesOf9', 'Find multiples of 9'),
    ('DivisionsOf9', 'Divide numbers by 9'),
    ('MultiplesOf11', 'Find multiples of 11'),
    ('DivisionsOf11', 'Divide numbers by 11'),
    ('MultiplesOf12', 'Find multiples of 12'),
    ('DivisionsOf12', 'Divide numbers by 12'),
    ('Multiply10&100', 'Multiply numbers by 10 and 100'),
    ('Divide10&100', 'Divide numbers by 10 and 100'),
    ('Multiply2Digit1Digit', 'Multiply a 2-digit number by a 1-digit number'),
    ('Multiply3Digit1Digit', 'Multiply a 3-digit number by a 1-digit number'),
    ('Multiply4Digit12Digit', 'Multiply a 4-digit number by a 1- or 2-digit number'),
    ('Divide4Digits', 'Divide numbers up to 4 digits'),
    ('DecimalMultiplication10', 'Multiply decimals by 10'),
    ('DecimalDivision10', 'Divide decimals by 10'),
    ('Squares', 'Square numbers'),
    ('Cubes', 'Cube numbers'),
    ('DecimalMultiplication', 'Multiply decimals'),
    ('DecimalDivision', 'Divide decimals'),
    ('FractionOfNumber', 'Find a fraction of a number'),
    ('AddFractionSameDenominatorWithin1', 'Add fractions with the same denominator (within 1)'),
    ('AddFractionSameDenominator', 'Add fractions with the same denominator'),
    ('SubFractionSameDenominator', 'Subtract fractions with the same denominator'),
    ('MixedToImproper', 'Convert mixed numbers to improper fractions'),
    ('AddFractionsMultipleDenominator', 'Add fractions with multiple denominators'),
    ('SubFractionsMultipleDenominator', 'Subtract fractions with multiple denominators'),
    ('Percentage2Fraction', 'Convert percentages to fractions'),
    ('Percentage2Decimal', 'Convert percentages to decimals'),
    ('SimplifyFractions', 'Simplify fractions'),
    ('AddFractionDifferentDenominator', 'Add fractions with different denominators'),
    ('SubFractionDifferentDenominator', 'Subtract fractions with different denominators'),
    ('MultiplyFractions', 'Multiply fractions'),
    ('DivideFractions', 'Divide fractions'),
    ('PercentageOfNumber', 'Find a percentage of a number'),
]

class QuestionForm(forms.Form):
    subtopics = forms.MultipleChoiceField(choices=SUBTOPICS, required=True, widget=forms.CheckboxSelectMultiple)

class AnswerForm(forms.Form):
    answer = forms.CharField(label="Your Answer", max_length=200, required=True)

#task assignment
class QuizForm(forms.Form):
    quiz_name = forms.CharField(label="Quiz Name", max_length=100, required=True)
    '''
    def __init__(self, *args, **kwargs):
        teacher_id = kwargs.pop('teacher_id', None)
        super(QuizForm, self).__init__(*args, **kwargs)
        if teacher_id:
            self.fields['school_class'].queryset = SchoolClass.objects.filter(teacher_id=teacher_id)
    school_class = forms.ModelChoiceField(queryset=SchoolClass.objects.none(), label="School Class", required=True)
    '''
    school_class = forms.ModelChoiceField(queryset=SchoolClass.objects.all(), label="School Class", required=True)
    teacher = forms.CharField(label="Teacher", max_length=100, required=True)
    due_date = forms.DateField(label="Due Date", required=True)


class QuizQuestionForm(forms.Form):
    subtopics = forms.MultipleChoiceField(choices=SUBTOPICS, required=True, widget=forms.CheckboxSelectMultiple)
    number_of_questions = forms.IntegerField(label="Number of Questions", required=True)

