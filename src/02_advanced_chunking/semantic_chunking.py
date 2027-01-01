from collections import Counter
from math import sqrt
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))

DOC_DIR = ROOT / "data" / "input" / "documents"

FALLBACK = """NovaFlow indexes workflow knowledge for semantic search. It uses dense
representations to match related language. Administrators can tune index refresh
intervals. TechNova also offers NovaSecure access controls. NovaSecure assigns roles
to teams and audits document access. Billing is calculated monthly per workspace."""


def load_text() -> str:
    """Load the sample topic-shifting text.

    Returns:
        Text used by the semantic chunking example.
    """    
    return FALLBACK


def words(text : str) -> Counter:
    return Counter(re.findall(f'[a-z]{3,}',text.lower()))


    # Convert text to lowercase, then find only alphabetic words with at least 3 chars.
        # Example: "Lets play cricket on Sunday" -> [word1, word2, word3]
        # Returns a Counter(...) obj -> counts how many times each word appears.
    # text = "Python is great. Python is powerful."

    # print(words(text))



def cosine(left: Counter, right: Counter) -> float:

    # Calculate dot product
    common = 0

    for key in left.keys() & right.keys():
        common += left[key] * right[key]
        # Add up the shared word counts between the two sentences.
        # left = Counter({"search": 2, "security": 1})
        # right = Counter({"search": 1, "security": 2})
        # common = (2*1)+(1*2) = 4

    # Calculate left magnitude
    total = 0

    for value in left.values():
        product = value * value
        total += product

    norm_l = sqrt(total)

    # Calculate right magnitude
    total = 0

    for value in right.values():
        product = value * value
        total += product

    norm_r = sqrt(total)
    # Compute the length (magnitude) of sentence A'a word vector.
    # To measure that how large the word-frequency vector is.
    # Ex:
    # left = Counter({"search": 2, "security": 1})
    # left.values() = [2, 1]
    # norm_l = (2*2) + (1*1) = sqrt(5)


    # Calculate cosine similarity
    if norm_l == 0 or norm_r == 0:
        return 0.0

    return common / (norm_l * norm_r)




def semantic_chunks(text :str, threshold : float = 0.08) -> list[str]:
    """Group neighboring sentences with similar wording.

    Args:
        text: Document text to split.
        threshold: Minimum similarity needed to join sentences.

    Returns:
        Semantically grouped text chunks.
    """ 
    sentences = []
    for s in re.split(r"(?<=[.!?])\s+", text):
        if s.strip():
            sentences.append(s)
        # Example: "A. B. C." -> ["A.", "B.", "C."]

    chunks = []
    if sentences:
        chunks.append([sentences[0]])
     # Start the first chunk with the first sentence, if there are no sentences, keep an empty list.


    for previous,sentence in zip(sentences,sentences[1:]):
        score = cosine(words(previous),words(sentence))
        decision = 'join' if score>=threshold else 'split'
        print(f'[boundary] simlarity = {score:.2f} -> {decision} : {sentence[:55]}') 

        if decision == 'join':
            chunks[-1].append(sentence)
        else:
            chunks.append([sentence])

    result = []

    for chunk in chunks:
        text = ' '.join(chunk)
        result.append(text)

    return result


def main():
    text = load_text()
    print(f'[Load] {len(text)} characters')
    chunks = semantic_chunks(text)
    print(f'[result] {len(chunks)} semantic chunks')

if __name__ == '__main__':
    main()





        
        
        
        
     
                                       


                                    

                                       
                                          



