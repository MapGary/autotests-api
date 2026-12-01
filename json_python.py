import json

json_data = '{"name": "Mary", "age": 30, "is_syudent": false}'
parsed_data = json.loads(json_data) # Преобразуем JSON-строку в Python-объект (dict)

print(parsed_data["name"], type(parsed_data))



data = {
    "name": "May", "age": 35, "is_syudent": True, "pets": None
}

json_string = json.dumps(data, indent=4) # Преобразуем Python-объект в JSON-строку
print(json_string)



with open("json_example.json", "r", encoding="utf-8") as f:
    read_data = json.load(f) # Загружаем JSON из файла
    print(read_data, type(read_data))



with open ("json_user.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False) # Сохраняем JSON в файл