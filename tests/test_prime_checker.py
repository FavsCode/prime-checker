from prime_checker import is_prime

def test_small_primes():
    assert is_prime(2)
    assert is_prime(3)
    assert is_prime(5)

def test_small_nonprimes():
    assert not is_prime(1)
    assert not is_prime(4)
    assert not is_prime(9)

def test_large_prime():
    assert is_prime(97)

def test_large_nonprime():
    assert not is_prime(100)