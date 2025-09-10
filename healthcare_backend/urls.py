from django.contrib import admin
from django.urls import path, include

# Customize Django admin titles
admin.site.site_header = "Healthcare Administration"
admin.site.site_title = "Healthcare Administration"
admin.site.index_title = "Site administration"

urlpatterns = [
	path('admin/', admin.site.urls),
	path('api/auth/', include('authentication.urls')),
	path('api/patients/', include('patients.urls')),
	path('api/doctors/', include('doctors.urls')),
	path('api/mappings/', include('mappings.urls')),
]

