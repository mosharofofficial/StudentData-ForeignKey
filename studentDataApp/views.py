from django.shortcuts import render, redirect
from studentDataApp.models import *


def formPage(req):

    if req.method == "POST":
        session = SessionModel.objects.get(id=(req.POST.get("session"))) 
        dept = DepartmentModel.objects.get(id=(req.POST.get("dept")))

        StudentModel(
            name=req.POST.get("name"),
            roll=req.POST.get("roll"),
            email=req.POST.get("email"),
            session=session,
            dept=dept
        ).save()

        return redirect('home')

    return render(req, 'form.html', {'depts': DepartmentModel.objects.all(), 'sessions': SessionModel.objects.all()})


def indexPage(req):

    students = StudentModel.objects.all()

    sessionFilter = req.GET.get('sessionFilter')
    yearFilter = req.GET.get('yearFilter')
    deptFilter = req.GET.get('deptFilter')

    if sessionFilter:
        students = students.filter(session__sessionName=sessionFilter)
    if yearFilter:
        students = students.filter(session__sessionYear=yearFilter)
    if deptFilter:
        students = students.filter(dept__deptName=deptFilter)

    context = {"students": students, 'filters': {
        'sessionFilter': sessionFilter,
        'yearFilter': yearFilter,
        'deptFilter': deptFilter,
    }}

    return render(req, 'index.html', context)
