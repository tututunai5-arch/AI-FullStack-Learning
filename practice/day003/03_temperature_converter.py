temperature = float(input("请输入温度："))
direction = input("请输入方向（A：摄氏转华氏，其他：华氏转摄氏）：").strip().upper()
if direction == "A":
    print(temperature * 9 / 5 + 32)
else:
    print((temperature - 32) * 5 / 9)
