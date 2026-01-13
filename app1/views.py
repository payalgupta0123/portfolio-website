from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')
def skill(request):
    return render(request,'skill.html')
def project(request):
    return render(request, 'project.html')
