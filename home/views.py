from django.shortcuts import render, redirect
from django.contrib import messages

from .models import Product, Inquiry
from .utils import send_email


def home(request):

    products = Product.objects.filter(is_active=True)

    if request.method == "POST":

        try:
            product = Product.objects.get(id=request.POST.get("product"))

            inquiry = Inquiry.objects.create(
                product=product,
                full_name=request.POST.get("full_name"),
                company_name=request.POST.get("company_name"),
                email=request.POST.get("email"),
                phone=request.POST.get("phone"),
                quantity=request.POST.get("quantity"),
                message=request.POST.get("message"),
            )

        except Exception as e:
            print("Inquiry Save Error:", e)

            messages.error(
                request,
                "Something went wrong while submitting your inquiry. Please try again."
            )
            return redirect("home")

        # Email notification
        try:
            # ------------------- Admin Email -------------------

            admin_message = f"""A new inquiry has been received.

            Product: {product.name}

            Customer Details
            -------------------------
            Name: {inquiry.full_name}
            Company: {inquiry.company_name}
            Email: {inquiry.email}
            Phone: {inquiry.phone}
            Quantity: {inquiry.quantity}

            Message:
            {inquiry.message}
            """
            send_email(
                subject=f"📩 New Inquiry From {inquiry.company_name}",
                message=admin_message,
                recipient_list=["vickysisodiyagame@gmail.com"],
            )

            # ---------------- Customer Auto Reply ----------------

            customer_message = f"""
            Dear {inquiry.full_name},

            Thank you for contacting Nimba's Industries.

            We have successfully received your inquiry regarding:

            Product : {product.name}

            Our sales team is reviewing your request and will get back to you within the next 24 business hours with the quotation and complete details.

            If your requirement is urgent, you can reply to this email.

            Thank you for choosing Nimba's Industries.

            Regards,

            Nimba's Industries
            """


            send_email(
                subject="Thank You for Contacting Nimba's Industries",
                message=customer_message,
                recipient_list=[inquiry.email],
            )

        except Exception as e:
            print("Email Error:", e)

        messages.success(
            request,
            "Thank you! Your inquiry has been submitted successfully. Our team will contact you shortly."
        )

        return redirect("home")

    context = {
        "products": products,
    }

    return render(request, "index.html", context)