# Import the tkinter library for building GUI applications
import tkinter as tk

# Import the Translator class from the googletrans library
from googletrans import Translator

# Initialize the Translator object
translator = Translator()

def translate():
    """
    Function to translate text from the input Text widget into
    the language specified in the Entry widget. Updates the
    output Text widget with the translated text.
    """
    # Get input text from the Text widget (from line 1, character 0 to END)
    text = input_text.get("1.0", tk.END)
    
    # Get the target language code from the Entry widget
    target_lang = lang_entry.get()
    
    # Use the translator object to translate the text
    result = translator.translate(text, dest=target_lang)
    
    # Clear the output Text widget
    output_text.delete("1.0", tk.END)
    
    # Insert the translated text into the output Text widget
    output_text.insert(tk.END, result.text)

# Create the main tkinter window
app = tk.Tk()
app.title("Translator App")  # Set window title

# Input text label and Text widget
tk.Label(app, text="Input Text").pack()
input_text = tk.Text(app, height=5)  # Multi-line input
input_text.pack()

# Target language code label and Entry widget
tk.Label(app, text="Target Language Code").pack()
lang_entry = tk.Entry(app)  # Single-line input for language code
lang_entry.pack()

# Translate button
tk.Button(app, text="Translate", command=translate).pack()

# Output text label and Text widget
tk.Label(app, text="Translated Text").pack()
output_text = tk.Text(app, height=5)  # Multi-line output
output_text.pack()

# Run the tkinter event loop
app.mainloop()