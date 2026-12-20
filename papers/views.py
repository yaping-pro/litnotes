import json

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Paper, Tag


def index(request):
    if not request.user.is_authenticated:
        return redirect("login")
    q = request.GET.get("q", "").strip()
    tag = request.GET.get("tag", "").strip()
    papers = Paper.objects.filter(owner=request.user)
    if q:
        papers = papers.filter(Q(title__icontains=q) | Q(authors__icontains=q) | Q(notes__icontains=q))
    if tag:
        papers = papers.filter(tags__name=tag)
    tags = Tag.objects.filter(papers__owner=request.user).distinct()
    return render(request, "papers/index.html", {"papers": papers, "tags": tags, "q": q, "tag": tag})


@login_required
def create(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        authors = request.POST.get("authors", "").strip()
        year = request.POST.get("year", "").strip()
        notes = request.POST.get("notes", "").strip()
        if not title or not authors or not year.isdigit():
            return render(request, "papers/create.html", {"error": "Title, authors and numeric year are required."}, status=400)
        paper = Paper.objects.create(owner=request.user, title=title, authors=authors, year=int(year), notes=notes)
        for name in request.POST.get("tags", "").split(","):
            name = name.strip()
            if name:
                tag, _ = Tag.objects.get_or_create(name=name)
                paper.tags.add(tag)
        return redirect("detail", pk=paper.pk)
    return render(request, "papers/create.html")


@login_required
def detail(request, pk):
    paper = get_object_or_404(Paper, pk=pk, owner=request.user)
    return render(request, "papers/detail.html", {"paper": paper})


@login_required
def edit(request, pk):
    paper = get_object_or_404(Paper, pk=pk, owner=request.user)
    if request.method == "POST":
        paper.title = request.POST.get("title", "").strip() or paper.title
        paper.authors = request.POST.get("authors", "").strip() or paper.authors
        year = request.POST.get("year", "").strip()
        if year.isdigit():
            paper.year = int(year)
        paper.notes = request.POST.get("notes", paper.notes)
        paper.save()
        paper.tags.clear()
        for name in request.POST.get("tags", "").split(","):
            name = name.strip()
            if name:
                tag, _ = Tag.objects.get_or_create(name=name)
                paper.tags.add(tag)
        return redirect("detail", pk=paper.pk)
    return render(request, "papers/edit.html", {"paper": paper})


@login_required
@require_POST
def delete(request, pk):
    paper = get_object_or_404(Paper, pk=pk, owner=request.user)
    paper.delete()
    return redirect("index")


def api_papers(request):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "auth"}, status=403)
    q = request.GET.get("q", "").strip()
    papers = Paper.objects.filter(owner=request.user)
    if q:
        papers = papers.filter(Q(title__icontains=q) | Q(authors__icontains=q))
    return JsonResponse({"papers": [
        {"id": p.id, "title": p.title, "authors": p.authors, "year": p.year,
         "tags": [t.name for t in p.tags.all()]} for p in papers[:50]
    ]})


def register(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        if not username or len(password) < 8:
            return render(request, "papers/register.html", {"error": "Username required, password at least 8 characters."}, status=400)
        if User.objects.filter(username=username).exists():
            return render(request, "papers/register.html", {"error": "Username already taken."}, status=400)
        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect("index")
    return render(request, "papers/register.html")


def login_view(request):
    if request.method == "POST":
        user = authenticate(request, username=request.POST.get("username"), password=request.POST.get("password"))
        if user is None:
            return render(request, "papers/login.html", {"error": "Invalid credentials."}, status=400)
        login(request, user)
        return redirect("index")
    return render(request, "papers/login.html")


def logout_view(request):
    logout(request)
    return redirect("login")
