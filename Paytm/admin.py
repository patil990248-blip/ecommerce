from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
	list_display = ('id', 'name', 'price', 'stock', 'image_tag')
	search_fields = ('name',)

	def image_tag(self, obj):
		if obj.image:
			return f"<img src='{obj.image.url}' style='height:50px;' />"
		return ''
	image_tag.allow_tags = True
	image_tag.short_description = 'Image'

from .models import Grocery


@admin.register(Grocery)
class GroceryAdmin(admin.ModelAdmin):
	list_display = ('id', 'name', 'price', 'stock', 'image_tag')
	search_fields = ('name',)

	def image_tag(self, obj):
		if obj.image:
			return f"<img src='{obj.image.url}' style='height:50px;' />"
		return ''
	image_tag.allow_tags = True
	image_tag.short_description = 'Image'

from .models import Order, Transaction


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
	list_display = ('id', 'created_at', 'total_amount', 'paid')
	readonly_fields = ('created_at',)


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
	list_display = ('id', 'order', 'transaction_id', 'status', 'created_at')
	readonly_fields = ('created_at',)
