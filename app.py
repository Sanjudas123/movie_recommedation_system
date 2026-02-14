from typing import final

import streamlit as st
import pickle
import pandas as pd


def recommand(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommanded_movies=[]
    for i in movies_list:
        recommanded_movies.append(movies.iloc[i[0]].title)
    return recommanded_movies



movie_dict= pickle.load(open('movie_dict.pkl','rb'))
movies= pd.DataFrame(movie_dict)

similarity= pickle.load(open('similarity.pkl','rb'))

st.title('movie recommender system')
selected_movie_name = st.selectbox(
    'Search here',
    movies['title'].values
)
if st.button('Recommand'):
    recommandations= recommand(selected_movie_name)
    for i in recommandations:
        st.write(i)
