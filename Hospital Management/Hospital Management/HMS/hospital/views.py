from django.shortcuts import render, redirect, get_object_or_404
from .models import DoctorsModel, PatientsModel, AppointmentsModel
from .forms import DoctorsModelForm, PatientsModelForm, AppointmentsModelForm
from django.contrib import messages

# Create your views here.
# doctor's CRUD
def create_doc(request):
    form = DoctorsModelForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Doctor added!!")
        return redirect('read_doc')
    return render(request, 'create_doc.html', {'form':form})

def read_doc(request):
    data = DoctorsModel.objects.all()
    return render(request, 'read_doc.html', {'context':data})

def update_doc(request, did):
    record = get_object_or_404(DoctorsModel, id = did)
    form = DoctorsModelForm(request.POST or None, instance=record)
    if form.is_valid():
        form.save()
        messages.success(request, "Doctor's Details Updated Successfully!!")
        return redirect('read_doc')
    return render(request, 'update_doc.html', {'form':form})

def delete_doc(request, did):
    record = get_object_or_404(DoctorsModel, id = did)
    if request.method == 'POST':
        record.delete()
        messages.success(request, "Doctor's record deleted Successfully!!")
        return redirect('read_doc')
    return render(request, 'delete_doc.html')


# Patient's CRUD
def create_pat(request):
    form = PatientsModelForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Patient added!!")
        return redirect('read_pat')
    return render(request, 'create_pat.html', {'form':form})

def read_pat(request):
    data = PatientsModel.objects.all()
    return render(request, 'read_pat.html', {'context':data})

def update_pat(request, did):
    record = get_object_or_404(PatientsModel, id = did)
    form = PatientsModelForm(request.POST or None, instance=record)
    if form.is_valid():
        form.save()
        messages.success(request, "Patient's Details Updated Successfully!!")
        return redirect('read_pat')
    return render(request, 'update_pat.html', {'form':form})

def delete_pat(request, did):
    record = get_object_or_404(PatientsModel, id = did)
    if request.method == 'POST':
        record.delete()
        messages.success(request, "Patient's record deleted Successfully!!")
        return redirect('read_pat')
    return render(request, 'delete_pat.html')



# Appointment's CRUD
def create_app(request):
    form = AppointmentsModelForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Appointment Booked Successfully!!")
        return redirect('read_app')
    return render(request, 'create_app.html', {'form':form})

def read_app(request):
    data = AppointmentsModel.objects.all()
    return render(request, 'read_app.html', {'context':data})

def update_app(request, did):
    record = get_object_or_404(AppointmentsModel, id = did)
    form = PatientsModelForm(request.POST or None, instance=record)
    if form.is_valid():
        form.save()
        messages.success(request, "Appointment Details Updated Successfully!!")
        return redirect('read_app')
    return render(request, 'update_app.html', {'form':form})

def delete_app(request, did):
    record = get_object_or_404(AppointmentsModel, id = did)
    if request.method == 'POST':
        record.delete()
        messages.success(request, "Appointment Cancelled Successfully!!")
        return redirect('read_app')
    return render(request, 'delete_app.html')
