from django.db import models

# Create your models here.
class Employee(models.Model):
    emp_no=models.CharField(max_length=20)
    emp_name=models.CharField(max_length=50)
    emp_contact=models.CharField(max_length=20)
    emp_salary=models.IntegerField()
    emp_joining_date=models.DateField(null=True)
    class Meta:
        db_table="employee"
    def __str__(self):
        return "Name: {}, Contact: {}".format(self.emp_name, self.emp_contact)
    

class Dreamreal(models.Model):
    website = models.CharField(max_length = 50)
    mail = models.CharField(max_length = 50)
    name = models.CharField(max_length = 50)
    phonenumber = models.IntegerField()

    class Meta:
        db_table = "dreamreal"


class DreamComesTrue(models.Model):
    website = models.CharField(max_length = 50)
    mail = models.CharField(max_length = 50)
    name = models.CharField(max_length = 50)
    rollno = models.CharField(max_length = 33,null=True)
    phonenumber = models.IntegerField()

    class Meta:
        db_table = "dreamComesTrue"