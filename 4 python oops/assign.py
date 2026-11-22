class Book:
    def __init__(self, title, author):   # __init__ not __inti__
        self.title = title
        self.author = author
        self.reviews = []   # use reviews everywhere

    def add_review(self, review):
        self.reviews.append(review)
        print("Review added")

    def count_reviews(self):   # function name should match while calling
        return len(self.reviews)

    def display_reviews(self):
        if len(self.reviews) == 0:
            print("No reviews available.")
        else:
            print(f"\nReviews for '{self.title}' by {self.author}:")
            for i, review in enumerate(self.reviews, start=1):
                print(f"{i}. {review}")


book1 = Book("might not first but last", "saylund")

book1.add_review("devdas bsdk")
book1.add_review("falsify truth")

print("Total Reviews:", book1.count_reviews())

book1.display_reviews()