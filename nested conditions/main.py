#Ask user for genre of movie 
movie_allowed_age = str(input("Enter the allowed age number mentioned for the movie your watching, please put a singular number:"))
User_age = str(input("Enter your own age:"))

if (User_age) is (movie_allowed_age):
    print("You are allowed to watch the movie")
else:
    print("You are not allowed to watch this movie")