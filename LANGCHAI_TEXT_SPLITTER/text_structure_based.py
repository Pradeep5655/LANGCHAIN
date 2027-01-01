from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """Naam bhi lage mythical
Umbilical cord pe mic ka jack karun main rap
Booth mein lagun main smooth criminal
Too clinical through syllabus
Yeh to saare haare aur hua main bruise minimal
Nikalun jaloos Belarus se door Senegal
Dakaar maarun kha ke yeh rapper hai too edible
Sunta hoon sab to tu banana na mistake
Aane wali peedhi bhi sunegi mere kisse
Jo bhi bole mere gaane chale saare diss se
Woh khud chale ban’ne reality show ke hisse
"""

# Initialize the splitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=0,
)

# Perform the split
chunks = splitter.split_text(text)

print(len(chunks))
print(chunks)