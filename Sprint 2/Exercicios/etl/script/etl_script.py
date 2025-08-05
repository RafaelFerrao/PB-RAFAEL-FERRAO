from csv_reader import CSVReader


reader = CSVReader("../data/actors.csv", read_only=True)

with reader as csv_reader:
    actors = csv_reader.to_dict(nums_as_float=True, include_headers=True)


# Etapa 1
def actors_with_most_movies(actors: list) -> dict:
    return max(actors, key=lambda actor: actor["Number of Movies"])


with open("../data/etapa-1.txt", "w") as file:
    most_movies = actors_with_most_movies(actors)
    file.write(
        f"Actor with most movies is {most_movies['Actor']} with {most_movies['Number of Movies']} movies.\n"
    )


# Etapa 2
def calculate_average_gross(actors: list) -> float:
    return sum(actor["Gross"] for actor in actors) / len(actors)


with open("../data/etapa-2.txt", "w") as file:
    average_gross = calculate_average_gross(actors)
    file.write(f"Average gross of all actors is ${average_gross:,.2f}.\n")


# Etapa 3
def calculate_most_avg_per_movie(actors: list) -> dict:
    return max(actors, key=lambda actor: actor["Average per Movie"])


with open("../data/etapa-3.txt", "w") as file:
    most_avg_per_movie = calculate_most_avg_per_movie(actors)
    file.write(
        f"Actor with highest average gross per movie is {most_avg_per_movie['Actor']} with ${most_avg_per_movie['Average per Movie']:,.2f}.\n"
    )


# Etapa 4
def most_common_movie(actors: list) -> dict:
    movie_counts = {}
    for actor in actors:
        movie = actor["#1 Movie"]
        if movie not in movie_counts:
            movie_counts[movie] = 1
        else:
            movie_counts[movie] += 1

    return movie_counts


with open("../data/etapa-4.txt", "w") as file:
    movie_counts = most_common_movie(actors)

    movie_ranks = sorted(movie_counts.items(), key=lambda x: (-x[1], x[0]))

    file.write("Ranking of movies with most appearances:\n")
    for i, movie in enumerate(movie_ranks):
        file.write(
            f"{i + 1} - The movie '{movie[0]}' appears {movie[1]} time(s) in the dataset.\n"
        )


# Etapa 5
def total_gross_actors_rank(actors: list) -> list:
    return sorted(actors, key=lambda actor: (-actor["Total Gross"], actor["Actor"]))

with open("../data/etapa-5.txt", "w") as file:
    file.write("Ranking of actors by total gross:\n")
    for i, actor in enumerate(total_gross_actors_rank(actors)):
        file.write(f"{i + 1} - {actor['Actor']}: ${actor['Total Gross']:,.2f}\n")
