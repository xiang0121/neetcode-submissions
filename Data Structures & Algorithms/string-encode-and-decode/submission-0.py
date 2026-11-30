class Solution:
        
    def encode(self, strs: List[str]) -> str:
        enc = ""
        for s in strs:
            enc = enc + str(len(s)) + "#" + s
        
        return enc

    def decode(self, s: str) -> List[str]:
        i = 0
        num = ""
        dec = []
        while i < len(s):
            if s[i] == "#":
                word = ""
                length = int(num)
                num = ""
                for k in range(i+1, i+length+1):
                    word += s[k]
                dec.append(word)
                i += length + 1
            else:
                num += s[i]
                i += 1
        return dec

