class Solution:
    def discountPrices(self, sentence: str, discount: int) -> str:
        words = sentence.split()

        for i, word in enumerate(words):

            if word[0] == '$' and len(word) > 1 and word[1:].isdigit():

                price = int(word[1:])
                new_price = price * (100 - discount) / 100

                words[i] = f"${new_price:.2f}"

        return " ".join(words)    