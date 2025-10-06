def chatbot():
    print("Halo! Saya ChatBot Wisnu. Ketik 'keluar' untuk mengakhiri.\n")
    
    salam = ["hai", "halo", "hi", "selamat pagi", "selamat malam"]
    perasaan = ["apa kabar", "bagaimana kabarmu", "gimana hari ini"]
    hobi = ["apa hobimu", "kamu suka apa"]
    games = ["kau suka game apa","game favorite kamu apa"]

    while True:
        user_input = input("Kamu: ").lower()
        
        if user_input == "keluar":
            print("ChatBot: Sampai jumpa! 👋")
            break
        
        elif user_input in salam:
            print("ChatBot: Halo juga! Ada yang bisa saya bantu?")
        
        elif user_input in perasaan:
            print("ChatBot: Aku baik-baik saja! Terima kasih sudah bertanya 😊")
        
        elif user_input in hobi:
            print("ChatBot: Aku suka membantu orang belajar coding! 💻")
        
        elif "berapa" in user_input and "umur" in user_input:
            print("ChatBot: Aku tidak punya umur seperti manusia, aku hanya program Python 😄")
        
        elif "siapa kamu" in user_input:
            print("ChatBot: Aku adalah chatbot buatan Wisnu, dibuat dengan Python!")
        elif user_input in games:
            print("Saya suka game roblox")

        else:
            print("ChatBot: Maaf, aku belum mengerti maksudmu 😢")


chatbot()
