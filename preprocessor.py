import pandas as pd
import re


def preprocess(data):
    pattern = r"\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}\s*(?:am|pm|AM|PM)\s-\s"
    message = re.split(pattern, data)[1:]
    data = data.replace('\u202f', ' ')
    dates = re.findall(pattern, data)
    dates = re.findall(pattern, data)
    df = pd.DataFrame({"user_message": message, "message_date": dates})
    df["message_date"] = pd.to_datetime(
        df["message_date"]
        .str.replace('\u202f', ' ', regex=False)
        .str.upper()
        .str.strip(),
        format="%d/%m/%y, %I:%M %p -"
    )

    # seperate user name and mesage
    users = []
    messages = []
    for message in df["user_message"]:
        entry = re.split("([\w\W]+?):\s", message)
        if entry[1:]:  # user name
            users.append(entry[1])
            messages.append(entry[2])
        else:
            users.append("group_notification")
            messages.append(entry[0])

    df["users"] = users
    df["messages"] = messages
    df.drop(columns=["user_message"], inplace=True)

    df["year"]=df["message_date"].dt.year
    df["month"] = df["message_date"].dt.month_name()
    df["month_num"] = df["message_date"].dt.month
    df["day"] = df["message_date"].dt.day
    df["day_name"] = df["message_date"].dt.day_name()
    df["hour"] = df["message_date"].dt.hour
    df["minute"] = df["message_date"].dt.minute

    period = []
    for hour in df[["day_name", "hour"]]["hour"]:
        if (hour == 23):
            period.append(str(hour) + "-" + str("00"))
        elif (hour == 0):
            period.append(str(00) + "-" + str(hour + 1))
        else:
            period.append(str(hour) + "-" + str(hour + 1))
    df["period"] = period

    return df