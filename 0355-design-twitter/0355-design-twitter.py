from collections import defaultdict

class Twitter:
    def __init__(self):
        self.timer = 0
        self.tweets = []
        self.follow_map = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.timer += 1
        self.tweets.append((self.timer, tweetId, userId))

    def getNewsFeed(self, userId: int) -> List[int]:
        followees = self.follow_map[userId] | {userId}
        feed = []
        for _, tweetId, uid in reversed(self.tweets):
            if uid in followees:
                feed.append(tweetId)
                if len(feed) == 10:
                    break
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follow_map[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follow_map[followerId].discard(followeeId)