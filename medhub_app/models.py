from django.db import models

# Create your models here.
# medhub/models.py
from django.db import models

#  Documents / PDFs 
class Document(models.Model):
    title = models.CharField(max_length=255)
    file = models.FileField(upload_to='documents/')
    description = models.TextField(blank=True)
    subject = models.CharField(max_length=100)

    def __str__(self):
        return self.title

#  Video Links 
class Video(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    youtube_url = models.URLField(blank=True, null=True)
    video_file = models.FileField(
        upload_to='videos/',
        blank=True,
        null=True
    )

    subject = models.CharField(max_length=100)

    def __str__(self):
        return self.title

#  Study Plans 
class StudyPlan(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField()

    def __str__(self):
        return self.title

#  Histology Slides 
from django.db import models

class HistologySlide(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to="histology_slides/")
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title
# Cadaveric Images 
from django.db import models

class CadaverImage(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to="cadaver_images/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

#  Quizzes 
class Quiz(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Question(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField()
    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)
    correct_option = models.CharField(
        max_length=1, 
        choices=[('A','A'),('B','B'),('C','C'),('D','D')]
    )

    def __str__(self):
        return f"{self.quiz.title} - {self.text[:50]}"
