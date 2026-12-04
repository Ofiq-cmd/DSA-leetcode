class Solution:
    def strongPasswordChecker(self, password: str) -> int:

        missing_lower = 1
        missing_upper = 1
        missing_digit = 1

        for c in password:
            if c.islower():
                missing_lower = 0
            elif c.isupper():
                missing_upper = 0
            elif c.isdigit():
                missing_digit = 0

        missing = missing_lower + missing_upper + missing_digit
        n = len(password)

        replace = 0
        one = 0
        two = 0

        i = 2
        while i < n:
            if password[i] == password[i - 1] == password[i - 2]:
                length = 3

                while i + 1 < n and password[i + 1] == password[i]:
                    length += 1
                    i += 1

                replace += length // 3

                if length % 3 == 0:
                    one += 1
                elif length % 3 == 1:
                    two += 1

            i += 1

        if n < 6:
            return max(missing, 6 - n)

        if n <= 20:
            return max(missing, replace)

        delete = n - 20

        use = min(delete, one)
        replace -= use
        delete -= use

        use = min(delete // 2, two)
        replace -= use
        delete -= use * 2

        replace -= delete // 3

        return (n - 20) + max(missing, replace)
