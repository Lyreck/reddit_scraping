import praw

reddit = praw.Reddit(
    client_id="PUT CLIENT ID HERE",
    client_secret="PUT YOUR SECRET HERE",
    user_agent="<platform>:<app ID>:<version string> (by u/<Reddit username>)"
)

subreddit = reddit.subreddit("GPTzero") # example subreddit with only 6 posts

for submission in subreddit.new(limit=10):
    print(submission.title)
