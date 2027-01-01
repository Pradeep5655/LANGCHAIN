from langchain_text_splitters import CharacterTextSplitter

from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('fastapi.pdf')

# text = """Naam bhi lage mythical
# Umbilical cord pe mic ka jack karun main rap
# Booth mein lagun main smooth criminal
# Too clinical through syllabus
# Yeh to saare haare aur hua main bruise minimal
# Nikalun jaloos Belarus se door Senegal
# Dakaar maarun kha ke yeh rapper hai too edible
# Sunta hoon sab to tu banana na mistake
# Aane wali peedhi bhi sunegi mere kisse
# Jo bhi bole mere gaane chale saare diss se
# Woh khud chale ban’ne reality show ke hisse
# """

docs = loader.load()

splitter = CharacterTextSplitter(
  chunk_size = 200,
  chunk_overlap = 0,
  separator=''
)

# result = splitter.split_text(text)
result = splitter.split_documents(docs)

print(result[1])