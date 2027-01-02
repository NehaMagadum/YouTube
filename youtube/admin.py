from django.contrib import admin

from youtube.models import Channel, Comment, Follow, Like, Video

# Register your models here.
admin.site.register(Channel)
admin.site.register(Comment)
admin.site.register(Follow)
admin.site.register(Like)
admin.site.register(Video)
