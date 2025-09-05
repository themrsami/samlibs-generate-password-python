#!/usr/bin/env python3
"""
Comprehensive test suite for samlibs-generate-password Python library
"""

import sys
import os
import time
import re
from typing import List, Union

# Add the package to the path for testing
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from samlibs_generate_password import generate_password, generate_password_dict


def run_test(test_name: str, test_function) -> bool:
    """Run a single test and report results"""
    global tests_passed, tests_total
    tests_total += 1
    
    print(f"{tests_total}. {test_name}:")
    try:
        result = test_function()
        if result:
            tests_passed += 1
            print("   ✅ Test passed\n")
            return True
        else:
            print("   ❌ Test failed\n")
            return False
    except Exception as error:
        print(f"   ❌ Test failed with error: {error}\n")
        return False


def test_default_generation() -> bool:
    """Test default password generation"""
    password = generate_password()
    print(f"   Generated: {password}")
    print(f"   Length: {len(password)}")
    return len(password) == 12 and isinstance(password, str)


def test_custom_length() -> bool:
    """Test custom length (20 characters)"""
    password = generate_password(length=20)
    print(f"   Generated: {password}")
    print(f"   Length: {len(password)}")
    return len(password) == 20


def test_multiple_passwords() -> bool:
    """Test multiple passwords (quantity: 5)"""
    passwords = generate_password(length=8, quantity=5)
    print(f"   Generated: {passwords}")
    print(f"   Count: {len(passwords)}")
    return isinstance(passwords, list) and len(passwords) == 5 and all(len(p) == 8 for p in passwords)


def test_lowercase_only() -> bool:
    """Test only lowercase letters"""
    password = generate_password(
        length=15,
        lowercase=True,
        uppercase=False,
        numbers=False,
        special=False
    )
    print(f"   Generated: {password}")
    has_only_lowercase = re.match(r'^[a-z]+$', password) is not None
    print(f"   Contains only lowercase: {has_only_lowercase}")
    return has_only_lowercase and len(password) == 15


def test_uppercase_only() -> bool:
    """Test only uppercase letters"""
    password = generate_password(
        length=12,
        lowercase=False,
        uppercase=True,
        numbers=False,
        special=False
    )
    print(f"   Generated: {password}")
    has_only_uppercase = re.match(r'^[A-Z]+$', password) is not None
    print(f"   Contains only uppercase: {has_only_uppercase}")
    return has_only_uppercase and len(password) == 12


def test_numbers_only() -> bool:
    """Test numbers only"""
    password = generate_password(
        length=10,
        lowercase=False,
        uppercase=False,
        numbers=True,
        special=False
    )
    print(f"   Generated: {password}")
    has_only_numbers = re.match(r'^[0-9]+$', password) is not None
    print(f"   Contains only numbers: {has_only_numbers}")
    return has_only_numbers and len(password) == 10


def test_special_only() -> bool:
    """Test special characters only"""
    password = generate_password(
        length=8,
        lowercase=False,
        uppercase=False,
        numbers=False,
        special=True
    )
    print(f"   Generated: {password}")
    has_only_special = re.match(r'^[!@#$%^&*()_+\-=\[\]{}|;:,.<>?]+$', password) is not None
    print(f"   Contains only special chars: {has_only_special}")
    return has_only_special and len(password) == 8


def test_mixed_character_sets() -> bool:
    """Test mixed character sets (lowercase + numbers)"""
    password = generate_password(
        length=16,
        lowercase=True,
        uppercase=False,
        numbers=True,
        special=False
    )
    print(f"   Generated: {password}")
    has_mixed = re.match(r'^[a-z0-9]+$', password) is not None
    has_lower = re.search(r'[a-z]', password) is not None
    has_number = re.search(r'[0-9]', password) is not None
    print(f"   Valid format: {has_mixed}, Has lowercase: {has_lower}, Has numbers: {has_number}")
    return has_mixed and len(password) == 16


