class TrieNode:

    def __init__(self):
        self.children = {}
        self.isEnd = False

class PrefixTree:

    def __init__(self):
        #graph with chars as node values
        #initialize with nested dictionaries, as well as flag for isEndOfWord
        #ex {a: {t: True, c: False, i: False}}
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        #go down the graph: look at each char in word, if that character not in children for curr letter (starting from root): add it. Regardless of this, then move next root we're looking at to the letter we just looked at
        curr = self.root
        for ch in word:
            if ch not in curr.children: 
                curr.children[ch] = TrieNode() #new node for every next letter
            curr = curr.children[ch] #go to that new node we either just created or looked and saw we already had
        curr.isEnd = True

    def search(self, word: str) -> bool:
        #try to build the word -> find first char in word, then go down the graph trying to complete word,
        #if any fail along the way or we don't reach end, return False
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                return False
            curr = curr.children[ch]
        if curr.isEnd:
            return True
        else:
            return False

    def startsWith(self, prefix: str) -> bool:
        #if we find prefix at the start of a word -> find first char in prefix, try to complete char going down the graph
        curr = self.root
        for ch in prefix:
            if ch not in curr.children:
                return False
            curr = curr.children[ch]

        return True
        