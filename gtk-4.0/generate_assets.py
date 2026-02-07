
import os

assets_dir = "/home/ivanilton/.config/gtk-4.0/assets"
os.makedirs(assets_dir, exist_ok=True)

# Cores Breeze
COLOR_NORMAL = "#fcfcfc"
COLOR_HOVER = "#fcfcfc" # Mantém branco, muda fundo no CSS se necessário, ou usamos cores de icone
COLOR_ACTIVE = "#fcfcfc"
COLOR_BACKDROP = "#a1a9b1"

# Shapes
def create_svg(shape_path, color):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">
  <path d="{shape_path}" fill="{color}" />
</svg>'''

# Paths (Geometric shapes for 24x24 icons)
# Close (X)
PATH_CLOSE = "M7 7 L17 17 M17 7 L7 17" # Simple X line? Better use fill path or stroke.
# Let's use standard paths assuming fill
PATH_CLOSE = "M 7.0507812 5.6367188 L 5.6367188 7.0507812 L 10.585938 12 L 5.6367188 16.949219 L 7.0507812 18.363281 L 12 13.414062 L 16.949219 18.363281 L 18.363281 16.949219 L 13.414062 12 L 18.363281 7.0507812 L 16.949219 5.6367188 L 12 10.585938 L 7.0507812 5.6367188 z"

# Maximize (Upside down V or Square?) Breeze uses `^` (chevron) usually for max, and square for restore?
# Let's use a Square for maximize as it's safer for "generic" themes, or the Chevron.
# User asked for Breeze. Breeze uses a generic symbol. Let's use a Circle? No.
# Standard: ^ (Chevron Up)
PATH_MAXIMIZE = "M 5.98 8.08 L 12.01 14.11 L 18.04 8.08 L 16.63 6.67 L 12.01 11.28 L 7.39 6.67 Z" # Inverted v (pointing down)? No we want pointing up
PATH_MAXIMIZE = "M 12 5.6367188 L 5.6367188 12 L 7.0507812 13.414062 L 12 8.4648438 L 16.949219 13.414062 L 18.363281 12 L 12 5.6367188 z" # Pointing up

# Minimize (Underscore/Line)
PATH_MINIMIZE = "M 6 11 L 18 11 L 18 13 L 6 13 Z"

# Restore (Square? or Chevron Down?) - Let's use Chevron Down to match Maximize Up
PATH_RESTORE = "M 12 18.363281 L 18.363281 12 L 16.949219 10.585938 L 12 15.535156 L 7.0507812 10.585938 L 5.6367188 12 L 12 18.363281 z"


icons = [
    ("close", PATH_CLOSE),
    ("maximize", PATH_MAXIMIZE),
    ("minimize", PATH_MINIMIZE),
    # Maximized state usually uses restore icon
    ("maximized", PATH_RESTORE) 
]

states = [
    ("normal", COLOR_NORMAL),
    ("hover", COLOR_HOVER),
    ("active", COLOR_ACTIVE),
    ("backdrop-normal", COLOR_BACKDROP),
    ("backdrop-hover", COLOR_BACKDROP),
    ("backdrop-active", COLOR_BACKDROP)
]

for icon_name, icon_path in icons:
    for state_name, color in states:
        filename = f"{icon_name}-{state_name}.svg"
        full_path = os.path.join(assets_dir, filename)
        content = create_svg(icon_path, color)
        with open(full_path, "w") as f:
            f.write(content)
        print(f"Created {full_path}")

print("Done creating assets.")
