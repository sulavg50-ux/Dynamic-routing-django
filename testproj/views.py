from django.shortcuts import render

# Create your views here.
def show(request, pk):
    return render(request, 'testproj/show.html', {'pk': pk})
