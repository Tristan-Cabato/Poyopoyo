# The censorship is killing me man
import re

def detect_words(paragraph, words_to_detect):
    normalized_paragraph = re.sub(r"[^\w\s]", "", paragraph.lower())
    normalized_paragraph = normalized_paragraph.replace(" ", "")

    detected = []
    for word in words_to_detect:
        if word in normalized_paragraph:
            matches = re.finditer(word, normalized_paragraph)
            for match in matches:
                detected.append((match.start(), word))  
    detected.sort()
    detected_order = [word for _, word in detected]

    return detected_order

words_to_detect = [
    "ream", "tit", "lesbian", "lezbian", "gay", "tar", "chu", "nig",
    "spicy", "rap", "ass", "fuck", "shit", "butt", "sex", "porn", "bitch"
]
paragraph = "Niigo situation recap so far, most recent release was Mafuyu running away. Mafuyu creates a huge bathtub in the SEKAI"

detected_words = detect_words(paragraph, words_to_detect)
print("Words detected in order:", detected_words)
