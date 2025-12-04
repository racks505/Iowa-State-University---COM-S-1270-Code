from myMath import add, subtract, multiply, divide, power, factorial, is_prime, sum_of_digits, gcd, fib, lcm, square_root, abs_diff, log, mod, mean, median, mode, celsius_to_fahrenheit, fahrenheit_to_celsius, inverse, triangular_number

def test_add():
    assert add(1,100) == 101
    assert add(-5,2) == -3
    assert add(0, 5) == 5

def test_subtract():
    assert subtract(100,50) == 50
    assert subtract(50,100) == -50
    assert subtract(50,0) == 50

def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(2, -1) == -2
    assert multiply(2, 0) == 0

def test_divide():
    assert divide(6, 2) == 3
    assert divide(6, -2) == -3
    assert divide(-6, -2) == 3

def test_power():
    assert power(2, 3) == 8
    assert power(2, 0) == 1
    assert power (2, 1) == 2

def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(3) == 6

def test_is_prime():
    assert is_prime(7) == True
    assert is_prime(8) == False
    assert is_prime(1) == False

def test_sum_of_digits():
    assert sum_of_digits(123) == 6
    assert sum_of_digits(2) == 2
    assert sum_of_digits(232) == 7

def test_gcd():
    assert gcd(8, 12) == 4
    assert gcd(15, 5) == 5
    assert gcd(21, 14) == 7

def test_fib():
    assert fib(0) == 0
    assert fib(1) == 1
    assert fib(2) == 1

def test_lcm():
    assert lcm(4, 6) == 12
    assert lcm(3, 5) == 15
    assert lcm(10, 15) == 30

def test_square_root():
    assert square_root(25) == 5
    assert square_root(1) == 1
    assert square_root(16) == 4

def test_abs_diff():
    assert abs_diff(5,3) == 2
    assert abs_diff(-5,3) == 8
    assert abs_diff(1,1) == 0

def test_log():
    assert log(1000) == 3
    assert log(100) == 2
    assert log(10) == 1

def test_mod():
    assert mod(10,3) == 1
    assert mod(6, 3) == 0
    assert mod(1, 1) == 0

def test_mean():
    assert mean([2,4,6]) == 4
    assert mean([1,1,1]) == 1
    assert mean([1,2,3]) == 2

def test_median():
    assert median([1, 3, 2]) == 2
    assert median([4, 2, 1, 3]) == 2.5
    assert median([10, 10, 10, 10]) == 10

def test_mode():
    assert mode([1, 2, 2, 3]) == 2
    assert mode([5, 5, 1, 2, 5, 3]) == 5
    assert mode([7, 7, 7, 8, 8]) == 7

def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(100) == 212
    assert celsius_to_fahrenheit(-40) == -40

def test_fahrenheit_to_celsius():
    assert fahrenheit_to_celsius(32) == 0
    assert fahrenheit_to_celsius(212) == 100
    assert fahrenheit_to_celsius(-40) == -40

def test_inverse():
    assert inverse(2) == 0.5
    assert inverse(4) == 0.25
    assert inverse(-5) == -0.2

def test_triangular_number():
    assert triangular_number(1) == 1
    assert triangular_number(3) == 6
    assert triangular_number(5) == 15




