import os

ENTRY = "Whisk 1 cup flour, 2 tsp baking powder, pinch salt, 3/4 cup milk, 1 egg, 2 tbsp butter; rest 10 min, cook low till bubbles pop, flip once, serve warm."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
