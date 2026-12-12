class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string: List[str] = []
        for string in strs:
            count_char = len(string)
            encode_function = f"{count_char}#{string}"
            encoded_string.append(encode_function)
        return "".join(encoded_string)

    def decode(self, s: str) -> List[str]:
        decoded_strings: List[str] = []
        i = 0
        while i < len(s):
            hash_idx = s.find("#",i)
            length = int(s[i:hash_idx])
            start = hash_idx + 1
            end = start + length
            decoded_strings.append(s[start:end])
            i = end
        return decoded_strings
            