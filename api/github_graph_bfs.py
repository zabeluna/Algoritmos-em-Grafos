import requests
from collections import deque

def get_followers(user):

    url = f"https://api.github.com/users/{user}/followers"
    response = requests.get(url)

    data = response.json()

    followers = []

    for f in data:
        followers.append(f["login"])

    return followers


def bfs(start, target):

    visited = set()
    queue = deque([(start,0)])

    while queue:

        user, dist = queue.popleft()

        if user == target:
            return dist

        if user not in visited:

            visited.add(user)

            neighbors = get_followers(user)

            for n in neighbors:
                queue.append((n, dist+1))

    return -1


print(bfs("torvalds","octocat"))