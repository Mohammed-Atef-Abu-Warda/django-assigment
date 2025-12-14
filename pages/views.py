from django.shortcuts import render
from datetime import date

def index(request):
    # Personal information data (replace with your own)
    context = {
        'full_name': 'Mohammed Atef ',  
        'last_name': 'AbuWarda',     
        'student_id': 120221420,     
        'address': 'North of Gaza',  
        'email': 'mohammedatefabuwarda229@gmail.com',              
        'date_of_birth': date(2004, 9, 22), 
        'additional_info': 'I am a student learning Django.',  
    }
    return render(request, 'pages/index.html', context)