class Book:
    def __init__(self,title,author,num_pages):
        self.title=title
        self.author=author
        self.num_pages=num_pages

    def __str__(self):
        return f"'{self.title}' by {self.author} is {self.num_pages} pages long."

    def __eq__(self,other):
        return self.title==other.title and self.author==other.author

    def __lt__(self,other):
        return self.num_pages<other.num_pages

    def __gt__(self,other):
        return self.num_pages>other.num_pages

    def __add__(self,other):
        return f"Total number of pages in reading list is {self.num_pages + other.num_pages}"

    def __contains__(self,keyword):
        return keyword in self.title or keyword in self.author

    def __getitem__(self,key):
        if key=="title":
            return self.title
        elif key=="author":
            return self.author
        elif key=="num_pages":
            return self.num_pages
        else:
            return f"{key} was not found"


book1=Book("Pather Panchali", "Bibdhudhibhushon Bandhopaddhay",240)
book2=Book("The Trial","Franz Kafka",272)
print(book1)
print(book2)
print(book1==book2)
print(book1<book2)
print(book1>book2)
print(book1+book2)
print("Trial" in book2)
print(book1['title'])
print(book2['author'])
print(book1['num_pages'])
print(book2['audio'])