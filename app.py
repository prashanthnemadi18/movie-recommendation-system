import streamlit as st
import pickle
import pandas as pd
import base64
import os
import random

# Load data
movies = pickle.load(open('movie_list.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

st.set_page_config(page_title="Movie Recommender", page_icon="🎬", layout="wide")

# Get list of movie poster images
movie_images = [f for f in os.listdir('images') if f.endswith('.jpg') and 'recommender' not in f]

# Function to set background image
def set_background(image_file):
    with open(image_file, "rb") as f:
        img_data = f.read()
    b64_encoded = base64.b64encode(img_data).decode()
    style = f"""
    <style>
    .stApp {{
        background-image: url(data:image/jpeg;base64,{b64_encoded});
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    .stApp::before {{
        content: "";
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.6);
        z-index: -1;
    }}
    h1, h3, p, label {{
        color: #ffffff !important;
        text-shadow: 2px 2px 8px rgba(0,0,0,0.9);
    }}
    h1 {{
        font-size: 3rem !important;
        font-weight: 700 !important;
        letter-spacing: 2px;
    }}
    h3 {{
        background: rgba(30, 30, 30, 0.9);
        padding: 1rem;
        border-radius: 8px;
        border-left: 5px solid #ffd700;
        font-size: 1.5rem !important;
    }}
    .stSelectbox label {{
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        color: #ffd700 !important;
    }}
    .stSelectbox > div > div {{
        background-color: rgba(30, 30, 30, 0.8);
        backdrop-filter: blur(10px);
        border: 2px solid rgba(255, 215, 0, 0.5);
        color: white !important;
        font-size: 1rem;
    }}
    .stSelectbox > div > div:hover {{
        border-color: #ffd700;
        background-color: rgba(40, 40, 40, 0.9);
    }}
    .movie-card {{
        background: rgba(30, 30, 30, 0.9);
        backdrop-filter: blur(10px);
        color: #ffffff;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 8px;
        font-size: 0.95rem;
        font-weight: 600;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.7);
        border: 2px solid rgba(255, 215, 0, 0.3);
    }}
    .movie-card:hover {{
        background: rgba(50, 50, 50, 0.95);
        transform: translateY(-5px);
        transition: all 0.3s ease;
        border-color: #ffd700;
        box-shadow: 0 8px 20px rgba(255, 215, 0, 0.4);
    }}
    .stButton > button {{
        background-color: rgba(30, 30, 30, 0.9);
        color: #ffd700;
        border: 2px solid #ffd700;
        font-weight: 600;
        padding: 0.6rem 2rem;
        border-radius: 4px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.3);
    }}
    .stButton > button:hover {{
        background-color: #ffd700;
        color: #000000;
        border-color: #ffd700;
    }}
    </style>
    """
    st.markdown(style, unsafe_allow_html=True)

# Set background
set_background('images/76889recommender-system-for-movie-recommendation.jpg')

# Header
st.title("🎬 Movie Recommender")
st.write("Find similar movies you'll love")

# Select movie
selected_movie = st.selectbox("Choose a movie:", movies['title'].values)

# Recommend function
def recommend(movie):
    idx = movies[movies['title'] == movie].index[0]
    distances = similarity[idx]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    return [movies.iloc[i[0]].title for i in movies_list]

# Show recommendations
if st.button("Get Recommendations", type="primary"):
    st.write("###  Recommended Movies:")
    
    recommendations = recommend(selected_movie)
    
    # Display with images in columns
    cols = st.columns(5)
    for idx, movie in enumerate(recommendations):
        with cols[idx]:
            # Pick a random movie poster image
            img_file = random.choice(movie_images)
            st.image(f'images/{img_file}', use_column_width=True)
            st.markdown(f'<div class="movie-card">{movie}</div>', unsafe_allow_html=True)


