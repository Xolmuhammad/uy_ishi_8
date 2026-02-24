from django.shortcuts import render, redirect
from django.http import HttpRequest
from .models import ServiceCategory, Service, Mechanic
from .forms import ServiceCategoryForm, MechanicForm, ServiceForm

def home_dashboard(request: HttpRequest):
    context = {
        "categories": ServiceCategory.objects.all(),
        "services": Service.objects.all(),
        "mechanics": Mechanic.objects.all(),
    }
    return render(request, "index.html", context)

def filter_services(request: HttpRequest, category_id):
    services = Service.objects.filter(category_id=category_id, is_available=True)
    return render(request, "index.html", {"services": services})

def view_service_info(request: HttpRequest, pk):
    service = Service.objects.get(pk=pk)
    other_services = Service.objects.filter(mechanic=service.mechanic).exclude(pk=pk)
    context = {
        "service": service,
        "other_services": other_services
    }
    return render(request, "index.html", context)

def mechanic_work_list(request: HttpRequest, mechanic_id):
    mechanic = Mechanic.objects.get(id=mechanic_id)
    services = Service.objects.filter(mechanic_id=mechanic_id)
    return render(request, "index.html", {"mechanic": mechanic, "services": services})

def show_mechanic_card(request: HttpRequest, pk):
    mechanic = Mechanic.objects.get(pk=pk)
    services = Service.objects.filter(mechanic=mechanic)
    context = {
        "mechanic": mechanic,
        "services": services,
        "count": services.count()
    }
    return render(request, "index.html", context)

def new_category(request):
    if request.method == "POST":
        form = ServiceCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main_home')
    else:
        form = ServiceCategoryForm()
    return render(request, 'detail.html', {'form': form, 'title': "Kategoriya yaratish"})

def new_mechanic(request):
    if request.method == "POST":
        form = MechanicForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main_home')
    else:
        form = MechanicForm()
    return render(request, 'detail.html', {'form': form, 'title': "Usta qo'shish"})

def new_service(request):
    if request.method == "POST":
        form = ServiceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main_home')
    else:
        form = ServiceForm()
    return render(request, 'detail.html', {'form': form, 'title': "Servis qo'shish"})

def edit_category_info(request, pk):
    category = ServiceCategory.objects.get(pk=pk)
    if request.method == "POST":
        form = ServiceCategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('main_home')
    else:
        form = ServiceCategoryForm(instance=category)
    return render(request, 'detail.html', {'form': form, 'title': "Kategoriyani yangilash"})

def edit_mechanic_info(request, pk):
    mechanic = Mechanic.objects.get(pk=pk)
    if request.method == "POST":
        form = MechanicForm(request.POST, instance=mechanic)
        if form.is_valid():
            form.save()
            return redirect('main_home')
    else:
        form = MechanicForm(instance=mechanic)
    return render(request, 'detail.html', {'form': form, 'title': "Usta ma'lumotlarini o'zgartirish"})

def edit_service_info(request, pk):
    service = Service.objects.get(pk=pk)
    if request.method == "POST":
        form = ServiceForm(request.POST, instance=service)
        if form.is_valid():
            form.save()
            return redirect('main_home')
    else:
        form = ServiceForm(instance=service)
    return render(request, 'detail.html', {'form': form, 'title': "Servisni tahrirlash"})

def remove_category(request, pk):
    category = ServiceCategory.objects.get(pk=pk)
    if request.method == "POST":
        category.delete()
        return redirect('main_home')
    return render(request, 'detail.html', {'item': category, 'title': "Kategoriyani o'chirish"})

def remove_mechanic(request, pk):
    mechanic = Mechanic.objects.get(pk=pk)
    if request.method == "POST":
        mechanic.delete()
        return redirect('main_home')
    return render(request, 'detail.html', {'item': mechanic, 'title': "Ustani o'chirish"})

def remove_service(request, pk):
    service = Service.objects.get(pk=pk)
    if request.method == "POST":
        service.delete()
        return redirect('main_home')
    return render(request, 'detail.html', {'item': service, 'title': "Servisni o'chirish"})