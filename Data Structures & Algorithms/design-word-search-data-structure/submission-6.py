class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isWord = False

# Notes:
    # max 2 dots in a word
    # if we reach a dot, we have to try all possible children and do dfs

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for char in word:
            index = ord(char) - ord('a')
            if not curr.children[index]:
                curr.children[index] = TrieNode()
            curr = curr.children[index]
        curr.isWord = True

    def dfs(self, word: str, node) -> bool:
        curr = node
        for i, char in enumerate(word):
            if char == ".":
                for child in curr.children:
                    if child is not None: # is a TrieNode
                        found = self.dfs(word[i + 1:], child)
                        if found:
                            return True
                return False
            else:
                index = ord(char) - ord('a')
                if not curr.children[index]:
                    return False
                curr = curr.children[index]

        return curr.isWord

    def search(self, word: str) -> bool:
        return self.dfs(word, self.root)


    # root -> d -> o -> g



        
