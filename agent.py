import requests

memory = {}

def calculator(a, b):
    return a + b

def remember(name):
    memory["name"] = name
    return "Name saved: " + name

def get_age(name):
    try:
        response = requests.get(
            "https://api.agify.io/",
            params={"name": name},
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        return {"error": "API unavailable"}

def study_agent():
    print("Welcome to AI Study Assistant!")

    while True:
        print("\n1. Calculator")
        print("2. Save name")
        print("3. Predict age")
        print("4. Recall name")
        print("5. Exit")

        choice = input("Choose: ")

        if choice == "1":
            a = float(input("First number: "))
            b = float(input("Second number: "))
            print("Answer:", calculator(a, b))

        elif choice == "2":
            name = input("Enter name: ")
            print(remember(name))

        elif choice == "3":
            name = input("Enter name: ")
            print(get_age(name))

        elif choice == "4":
            print(memory.get("name", "No name saved"))

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    study_agent()
