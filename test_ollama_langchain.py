from langchain_ollama import OllamaLLM


def main():
    llm = OllamaLLM(model="llama3.1")
    response = llm.invoke("Explain RAG in one simple line.")
    print("\nMODEL RESPONSE:\n", response)

if __name__ == "__main__":
    main()
