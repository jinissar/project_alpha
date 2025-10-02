import tkinter as tk
import random
import winsound  # สำหรับเล่นเสียงบน Windows

class FruitCatchGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Fruit Catch Game")
        self.root.geometry("400x500")
        self.score = 0
        self.basket_x = 180

        self.canvas = tk.Canvas(root, width=400, height=400, bg="lightblue")
        self.canvas.pack()
        self.score_label = tk.Label(root, text=f"คะแนน: {self.score}", font=("Arial", 16))
        self.score_label.pack(pady=10)

        self.basket = self.canvas.create_rectangle(self.basket_x, 370, self.basket_x+60, 390, fill="brown")

        # โหลดรูปผลไม้ 4 รูป (ชื่อไฟล์ต้องตรงกับที่อยู่ในโฟลเดอร์เดียวกัน)
        self.fruit_files = [
            "apple.png",
            "banana.png",
            "orange.png",
            "grape.png"
        ]
        self.fruit_images = [tk.PhotoImage(file=f) for f in self.fruit_files]

        # สร้างข้อมูลผลไม้ 2 ลูก
        self.fruits = [self.spawn_fruit(i) for i in range(2)]

        self.root.bind("<Left>", self.move_left)
        self.root.bind("<Right>", self.move_right)
        self.update_game()

    def spawn_fruit(self, i):
        fruit_idx = random.randint(0, len(self.fruit_images)-1)
        x = random.randint(20, 360)
        y = 0 if i == 0 else -random.randint(80, 200)
        speed = random.randint(2, 6)  # ความเร็วสุ่มแต่ละลูก
        img = self.fruit_images[fruit_idx]
        obj = self.canvas.create_image(x, y, anchor="nw", image=img)
        return {"x": x, "y": y, "speed": speed, "img": img, "obj": obj}

    def move_left(self, event):
        if self.basket_x > 0:
            self.basket_x -= 20
            self.canvas.coords(self.basket, self.basket_x, 370, self.basket_x+60, 390)

    def move_right(self, event):
        if self.basket_x < 340:
            self.basket_x += 20
            self.canvas.coords(self.basket, self.basket_x, 370, self.basket_x+60, 390)

    def update_game(self):
        for i, fruit in enumerate(self.fruits):
            fruit["y"] += fruit["speed"]
            self.canvas.coords(fruit["obj"], fruit["x"], fruit["y"])
            # ตรวจสอบการชนแบบใช้ขอบซ้าย-ขวาของผลไม้และตะกร้า
            fruit_left = fruit["x"]
            fruit_right = fruit["x"] + fruit["img"].width()
            basket_left = self.basket_x
            basket_right = self.basket_x + 60
            if fruit["y"] + fruit["img"].height() >= 370:
                if fruit_right > basket_left and fruit_left < basket_right:
                    self.score += 1
                    self.score_label.config(text=f"คะแนน: {self.score}")
                    winsound.Beep(1000, 100)
                    self.canvas.delete(fruit["obj"])
                    self.fruits[i] = self.spawn_fruit(i)
                else:
                    self.game_over()
                    return
        self.root.after(40, self.update_game)

    def game_over(self):
        winsound.Beep(400, 400)
        self.canvas.create_text(200, 200, text="Game Over!", font=("Arial", 24), fill="black")
        self.root.unbind("<Left>")
        self.root.unbind("<Right>")

if __name__ == "__main__":
    root = tk.Tk()
    game = FruitCatchGame(root)
    root.mainloop()