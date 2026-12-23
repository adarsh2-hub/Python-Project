class Movie:
    def __init__(self,title,rating):
        self.title=title
        self.rating=rating
    def display_movie(self):
        print(f"Movie Title is:{self.title} and its Rating is:{self.rating}.")
movie1=Movie("Ramayan",10)
movie2=Movie("Toxic",9)
movie1.display_movie()
movie2.display_movie()