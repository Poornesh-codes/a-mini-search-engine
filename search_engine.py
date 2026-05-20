import math
import re
class Vectorcompare:
    def concordance(self,document):
        count={}
        STOPWORDS = {
            "the","is","a","an","and","of",
            "to","in","on","for","with",
            "this","that","it","as","are"
        }
        document=document.lower()
        document = re.sub(r'[^a-zA-Z0-9 ]', '', document)
        for word in document.split(" "):
            if word in STOPWORDS:
                continue
            elif  word in count:
                count[word]+=1
            else:
                count[word]=1
        return count
    def magnitude(self,concordance):
        total=0
        for count in concordance.values():
            total+=count**2
        return math.sqrt(total)
    def relation(self,con1,con2):
        numerator=0
        for word,count in con1.items():
            if word in con2:
                numerator+=count*con2[word]

        denominator = self.magnitude(con1)*self.magnitude(con2)
        if denominator == 0:
            return 0
        return numerator/denominator
documents = [
    "Python is a powerful programming language used for artificial intelligence",
    "Machine learning enables computers to learn from data",
    "Cybersecurity protects systems from attacks and malware",
    "Search engines use indexing and ranking algorithms",
    "Deep learning uses neural networks with many layers",
    "Cloud computing provides scalable online infrastructure",
    "Data science combines statistics and programming",
    "Computer vision analyzes images and videos",
    "Natural language processing understands human language",
    "Git helps developers manage source code"
]
v=Vectorcompare()
index=[]
for doc in documents:
    index.append(v.concordance(doc))
query=input("search:")
query_con=v.concordance(query)
results=[]
for i in range(len(index)):
    score=v.relation(query_con,index[i])
    if score>0:
        results.append((score,documents[i]))
results.sort(reverse=True)
print("\n Results: \n")
for score,doc in results:
    print(score,"->",doc)