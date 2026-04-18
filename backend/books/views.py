from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Book
from .rag import add_book_embedding, query_rag

@api_view(['GET'])
def list_books(request):
    books = Book.objects.all().values()
    return Response(list(books))

@api_view(['POST'])
def add_book(request):
    book = Book.objects.create(**request.data)
    add_book_embedding(book)
    return Response({"msg":"added & embedded"})

@api_view(['POST'])
def ask(request):
    q = request.data.get('question')
    ans = query_rag(q)
    return Response({"answer": ans})
