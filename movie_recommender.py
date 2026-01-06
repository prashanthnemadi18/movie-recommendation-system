import pandas as pd
import ast

# Load datasets
movies = pd.read_csv("tmdb_5000_movies.csv")
credits = pd.read_csv("tmdb_5000_credits.csv")

# Rename column for merge
credits.rename(columns={'movie_id': 'id'}, inplace=True)

# Merge datasets
movies = movies.merge(credits, on='id')

# Use title_x (from movies file)
movies = movies[['id','title_x','overview','genres','keywords','cast','crew']]

# Rename title_x to title
movies.rename(columns={'title_x': 'title'}, inplace=True)

# Drop missing values
movies.dropna(inplace=True)

print(movies.head())
 
 # ---------- STEP 1: TEXT PROCESSING ----------

# Convert JSON-like strings to list of names
def convert(text):
    return [i['name'] for i in ast.literal_eval(text)]

movies['genres'] = movies['genres'].apply(convert)
movies['keywords'] = movies['keywords'].apply(convert)

# Take top 3 actors only
def convert_cast(text):
    return [i['name'] for i in ast.literal_eval(text)[:3]]

movies['cast'] = movies['cast'].apply(convert_cast)

# Fetch director name
def fetch_director(text):
    for i in ast.literal_eval(text):
        if i['job'] == 'Director':
            return i['name']
    return ""

movies['crew'] = movies['crew'].apply(fetch_director)
# Split overview into words
movies['overview'] = movies['overview'].apply(lambda x: x.split())

# Convert director string → list
movies['crew'] = movies['crew'].apply(lambda x: [x])

# Combine all features into one column
movies['tags'] = (
    movies['overview'] +
    movies['genres'] +
    movies['keywords'] +
    movies['cast'] +
    movies['crew']
)

# Create final dataframe
new_df = movies[['id', 'title', 'tags']].copy()

# Convert list → string and lowercase
new_df['tags'] = new_df['tags'].apply(lambda x: " ".join(x).lower())

print(new_df.head())

# ---------- STEP 2: VECTORIZATION ----------
from sklearn.feature_extraction.text import CountVectorizer

cv = CountVectorizer(max_features=5000, stop_words='english')
vectors = cv.fit_transform(new_df['tags']).toarray()

print(f"Vector shape: {vectors.shape}")

# ---------- STEP 3: SIMILARITY CALCULATION ----------
from sklearn.metrics.pairwise import cosine_similarity

similarity = cosine_similarity(vectors)
print(f"Similarity matrix shape: {similarity.shape}")

# ---------- STEP 4: RECOMMENDATION FUNCTION ----------
def recommend(movie):
    try:
        # Find movie index
        movie_index = new_df[new_df['title'] == movie].index[0]
        
        # Get similarity scores
        distances = similarity[movie_index]
        
        # Sort and get top 5 similar movies (excluding itself)
        movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
        
        print(f"\nMovies similar to '{movie}':\n")
        for i in movies_list:
            print(f"  - {new_df.iloc[i[0]].title}")
            
    except IndexError:
        print(f"Movie '{movie}' not found in database")

# ---------- STEP 5: TEST THE RECOMMENDER ----------
print("\n" + "="*50)
print("TESTING MOVIE RECOMMENDER")
print("="*50)

# Test with a popular movie
recommend('Avatar')

# Try another one
recommend('The Dark Knight')

# ---------- STEP 6: SAVE MODEL (OPTIONAL) ----------
import pickle

# Save the data
pickle.dump(new_df, open('movie_list.pkl', 'wb'))
pickle.dump(similarity, open('similarity.pkl', 'wb'))

print("\n✓ Model saved successfully!")
print("  - movie_list.pkl")
print("  - similarity.pkl")
