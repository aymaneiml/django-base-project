from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User, auth
# Create your views here.
def register(request):

    if request.method == 'POST':
        first_name = request.POST['first_name'] #'first_name is the name of the field in HTML
        last_name = request.POST['last_name']
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirme_password = request.POST['confirme_password']


        #check is passwords are matched
        if password == confirme_password :
            #check if username and email taken
            if User.objects.filter(username=username).exists():
                print(f'Username : {username} taken...')
                #send message to template
                messages.info(request, 'Username Taken')
                return redirect('register')
            elif User.objects.filter(email=email).exists():
                print(f'email : {email} taken..')
                messages.info(request, 'Email Taken')
                return redirect('register')
            else:
                #save the user
                user = User.objects.create_user(username=username,password=password, email=email, first_name=first_name, last_name=last_name)
                user.save()
                print(f'user created with username {username}')
                return redirect('login')

        else:
            print('passwords not matching..')
            messages.info(request, 'Password do not matching!!')
            return redirect('register')
        
            
    
    else:
        return render(request, 'register.html')
    
###################################################
###########LOGIN###################################
def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = auth.authenticate(username=username, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect("/")
        else:
            messages.info(request, 'invalid credentials')
            return redirect('login')

    else:
        return render(request, 'login.html')
    

################################################
###########LOG OUT##############################
def logout(request):
    auth.logout(request)
    return redirect('/')

