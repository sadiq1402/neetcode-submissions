class Solution:

    def encode(self, strs: List[str]) -> str:
        if bool(strs) is False:
            return 'empty'
        return "sadiq".join(strs)

    def decode(self, s: str) -> List[str]:
        decoded_str = s.split("sadiq")
        if "empty" in decoded_str:
            decoded_str.remove("empty")
        return decoded_str
