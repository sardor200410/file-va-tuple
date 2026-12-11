talabalar = [("ali", 85), ("vali", 92), ("aziza", 78)]

yigindi = 0
eng_yaxshi_ism = ""
eng_yaxshi_ball = -1

for ism, ball in talabalar:
    print(f"{ism}: {ball}")
    yigindi += ball
    if ball > eng_yaxshi_ball:
        eng_yaxshi_ball = ball
        eng_yaxshi_ism = ism

ortacha = yigindi / len(talabalar)
print("Eng yuqori ball:", eng_yaxshi_ism, "-", eng_yaxshi_ball)
print("O'rtacha ball:", round(ortacha, 2))
