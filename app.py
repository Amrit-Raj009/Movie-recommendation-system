import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)


# -----------------------------
# Title
# -----------------------------
st.title("🎬 Movie Recommendation System")
st.write(
    "Find movies similar to your favorite movie using "
    "TF-IDF Vectorization and Cosine Similarity"
)


# -----------------------------
# Movie Dataset
# -----------------------------
movies = pd.DataFrame({
    "title": [
        "Interstellar", "Inception", "The Martian", "Arrival",
        "The Matrix", "Avatar", "Titanic", "The Notebook",
        "Avengers: Endgame", "Iron Man", "Jurassic Park",
        "The Dark Knight"
    ],

    "description": [
        "space science fiction astronauts future adventure",
        "science fiction dreams technology thriller mind bending",
        "space science fiction astronaut survival mars adventure",
        "science fiction aliens language space mystery",
        "science fiction technology artificial intelligence action",
        "science fiction space aliens adventure fantasy",
        "romance drama ship ocean historical tragedy",
        "romance relationship love drama emotional",
        "superhero action marvel time travel adventure",
        "superhero action technology marvel engineering",
        "dinosaurs science adventure action island",
        "superhero action crime batman thriller"
    ]
})


# -----------------------------
# Text Vectorization
# -----------------------------
movie_vectorizer = TfidfVectorizer(
    stop_words="english"
)

movie_matrix = movie_vectorizer.fit_transform(
    movies["description"]
)


# -----------------------------
# Similarity Calculation
# -----------------------------
similarity_matrix = cosine_similarity(
    movie_matrix
)


# -----------------------------
# Recommendation Function
# -----------------------------
def recommend_movies(movie_title, number_of_recommendations=5):

    movie_index = movies.index[
        movies["title"] == movie_title
    ][0]


    similarity_scores = list(
        enumerate(similarity_matrix[movie_index])
    )


    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )


    recommendations = []

    for index, score in similarity_scores:

        if index != movie_index:

            recommendations.append({
                "Movie": movies.iloc[index]["title"],
                "Similarity Score": round(score, 3)
            })


        if len(recommendations) == number_of_recommendations:
            break


    return pd.DataFrame(recommendations)



# -----------------------------
# Streamlit User Interface
# -----------------------------

selected_movie = st.selectbox(
    "Choose a movie",
    movies["title"]
)


number = st.slider(
    "Number of recommendations",
    min_value=1,
    max_value=10,
    value=5
)


if st.button("Recommend Movies"):

    st.subheader(
        f"Movies similar to {selected_movie}"
    )

    result = recommend_movies(
        selected_movie,
        number
    )

    st.dataframe(
        result,
        use_container_width=True
    )


# -----------------------------
# Dataset Preview
# -----------------------------
with st.expander("View Movie Dataset"):
    st.dataframe(
        movies,
        use_container_width=True
    )


st.markdown(
    "---\n"
    "Built using **Python | Scikit-learn | Streamlit**"
)