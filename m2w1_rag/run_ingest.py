from rag.ingest import ingest_folder; 
from rag.chunk import count_tokens; 
from langchain_text_splitters import RecursiveCharacterTextSplitter; 
docs = ingest_folder('data'); 
m = [d for d in docs if d.metadata['source']=='mayor-statement.md'][0]; 
s = RecursiveCharacterTextSplitter(chunk_size=50, chunk_overlap=0, length_function=count_tokens, separators=['\n\n','\n','. ',' ','']); 
[print(f'chunk {i} ({count_tokens(p)} tok):', repr(p[-55:])) for i,p in enumerate(s.split_text(m.text))]