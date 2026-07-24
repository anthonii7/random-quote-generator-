"""Quote Generator - displays a random inspirational quote."""
import random

quotes = [
    ("The only way to do great work is to love what you do.", "--Steve Jobs"),
    ("The best way out is through.", "--Robert Frost"),
    ("Success is not final, failure is not fatal.", "--Winston Churchill"),
    ("No road is long with good company.", "--Proverb"),
    ("It does not matter how slowly you go as long as you do not stop.", "--Confucius"),
    ("Believe you can and you're halfway there.", "--Theodore Roosevelt"),
    ("The only limit to our realization of tomorrow is our doubts of today.", "--Franklin D. Roosevelt"),
    ("Love all, trust a few, do wrong to none.", "--William Shakespeare"),
    ("Everything you've ever wanted is on the other side of fear.", "--George Addair"),
    ("Hardships often prepare ordinary people for an extraordinary destiny.", "--C.S. Lewis"),
]

def get_random_quote():
    """Pick and return a random (quote, author) tuple from the list."""
    return random.choice(quotes)

if __name__ == "__main__":
    quote, author = get_random_quote()
    print(f'"{quote}" — {author}')