import math
import argparse

def is_prime(n):
    """Check if a number is prime."""
    if n <= 1:
        return False
    elif n == 2:
        return True
    elif n % 2 == 0:
        return False
    else:
        # Check odd number divisors since even numbers greater than 2 are not prime.
        for i in range(3, int(math.sqrt(n)) + 1, 2):  # Check odd divisors up to √n because all factors wouldv'e been found already. 
            if n % i == 0:
                return False
    # If no divisors found, it is prime.
    return True

def main():
    parser = argparse.ArgumentParser(description="Check if a number is prime.")
    parser.add_argument("number", type=int, help="The number to check for primality")
    args = parser.parse_args()
    args = parser.parse_args()
 
    if is_prime(args.number):
        print(f"{args.number} is prime ✅")
    else:
        print(f"{args.number} is not prime ❌")

if __name__ == "__main__":
    main()