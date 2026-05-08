from django.urls import path 
from .views import *
urlpatterns = [
    path('' , all_jobs , name='home'),
    path('jobs/detail/<int:pk>/' ,job_detail , name="detail"),
    path('field/<int:field_id>/' , job_by_field , name="job_by_field") , 
    path('jobs/add/' , add_job , name='add_job') , 
    path('jobs/update/<int:pk>/' , update_job , name="update_job") ,
    path('fields/add/' , add_field , name='add_field') , 
    path('fields/update/<int:pk>/' , update_field , name="update_field") ,
    path('jobs/delete/<int:pk>/' , delete_job , name="delete_job") ,
    path('fields/delete/<int:pk>/' , delete_field , name="delete_field") ,
    path('jobs/add/comment/<int:job_id>/' , add_comment, name='add_comment'),
    path('comment/update/<int:comment_id>/', update_comment, name='update_comment'),
    path('comment/delete/<int:comment_id>/<int:job_id>/', delete_comment, name='delete_comment'),
    path('jobs/like/<int:job_id>/', add_liked_jobs, name='add_liked_jobs'),
    path('author/<int:author_id>/', author_detail, name='author_detail')
] 