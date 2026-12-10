

# Problem : "Implement Trie II - Support word count and Erase"

# Description:

#       Design a class Trie that works like a smart dictionary. It should support 4 operations:
#               1) Insert a word into the dictionary.
#               2) count how many times a specific word has been added.
#               3) count how many words start with a given prefix.
#               4) Erase (remove) one occurrence of a word.


# ==============================================================



class TrieNode :
    def __init__(self):
        self.children = {}
        self.wordcount = 0
        self.prefixcount = 0
        
class Trie:
    def __init__(self):
        self.root = TrieNode()
        
    def insert (self,word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
            node.prefixcount += 1
        node.wordcount += 1
        
    def countWordsEqualTo(self,word):
        node = self.root
        for char in word:
            if char not in node.children:
                return 0
            node = node.children[char]
        return node.wordcount

    def countWordsStartingWith(self,prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return 0
            node = node.children[char]
        return node.prefixcount
    
    def erase(self,word):
        node = self.root
        stack = []
        for char in word:
            if char not in node.children:
                print(f"the word:- (word) does not exist")
                break
            stack.append((node,char))
            node = node.children[char]
            node.prefixcount -= 1
        if node.wordcount == 0:
            return
        node.wordcount -= 1
        for parent, char in stack:
            parent.children[char].prefixcount -= 1
        
        for parent, char in reversed(stack):
            child = parent.children[char]
            if child.prefixcount == 0 and child.wordcount == 0:
                del parent.children[char]
            else:
                break
            
            
trie = Trie()

# Inserting

trie.insert("pavan")
trie.insert("pavan")
trie.insert("pavani")
trie.insert("door")
trie.insert("dog")

print("count of word : ", trie.countWordsEqualTo("pavan"))

print("word Starting with: ", trie.countWordsStartingWith("do"))

print("count of word after erase: ", trie.erase("do"))

print("word Starting with: ", trie.countWordsStartingWith("do"))
    