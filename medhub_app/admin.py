
from django.contrib import admin

# Register your models here.

from .models import Document, Video, StudyPlan, HistologySlide, CadaverImage, Quiz, Question
# Register your models here.
admin.site.register(Document)
admin.site.register(Video)
admin.site.register(StudyPlan)
admin.site.register(CadaverImage)
admin.site.register(Quiz)
admin.site.register(Question)
admin.site.register(HistologySlide)