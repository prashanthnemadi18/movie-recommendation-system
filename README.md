# 🎬 Movie Recommendation System

A machine learning-based desktop application that provides personalized movie recommendations. This system utilizes content-based filtering and movie metadata to suggest movies that users are likely to enjoy.

## Table of Contents
- [Description](#description)
- [Features](#features)
- [Datasets](#datasets)
- [APIs Used](#apis-used)
- [Screenshots](#screenshots)
- [Installation](#installation)
- [Contributing](#contributing)
- [Authors](#authors)
- [License](#license)

## Description

This Movie Recommendation System uses machine learning algorithms to analyze movie features such as genres, keywords, cast, crew, and plot overview. By calculating similarity scores between movies, the system recommends films that share similar characteristics with the user's selected movie.

The application is built using:
- **Python** for backend processing
- **Scikit-learn** for machine learning algorithms
- **Streamlit** for the web interface
- **Pandas** for data manipulation

## Features

✨ **Content-Based Filtering**: Recommends movies based on movie metadata (genres, cast, crew, keywords, overview)

🎯 **Accurate Recommendations**: Uses cosine similarity to find the most similar movies

🖥️ **User-Friendly Interface**: Simple and intuitive Streamlit web interface with cinematic dark theme

⚡ **Fast Performance**: Pre-computed similarity matrix for instant recommendations

📊 **Large Dataset**: Trained on 4800+ movies from TMDB dataset

🔍 **Smart Search**: Easy dropdown selection from entire movie database

🎬 **Visual Display**: Movie poster images displayed with each recommendation (images sourced from Pinterest)

## Datasets

The system uses the TMDB 5000 Movie Dataset:

- **tmdb_5000_movies.csv**: Contains movie metadata including:
  - Movie titles
  - Overview/plot
  - Genres
  - Keywords
  - Budget and revenue
  - Release dates

- **tmdb_5000_credits.csv**: Contains cast and crew information:
  - Cast members
  - Director information
  - Crew details

Dataset Source: [TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)

## APIs Used

This project currently does not use any external APIs. It works entirely with local datasets and pre-computed similarity matrices for fast, offline movie recommendations.

**Potential Future Enhancements:**
- **TMDB API**: Could be integrated to fetch real-time movie posters and updated information
- **OMDb API**: Could provide additional movie details and ratings

For now, the system uses static datasets and locally stored images for a fully offline experience.

## Screenshots

### Application Interface
![Movie Recommender Interface](images/76889recommender-system-for-movie-recommendation.jpg)

The application features a cinematic dark theme with movie poster displays for each recommendation.

*Note: Movie poster images in this project are collected from Pinterest for demonstration purposes.*

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Steps

1. Clone the repository
```bash
git clone https://github.com/prashanthnemadi18/movie-recommendation-system.git
cd movie-recommendation-system
```

2. Install required packages
```bash
pip install -r requirements.txt
```

3. Run the movie recommender script to generate model files
```bash
python movie_recommender.py
```

4. Launch the Streamlit app
```bash
streamlit run app.py
```

5. Open your browser and navigate to `http://localhost:8501`

## Usage

1. Select a movie from the dropdown menu
2. Click the "Recommend" button
3. View the top 5 similar movie recommendations

## Project Structure

```
movie-recommendation-system/
│
├── movie_recommender.py      # Main ML script for training
├── app.py                     # Streamlit web application
├── requirements.txt           # Python dependencies
├── tmdb_5000_movies.csv      # Movie dataset
├── tmdb_5000_credits.csv     # Credits dataset
├── movie_list.pkl            # Processed movie data (generated)
├── similarity.pkl            # Similarity matrix (generated)
├── images/                   # Movie poster images (from Pinterest)
│   └── *.jpg                 # Various movie posters
└── README.md                 # Project documentation
```

**Note:** Movie poster images used in this project are collected from Pinterest for educational and demonstration purposes.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Authors

**Prashanth Nemadi**
- 💼 LinkedIn: [Prashanth Nemadi](https://www.linkedin.com/in/prashanth-nemadi-b68293379/)
- 🐙 GitHub: [@prashanthnemadi18](https://github.com/prashanthnemadi18)
- 📧 Email: prashanthnemadi@gmail.com

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- TMDB for providing the movie dataset
- Scikit-learn for machine learning tools
- Streamlit for the web framework

---

Made with ❤️ by [Prashanth Nemadi](https://github.com/prashanthnemadi18)