def test_character_exclusion() -> bool:
    """Test character exclusion"""
    password = generate_password(
        length=30,
        exclude=['0', 'O', 'l', '1', 'I']
    )
    print(f"   Generated: {password}")
    has_excluded_chars = re.search(r'[0Ol1I]', password) is not None
    print(f"   Contains excluded chars: {has_excluded_chars}")
    return not has_excluded_chars and len(password) == 30


def test_large_exclusion_list() -> bool:
    """Test large exclusion list"""
    password = generate_password(
        length=20,
        exclude=['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U', '0', '1', '2']
    )
    print(f"   Generated: {password}")
    has_excluded_chars = re.search(r'[aeiouAEIOU012]', password) is not None
    print(f"   Contains excluded chars: {has_excluded_chars}")
    return not has_excluded_chars and len(password) == 20


def test_minimum_length() -> bool:
    """Test minimum length (1 character)"""
    password = generate_password(length=1)
    print(f"   Generated: {password}")
    print(f"   Length: {len(password)}")
    return len(password) == 1 and isinstance(password, str)


def test_large_length() -> bool:
    """Test large length (100 characters)"""
    password = generate_password(length=100)
    print(f"   Generated: {password[:50]}... (showing first 50 chars)")
    print(f"   Length: {len(password)}")
    return len(password) == 100


def test_single_password_return() -> bool:
    """Test single password return type"""
    password = generate_password(quantity=1)
    print(f"   Generated: {password}")
    print(f"   Type: {type(password).__name__}")
    return isinstance(password, str)


def test_multiple_passwords_return() -> bool:
    """Test multiple passwords return type"""
    passwords = generate_password(quantity=2)
    print(f"   Generated: {passwords}")
    print(f"   Type: {type(passwords).__name__}")
    return isinstance(passwords, list) and len(passwords) == 2


def test_error_no_character_sets() -> bool:
    """Test error handling (no character sets)"""
    try:
        generate_password(
            lowercase=False,
            uppercase=False,
            numbers=False,
            special=False
        )
        return False  # Should not reach here
    except ValueError as error:
        print(f"   Error caught: {error}")
        return str(error) == 'At least one character set must be enabled'


def test_error_invalid_length() -> bool:
    """Test error handling (invalid length: 0)"""
    try:
        generate_password(length=0)
        return False  # Should not reach here
    except ValueError as error:
        print(f"   Error caught: {error}")
        return str(error) == 'Password length must be at least 1'


def test_error_negative_length() -> bool:
    """Test error handling (negative length)"""
    try:
        generate_password(length=-5)
        return False  # Should not reach here
    except ValueError as error:
        print(f"   Error caught: {error}")
        return str(error) == 'Password length must be at least 1'


def test_error_invalid_quantity() -> bool:
    """Test error handling (invalid quantity: 0)"""
    try:
        generate_password(quantity=0)
        return False  # Should not reach here
    except ValueError as error:
        print(f"   Error caught: {error}")
        return str(error) == 'Quantity must be at least 1'


def test_error_invalid_exclude() -> bool:
    """Test error handling (invalid exclude parameter)"""
    try:
        generate_password(exclude='not-a-list')
        return False  # Should not reach here
    except ValueError as error:
        print(f"   Error caught: {error}")
        return str(error) == 'Exclude must be a list'


def test_error_all_excluded() -> bool:
    """Test error handling (all characters excluded)"""
    try:
        generate_password(
            length=5,
            lowercase=True,
            uppercase=False,
            numbers=False,
            special=False,
            exclude=list('abcdefghijklmnopqrstuvwxyz')
        )
        return False  # Should not reach here
    except ValueError as error:
        print(f"   Error caught: {error}")
        return str(error) == 'No characters available after exclusion'


def test_performance() -> bool:
    """Test performance (10,000 passwords)"""
    start_time = time.time()
    passwords = generate_password(length=12, quantity=10000)
    end_time = time.time()
    duration = (end_time - start_time) * 1000  # Convert to milliseconds
    
    print(f"   Generated 10,000 passwords in {duration:.2f}ms")
    print(f"   Average: {duration/10000:.4f}ms per password")
    print(f"   Count: {len(passwords)}")
    return len(passwords) == 10000 and duration < 5000  # Should be fast


