from wordcloud import WordCloud
from collections import Counter
import emoji

def fetch_stat(selected_user,df):
    if(selected_user != "Overall"):
        df = df[df["users"] == selected_user]



    # number of messages
    num_message=df.shape[0]

    # number of words in messages
    num_word = 0
    for message in df["messages"]:
        num_word = num_word + len(message.split())

    # number of media
    num_media=df[df["messages"]=='<Media omitted>\n'].shape[0]

    # number of link shared
    from urlextract import URLExtract
    extractor = URLExtract()
    urls = []
    for i in df["messages"]:
        urls.extend(extractor.find_urls(i))

    num_link=len(urls)

    return num_message,num_word,num_media,num_link

import pandas as pd

def most_busy_users(df):
    x = df["users"].value_counts().head()
    df=(df["users"].value_counts()/df.shape[0]*100).reset_index().rename(columns={"users":"Users","count":"Percentage"})
    return x,df

def create_word_cloud(df, selected_user):

    if selected_user != "Overall":
        df = df[df["users"] == selected_user]

    temp = df[df["messages"] != "<Media omitted>\n"]
    temp = temp[temp["users"] != "group_notification"]
    temp = temp[temp["messages"] != "This message was deleted\n"]
    temp = temp[temp["messages"] != "Missed voice call\n"]
    temp = temp[temp["messages"] != "Missed group video call\n"]
    temp = temp[temp["messages"] != "Missed video call\n"]

    with open("stop_hinglish.txt", "r", encoding="utf-8") as f:
        stop_words = set(f.read().splitlines())

    def remove_stopwords(text):
        words = []
        for word in text.lower().split():
            if word not in stop_words:
                words.append(word)

        return " ".join(words)

    text = temp["messages"].apply(remove_stopwords).str.cat(sep=" ")

    if text.strip() == "":
        return None

    wc = WordCloud(
        width=500,
        height=500,
        min_font_size=10,
        background_color="white"
    )

    return wc.generate(text)

def most_common_words(selected_user,df):
    if (selected_user != "Overall"):
        df = df[df["users"] == selected_user]

    temp = df[df["messages"] != "<Media omitted>\n"]
    temp = temp[temp["users"] != "group_notification"]
    temp = temp[temp["messages"] != "This message was deleted\n"]
    temp = temp[temp["messages"] != "Missed voice call\n"]
    temp = temp[temp["messages"] != "Missed group video call\n"]
    temp = temp[temp["messages"] != "Missed video call\n"]

    f = open("stop_hinglish.txt", "r")
    stop_words = f.read()

    words = []
    for message in temp["messages"]:
        for word in message.lower().split():
            if word not in stop_words:
                words.append(word)

    if len(words) == 0:
        return None

    from collections import Counter
    most_common_df=pd.DataFrame(Counter(words).most_common(min(len(set(words)),20)))

    return most_common_df




def emoji_helper(selected_user,df):
    if (selected_user != "Overall"):
        df = df[df["users"] == selected_user]

    emojis = []

    for message in df["messages"]:
        emojis.extend([e["emoji"] for e in emoji.emoji_list(message)])

    return pd.DataFrame(Counter(emojis).most_common(len(Counter(emojis))))


def monthly_timeline(selected_user,df):
    if (selected_user != "Overall"):
        df = df[df["users"] == selected_user]

    timeline = df.groupby(["year", "month_num", "month"]).count()["messages"].reset_index()
    time = []
    for i in range(timeline.shape[0]):
        time.append(timeline["month"][i] + "-" + str(timeline["year"][i]))

    timeline["time"] = time
    return timeline

def week_activity_map(selected_user,df):
    if (selected_user != "Overall"):
        df = df[df["users"] == selected_user]

    return df["day_name"].value_counts()

def month_activity_map(selected_user,df):
    if (selected_user != "Overall"):
        df = df[df["users"] == selected_user]

    return df["month"].value_counts()


def activity_heatmap(selected_user,df):
    if (selected_user != "Overall"):
        df = df[df["users"] == selected_user]

    import seaborn as sns
    user_heatmap=df.pivot_table(index="day_name", columns="period", values="messages", aggfunc="count").fillna(0)
    return user_heatmap
