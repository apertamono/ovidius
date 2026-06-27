import os
# match-case loop requires Python 3.10
# regex library not needed yet
# Windows file paths are used
# Tabs used for indentation

# PARAMETERS:
# TODO 1. Number of words in selected phrases. Recommended: 4 to 7.
# TODO 2. Select top number of phrases (N), percentage (P) or score (S).
# TODO 3. Which number, percentage or score?
# TODO 4. Optional: Corpus text file, if not the default
# TODO later: # 5. Optional: Language for language-specific scores

# STAGES:
# 1. Read and split corpus
# 2. Phrase sampling
# 3. Letter scores
# 4. Average letter score
# 5. Ranking

# 1. Read and split corpus
# 1.1. Open and read
fileobject = open("testcorpus\\Frankenstein.txt", errors="ignore") # ignore encoding errors
corpusfile = fileobject.read()

# 1.2. Remove punctuation except period
# Removed most of this, because it wasn't necessary
corpustext = (
	corpusfile.replace(",", "") # Split at commas too? Then replace them with periods.
	.replace("\'", "") # Contractions might be misspelled when you remove the apostrophe; regexp preprocessing needed
	.replace("\"", "")
	.replace(";", ".")
	.replace(":", ".")
	.replace("?", ".")
	.replace("!", ".")
    .replace("\t", " ")   
    .replace("\n", " ") # Also remove hard line breaks to avoid breaking up sentences # But not for poetry
	.replace("   ", " ")
	.replace("  ", " ") # This should actually be done with regexp
)

# 1.3. Split into sentences
sentencelist = corpustext.split(".")
# Testing
for i in range(len(sentencelist)):
    print(sentencelist[i])
    print(" ")



## TODO:  # 1.4. Split sentences into words

## TODO:  # 2. Phrase sampling

# 3. Letter scores

def naso(letter):
	global nasality
	match letter:
        # nasality values based on suggestions
		case 'C' | 'c' | 'K' | 'k' | 'P' | 'p' | 'Q' | 'q' | 'T' | 't' | 'X' | 'x':
			nasality = 0
		case 'B' | 'b' | 'ç' | 'D' | 'd' | 'F' | 'f' | 'G' | 'g' | 'S' | 's' | 'V' | 'v' | 'Z' | 'z':
			nasality = 1
		case 'h' | 'H' | 'J' | 'j' | 'L' | 'l' | 'R' | 'r' | 'W' | 'w' | 'Y' | 'y':
			nasality = 2
		case 'ä' | 'e' | 'ë' | 'E' | 'é' | 'è' | 'I' | 'i' | 'í' | 'ì' | 'ï' | 'O' | 'ö' | 'o' | 'ó' | 'ò' | 'U' | 'u' | 'ú' | 'ù' | 'ü':
			nasality = 5
		case 'A' | 'a' | 'á' | 'à':
			nasality = 6
		case 'n':
			nasality = 12
		case 'm' | 'ñ':
			nasality = 15
		case 'N':
			nasality = 18
		case 'M':
			nasality = 20
		case _:
			nasality = 1 #default value

# 4. Average letter score
# TODO: Iterate over multiple strings from corpus
	
teststring = "Nanda nam bananen mee"
# teststring = "The poetic function projects the principle of equivalence from the axis of selection onto the axis of combination."
testscore = 0
for i in range(len(teststring)):
	naso(teststring[i])
	testscore = (testscore + nasality)
testscore = int(testscore * 100 / len(teststring)) # Result: scores from ~200 to ~800
print(testscore)

# 5. TODO: Ranking