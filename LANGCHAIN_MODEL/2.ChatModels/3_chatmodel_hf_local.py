from pathlib import Path

from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

model_path = (
    Path.home()
    / ".cache"
    / "huggingface"
    / "local_models"
    / "TinyLlama-1.1B-Chat-v1.0"
)

llm = HuggingFacePipeline.from_model_id(
    model_id=str(model_path),
    task='text-generation',
    model_kwargs={"local_files_only": True, "dtype": "auto"},
    pipeline_kwargs=dict(
        temperature=0.5,
        max_new_tokens=100,
        return_full_text=False
    )
)
model = ChatHuggingFace(llm=llm)

while True:
    question = input("Ask TinyLlama (or type 'exit' to quit): ").strip()
    if question.lower() in {"exit", "quit"}:
        break
    if question:
        result = model.invoke(question)
        print(result.content)