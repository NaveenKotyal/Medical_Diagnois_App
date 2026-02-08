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

def get_diagnosis(symptoms: list[str]) -> str:
    # 1. Define the template with a simple variable name
    template = PromptTemplate(
        template="Patient has symptoms: {symptoms}. Suggest possible medical diagnosis and a possible cure.",
        input_variables=["symptoms"]
    )
    
    # 2. Format the symptoms into a single string
    formatted_symptoms = ", ".join(symptoms)
    
    # 3. Format the prompt and pass it to the model
    prompt = template.format(symptoms=formatted_symptoms)
    result = model.invoke(prompt)
    
    return result.content

