from django.shortcuts import render , HttpResponse
from datetime import datetime
from Home.models import Contact
from django.contrib import messages

# Create your views here.
def index(request):
   context= {
       'variable': "this is sent"
   }
   return render(request, 'index.html', context)
   #return HttpResponse("This is Home Page")

def about(request):
   return render(request, 'about.html')
    #return HttpResponse("This is About Page")

def services(request):
      return render(request, 'services.html')

   # return HttpResponse("This is Services Page")

def contact(request):
       if request.method=='POST':
             name = request.POST.get('name')
             email = request.POST.get('email')
             phone = request.POST.get('phone-number')
             desc = request.POST.get('desc')
             contact_instance = Contact(name=name, email=email, phone=phone, desc=desc, date=datetime.today())
             contact_instance.save()
             messages.success(request, "Your message has been sent!")
        
             return render(request, 'contact.html', {'contact': contact_instance})
   
       return render(request, 'contact.html')

   # return HttpResponse("This is Contact Page")


def vanilla(request):
      return render(request, 'vanilla.html')

        
