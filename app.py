# import streamlit as st
# import pandas as pd
# import pickle
# import requests


# # Fetch poster from TMDB API

# @st.cache_data
# def fetch_poster(movie_id):

#     api_key = "24e5fea225e2bc1187311f4340feec18"

#     url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US"

#     try:

#         response = requests.get(url, timeout=10)

#         data = response.json()

#         poster_path = data.get('poster_path')

#         if poster_path:
#             return "https://image.tmdb.org/t/p/w500/" + poster_path
#         else:
#             return "https://via.placeholder.com/500x750?text=No+Poster"

#     except requests.exceptions.RequestException:
#         return "https://via.placeholder.com/500x750?text=Connection+Error"

# def recommend(movie):

#     movie_index = movies[movies['title'] == movie].index[0]

#     distances = similarity[movie_index]

#     movies_list = sorted(
#         list(enumerate(distances)),
#         reverse=True,
#         key=lambda x: x[1]
#     )[1:6]

#     recommended_movies = []
#     recommended_posters = []

#     for i in movies_list:

#         movie_id = movies.iloc[i[0]].movie_id

#         recommended_movies.append(movies.iloc[i[0]].title)

#         recommended_posters.append(fetch_poster(movie_id))

#     return recommended_movies, recommended_posters


# # Load movie data
# movie_dict = pickle.load(open('movie_dict.pkl', 'rb'))

# movies = pd.DataFrame(movie_dict)

# # Load similarity matrix
# similarity = pickle.load(open('similarity.pkl', 'rb'))


# # Streamlit UI
# st.title("Movie Recommendation System")

# selected_movie = st.selectbox(
#     "Select a movie",
#     movies['title'].values
# )


# # Show selected movie poster
# movie_id = movies[movies['title'] == selected_movie]['movie_id'].values[0]

# poster = fetch_poster(movie_id)

# st.image(poster)


# # Recommendation button
# if st.button('Recommend'):

#     names, posters = recommend(selected_movie)

#     col1, col2, col3, col4, col5 = st.columns(5)

#     with col1:
#         st.text(names[0])
#         st.image(posters[0])

#     with col2:
#         st.text(names[1])
#         st.image(posters[1])

#     with col3:
#         st.text(names[2])
#         st.image(posters[2])

#     with col4:
#         st.text(names[3])
#         st.image(posters[3])

#     with col5:
#         st.text(names[4])
#         st.image(posters[4])

import streamlit as st
import pandas as pd
import pickle
import requests


# ---------------- PAGE SETTINGS ---------------- #

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)


# ---------------- FETCH POSTER FUNCTION ---------------- #

@st.cache_data
def fetch_poster(movie_id):

    api_key = "24e5fea225e2bc1187311f4340feec18"

    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US"

    try:

        response = requests.get(url, timeout=10)

        data = response.json()

        poster_path = data.get('poster_path')

        # If poster exists
        if poster_path is not None:

            full_path = "https://image.tmdb.org/t/p/w500/" + poster_path

            return full_path

        # If no poster available
        else:

            return "https://via.placeholder.com/300x450?text=No+Poster"

    # Handle internet/API errors
    except requests.exceptions.RequestException:

        return "https://via.placeholder.com/300x450?text=Connection+Error"


# ---------------- RECOMMEND FUNCTION ---------------- #

def recommend(movie):

    # Get selected movie index
    movie_index = movies[movies['title'] == movie].index[0]

    # Get similarity scores
    distances = similarity[movie_index]

    # Sort similarity scores
    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_movies = []
    recommended_posters = []

    count = 0

    # Loop through recommended movies
    for i in movies_list[1:]:

        # Get TMDB movie id
        movie_id = movies.iloc[i[0]]['movie_id']

        # Fetch poster
        poster = fetch_poster(movie_id)

        # Skip movies without posters
        if "No+Poster" not in poster and "Connection+Error" not in poster:

            # Append movie title
            recommended_movies.append(
                movies.iloc[i[0]]['title']
            )

            # Append poster
            recommended_posters.append(poster)

            count += 1

        # Stop after 5 movies
        if count == 5:
            break

    return recommended_movies, recommended_posters


# ---------------- LOAD PICKLE FILES ---------------- #

movie_dict = pickle.load(open('movie_dict.pkl', 'rb'))

movies = pd.DataFrame(movie_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))


# ---------------- UI ---------------- #

st.markdown(
    "<h1 style='text-align:center;'>🎬 Movie Recommendation System</h1>",
    unsafe_allow_html=True
)


# Movie dropdown
selected_movie = st.selectbox(
    "Select a movie",
    movies['title'].values
)


# Show selected movie poster
movie_id = movies[movies['title'] == selected_movie]['movie_id'].values[0]

poster = fetch_poster(movie_id)

st.image(poster, width=300)


# ---------------- RECOMMEND BUTTON ---------------- #

if st.button('Recommend'):

    names, posters = recommend(selected_movie)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.image(posters[0], width=200)
        st.caption(names[0])

    with col2:
        st.image(posters[1], width=200)
        st.caption(names[1])

    with col3:
        st.image(posters[2], width=200)
        st.caption(names[2])

    with col4:
        st.image(posters[3], width=200)
        st.caption(names[3])

    with col5:
        st.image(posters[4], width=200)
        st.caption(names[4])