def test_randomness() -> bool:
    """Test randomness (uniqueness)"""
    passwords = generate_password(length=16, quantity=1000)
    unique_passwords = set(passwords)
    unique_count = len(unique_passwords)
    duplicate_count = len(passwords) - unique_count
    
    print(f"   Generated: 1000 passwords")
    print(f"   Unique: {unique_count}")
    print(f"   Duplicates: {duplicate_count}")
    print(f"   Uniqueness rate: {unique_count/1000*100:.2f}%")
    return unique_count > 990  # Should have very few duplicates


def test_dict_api() -> bool:
    """Test dictionary API (Node.js style)"""
    password = generate_password_dict({
        'length': 15,
        'uppercase': True,
        'lowercase': True,
        'numbers': False,
        'special': False
    })
    print(f"   Generated: {password}")
    has_only_letters = re.match(r'^[a-zA-Z]+$', password) is not None
    print(f"   Contains only letters: {has_only_letters}")
    return has_only_letters and len(password) == 15


def test_empty_exclude() -> bool:
    """Test empty exclude list"""
    password = generate_password(exclude=[])
    print(f"   Generated: {password}")
    return len(password) == 12


def test_none_exclude() -> bool:
    """Test None exclude parameter"""
    password = generate_password(exclude=None)
    print(f"   Generated: {password}")
    return len(password) == 12


if __name__ == "__main__":
    print("🔐 Comprehensive Testing for samlibs-generate-password Python library...\n")
    
    tests_passed = 0
    tests_total = 0
    
    # Run all tests
    test_functions = [
        ("Default password generation", test_default_generation),
        ("Custom length (20 characters)", test_custom_length),
        ("Multiple passwords (quantity: 5)", test_multiple_passwords),
        ("Only lowercase letters", test_lowercase_only),
        ("Only uppercase letters", test_uppercase_only),
        ("Numbers only", test_numbers_only),
        ("Special characters only", test_special_only),
        ("Mixed character sets (lowercase + numbers)", test_mixed_character_sets),
        ("Character exclusion (exclude 0, O, l, 1, I)", test_character_exclusion),
        ("Large exclusion list", test_large_exclusion_list),
        ("Minimum length (1 character)", test_minimum_length),
        ("Large length (100 characters)", test_large_length),
        ("Single password return type", test_single_password_return),
        ("Multiple passwords return type", test_multiple_passwords_return),
        ("Error handling (no character sets)", test_error_no_character_sets),
        ("Error handling (invalid length: 0)", test_error_invalid_length),
        ("Error handling (negative length)", test_error_negative_length),
        ("Error handling (invalid quantity: 0)", test_error_invalid_quantity),
        ("Error handling (invalid exclude parameter)", test_error_invalid_exclude),
        ("Error handling (all characters excluded)", test_error_all_excluded),
        ("Performance test (10,000 passwords)", test_performance),
        ("Randomness test (uniqueness)", test_randomness),
        ("Dictionary API (Node.js style)", test_dict_api),
        ("Empty exclude list", test_empty_exclude),
        ("None exclude parameter", test_none_exclude),
    ]
    
    for test_name, test_func in test_functions:
        run_test(test_name, test_func)
    
    # Final results
    print("=" * 60)
    print("🏁 COMPREHENSIVE TEST RESULTS:")
    print(f"   Tests Passed: {tests_passed}/{tests_total}")
    print(f"   Success Rate: {tests_passed/tests_total*100:.2f}%")
    
    if tests_passed == tests_total:
        print("\n🎉 ALL TESTS PASSED! Python library is production-ready!")
        print("\n📦 Ready for publishing:")
        print("   1. pip install build twine")
        print("   2. python -m build")
        print("   3. python -m twine upload dist/*")
    else:
        print("\n⚠️  Some tests failed. Please review and fix issues before publishing.")
    
    sys.exit(0 if tests_passed == tests_total else 1)