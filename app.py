from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Minha Ferramenta Docker")


class InputData(BaseModel):
    text: str


class OutputData(BaseModel):
    word_count: int
    reversed_text: str
    upper_text: str


@app.post("/process", response_model=OutputData)
async def process_text(data: InputData):
    """Retorna contagem de palavras, texto invertido e texto em maiúsculas."""
    return OutputData(
        word_count=len(data.text.split()),
        reversed_text=data.text[::-1],
        upper_text=data.text.upper(),
    )


@app.get("/health")
async def health():
    return {"status": "ok"}
