from django.shortcuts import render,redirect,HttpResponse
from django.contrib.auth.models import User
from django.contrib import messages
# from django.template.loader import render_to_string
# from django.utils.http import urlsafe_base64_decode,urlsafe_base64_encode
# from .utils import TokenGenerator,generate_token
# from django.utils.encoding import force_bytes

from django.contrib.auth import authenticate,login,logout
# Create your views here.
def signup(request):  
    if request.method == "POST":
            email = request.POST['email']
            password = request.POST['pass1']
            confirm_password = request.POST['pass2']
            if password != confirm_password:
                messages.warning(request , "password is not matching")
                return render(request , 'signup.html')
            
            try:
                if User.objects.get(username=email):
                    messages.info(request , "email is taken")
                    return render(request, 'signup.html')
                
            except Exception as identifier:
                pass
            
            user = User.objects.create_user(email,email,password)
            # user.is_active=False
            user.save()
            #to activate the email
            # email_subject="Activate Your Account"
            # message=render_to_string('activate.html' ,{
            #     'user':user,
            #     'domain':'127.0.0.1.8000',
            #     'uid':urlsafe_base64_encode(force_bytes(user.pk)),
            #     'token':generate_token.make_token(user)
            # })
        
               
                                
                   
            
            return HttpResponse("USER CREATED " , email)             
    return render (request, "signup.html")

def handlelogin(request):
    if request.method == "POST":
        username = request.POST['email']
        userpassword = request.POST['pass1']
        myuser = authenticate(username = username, password = userpassword)
        
        if myuser is not None :
            login(request , myuser)
            messages.success(request , "Login Success")
            return redirect('/')
        
        else:
            messages.error(request, "Invalid Credentials")
            return render(request , '/login/')
           
    return render (request, "login.html")

def handlelogout(request):
    logout(request)
    messages.success(request,"logout success" )
    return render(request , "login.html")

# Create your views here.
