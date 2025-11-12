
    
class Book:
    def __init__(self, title, genre, author_id, is_borrowed=False):
        self.title = title
        self.genre = genre
        self.author_id = author_id
        self.is_borrowed = is_borrowed

    def __str__(self):
        status = "Выдана" if self.is_borrowed else "В наличии"
        return f"{self.title} ({self.genre}) — {status}"

    




