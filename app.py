import streamlit as st
from matplotlib import pyplot as plt

import preprocessor
import helper
from helper import fetch_stat, activity_heatmap

st.sidebar.title("Whatsapp Chat Analyzer")

import pandas as pd
from io import StringIO

uploaded_file = st.sidebar.file_uploader("Choose a file")
if uploaded_file is not None:
    # To read file as bytes:
    bytes_data = uploaded_file.getvalue()
    data=bytes_data.decode("utf-8")
    df=preprocessor.preprocess(data)

    # st.dataframe(df)

    #fetch unique users
    user_list=df["users"].unique().tolist()
    user_list.remove("group_notification")
    user_list.sort()
    user_list.insert(0,"Overall")
    selected_user=st.sidebar.selectbox("Show Analysis Wrt",user_list)

    if st.sidebar.button("Analyze"):
        st.title("Top Statistics")
        col1 , col2  , col3 , col4 = st.columns(4)
        num_message,num_word,num_media,num_link=fetch_stat(selected_user=selected_user,df=df)

        with col1:
            st.header("Total Message")
            st.title(num_message)
        with col2:
            st.header("Total Words")
            st.title(num_word)
        with col3:
            st.header("Media Shared")
            st.title(num_media)
        with col4:
            st.header("Links Shared")
            st.title(num_link)



# Monthly Timeline
    st.title("Monthly Timeline")
    timeline=helper.monthly_timeline(selected_user, df)
    fig , ax = plt.subplots()
    ax.plot(timeline["time"], timeline["messages"],color="green")
    plt.xticks(rotation="vertical")
    st.pyplot(fig)



# week_activity_map
    st.title("Week Acitivity")

    col1 ,col2=st.columns(2)
    with col1:
        st.header("Most Busy Day")
        week_acivity_df = helper.week_activity_map(selected_user, df)
        fig ,ax = plt.subplots()
        ax.bar(week_acivity_df.index,week_acivity_df.values,color="red")
        plt.xticks(rotation="vertical")
        st.pyplot(fig)

    with col2:
        st.header("Most Busy Month")
        month_acivity_df = helper.month_activity_map(selected_user, df)
        fig ,ax = plt.subplots()
        ax.bar(month_acivity_df.index,month_acivity_df.values,color="orange")
        plt.xticks(rotation="vertical")
        st.pyplot(fig)

    import seaborn as sns
    st.title("Week Acitivity Map")
    user_heatmap=helper.activity_heatmap(selected_user, df)
    fig,ax = plt.subplots()
    ax=sns.heatmap(user_heatmap)
    st.pyplot(fig)






#Most busy user
    if (selected_user=="Overall"):
        st.title("Most Busy Users")

        x,new_df=helper.most_busy_users(df)
        fig , ax = plt.subplots()


        col1, col2 = st.columns(2)


        with col1:
            ax.bar(x.index, x.values)
            plt.xticks(rotation="vertical")
            st.pyplot(fig)
        with col2:
            st.dataframe(new_df)


#word Cloud

    st.title("Word Cloud")
    df_wc=helper.create_word_cloud(df=df,selected_user=selected_user)

    if df_wc is not None:
        fig, ax = plt.subplots()
        ax.imshow(df_wc)
        st.pyplot(fig)
    else :
        st.write("This guy doesn't message any thing")


#most common words
    st.title("Most common used words")
    most_common_df=helper.most_common_words(selected_user=selected_user,df=df)
    if(most_common_df is  None or most_common_df.empty):
        st.write("No words found after removing stop words ")
    else:
        most_common_df.rename(columns={0:"Used Word",1:"Counts"}, inplace=True)
        fig, ax = plt.subplots()
        ax.barh(most_common_df["Used Word"], most_common_df["Counts"],color="r")
        plt.xticks(rotation="vertical")
        st.pyplot(fig)
        st.dataframe(most_common_df)

# import helper
# print(helper.__file__)

# emoji analysis
    st.title("Emoji Analysis")
    emoji_df=helper.emoji_helper(df=df,selected_user=selected_user)
    emoji_df.rename(columns={0:"Emoji",1:"Emoji Count"}, inplace=True)
    col1, col2 = st.columns(2)
    with col1:
        st.dataframe(emoji_df)
    with col2:
        if emoji_df.empty:
            st.write("No emojis found")
        else:
            fig, ax = plt.subplots()
            ax.pie(
            emoji_df["Emoji Count"],
            labels=emoji_df["Emoji"],
            autopct="%0.1f%%"
            )
            st.pyplot(fig)


