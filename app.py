def format_widget(w):
    return f"{w['name']} (#{w['id']})"

if __name__ == "__main__":
    print(format_widget({"id": 7, "name": "sprocket"}))
