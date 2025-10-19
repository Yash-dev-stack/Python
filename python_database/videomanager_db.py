import sqlite3

connection = sqlite3.connect('viedo.db')

cursor = connection.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS  viedos (
               id INTEGER PRIMARY KEY,
               name TEXT NOT NULL, 
               time  TEXT NO NULL
               )
''')

def list_video():
    cursor.execute("SELECT * FROM viedos")
    for data in cursor.fetchall():
        print(data)

def add_video(name, time):
    cursor.execute("INSERT INTO viedos (name, time) VALUES (?, ?)", (name, time))
    connection.commit()

def update_video(video_id, new_name, new_time):
    cursor.execute("UPDATE viedos SET name = ?, time = ? WHERE id = ?", (new_name, new_time, video_id))
    connection.commit()

    

def delete_video(viedo_id):
    cursor.execute("DELETE FROM viedos WHERE id = ?",(viedo_id,))
    connection.commit()



def main():
    while True:
        print('********* VIEDO MANAGER **********')
        print('1. List all viedos: ')
        print('2. Add new viedo: ')
        print('3. Update the viedo: ')
        print('4. Delete the viedo: ')
        print('5. Exit the app: ')

        choice = input("Enter your choice: ")

        if choice == '1':
            list_video()
        elif choice == '2':
            name = input("Enter the video name: ")
            time = input("Enter the video time: ")
            add_video(name, time)
        
        elif choice == '3':
            viedo_id = input("Enter the video ID: ")
            name = input("Enter the new video name: ")
            time = input("Enter the new video time: ")
            update_video(viedo_id, name, time)
        elif choice == '4':
            viedo_id = input("Enter the video ID: ")
            delete_video(viedo_id)
        elif choice == '5':
            break
        else:
            print('Invalid input')

    connection.close()

if __name__ == "__main__":
    main()