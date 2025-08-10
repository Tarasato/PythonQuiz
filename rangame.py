import random

def guess_number():
    maxnumber =50
    while True:
        number_to_guess = random.randint(1, maxnumber)
        attempts = 0
        
        print("เดาตัวเลขระหว่าง 1 ถึง %d" % maxnumber)
        print("=================")
        print("NUMBER GUESSING")
        print("=================")

        while True:
            guess = int(input("ใส่ตัวเลขที่คุณคิดว่าใช่: "))
            attempts += 1

            if guess < number_to_guess:
                print("น้อยไป! ลองใหม่")
            elif guess > number_to_guess:
                print("มากไป! ลองใหม่")
            else:
                print(f"ยินดีด้วย! คุณเดาถูกต้องใน {attempts} ครั้ง")
                break
        
        play_again = input("ต้องการเล่นอีกครั้งหรือไม่? (y/n): ")
        print("=================")
        if play_again.lower() != 'y':
            print("ขอบคุณที่เล่น!")
            print("=================")
            break

guess_number()
