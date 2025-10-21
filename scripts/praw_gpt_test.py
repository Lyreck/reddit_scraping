import praw
import pandas as pd

import os

from dotenv import load_dotenv
load_dotenv() # load secrets into environment variables from .env file.

reddit = praw.Reddit(
    client_id=os.environ.get("REDDIT_CLIENT_ID"),
    client_secret=os.environ.get("REDDIT_CLIENT_SECRET"),
    user_agent=os.environ.get("REDDIT_USER_AGENT"),
)

# --- CONFIGURATION ---
REDDIT_CLIENT_ID = "cyGR8-u-ZhkISpgnXLakvw"
REDDIT_CLIENT_SECRET = "9soAN8JwwOYrIv6LhtZ5pQxW8xHfLQ"
REDDIT_USER_AGENT = "python:sub_scrapping:v1.0 (by u/Lyreck7)" #<platform>:<app ID>:<version string> (by u/<Reddit username>)
SUBREDDIT_NAME = "GPTzero"  # change this to get a different subreddit.

# --- INITIALIZE API ---
reddit = praw.Reddit(
    client_id=REDDIT_CLIENT_ID,
    client_secret=REDDIT_CLIENT_SECRET,
    user_agent=REDDIT_USER_AGENT,
)

# --- COLLECT POSTS ---
subreddit = reddit.subreddit(SUBREDDIT_NAME)

# Example: get the top 100 posts from the last month
posts = []
for submission in subreddit.new(limit=None):
    submission.comments.replace_more(limit=0) #remove the "more comments" - might mean some comments are not taken up.
    # From the documentation:
    # note that the value of submission.num_comments may not match up 100% with the number of comments extracted via PRAW. This discrepancy is normal as that count includes deleted, removed, and spam comments.

    posts.append({
        "id": submission.id,
        "title": submission.title,
        "score": submission.score, #number of upvotes
        "upvote_ratio": submission.upvote_ratio,
        "num_comments": submission.num_comments,
        "author": str(submission.author), #submission.author is an instance of Redditor.
        "created_utc": submission.created_utc, #Time the submission was created, represented in Unix Time.
        "url": submission.url,
        "selftext": submission.selftext, #The submissions’ selftext - an empty string if a link post.
        "all_comments" : [comm.body for comm in submission.comments.list()] #comments in a single list. One can check whether num_comments == len(all_comments) but in general it is not the case for the reasons explained above
    })

# --- SAVE TO DATAFRAME ---
df = pd.DataFrame(posts)
print(df.head())

# --- OPTIONAL: SAVE TO CSV ---
df.to_csv(f"{SUBREDDIT_NAME}_posts.csv", index=False)
print(f"Saved {len(df)} posts from r/{SUBREDDIT_NAME}")
