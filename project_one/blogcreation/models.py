from django.db import models

#models.py -> retrieves content from database and provides to the views

# Create your models here.
class BlogPost(models.Model):
    title=models.CharField(max_length=200)
    content=models.TextField()
    image=models.ImageField(upload_to='images/',blank=True) #to ensure that forms without images and videos get accepted (empty fields accepted)
    video=models.FileField(upload_to='videos/',blank=True)
    created_at=models.DateTimeField(auto_now_add=True) 

def _str_(self): #update data inside forms gets updates as objects (object1, object2) inside the database
    return self.title #so we're renaming the object to the title of the blog instead of object1, object2...