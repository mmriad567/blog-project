from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Post,Comment
from .forms import SignUpForm,PostForm,CommentForm
# Create your views here.


def post_list(request):
    posts=Post.objects.filter(published_date__isnull=False).order_by('-published_date')
    return render(request,'blog/post_list.html',{'posts':posts})



def post_detail(request,pk):
    post=get_object_or_404(Post,pk=pk)
    return render(request,'blog/post_detail.html',{'post':post})

@login_required
def post_new(request):
    if request.method=='POST':
        form=PostForm(request.POST)
        if form.is_valid():
            post=form.save(commit=False)
            post.author=request.user
            post.save()
            post.publish()
            return redirect('post_detail',pk=post.pk)
    else:
        form=PostForm()
    return render(request,'blog/post_edit.html',{'form':form})


@login_required
def post_edit(request,pk):
    post=get_object_or_404(Post,pk=pk)

    if request.method=='POST':
        form=PostForm(request.POST,instance=post)
        if form.is_valid():
            post=form.save(commit=False)
            post.save()
            return redirect('post_detail',pk=post.pk)
    else:
        form=PostForm(instance=post)
    return render(request,'blog/post_edit.html',{'form':form})

@login_required
def post_delete(request,pk):
    post=get_object_or_404(Post,pk=pk)
    if request.method=='POST':
        post.delete()
        return redirect('post_list')
    return render(request,'blog/post_confirm_delete.html',{'post':post})



def signup(request):
    if request.method=='POST':
        form=SignUpForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            messages.success(request,'Welcome ! Successfully Sign up done')
            return redirect('post_list')
    else:
        form=SignUpForm()
    return render(request,'registration/signup.html',{'form':form})

