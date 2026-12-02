class Solution:
    def simplifiedFractions(self, n: int) -> List[str]:
        result = []
        
        for denom in range(2, n + 1):
            for numer in range(1, denom):
                if gcd(numer, denom) == 1:
                    result.append(f"{numer}/{denom}")
        
        return result