from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def classes(request):
    return render(request, 'classes.html')

def contact(request):
    return render(request, 'contact.html')

def gallery(request):
    return render(request, 'gallery.html')

def course_dawyebiti(request):
    return render(request, 'course_dawyebiti.html')

def course_sakoncerto(request):
    return render(request, 'course_sakoncerto.html')

def course_samoyvarulo(request):
    return render(request, 'course_samoyvarulo.html')

def gallery_koncertebi(request):
    return render(request, 'gallery_koncertebi.html')

def gallery_gamzadeba(request):
    return render(request, 'gallery_gamzadeba.html')

def gallery_repeticia(request):
    return render(request, 'gallery_repeticia.html')

def gallery_zborebi(request):
    return render(request, 'gallery_zborebi.html')

def gallery_jildoebi(request):
    return render(request, 'gallery_jildoebi.html')
