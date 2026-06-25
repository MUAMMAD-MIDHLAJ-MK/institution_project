from django.shortcuts import render

# Create your views here.
from django.shortcuts import render,redirect
from .forms import StudentForm
from .models import Student

import openpyxl
from django.http import HttpResponse


def student_form(request):

    if request.method=="POST":

        form=StudentForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("student_list")

    else:

        form=StudentForm()

    return render(request,"student_form.html",{"form":form})


def student_list(request):

    students=Student.objects.all()

    return render(request,"student_list.html",{"students":students})


def export_excel(request):

    workbook=openpyxl.Workbook()

    worksheet=workbook.active

    worksheet.title="Students"

    worksheet.append([
        "ID",
        "Name",
        "Age",
        "Gender",
        "Course",
        "Phone",
        "Email",
        "Address",
        "Joining Date"
    ])

    students=Student.objects.all()

    for s in students:

        worksheet.append([

            s.id,
            s.name,
            s.age,
            s.gender,
            s.course,
            s.phone,
            s.email,
            s.address,
            str(s.joining_date)

        ])

    response=HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    response["Content-Disposition"]="attachment; filename=students.xlsx"

    workbook.save(response)

    return response