"""
A complete, runnable Python script using FastAPI and Strawberry GraphQL (the modern, type-safe GraphQL library for Python). It includes queries, mutations, input types, and GraphiQL enabled out of the box.

Prerequisites
Install FastAPI, Strawberry (with FastAPI support), and Uvicorn:
pip install fastapi "strawberry-graphql[fastapi]" uvicorn

To run:
python main.py

Verify:
http://127.0.0.1:8000/graphql

Example Query (be sure to put this in the query editor pane on the top): 
query {
  hello(name: "Developer")
  books {
    id
    title
    author
    year
  }
}

Example Mutation:
mutation {
  addBook(data: { title: "Fluent Python", author: "Luciano Ramalho", year: 2022 }) {
    id
    title
    author
    year
  }
}

Example query with variable:
query GetBook($bookId: ID!) {
  book(id: $bookId) {
    id
    title
    author
    year
  }
}

(In the Variables pane:)

{
  "bookId": "1"
}

"""

from typing import List, Optional
import strawberry
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

# --- In-memory "database" for demonstration ---
BOOKS_DB: List[dict] = [
    {"id": "1", "title": "The Pragmatic Programmer", "author": "David Thomas", "year": 1999},
    {"id": "2", "title": "Designing Data-Intensive Applications", "author": "Martin Kleppmann", "year": 2017},
]
next_id = 3


# --- GraphQL Types & Inputs ---
@strawberry.type
class Book:
    id: strawberry.ID
    title: str
    author: str
    year: Optional[int] = None


@strawberry.input
class BookInput:
    title: str
    author: str
    year: Optional[int] = None


# --- Queries ---
@strawberry.type
class Query:
    @strawberry.field
    def hello(self, name: str = "World") -> str:
        return f"Hello, {name}!"

    @strawberry.field
    def books(self, author: Optional[str] = None) -> List[Book]:
        if author:
            return [
                Book(**b) for b in BOOKS_DB if b["author"].lower() == author.lower()
            ]
        return [Book(**b) for b in BOOKS_DB]

    @strawberry.field
    def book(self, id: strawberry.ID) -> Optional[Book]:
        for b in BOOKS_DB:
            if b["id"] == id:
                return Book(**b)
        return None


# --- Mutations ---
@strawberry.type
class Mutation:
    @strawberry.mutation
    def add_book(self, data: BookInput) -> Book:
        global next_id
        new_book = {
            "id": str(next_id),
            "title": data.title,
            "author": data.author,
            "year": data.year,
        }
        next_id += 1
        BOOKS_DB.append(new_book)
        return Book(**new_book)

    @strawberry.mutation
    def delete_book(self, id: strawberry.ID) -> bool:
        global BOOKS_DB
        initial_len = len(BOOKS_DB)
        BOOKS_DB = [b for b in BOOKS_DB if b["id"] != id]
        return len(BOOKS_DB) < initial_len


# --- FastAPI App Setup ---
schema = strawberry.Schema(query=Query, mutation=Mutation)
graphql_app = GraphQLRouter(schema)

app = FastAPI(title="FastAPI + Strawberry GraphQL Example")
app.include_router(graphql_app, prefix="/graphql")


@app.get("/health")
def health_check():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

"""
Why Strawberry + FastAPI?
Native type annotations: Uses standard Python dataclasses and type hints (Optional, List, strawberry.ID) so your GraphQL schema stays in sync with your Python types.

Async-ready: Works seamlessly with async def resolvers, FastAPI dependency injection (Depends), and Request context.

Clean separation: Standard REST endpoints (like /health or webhooks) can live right alongside /graphql in the same FastAPI app.
"""