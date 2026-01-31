from typing import Optional
from pydantic import BaseModel # pydantic already packed with fastapi 
from fastapi.params import Body
from fastapi import FastAPI, HTTPException
from random import randrange

app = FastAPI()

@app.get('/')
async def root():
    print('Welcome to my url!')
    return {'message': 'Hello world, and i love you do '}

class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = None
my_posts = [{'title': 'title of post1', 'content': 'content of post 1', 'id': 1}, {'title': 'favorite food', 'content': 'I like pizza', 'id' : 2}]
# @app.get('/') 


async def find_post(post_id):
    for p in my_posts:
        if p['id'] == post_id:
            return p
    return None

async def root():
    return 1

@app.get('/posts')
async def get_posts():
    return {'data': my_posts}

# request come in with get method url : '/'

# search for the first match

# @app.post('/posts1')
# async def create_post(user_sent_data: dict = Body(...)):
#     # send data to our api server
#     print(user_sent_data)
#     # print(post.model_dump())
#     return { f'title {user_sent_data['title']}, content {user_sent_data['content']} {user_sent_data['and']}'}
#     return {"new_post": f' title {['title']}, content {['content']}'}
#     # return {'new_post': f'title: {payload['title']} content: {payload['content']}'}

# title: str, content: str, category, bool published


@app.post('/posts')
async def create_post(post: Post):
    print(post)
    # convert pydantic model to a dict
    post_dict = post.__dict__
    post_dict['id'] = randrange(100000)
    my_posts.append(post_dict)
    # print(my_posts)  
    # print(post.model_dump)
    return {'data': my_posts}
    return {f'title: {post.title}, content: {post.content},  {post.rating}'}

@app.get('/posts/latest')
async def get_latest():
    if not my_posts:
        raise HTTPException(status_code = 404, detail = "No post found")
    return my_posts[-1]

@app.get('/posts/{post_id}') # id field refer to path parameter
async def get_post(post_id: int):
    post = find_post(post_id)
    if not post:
        raise HTTPException(status_code = 404, detail = 'Posts not found')
    return {'post': post['content']}