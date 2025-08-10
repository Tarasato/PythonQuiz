from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer


chatbot = ChatBot('ThaiFoodBot')

trainer = ListTrainer(chatbot)

conversation = [
    "แกงเขียวหวาน",
    "แกงเขียวหวานเป็นอาหารประเภทแกงที่มีรสชาติหวานและเผ็ด มักมีส่วนประกอบของเนื้อสัตว์และมะเขือพวง",
    "ต้มยำกุ้ง",
    "ต้มยำกุ้งเป็นอาหารที่มีรสเปรี้ยวและเผ็ด มีส่วนประกอบหลักคือกุ้งและเครื่องต้มยำ",
    "ผัดไทย",
    "ผัดไทยเป็นอาหารจานผัดที่ประกอบด้วยเส้นก๋วยเตี๋ยว ไข่ เต้าหู้ และมักใส่กุ้งหรือไก่",
    "ข้าวมันไก่",
    "ข้าวมันไก่เป็นอาหารที่ประกอบด้วยข้าวหุงกับน้ำมันไก่และเนื้อไก่ต้ม",
    "ส้มตำ",
    "ส้มตำเป็นสลัดที่มีส่วนประกอบหลักคือมะละกอดิบ รสชาติเผ็ด เปรี้ยว และหวาน"
]

trainer.train(conversation)

def get_response(user_input):
    response = chatbot.get_response(user_input)
    if response.confidence > 0.5:
        return response
    else:
        return "ฉันไม่แน่ใจเกี่ยวกับคําถามของคุณ กรุณาถามคําถามอื่น"

if __name__ == "__main__":
    print("=======================")
    print("ChatBot อาหารไทย")
    print("=======================")
    
    while True:
        user_input = input("กรุณาถามคำถามที่คุณต้องการทราบ: ")
        if user_input.lower() == "exit":
            print("ขอบคุณที่ใช้บริการ ChatBot")
            break
        response = get_response(user_input)
        print("คำตอบ:", response)
        print("=======================")
