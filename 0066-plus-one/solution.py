class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        number=0
        for num in digits:
            number = (number *10)+num
        number+=1
        plus = [int(d) for d in str(number)]
        return plus
