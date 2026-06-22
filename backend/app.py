from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from rag.loader import load_document
from rag.vector import create_vector_db
from rag.chatbot import answer_question


app = FastAPI(
    title="SmartDoc AI"
)


# -----------------------------
# CORS Configuration
# -----------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# -----------------------------
# Global Vector Database
# -----------------------------

db = None



# -----------------------------
# Home API
# -----------------------------

@app.get("/")
def home():

    return {
        "message":
        "SmartDoc AI Backend Running"
    }




# -----------------------------
# Upload PDF
# -----------------------------

@app.post("/upload")
async def upload_document(
    file: UploadFile = File(...)
):

    global db


    try:

        # Save uploaded file

        file_path = "document.pdf"


        with open(
            file_path,
            "wb"
        ) as f:

            content = await file.read()

            f.write(content)



        # Load PDF

        documents = load_document(
            file_path
        )


        # Create embeddings + vector DB

        db = create_vector_db(
            documents
        )


        return {

            "status":
            "success",

            "message":
            "Document uploaded and processed"

        }


    except Exception as e:


        return {

            "status":
            "error",

            "message":
            str(e)

        }





# -----------------------------
# Chat Endpoint
# -----------------------------

@app.post("/chat")
def chat(
    data: dict
):

    global db


    question = data.get(
        "question"
    )


    if question is None:

        return {

            "answer":
            "Please enter a question"

        }



    # If no document uploaded

    if db is None:

        return {

            "answer":
            "Please upload a document first"

        }



    try:


        response = answer_question(
            db,
            question
        )


        return {

            "answer":
            response

        }



    except Exception as e:


        return {

            "answer":
            "Error: " + str(e)

        }