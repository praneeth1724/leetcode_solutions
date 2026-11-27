class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        product = 1
        add = 0
        while n != 0:
            product=product*(n%10)
            add = add+(n%10)
            n//=10
        print(product,add)
        return product - add
