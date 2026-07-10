pets = {}

pet_name = input("Введите имя питомца: ")
pet_type = input("Введите вид питомца: ")
pet_age = int(input("Введите возраст питомца (число): "))  
owner_name = input("Введите имя владельца: ")

pets[pet_name] = {
    "Вид питомца": pet_type,
    "Возраст питомца": pet_age,
    "Имя владельца": owner_name
}

if pet_age % 100 in [11, 12, 13, 14]:
    age_string = f"{pet_age} лет"
elif pet_age % 10 == 1:
    age_string = f"{pet_age} год"
elif pet_age % 10 in [2, 3, 4]:
    age_string = f"{pet_age} года"
else:
    age_string = f"{pet_age} лет"

name_key = list(pets.keys())[0]  
inner_values = list(pets[name_key].values())

type_val = inner_values[0]
owner_val = inner_values[2]

print(f'Это {type_val} по кличке "{name_key}". Возраст питомца: {age_string}. Имя владельца: {owner_val}')
