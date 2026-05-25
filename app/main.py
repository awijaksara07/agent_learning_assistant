from app.reques import execute
from UI.greetings import greets
from database.queries import get_topics
import time

def start_new_topic():
    topic = input("\nMau belajar apa hari ini? \n")
    print("\nAI sedang menyiapkan materi...\n")
    execute(f"[START_TOPIC] {topic}")
    print()
    print("="*100)
    while True:
        ask = input("\n\n(Ketik 0 jika ingin keluar)\nAda yang ingin ditanyakan lagi?: ")
        if ask == "0":
            break
        execute(ask)
        print()
        print("="*100)


def continue_topic():
    print("\nMemuat topik lama...\n")
    execute("[CONTINUE_TOPIC] lanjutkan pembelajaran sebelumnya")
    print()
    print("="*100)
    while True:
        ask = input("\n\n(Ketik 0 jika ingin keluar)\nAda yang ingin ditanyakan lagi?: ")
        if ask == "0":
            break
        execute(ask)
        print()
        print("="*100)


def show_progress():
    print("\nProgress belajar kamu akan ditampilkan di sini")
    execute("[SHOW_PROGRESS]")
    print()
    print("="*100)
    time.sleep(2)


def menu():
    greets()

    while True:
        print("\n")
        print("1. Mulai Belajar Topik Baru")
        print("2. Lanjut Topik Lama")
        print("3. Lihat Progress")
        print("4. Keluar")

        choice = input("\nPilih menu: ")

        if choice == "1":
            start_new_topic()

        elif choice == "2":
            topics = get_topics(user_id=1)

            if topics:
                continue_topic()
            else:
                print("Belum ada topik lama, mulai belajar baru dulu di menu 1 ya!")
                time.sleep(3)

        elif choice == "3":
            topics = get_topics(user_id=1)
            
            if topics:
                show_progress()
            else:
                print("\nKamu belum punya progress belajar sama sekali.")
                print("Mulai belajar dulu di menu 1 ya")
                time.sleep(3)

        elif choice == "4":
            print("Bye 👋")
            break

        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    menu()