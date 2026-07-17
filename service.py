import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.chat_message_histories import SQLChatMessageHistory

load_dotenv()

# ==========================================
# TODO Level 1 : LLM Wrapper
# Inisialisasi Model LLM 
client = genai.Client(api_key=os.getenv("FIXME"))
model_id = 'FIXME'

# Inisialisasi Model Embedding
embeddings_model = GoogleGenerativeAIEmbeddings(
    model="models/FIXME",
)

# ==========================================
# TODO Level 2: RAG (Retrieval-Augmented Generation) / Knowledge
# ==========================================
# def ingest_data():
#     loader = TextLoader("FIXME")
#     documents = loader.load()
#     text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
#     docs = text_splitter.split_documents(documents)
    
#     Chroma.from_documents(docs, embeddings_model, persist_directory="./chroma_db")
#     return {"message": "Data berhasill di-ingest"}


# ==========================================
# TODO Level 3: Menyiapkan Tools & Grounding 
# ==========================================
# def cek_stok_menu(nama_menu: str) -> str:
#     """Mengecek ketersediaan stok menu secara real-time dari database dapur kafe."""
#     stok_db = {
#         "matcha latte": 0,
#         "kopi susu aren": 15,
#         "roti bakar": 5
#     }
#     menu_diminta = nama_menu.lower()
#     for menu, stok in stok_db.items():
#         if menu in menu_diminta:
#             if stok > 0:
#                 return f"Stok {nama_menu} tersedia sebanyak {stok} porsi."
#             else:
#                 return f"Maaf, stok {nama_menu} sedang habis hari ini."
#     return f"Stok untuk {nama_menu} tidak tercatat di sistem kami."

# Opsi 1: Menggunakan Custom Function Calling
# tools = [FIXME]

# # Opsi 2: Menggunakan Google Search Grounding
# # tools = [types.Tool(google_search=types.GoogleSearch())]

# ==========================================
# TODO 4: Setup Memory & Binding 
# (Fokus Level 3)
# ==========================================
# config = types.GenerateContentConfig(
#     tools=tools,
#     temperature=0.0
# )
# def memori_sqlite(session_id: str) -> SQLChatMessageHistory:
#     """Menginisialisasi koneksi memori database SQLite."""
#     return SQLChatMessageHistory(
#         session_id=session_id,
#         connection="sqlite:///sqlite_memory.db"
#     )

# ==========================================
# TODO 5: Orkestrasi & Prompting 
# ==========================================
def proses_chat(session_id: str, pertanyaan: str) -> str:
    # 1. RETRIEVAL
    # db = Chroma(persist_directory="./chroma_db", embedding_function=embeddings_model)
    # retriever = db.as_retriever(search_kwargs={"k": 2})
    # relevant_docs = retriever.invoke(pertanyaan)
    # context = "\n".join([doc.page_content for doc in relevant_docs])
    
    # 2. PROMPT
    # prompt = f"""
    # Kamu adalah asisten kafe. 
    # Jika pertanyaan berkaitan dengan menu, jawab berdasarkan konteks berikut: 
    # {FIXME}
    
    # Jika pertanyaan terkait menu namun tidak ada pada catatan menu (seperti manfaat kandungan yang ada pada setiap menu), kamu diizinkan untuk mencarinya di Google.
    
    # Pertanyaan: {FIXME}
    # """
    
    # 3. TARIK HISTORY & KONVERSI
    # history = memori_sqlite(session_id)
    # contents = []
    # for msg in history.messages:
    #     role = "user" if msg.type == "human" else "model"
    #     contents.append(
    #         types.Content(role=role, parts=[types.Part.from_text(text=msg.content)])
    #     )
    
    # 4. BIKIN CHAT SESSION 
    # chat_session = client.chats.create(
    #     model=model_id,
    #     config=config,
    #     history=contents
    # )
    
    # 5. GENERATE   
    # response = chat_session.send_message(prompt) # dibuka comment saat masuk ke lvl 3
    response = client.models.generate_content(
        model=model_id,
        #contents=prompt # digunakan untuk level 2
        contents=pertanyaan
    )
    
    # 6. SIMPAN KE MEMORI 
    # history.add_user_message(pertanyaan)
    # history.add_ai_message(response.text)
    
    return response.text

