from django.shortcuts import render  ,redirect , get_object_or_404
from django.http import HttpRequest
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator

from .models import Field , Job , Comment , LikedJobs , Author
from .forms import JobForm , FieldForm , CommentForm


def all_jobs(request: HttpRequest):
    fields = Field.objects.all()


    liked_jobs_ids = []

    jobs = Job.objects.all()

    if request.user.is_authenticated:

        liked_jobs = LikedJobs.objects.filter(user=request.user)
        liked_jobs_ids = [item.job.id for item in liked_jobs]

        if request.GET.get('saved'):

            jobs = [item.job for item in liked_jobs]

    paginator = Paginator(jobs , per_page=3)
    page = paginator.page(request.GET.get('page' , 1))

    context = {
        'fields': fields,
        'page': page,
        'title': "Najot Jobs",
        'liked_jobs_ids': liked_jobs_ids
    }


    return render(request, "main/index.html", context)
 
def job_detail(request:HttpRequest , pk):

    fields = Field.objects.all()
    job = get_object_or_404(Job , pk=pk)
    form = CommentForm()
    comments = Comment.objects.filter(job=job).order_by('-created')

    context = { 
        'fields' : fields,
        'job': job,
        'title' : job.name , 
        'form' : form,
        'comments': comments
    }

    return render(request , "main/detail.html" , context)

def author_detail(request : HttpRequest , author_id : int ):

    author = get_object_or_404(Author , pk=author_id)

    return render(request , "main/author_detail.html" , context={'author' : author})

def job_by_field(request : HttpRequest , field_id):

    fields = Field.objects.all()
    field = get_object_or_404(Field, id=field_id)
    jobs = Job.objects.filter(field_id = field_id)
    

    context = {
        'fields' : fields,
        'jobs' : jobs,
        'title' : field.name
        
    }

    return render(request , 'main/index.html' , context)

def add_job(request : HttpRequest):

    if request.user.is_staff :
        if request.method == "POST":
            form = JobForm(data=request.POST , files=request.FILES)
            if form.is_valid():
                job = form.save()
                messages.success(request , 'Ish muvaffaqiyatli qoshildi!!!')
                return redirect('detail', pk=job.id)
        else:
            form = JobForm()

        context = {
            'form' : form,
            'title' : "ADD JOB"
            }
        return render(request , "main/add_job.html" , context)  
    
    else:
        return redirect('home')

def add_field(request : HttpRequest):

    if request.user.is_staff :
        if request.method == "POST":
            form = FieldForm(data=request.POST , files=request.FILES)
            if form.is_valid():
                field = form.save()
                return redirect('home')
        else:
            form = FieldForm()

        context = {
            'form' : form,
            'title' : "ADD FIELD"
            }

        return render(request , "main/add_job.html" , context)  
    
    else:
        return redirect('home') 

    
def update_job(request : HttpRequest , pk:int):

    if request.user.is_staff :
        job = Job.objects.get(pk=pk)
        if request.method == "POST":
            form = JobForm(data=request.POST , files=request.FILES , instance=job)
            if form.is_valid():
                form.save()
                messages.success(request , 'Ish muvaffaqiyatli yangilandi!!!')
                return redirect('detail' , pk = job.id)
            
        else :
            form = JobForm(instance=job)

        context = {
            'job' : job,
            'form' : form , 
            'title' : "UPDATE JOB"
        }

        return render(request , 'main/add_job.html' , context)
    
    else : 
        return redirect('home')


def update_field(request : HttpRequest , pk:int):

    if request.user.is_staff :
        field = Field.objects.get(pk=pk)
        if request.method == "POST":
            form = FieldForm(data=request.POST , files=request.FILES , instance=field)
            if form.is_valid():
                form.save()
                return redirect('home')
            
        else :
            form = FieldForm(instance=field)

        context = {
            'field' : field,
            'form' : form ,
            'title' : "UPDATE FIELD"
        }

        return render(request , 'main/add_job.html' , context)
    
    else : 
        return redirect('home')

def delete_job(request : HttpRequest , pk:int) :

    if request.user.is_staff:
        job = Job.objects.get(pk = pk)        
        if request.method == "POST":  
            job.delete()
            messages.success(request , 'Ish muvaffaqiyatli ochirildi!!!')
            return redirect('home')
        messages.error(request , 'Siz haqiqatdan ham bu ishni ochirmoqchimisiz')
        return render(request , "main/confirm_delete.html" , {'job' : job})
    
    else:
        return redirect('home')
    
def delete_field(request : HttpRequest , pk:int) :

    if request.user.is_staff:
        field = Field.objects.get(pk = pk)      
        
        if request.method == "POST":  
            field.delete()
            return redirect('home')

        context = {
            'field' : field
        }

        return render(request , "main/confirm_field_delete.html"  , context)
    
    else:
        return redirect('home')

@login_required(login_url='home')   
def add_comment(request : HttpRequest , job_id:int):
    if request.method == "POST":
        form = CommentForm(data=request.POST)
        if form.is_valid():
            
            job = Job.objects.get(pk=job_id)
            comment = form.save(commit=False)
            comment.user = request.user
            comment.job = job
            comment.save()

    return redirect('detail', pk=job_id)
    
@login_required(login_url='home')   
def update_comment(request : HttpRequest , comment_id : int ):
    if request.user.is_authenticated:
        comment = Comment.objects.get(pk = comment_id)
        if request.method == "POST":
            form = CommentForm(data=request.POST , instance=comment)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.edited = True
                comment.save()
                return redirect('detail', pk=comment.job.id)
        else:
            form = CommentForm(instance=comment)

        context = {
            'form' : form
        }          

        return render(request , 'main/update_comment.html' , context)
    return redirect('home')

@login_required(login_url='home')   
def delete_comment(request: HttpRequest, comment_id: int, job_id: int):
    if request.user.is_authenticated:
        comment = Comment.objects.get(pk=comment_id)
        if comment.user == request.user:
            comment.delete()
        return redirect('detail', pk=job_id)
    return redirect('home')

@login_required(login_url='home')
def add_liked_jobs(request:HttpRequest , job_id):
    job = get_object_or_404(Job , id = job_id)
    liked_jobs , created = LikedJobs.objects.get_or_create(job = job , user = request.user)
    if not created:
        liked_jobs.delete()
    current_page = request.META.get('HTTP_REFERER' , 'home')
    return redirect(current_page)
