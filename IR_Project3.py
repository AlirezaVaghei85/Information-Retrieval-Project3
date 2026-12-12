import os
import math
import time
from collections import deque
import pickle
import bisect
import nltk
"""nltk.download('all')"""
# from pympler import asizeof
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.stem import WordNetLemmatizer
import string


"""
import nltk
from nltk.corpus import reuters
from nltk.tokenize import word_tokenize
# download resources (only once)
nltk.download('reuters')
nltk.download('punkt')
nltk.download('punkt_tab')

data = []

for doc_id in reuters.fileids():
    text = reuters.raw(doc_id)          # get raw text
    tokens = word_tokenize(text)        # tokenize using NLTK
    data.append((doc_id, tokens))       # (doc_id, tokens)

with open("data.pkl", "wb") as f:
    pickle.dump(data, f)

print('First document id',data[0][0])
print('First document tokens',data[0][1])
print('Total number of documents',len(data))

"""


with open("data.pkl", "rb") as f:
    data = pickle.load(f)


invertedIndex = {}  # {"ASIAN" : ["test/14826" , "test/14828" , ...]}

doc_dict = {}  # {"test/14826" : ["ASIAN" , "IS" , ....]}

wt = {}  # {"ASIAN" : {"test/14826"  : 5
#                      "test/14828"  : 1
#                       query        : 1 }
#          }

normalize = {}  # {"test/14826" : { "T1" = n1 , "T2" = n2}
#                   query       : { "T1" = n1 , "T2" = n2}
#                 }


stopwords = set(stopwords.words('english'))
list20 = []
list50 = []
termSorted = []


def build_doc_dictionary():
    for docid, tockens in data:
        doc_dict[docid] = []
        doc_dict[docid] = tockens


def build_inverted_index():
    for docId, terms in data:
        for term in terms:
            if term not in invertedIndex:
                invertedIndex[term] = {}
                invertedIndex[term]["Doc_List"] = []
            if docId not in invertedIndex[term]["Doc_List"]:
                bisect.insort(invertedIndex[term]["Doc_List"], docId)


def build_wt_matrix(query: str):
    for term in invertedIndex:
        wt[term] = {}
        df = len(invertedIndex[term]["Doc_List"]) + query.count(term)
        for doc in invertedIndex[term]["Doc_List"]:
            tf = doc_dict[doc].count(term)
            wt[term][doc] = math.log10(1 + tf) * math.log10(len(data) / df)
        if term in query:
            tf = query.count(term)
            wt[term][query] = math.log10(1 + tf) * math.log10(len(data) / df)


def normalization(query: str):
    for doc in doc_dict:
        document_length = 0
        for term in set(doc_dict[doc]):
            document_length += wt[term][doc]**2
        document_length = math.sqrt(document_length)

        normalize[doc] = {}
        for term in set(doc_dict[doc]):
            normalize[doc][term] = wt[term][doc] / \
                document_length if document_length > 0 else 0

    query_words = query.split()
    query_length = 0
    for term in set(query_words):
        if term in wt and query in wt[term]:
            query_length += wt[term][query]**2

    query_length = math.sqrt(query_length)

    normalize[query] = {}
    for term in set(query_words):
        if term in wt and query in wt[term]:
            normalize[query][term] = wt[term][query] / \
                query_length if query_length > 0 else 0


def cosine_simularity(query: str, doc: str):
    cosine = 0
    query_words = query.split()

    for term in set(query_words):
        if term in normalize[query] and term in normalize[doc]:
            cosine += normalize[doc][term] * normalize[query][term]

    return cosine


def format_time(seconds):
    """Simple time formatter"""
    if seconds < 0.001:
        return f"{seconds * 1000000:.1f} μs"
    elif seconds < 1:
        return f"{seconds * 1000:.1f} ms"
    elif seconds < 60:
        return f"{seconds:.4f} s"
    else:
        return f"{seconds / 60:.4f} min"


os.system('cls')
build_doc_dictionary()
build_inverted_index()


def main(query: str):
    start_time = time.perf_counter()
    build_wt_matrix(query)
    normalization(query)
    score_vector = {}
    for doc in doc_dict:
        score_vector[doc] = cosine_simularity(query, doc)
    sorted_scores = {k: v for k, v in sorted(
        score_vector.items(), key=lambda item: item[1])}

    last_10 = deque(sorted_scores.items(), maxlen=10)
    for doc, score in last_10:
        print(f"docID: {doc}  Score: {score}")
    end_time = time.perf_counter()
    print(f"time of search: {format_time(end_time - start_time)}")
    print(f"Query Length: {len(query.split())}")
    print()


