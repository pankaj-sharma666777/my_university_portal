from django.shortcuts import render
from .models import dep_info,colleges
from django.shortcuts import  get_object_or_404
from.forms import  collegesForm


# Create your views here.
def all_departments(request):
    store_var = dep_info.objects.all()
    return render(request,'departments/all_departments.html',{'store_var': store_var})


def dep_detail(request,dep_id):
    dep_var = get_object_or_404(dep_info,pk =dep_id)
    return render(request, 'departments/dep_detail.html',{'dep_details':dep_var})

def college_form_view(request):
    program =None
    if request.method == 'POST':
        form =collegesForm(request.POST)
        if form.is_valid():
           colleges = form.cleaned_data['Program']
           program = colleges.objects.filter(programs = program)

    else:
        form =collegesForm()       
           
    return render(request, 'departments/college.html',{"college":program,'form': form})
