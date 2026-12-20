from research_assistant.agent import run_agent

def main():

    history = []

    while True:
        question = input("Question: ")
        if question == "quit":
            break

        answer, sources = run_agent(question, history)

        print(answer)

        if sources:
            print("\nSources:")
            for i, url in enumerate(sources, start=1):
                if f"[{i}]" in answer or f"[{i}]" in answer:
                    print(f"[{i}]", url)

        history.append({"role": "user", "content": question})
        history.append({"role": "assistant", "content": answer})


if __name__ == "__main__":
    main()