for_integral = 1
def calc_or_lenses_meter():
	question = input("уёбище:\n")
	if question == "1":
		needed = input("формат 2 + 2\n")
		parts = needed.strip().split()
		if len(parts) != 3:
			print("Неверный формат. Нужно ввести два числа и знак через пробел.")
			return

		first, operator, second = parts


		try:
			num1 = int(first)
			num2 = int(second)
		except ValueError:
			print("Первое или второе значение — не число.")
			return




		if operator == "/":
			if num2 == 0:
				return("nah")
			else:
				answer = num1 / num2
		elif operator == "-":
			answer = num1 - num2
		elif operator == "+":
			answer = num1 + num2    
		elif operator == "*":
			answer = num1 * num2    
		elif operator == "!":
			answer = answer * for_integral
			for_integral += 1
			return answer
		else:
			answer = ("число/знак невалидное, либо я его ещё не добавил")
		print(answer)    
	
	
	
	
	elif question == "2":
		words = input("пиши два слова:\n")
		parts = words.strip().split()
		first, second = parts


		if len(parts) != 2:
			print("нужно написать 2 слова")
			return
		
		len1, len2 = len(first), len(second)
		diff = abs(len1 - len2)

		if len1 > len2:
			print(f"В первом слове больше букв ({len1} против {len2}), разница: {diff}")
		elif len2 > len1:
			print(f"Во втором слове больше букв ({len2} против {len1}), разница: {diff}")
		else:
			print("Оба слова одинаковой длины.")



calc_or_lenses_meter()


while True:
    calc_or_lenses_meter()
    repeat = input("once again? (1 — калькулятор, 2 — лен метр, другое — выход):\n")
    if repeat not in ["1", "2"]:
        print("не думаю, что это то, что нужно")