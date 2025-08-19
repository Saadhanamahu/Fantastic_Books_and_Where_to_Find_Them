from django.urls import path
from . import views # . => parent directory, importing views from parent directory.

urlpatterns = [
    path('',views.bloglist,name="blog"), #landing page, no directory mentioned-local host should open bloglist page first
    path('bloglist/',views.bloglist,name="blog"),
    path('create_blog/',views.create_blog,name="blogcreate"),
]