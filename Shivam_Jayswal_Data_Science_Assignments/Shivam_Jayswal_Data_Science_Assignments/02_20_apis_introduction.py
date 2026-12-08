import requests

# 1. JSONPlaceholder post objects contain userId, id, title and body.
try:
    response=requests.get("https://jsonplaceholder.typicode.com/posts",timeout=15)
    response.raise_for_status()
    posts=response.json()
    print("Keys in a post:",list(posts[0].keys()))
except requests.RequestException as error: print(error)

# 2. Postman GET task:
# Method GET; URL https://jsonplaceholder.typicode.com/users
# Press Send. Check Headers and Body tabs and take your own screenshots.

# 3. JavaScript function for first comment (run in browser console).
javascript = """
async function fetchFirstComment() {
  const response = await fetch('https://jsonplaceholder.typicode.com/comments');
  const comments = await response.json();
  console.log(comments[0].name, comments[0].email);
}
fetchFirstComment();
"""
print(javascript)

# 4. Postman POST task:
# URL https://jsonplaceholder.typicode.com/posts
# Body -> raw -> JSON:
# {"title":"My practice post","body":"Learning APIs","userId":7}
# A successful test response usually has status 201 and an id.

# 5. API rate limit means maximum requests allowed in a time period.
# If exceeded, the service may return HTTP 429 (Too Many Requests).
