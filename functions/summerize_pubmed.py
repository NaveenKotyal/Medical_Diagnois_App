from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEndpoint,ChatHuggingFace
from langchain_core.prompts import PromptTemplate
import os


load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-7B-Instruct", # Example of a more widely supported model
    temperature=0
)

# Pass the llm to the Chat wrapper
model = ChatHuggingFace(llm=llm)

def summarize_text(text:str) -> str:
    # 1. Define the template with a simple variable name
    template = PromptTemplate(
        template="Summarize the following medical abstract:\n\n{text}",
        input_variables=["text"]
    )
    
    
    # 3. Format the prompt and pass it to the model
    prompt = template.invoke({"text":text})
    result = model.invoke(prompt)
    
    return result.content





