# Import the tkinter library for GUI applications (currently not used but can be added later)
import tkinter as tk

# Import the Translator class from googletrans library
from googletrans import Translator

def translate_text(text, target_language):
    """
    Translates the given text into the target language using Google Translate.

    Parameters:
        text (str): The text to translate.
        target_language (str): The language code to translate the text into
                               (e.g., 'fr' for French, 'es' for Spanish).

    Returns:
        str: The translated text.
    """
    # Initialize the Translator object
    translator = Translator()
    
    # Perform the translation
    translation = translator.translate(text, dest=target_language)
    
    # Return the translated text
    return translation.text

if __name__ == "__main__":
    # Print a welcome message for the user
    print("Simple Translator App")
    
    # Get input text from the user
    text = input("Enter text to translate: ")
    
    # Get the target language code from the user
    target_language = input(
        "Enter target language code (e.g. 'fr', 'es', 'ja', 'de', 'zh-cn', 'ko', 'en'): "
    )
    
    # Call the translation function
    result = translate_text(text, target_language)
    
    # Display the translated text
    print(f"Translated Text: {result}")

