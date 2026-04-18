print("INICIANDO", flush=True)
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate
 
# carrega o .env
load_dotenv() 

def create_chain() -> ConversationChain:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("Defina GROQ_API_KEY no arquivo .env")
    # Cria o objeto da IA
    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.3,
        groq_api_key=api_key,
    )
    # Gera memória de conversa que acumula o histórico
    memory = ConversationBufferMemory(
        memory_key="history",
        return_messages=False,
    )
    # Define a estrutura base que será enviada (a entrada do usuário e o histórico)
    template = (
        "Você é um assistente especializado em programação Python.\n"
        "Responda de forma clara e objetiva, com exemplos de código quando fizer sentido.\n\n"
        "Histórico:\n"
        "{history}\n\n"
        "Usuário: {input}\n"
        "Assistente:"
    )
    # Registra o template de prompt
    prompt = PromptTemplate(
        input_variables=["history", "input"],
        template=template,
    )

    # Monta a chain da conversa
    return ConversationChain(
        llm=llm,
        memory=memory,
        prompt=prompt,
        verbose=False,
    )

    # Exemplos de conversa
def execute_chat(chain: ConversationChain) -> None:
    examples = [
        "Quando devo escolher usar Python?",
        "Como criar uma lista em Python?",
        "Como funciona um laço for em Python?",
    ]

    print("Amostragem")
    for question in examples:
        print(f"Pergunta: {question}")
        answer = chain.predict(input=question)
        print(f"Resposta:\n{answer}\n")
        print("-" * 60)


def main() -> None:
    try:
        chain = create_chain()
    except Exception as err:
        # Erro na criação da chain aparece aqui
        print(f"[ERRO AO CRIAR A CHAIN] {err}")
        return

    execute_chat(chain)

    print("########## digite 'sair' | 'exit' | 'quit' | 'die' para FECHAR #########\n")
    while True:
        try:
            user_input = input("Você: ").strip()
        except EOFError:
            break

        if not user_input:
            continue
        if user_input.lower() in {"sair", "exit", "quit", "die"}:
            break

        try:
            answer = chain.predict(input=user_input)
        except Exception as err:
            print(f"[ERRO NA REQUISIÇÃO AO LLM] {err}")
            continue

        print(f"Assistente: {answer}\n")


if __name__ == "__main__":
    main()