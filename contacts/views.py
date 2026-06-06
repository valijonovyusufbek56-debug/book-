from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Contact

def contact_list(request):
    """Barcha kontaktlarni ro'yxatini ko'rsatish"""
    contacts = Contact.objects.all()
    return render(request, 'contact_list.html', {'contacts': contacts})

def contact_detail(request, pk):
    """Bitta kontaktning batafsil ma'lumotlarini ko'rsatish"""
    contact = get_object_or_404(Contact, pk=pk)
    return render(request, 'contact_detail.html', {'contact': contact})

def add_contact(request):
    """Yangi kontakt qo'shish"""
    if request.method == 'POST':
        name = request.POST.get('name')
        last_name = request.POST.get('last_name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        address = request.POST.get('address')
     
        if not name or not phone:
            messages.error(request, 'Ism va Telefon raqam majburiy!')
            return render(request, 'add_contact.html')
        contact = Contact.objects.create(
            name=name,
            last_name=last_name,
            phone=phone,
            email=email,
            address=address
        )
        
        messages.success(request, f'"{contact.name}" kontakti muvaffaqiyatli qo\'shildi!')
        return redirect('contact_detail', pk=contact.id)
    
    return render(request, 'add_contact.html')

def edit_contact(request, pk):
    """Kontakt ma'lumotlarini tahrirlash"""
    contact = get_object_or_404(Contact, pk=pk)
    
    if request.method == 'POST':
        contact.name = request.POST.get('name')
        contact.last_name = request.POST.get('last_name')
        contact.phone = request.POST.get('phone')
        contact.email = request.POST.get('email')
        contact.address = request.POST.get('address')
        contact.save()
        
        messages.success(request, f'"{contact.name}" kontakti muvaffaqiyatli tahrirlandi!')
        return redirect('contact_detail', pk=contact.id)
    
    return render(request, 'edit_contact.html', {'contact': contact})

def delete_contact(request, pk):
    """Kontaktni o'chirish"""
    contact = get_object_or_404(Contact, pk=pk)
    
    if request.method == 'POST':
        contact_name = contact.name
        contact.delete()
        messages.success(request, f'"{contact_name}" kontakti muvaffaqiyatli o\'chirildi!')
        return redirect('contact_list')
    
    return render(request, 'delete_contact.html', {'contact': contact})