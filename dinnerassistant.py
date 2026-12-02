import tkinter as tk
from tkinter import messagebox
from recipedata import load_recipes, get_ingredient_options
from dinnerqueue import DinnerQueue
from recommendations import get_recommendations

BACKGROUND_COLOR = "#FAF3E7"
TEXT_COLOR = "#59402E"
ACCENT_COLOR = "#A65C36"
PANEL_COLOR = "#FFFAF2"
BUTTON_TEXT_COLOR = "#FFFFFF"


class DinnerAssistant:
    def __init__(self, root):
        self.root = root
        self.setup_window()

        self.button_style = {
            "bg": ACCENT_COLOR,
            "fg": BUTTON_TEXT_COLOR,
            "activebackground": TEXT_COLOR,
            "activeforeground": BUTTON_TEXT_COLOR,
            "font": ("Arial", 10, "bold"),
            "width": 16,
            "relief": "flat",
            "cursor": "hand2",
        }

        self.recipe_table = load_recipes()
        self.dinner_queue = DinnerQueue()

        self.create_title()
        self.create_ingredient_controls()
        self.create_cook_time_controls()
        self.create_recipe_controls()

    def setup_window(self):
        self.root.title("Dinner Assistant")
        # self.root.iconbitmap('') # Add icon to images folder
        self.root.geometry("800x600")
        self.root.config(bg=BACKGROUND_COLOR)

    def create_title(self):
        title_label = tk.Label(
            self.root,
            text="Dinner Assistant",
            font=("Arial", 22, "bold"),
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR,
        )
        title_label.pack(pady=15)

    def create_ingredient_controls(self):
        ingredients_label = tk.Label(
            self.root,
            text="Select your available ingredients:",
            font=("Arial", 11, "bold"),
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR,
        )
        ingredients_label.pack(pady=5)

        ingredient_options = get_ingredient_options(self.recipe_table)
        ingredient_options.sort()

        # Ingredients section
        ingredients_frame = tk.Frame(self.root, bg=BACKGROUND_COLOR)
        ingredients_frame.pack(pady=5)

        self.ingredient_variables = {}

        # Create checkboxes from the available recipe ingredients.
        for index, ingredient in enumerate(ingredient_options):
            self.ingredient_variables[ingredient] = tk.BooleanVar()

            ingredient_checkbox = tk.Checkbutton(
                ingredients_frame,
                text=ingredient.title(),
                variable=self.ingredient_variables[ingredient],
                font=("Arial", 10),
                fg=TEXT_COLOR,
                activebackground=BACKGROUND_COLOR,
                activeforeground=TEXT_COLOR,
                selectcolor=PANEL_COLOR,
            )

            ingredient_checkbox.grid(
                row=index // 3, column=index % 3, sticky="w", padx=15, pady=3
            )

        clear_selections_button = tk.Button(
            self.root, text="Clear", command=self.clear_selections, **self.button_style
        )
        clear_selections_button.pack(pady=5)

    def create_cook_time_controls(self):
        cook_time_label = tk.Label(
            self.root,
            text="Select maximum cooking time (minutes):",
            font=("Arial", 11, "bold"),
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR,
        )
        cook_time_label.pack(pady=5)

        # Dropdown menu with cook times
        cook_time_options = [15, 30, 45, 60]

        self.max_cook_time = tk.IntVar(value=30)

        cook_time_menu = tk.OptionMenu(
            self.root, self.max_cook_time, *cook_time_options
        )

        cook_time_menu.config(
            bg=PANEL_COLOR,
            fg=TEXT_COLOR,
            activebackground=BACKGROUND_COLOR,
            activeforeground=TEXT_COLOR,
            font=("Arial", 10, "bold"),
            width=6,
            relief="flat",
            highlightthickness=0,
            cursor="hand2",
        )

        cook_time_menu["menu"].config(
            bg=PANEL_COLOR,
            fg=TEXT_COLOR,
            activebackground=ACCENT_COLOR,
            activeforeground=BUTTON_TEXT_COLOR,
            font=("Arial", 10),
            relief="flat",
            borderwidth=0,
        )
        cook_time_menu.pack()

    def create_recipe_controls(self):

        find_recipes_button = tk.Button(
            self.root,
            text="Find Recipes",
            command=self.find_recipes,
            **self.button_style,
        )
        find_recipes_button.pack(pady=10)

        recipe_frame = tk.LabelFrame(
            self.root,
            text="Recommended Recipe",
            font=("Arial", 12, "bold"),
            bg=PANEL_COLOR,
            fg=TEXT_COLOR,
            padx=15,
            pady=10,
        )
        recipe_frame.pack(padx=30, pady=5, fill="x")

        self.recipe_display_label = tk.Label(
            recipe_frame,
            text="Recommended recipes will appear here.",
            font=("Arial", 8),
            bg=PANEL_COLOR,
            fg=TEXT_COLOR,
            justify="left",
            anchor="w",
            wraplength=650,
        )
        self.recipe_display_label.pack(fill="x")

        self.next_recipe_button = tk.Button(
            self.root,
            text="Next Recipe",
            command=self.next_recipe,
            state="disabled",
            disabledforeground="#D9C8B8",
            **self.button_style,
        )
        self.next_recipe_button.pack(pady=5)

    # Retrieve ingredient input
    def get_available_ingredients(self):
        available_ingredients = []

        for ingredient in self.ingredient_variables:
            if self.ingredient_variables[ingredient].get():
                available_ingredients.append(ingredient)

        return available_ingredients

    def clear_selections(self):
        # Reset ingredients
        for ingredient in self.ingredient_variables:
            self.ingredient_variables[ingredient].set(False)

    def find_recipes(self):
        available_ingredients = self.get_available_ingredients()
        selected_cook_time = self.max_cook_time.get()

        # Verify at least one ingredient is selected
        if len(available_ingredients) == 0:
            messagebox.showwarning(
                "No Ingredients Selected", "Please select at least one ingredient."
            )
            return

        # Selected ingredients for the current recommendations.
        self.available_ingredients = available_ingredients

        self.dinner_queue = get_recommendations(
            self.recipe_table, available_ingredients, selected_cook_time
        )

        self.display_recipe()

    def display_recipe(self):
        if self.dinner_queue.is_empty():
            self.recipe_display_label.config(text="No matching recipes found.")
            self.next_recipe_button.config(state="disabled")
            return

        self.next_recipe_button.config(state="normal")

        current_recipe = self.dinner_queue.peek()

        missing_ingredients = current_recipe.get_missing_ingredients(
            self.available_ingredients
        )

        if len(missing_ingredients) == 0:
            match_type = "Full Match"
            missing_ingredients_text = "None"
        else:
            match_type = "Partial Match"
            missing_ingredients_text = ", ".join(missing_ingredients).title()

        recipe_details = (
            f"Recipe: {current_recipe.name}\n"
            f"Match Type: {match_type}\n"
            f"Cooking Time: {current_recipe.cook_time} minutes\n"
            f"Ingredients: {', '.join(current_recipe.ingredients).title()}\n"
            f"Missing Ingredients: {missing_ingredients_text}\n\n"
            f"Instructions: \n{current_recipe.instructions}"
        )
        self.recipe_display_label.config(text=recipe_details)

    def next_recipe(self):
        if not self.dinner_queue.is_empty():
            self.dinner_queue.dequeue()

            if self.dinner_queue.is_empty():
                self.recipe_display_label.config(text="No more recipe recommendations.")
                self.next_recipe_button.config(state="disabled")
                return

            self.display_recipe()


if __name__ == "__main__":
    root = tk.Tk()
    dinner_assistant = DinnerAssistant(root)
    root.mainloop()
