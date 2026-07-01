from django.shortcuts import render, redirect
from .models import Product, Inquiry
from django.contrib import messages



def home(request):

    products = Product.objects.filter(is_active=True)

    if request.method == "POST":

        Inquiry.objects.create(
            product_id=request.POST.get("product"),
            full_name=request.POST.get("full_name"),
            company_name=request.POST.get("company_name"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            quantity=request.POST.get("quantity"),
            message=request.POST.get("message"),
        )
        messages.success(
                request,
                "Thank you! Your inquiry has been submitted successfully. Our team will contact you shortly."
            )
        return redirect("home")

    context = {
        "products": products,
    }

    return render(request, "index.html", context)