class Solution:

    def encode(self, strs: List[str]) -> str:
        if bool(strs) is False:
            return "empty"
        encoded_string = "sadiq".join(strs)
        # print(encoded_string)
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_string = s.split("sadiq")
        if "empty" in decoded_string:
            decoded_string.remove("empty")
        return decoded_string

    