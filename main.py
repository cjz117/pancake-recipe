import os

text = "Whisk 1 cup flour, 1 tbsp sugar, 2 tsp baking powder, pinch salt, 3/4 cup milk, 1 egg, 2 tbsp melted butter; rest 10 min, cook low till bubbles pop, flip once, serve golden."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
print(text)
