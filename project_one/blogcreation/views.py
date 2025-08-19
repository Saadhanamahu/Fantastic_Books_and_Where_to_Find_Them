from django.shortcuts import render,redirect,HttpResponse
from .models import BlogPost
from .forms import BlogPostForm

# Create your views here.
def base(request):
    return HttpResponse("Hello World") 

def bloglist(request): #fetch all blogs stored in the database in list/dictionary format
   blogs=BlogPost.objects.all #DJANGO -> ORM (Obejct relational model): Makes it easy to query complex queries , ex: .all
   return render(request, "bloglist.html",{'blogs':blogs}) 

def create_blog(request): 
   if request.method == "POST" : #if submit button is clicked by user, then django's default form validation and authentication begins =>> function: is_valid()
       form=BlogPostForm(request.POST,request.FILES)
       if form.is_valid():
          form.save() #data recieved in the form is saved to database
          return redirect(bloglist) #redirect to view the created blog
    
   else:
       form=BlogPostForm() #if form not submitted, go back to form submission
       
   return render(request,'create_blog.html',{'form':form})