print("Query 1: oil price increase in international markets")
main("oil price increase in international markets")
print("Query 2: bank mergers and acquisition news")
main("bank mergers and acquisition news")
print("Query 3: U.S. interest rate policy changes")
main("U.S. interest rate policy changes")
print("Query 4: agricultural wheat production forecasts")
main("agricultural wheat production forecasts")
print("Query 5: economic growth in Asia during 1980s")
main("economic growth in Asia during 1980s")
print("Query 6: gold trading and mining companies")
main("gold trading and mining companies")
print("Query 7: export regulations for electronics industry")
main("export regulations for electronics industry")
print("Query 8: stock market crash predictions")
main("stock market crash predictions")
print("Query 9: currency exchange fluctuations in Europe")
main("currency exchange fluctuations in Europe")
print("Query 10: trade agreements between Japan and the U.S.")
main("trade agreements between Japan and the U.S.")

"""
x=input("query:")
print(x,":")
normal()
print("Normal:")
query(x)
invertedIndex.clear()
print("-------------------------------")
#
#
lowercasing()
print("Lowercasing:")
x2=x.lower()
query(x2)
invertedIndex.clear()
print("-------------------------------")
#
#
stopewordsRemoval20()
print("StpwordsRemoval:")
query(x)
invertedIndex.clear()
print("-------------------------------")
#
#
stopewordsRemoval50()
print("StopwordsRemoval")
query(x)
invertedIndex.clear()
print("-------------------------------")
#
#
stemming()
print("Stemming:")

query(x)
invertedIndex.clear()
print("-------------------------------")
#
#
lemmatization()
print("Lemmatization:")
query(x)
invertedIndex.clear()
print("-------------------------------")
#
#
lossypruning()
print("Lossy Pruning:")
query(x)
invertedIndex.clear()
print("-------------------------------")
#
#
keeptop()
print("Keep top-k terms:")
query(x)
invertedIndex.clear()
print("-------------------------------")
#
#
punctuations_number()
print("Removing punctuation and number:")
query(x)
"""


"""normal()

print("Normal:")
Index=asizeof.asizeof(invertedIndex)
print("Size of Index",Index, sep=":")
termsize = sum(asizeof.asizeof(term) for term in invertedIndex.keys())
print("Size of Term", termsize , sep=":")
postingsize = sum(asizeof.asizeof(posting) for posting in invertedIndex.values())
print("Size of Postings", postingsize , sep=":")
numterms = len(invertedIndex)
print("Terms",numterms,sep=":")
numpostings = sum(len(postings) for postings in invertedIndex.values())
print("Posting",numpostings,sep=":")
invertedIndex.clear()
print("-------------------------------")
#
#
lowercasing()
print("Lowercasing:")
sizes(Index,termsize,postingsize)
invertedIndex.clear()
print("-------------------------------")
#
#
stopewordsRemoval20()
print("StopwordsRemoval(20):")
sizes(Index,termsize,postingsize)
invertedIndex.clear()
print("-------------------------------")
#
#
stopewordsRemoval50()
print("StopwordsRemoval(50):")
sizes(Index,termsize,postingsize)
invertedIndex.clear()
print("-------------------------------")
#
#
stemming()
print("Stemming:")
sizes(Index,termsize,postingsize)
invertedIndex.clear()
print("-------------------------------")
#
#
lemmatization()
print("Lemmatization:")
sizes(Index,termsize,postingsize)
invertedIndex.clear()
print("-------------------------------")
#
#
lossypruning()
print("Lossy pruning:")
sizes(Index,termsize,postingsize)
invertedIndex.clear()
print("-------------------------------")
#
#
print("Keep toop-k terms:")
keeptop()
sizes(Index,termsize,postingsize)
invertedIndex.clear()
print("-------------------------------")
#
#
print("Removing punctuation and number")
punctuations_number()
sizes(Index,termsize,postingsize)
"""
"""
print("Size of Index:",asizeof.asizeof(invertedIndex)/1024**2,sep=":")
termsize = sum(asizeof.asizeof(term) for term in invertedIndex.keys())
print("Size of Term:",termsize//1024**2,sep=":")
postingsize = sum(asizeof.asizeof(posting)for posting in invertedIndex.values())
print("Size of Postings",postingsize//1024**2)
"""
