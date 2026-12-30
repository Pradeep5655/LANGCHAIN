from langchain_community.document_loaders import TextLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

prompt = PromptTemplate(
  template = 'write a summary for the following rap - \n {rap}',
  input_variables=['rap']
)

parser = StrOutputParser()


loader = TextLoader('rap.txt',encoding='utf-8')

docs = loader.load()
print(type(docs))
print(len(docs))
# print(docs[0])
print(type(docs[0]))

chain = prompt | model | parser 

print(chain.invoke({'rap':docs[0].page_content}))