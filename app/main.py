
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database import SessionLocal, Conversation
from app.nlp import classify_intent, extract_entities
from app.knowledge import retrieve_answer


class ChatRequest(BaseModel):
    message: str = Field(min_length=2, max_length=2000)


class ChatResponse(BaseModel):
    customer_message: str
    intent: str
    entities: dict
    response: str


app = FastAPI(
    title="InsureAssist AI",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Welcome to InsureAssist AI"}


@app.get("/health")
def health():
    return {"status": "healthy"}


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/chat", response_model=ChatResponse)
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db)
):

    message = request.message

    try:
        # 1. Classify intent
        intent = classify_intent(message)

        # 2. Extract entities
        entities = extract_entities(message)

        # 3. Retrieve FAQ answer
        answer = retrieve_answer(intent, message)

        # 4. Create database record
        conversation = Conversation(
            customer_message=message,
            assistant_response=answer,
            intent=intent,
            policy_number=entities.get("policy_number")
        )

        # 5. Save conversation
        db.add(conversation)
        db.commit()

        # 6. Return result
        return ChatResponse(
            customer_message=message,
            intent=intent,
            entities=entities,
            response=answer
        )

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@app.get("/conversations")
def get_conversations(db: Session = Depends(get_db)):

    conversations = (
        db.query(Conversation)
        .order_by(Conversation.id.desc())
        .all()
    )

    return [
        {
            "id": item.id,
            "customer_message": item.customer_message,
            "intent": item.intent,
            "policy_number": item.policy_number,
            "assistant_response": item.assistant_response
        }
        for item in conversations
    ]
