import turtle
import random

# Ekran ayarları
turtle_screen = turtle.Screen()
turtle_screen.bgcolor("lightblue")
turtle_screen.setup(800,600)
turtle_screen.setup(800,600)
turtle_screen.title("Barlas'ı YAKALA")

# Oyun kaplumbağası
Barlas = turtle.Turtle()
Barlas.shape("turtle")   # imleci kaplumbağa yap
Barlas.color("green")
Barlas.penup()
Barlas.speed(0)
Barlas.shapesize(2,2)

# Panel (skor ve zaman için)
panel = turtle.Turtle()
panel.color("red")
panel.penup()
panel.hideturtle()       # sadece yazı için kullanacağımızdan gizleyelim
panel.goto(0,260)        # ekranın üst kısmında görünsün

# Mesaj kutusu
message_box = turtle.Turtle()
message_box.color("red")
message_box.hideturtle()
message_box.penup()

# Oyun değişkenleri
skor = 0
time = 30
over = False
speed_ms = 1000

# Panel yazısı
def panel_yaz(metin):
    panel.clear()
    panel.write(metin, align="center", font=("Arial", 16, "bold"))

def panel_update():
    panel_yaz(f"Time: {time}   Score: {skor}")

# Rastgele pozisyon
def rand_pos():
    w = (turtle_screen.window_width()//2)
    h = (turtle_screen.window_height()//2)

    max_x = min(w,350)
    max_y = min(h,260)
    min_x = max(-w,-350)
    min_y = max(-h,-260)

    x = random.randint(min_x,max_x)
    y = random.randint(min_y,max_y)

    return x,y

# Kaplumbağanın zıplaması
def hop():
    if over:
        return
    x,y = rand_pos()
    Barlas.setheading(random.randint(0,360))
    Barlas.goto(x,y)

    current_speed = max(speed_ms-(skor*50),500)   # hız skorla artıyor
    turtle_screen.ontimer(hop,current_speed)

# Tıklama (yakalama)
def hit(x,y):
    global skor, speed_ms
    if over:
        return
    skor += 1
    panel_update()

    Barlas.onclick(None)
    Barlas.goto(rand_pos()[0],rand_pos()[1])
    Barlas.onclick(hit)

# Zaman sayacı
def tick():
    global time, over
    if over:
        return
    if time > 0:
        panel_update()
        time -= 1
        turtle_screen.ontimer(tick,1000)
    else:
        over = True
        Barlas.onclick(None)
        message_box.clear()
        message_box.goto(0,0)
        message_box.write(f"Zaman Doldu!\nSkor: {skor}",align="center",font=("Arial",14,"bold"))
        message_box.goto(0,-40)
        message_box.write("Tekrar başlatmak için Boşluk tuşuna basın",align="center",font=("Arial",12,"bold"))

# Oyunu başlat
def start():
    global skor, time, over, speed_ms
    skor = 0
    time = 30
    over = False
    speed_ms = 1000
    panel_update()
    message_box.clear()

    Barlas.goto(rand_pos()[0],rand_pos()[1])
    Barlas.onclick(hit)
    hop()
    tick()

# Başlangıç mesajı
message_box.goto(0,0)
message_box.write("Barlas'ı yakalamak için\nBoşluk tuşuna bas",align="center",font=("Arial",14,"bold"))

# Tuş dinleme
turtle_screen.onkey(start,"space")
turtle_screen.listen()
turtle_screen.mainloop()
