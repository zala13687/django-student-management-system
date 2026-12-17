from django.db import models

# Create your models here.
class Student(models.Model):
    GENDER_CHOICES = (
        ('Male' , 'Male'),
        ('Female' , 'Female') 
    )
    name = models.CharField(max_length=40, null = True, blank = True)
    RollNo = models.CharField(max_length=7, null = True, blank = True)
    semester = models.CharField(max_length=5, null = True, blank = True)
    # image = models.ImageField(
    # upload_to='students/',
    # blank=True,
    # null=True)
    image = models.ImageField(null = True, blank = True)
    gender = models.CharField(max_length=7, choices = GENDER_CHOICES, null = True, blank = True)
    gpa = models.DecimalField(max_digits=2, decimal_places=1, null = True, blank = True)


    
    def __str__(self):
        return self.name