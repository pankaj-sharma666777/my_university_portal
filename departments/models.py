from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# Create your models here.
class dep_info(models.Model):
    DEFFERENT_PROGRAM_CHOICE =[
        ('PG', 'POSTGRADUATE'),
        ('UG', 'UNDERGRADUATE'),
        ('DP','DEPLOMA'),
        ('CT', 'CERTIFICATE'),
    ]
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='store_dep/')
    date_of_establish = models.DateTimeField(default=timezone.now)
    type =models.CharField(max_length=2,choices=DEFFERENT_PROGRAM_CHOICE)
    description = models.TextField(default='')

    def __str__(self):
        return self.name
    
   # one to many
class departmentreview(models.Model):
    department =models.ForeignKey(dep_info,on_delete=models.CASCADE, related_name='reviews')
    candidate = models.ForeignKey(User,on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField()
    date_added = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f'{self.candidate.username} review for {self.department.name}'
    

    #many to many
class  colleges(models.Model):
    coll_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    program = models.ManyToManyField(dep_info,related_name='prog_of_colleges')

    def __str__(self):
        return self.coll_name

class hod(models.Model):
    college =models.ForeignKey(colleges,  on_delete=models.CASCADE, related_name='hods')
    department = models.OneToOneField(dep_info,on_delete=models.CASCADE, related_name='hod_department')
    hod_name = models.CharField(max_length=100)
    join_date = models.DateTimeField(default=timezone.now)


    def __str__(self):
        return f'hod of the college {self.college} of {self.department} is {self.hod_name}'
