from django.contrib import admin
from .models import Product
from django.utils.html import format_html

# Customize Django admin site titles
admin.site.site_header = 'Grocery Store Management'
admin.site.site_title = 'Grocery Store Admin'
admin.site.index_title = 'Grocery Store Management'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
	list_display = ('id', 'name', 'price', 'stock', 'image_tag')
	search_fields = ('name',)

	def image_tag(self, obj):
		if obj.image:
			return format_html('<img src="{}" style="height:50px;" />', obj.image.url)
		return ''
	image_tag.short_description = 'Image'
	image_tag.short_description = 'Image'

from .models import Grocery


@admin.register(Grocery)
class GroceryAdmin(admin.ModelAdmin):
	list_display = ('id', 'name', 'price', 'stock', 'image_tag', 'update_image')
	search_fields = ('name',)
	actions = ['set_tomato_image_action']

	def image_tag(self, obj):
		if obj.image:
			return format_html('<img src="{}" style="height:50px;" />', obj.image.url)
		return ''
	image_tag.short_description = 'Image'

	def update_image(self, obj):
		# link to a custom admin view to update this object's image
		return f"<a href='../update-grocery-image/{obj.pk}/'>Update image</a>"
	update_image.allow_tags = True
	update_image.short_description = 'Update'

	def get_urls(self):
		from django.urls import path
		urls = super().get_urls()
		custom_urls = [
			path('update-grocery-image/<int:pk>/', self.admin_site.admin_view(self.update_image_view), name='update-grocery-image'),
		]
		return custom_urls + urls

	def update_image_view(self, request, pk):
		# Attach the local tomato SVG if available
		from django.shortcuts import redirect, get_object_or_404
		from django.conf import settings
		from django.core.files import File
		import os

		g = get_object_or_404(Grocery, pk=pk)
		local_svg = os.path.join(settings.MEDIA_ROOT, 'products', 'tomato_4.svg')
		if os.path.exists(local_svg):
			with open(local_svg, 'rb') as f:
				g.image.save(f'tomato_{g.id}.svg', File(f), save=True)
		self.message_user(request, f"Updated image for {g.name}")
		return redirect(request.META.get('HTTP_REFERER', '../../'))

	def set_tomato_image_action(self, request, queryset):
		# Bulk action to attach local tomato SVG to selected groceries
		from django.conf import settings
		from django.core.files import File
		import os
		local_svg = os.path.join(settings.MEDIA_ROOT, 'products', 'tomato_4.svg')
		if not os.path.exists(local_svg):
			self.message_user(request, 'Local tomato SVG not found in media/products/')
			return
		for g in queryset:
			with open(local_svg, 'rb') as f:
				g.image.save(f'tomato_{g.id}.svg', File(f), save=True)
		self.message_user(request, f'Updated {queryset.count()} items with tomato image')

from .models import Order, Transaction


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
	list_display = ('id', 'created_at', 'total_amount', 'paid')
	readonly_fields = ('created_at',)


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
	list_display = ('id', 'order', 'transaction_id', 'status', 'created_at')
	readonly_fields = ('created_at',)
