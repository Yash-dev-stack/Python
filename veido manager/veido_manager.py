import json

FILE_NAME = "veido.txt"

def load_data():
    try:
        with open(FILE_NAME, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return [1,2,3]

def save_veido(veidos):
    with open(FILE_NAME, 'w') as file:
        json.dump(veidos, file)

def add_veidos(veidos):
    name = input("Enter the veido name: ")
    time = input("Enter the time of veido: ")
    veidos.append({'name': name, 'time': time})
    save_veido(veidos)
    print("\n")
    print("Veido added successfully")


def delete_veidos(veidos):
    list_veidos(veidos)
    index = int(input("Enter the veido number that you want to delete: "))
    print("\n")
    print("*"* 45)
    if 1 <= index <= len(veidos):
        del veidos[index-1]
        save_veido(veidos)
        print("\n")
        print(f"Veido {index} successfully deleted")
        print("*"* 45)
    else:
        print("Please enter a valid veido number")


def list_veidos(veidos):
    if not veidos:
        print("No veidos are available")
    print("\n")
    print("*"* 45)
    for index, veido in enumerate(veidos, start=1):
        print(f"{index}. name: {veido['name']}, time: {veido['time']}")
    print("*"* 45)


def update_veidos(veidos):
    list_veidos(veidos)

    index = int(input("Enter the veido number that you want to update: "))
    print("\n")
    print("*"* 45)
    if 1<=index<=len(veidos):
        new_name = input("Enter the new veido name: ")
        new_time = input("Enter the new veido time: ")
        veidos[index-1] = {"name": new_name, "time": new_time}
        save_veido(veidos)
        print("\n")
        print(f"Veido {index} updated successfully")
        print("*"* 45)
    else:
        print("Please enter a valid veido number")


def main():
    veidos = load_data()
    while True:
        print('*****Veido Manager*****')
        print('1. Add a new veido')
        print('2. Delete a veido')
        print('3. List all veido')
        print('4. Update a veido')
        print('5. Exit the app')

        choice = input("Enter your chioce: ")

        match choice:
            case '1':
                add_veidos(veidos)
            case '2':
                delete_veidos(veidos)
            case '3':
                list_veidos(veidos)
            case '4':
                update_veidos(veidos)
            case '5':
                print("Thanks for using")
                break 
            case _:
                print('Ivalid choice')

          

if __name__ ==  "__main__":
    main() 



