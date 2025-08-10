class MathOperations:
    def factorial(self, n):
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result

math = MathOperations()
print("Factorial of 5:", math.factorial(5))