import json
from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.shortcuts import get_object_or_404
from .models import Author, Book


@method_decorator(csrf_exempt, name='dispatch')
class AuthorListCreateView(View):

    def get(self, request):
        authors = Author.objects.all()
        data = [
            {
                "id": author.id,
                "name": author.name,
                "email": author.email
            }
            for author in authors
        ]
        return JsonResponse(data, safe=False, status=200)

    def post(self, request):
        try:
            body = json.loads(request.body)
            author = Author.objects.create(
                name=body.get("name"),
                email=body.get("email")
            )
            return JsonResponse({
                "id": author.id,
                "name": author.name,
                "email": author.email
            }, status=201)
        except Exception:
            return JsonResponse(
                {"error": "Invalid data"},
                status=400
            )

@method_decorator(csrf_exempt, name='dispatch')
class BookListCreateView(View):

    def get(self, request):
        books = Book.objects.select_related("author").all()
        data = [
            {
                "id": book.id,
                "title": book.title,
                "description": book.description,
                "author": book.author.id,
                "author_name": book.author.name,
                "published_at": book.published_at
            }
            for book in books
        ]
        return JsonResponse(data, safe=False, status=200)

    def post(self, request):
        try:
            body = json.loads(request.body)
            author = get_object_or_404(Author, id=body.get("author"))

            book = Book.objects.create(
                title=body.get("title"),
                description=body.get("description"),
                author=author,
                published_at=body.get("published_at")
            )

            return JsonResponse({
                "id": book.id,
                "title": book.title,
                "description": book.description,
                "author": book.author.id,
                "author_name": book.author.name,
                "published_at": book.published_at
            }, status=201)

        except Exception:
            return JsonResponse(
                {"error": "Invalid data"},
                status=400
            )


@method_decorator(csrf_exempt, name='dispatch')
class BookDeleteView(View):

    def delete(self, request, pk):
        book = get_object_or_404(Book, pk=pk)
        book.delete()
        return JsonResponse({}, status=204)