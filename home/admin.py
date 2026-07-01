from django.contrib import admin

# Register your models here.#
from .models import Category, Product, Inquiry


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "category",
        "is_active",
        "created_at",
    )

    list_filter = (
        "category",
        "is_active",
    )

    search_fields = (
        "name",
        "short_description",
    )

    prepopulated_fields = {
        "slug": ("name",)
    }


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "full_name",
        "company_name",
        "product",
        "email",
        "phone",
        "created_at",
    )

    search_fields = (
        "full_name",
        "company_name",
        "email",
        "phone",
    )

    list_filter = (
        "product",
        "created_at",
    )

    readonly_fields = ("created_at",)