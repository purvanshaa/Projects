from django.http import HttpResponse

def aboutUs(response):
    return HttpResponse("Hello this is Httpresponse")

def Course(request):
    return HttpResponse(id+" welcome to django application")