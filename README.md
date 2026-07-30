# 🎬 Movie Recommendation System

## 📌 Project Overview

The Movie Recommendation System is a machine learning-based application that recommends similar movies based on their descriptions.

This project uses **Natural Language Processing (NLP)** techniques to analyze movie descriptions and find similarities between movies. The application is developed using **Python, Scikit-learn, and Streamlit**.

---

## 🚀 Features

- Select a movie from the available movie list
- Get similar movie recommendations
- Display similarity scores for recommended movies
- Interactive web interface using Streamlit
- Fast text-based movie similarity calculation

---

## 🛠️ Technology Stack

- **Python** - Core programming language
- **Pandas** - Data manipulation
- **Scikit-learn** - Machine learning library
- **TF-IDF Vectorizer** - Text feature extraction
- **Cosine Similarity** - Similarity calculation
- **Streamlit** - Web application framework

---

## ⚙️ Working Process

1. Movie data containing titles and descriptions is created.
2. Text descriptions are converted into numerical vectors using TF-IDF Vectorization.
3. Cosine similarity is calculated between all movie vectors.
4. When a user selects a movie, the system compares similarity scores.
5. The most similar movies are displayed as recommendations.

---

## 🧠 Algorithms Used

### TF-IDF Vectorization

TF-IDF converts movie descriptions into numerical feature vectors by calculating the importance of words in each description.

### Cosine Similarity

Cosine Similarity measures the similarity between movie vectors.

- Higher similarity score → Movies are more related
- Lower similarity score → Movies are less related

---

## 📂 Project Structure
Movie-Recommendation-System/
│
├── app.py
├── requirements.txt
└── README.md


---

## 📦 Installation and Setup

### Clone Repository

```bash
git clone https://github.com/your-username/movie-recommendation-system.git
cd movie-recommendation-system
pip install -r requirements.txt

▶️ Run Application

Start the Streamlit application:
streamlit run app.py

📋 Requirements
streamlit
pandas
scikit-learn

🔄 Project Workflow

Movie Dataset
      |
      ↓
Text Description Processing
      |
      ↓
TF-IDF Vectorization
      |
      ↓
Cosine Similarity Calculation
      |
      ↓
Find Similar Movies
      |
      ↓
Display Recommendations


🔮 Future Enhancements
Use a larger movie dataset
Add movie posters and ratings
Use advanced recommendation algorithms
Add user-based recommendations
Deploy with a cloud database

👨‍💻 Author

Amrit Raj
B.Tech Computer Science Engineering