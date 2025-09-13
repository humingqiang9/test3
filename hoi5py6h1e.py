# API Response Data
# URL: https://jsonplaceholder.typicode.com/posts/1
# Status Code: 200
# Retrieved: Sat, 13 Sep 2025 09:35:01 GMT

import json

# Response data
data = {
  "userId": 1,
  "id": 1,
  "title": "sunt aut facere repellat provident occaecati excepturi optio reprehenderit",
  "body": "quia et suscipit\nsuscipit recusandae consequuntur expedita et cum\nreprehenderit molestiae ut ut quas totam\nnostrum rerum est autem sunt rem eveniet architecto"
}

# Print the data
print(json.dumps(data, indent=2))
