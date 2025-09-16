from django.shortcuts import render,redirect
from .models import StudentAttendance

# Create your views here.
def listPage(request):
    students = StudentAttendance.objects.all()
    context = {
        "students" : students
    }
    return render(request, 'index.html', context)

def createPage(request):
    if request.method == "POST":
        name = request.POST.get("name")
        student_id = request.POST.get("student_id")
        is_present = request.POST.get("status")== "True"
        date = request.POST.get("date")

        
        new_info = StudentAttendance()
        new_info.name = name
        new_info.student_id = student_id
        new_info.is_present = is_present
        new_info.date = date
        new_info.save()
        return redirect('/')
    return render(request, 'form.html')

def detailPage(request, stud_id):
    Picked = StudentAttendance.objects.get(student_id=stud_id)
    context = {
        "Picked":Picked
    }
    return render(request, 'details.html', context)

def update(request, stud_id):
    Info_update = StudentAttendance.objects.get(student_id=stud_id)
    if request.method =='POST':
        new_is_present = request.POST.get('status')
        Info_update.is_present = new_is_present == 'True'
        Info_update.save()
        return redirect('/')
    
    context ={
        "Info_update" : Info_update
    }

    return render(request, 'update.html', context)

def delete(request, stud_id):
    to_delete = StudentAttendance.objects.get(student_id=stud_id)
    to_delete.delete()
    return redirect('/')
    

def edit(request, stud_id):
    edit_info = StudentAttendance.objects.get(student_id=stud_id)
    if request.method == 'POST':
        form_data = request.POST
        edited_name = form_data.get('name')
        edited_student_id = form_data.get('student_id')
        edited_is_present = form_data.get('status') == 'True'
        edited_date = form_data.get('date')

        edit_info.name = edited_name
        edit_info.student_id = edited_student_id
        edit_info.is_present = edited_is_present
        edit_info.date = edited_date
        edit_info.save()
        #return redirect('/' +str(edit_info.student_id))
        return redirect('detailPage', stud_id=edit_info.student_id)

    context ={
        'edit_info':edit_info
    }

    return render(request, 'edit.html', context)    