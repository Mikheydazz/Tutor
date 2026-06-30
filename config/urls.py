from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

urlpatterns = [

    path('admin/', admin.site.urls),

    path('', include('users.urls')),
    path('courses/', include('courses.urls')),
    path('lessons/', include('lessons.urls')),
    path('grades/', include('grades.urls')),
    path('posts/', include('posts.urls')),
    path('schedule/', include('schedule_app.urls')),
    path('chat/', include('chat.urls')),
    path('core/', include('core.urls')),
    path('ckeditor/', include('ckeditor_uploader.urls')),
    
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)