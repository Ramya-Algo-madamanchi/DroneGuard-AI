
from src.agent import DroneGuardAgent


def main():

    agent = DroneGuardAgent()

    print("=" * 50)
    print("DRONEGUARD AI - SECURITY ANALYST")
    print("=" * 50)

    print("Ask questions about drone observations.")
    print("Type 'exit' to stop.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() in ("exit", "quit"):
            print("Monitoring assistant closed.")
            break

        if not question:
            continue

        try:
            answer = agent.ask(question)
            print(f"\nDroneGuard AI: {answer}\n")

        except Exception as error:
            print(f"\nError: {error}\n")


if __name__ == "__main__":
    main()
