from  markdown2 import Markdown
from django.shortcuts import render
from django.http import HttpResponse
from . import util
from django.utils.html import escape
from django import forms
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.shortcuts import get_object_or_404
import random


markdowner = Markdown()

class NewTaskForm(forms.Form):
    title = forms.CharField(label="Title")
    textarea = forms.CharField(label="Content", max_length=300)
    
    


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def user(request):
    return render(request, "encyclopedia/user.html", {})

def encyclopedia(request, name):
    if util.get_entry(name):
        text = markdowner.convert(util.get_entry(name))
        #return HttpResponse(f"file note found, {normal_text}!")
        return render(request,"encyclopedia/entrypage.html", {
            "entry":name,
            "text":text
        })
    else:
        return HttpResponse(f"file note found, {name}!")
    
def search(request):
    name=request.GET.get('q','')
    entries = util.list_entries()
    substrings = []
    lowername = name.lower()
    
    for entry in entries:
        if lowername in entry.lower():
            substrings.append(entry)
    
    if util.get_entry(name):
        text = markdowner.convert(util.get_entry(name))
        #return HttpResponse(f"file note found, {normal_text}!")
        return render(request,"encyclopedia/entrypage.html", {
            "entry":name,
            "text":text
        }) 
        
    elif substrings:
        return render(request,"encyclopedia/index.html",{
                "entries":substrings
        })
        
    else:
        #return HttpResponse(f"file note found, !")
        return render(request,"encyclopedia/nofiles.html",{
        })
        
def add(request):
    if request.method == "POST":
        form = NewTaskForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data["title"]
            content = form.cleaned_data["textarea"]
            if form.cleaned_data["title"] not in util.list_entries():
                util.save_entry(title, content)
                return HttpResponseRedirect(reverse("encyclopedia:page", kwargs={"name": title}))
            else:
                return render(request, "encyclopedia/error.html",{
                    "error":"File already exists!"
                })
            
        else:
            return render(request, "encyclopedia/add.html", {
                "form":form
            })
            
    return render(request, "encyclopedia/add.html", {
        "form": NewTaskForm()
    })

    
def edit(request,name):
    title =name
    content = util.get_entry(title)
    print(content)
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "error": "Entry does not exist!"
        })
        
        
    if request.method == "POST":
        new_content = request.POST.get("content")        
        if new_content:
            # Save the edited entry
            util.save_entry(title, new_content)
            
            return HttpResponseRedirect(reverse("encyclopedia:page", kwargs={"name": title}))
    
    
    else:
        
        return render(request, "encyclopedia/edit.html", {
            "title":name,
            "content": content
        })
    
def randompage(request):
    entries = util.list_entries()
    name=random.choice(entries)
    text = markdowner.convert(util.get_entry(name))
    return render(request,"encyclopedia/entrypage.html", {
            "entry":name,
            "text":text
        })
