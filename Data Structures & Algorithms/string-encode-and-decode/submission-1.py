class Solution:

    def encode(self, strs: List[str]) -> str:
        pieces = [f"{len(i)}#{i}" for i in strs]
        res = "".join(pieces)
        return res

    def decode(self, s: str) -> List[str]:
        arr=[]
        i=0
        while i<len(s):
            j = s.find('#', i)
        
            # The length is the number between i and j
            length = int(s[i:j])
            
            # Start after the '#' (j+1) and go for 'length' characters
            string = s[j+1 : j+1+length]
            arr.append(string)
        
            i = j + 1 + length
        return arr

