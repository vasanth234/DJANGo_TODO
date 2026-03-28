from django.db import models

class Employees(models.Model):
    firstName = models.CharField(max_length=100)
    lastName = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='employee_photos/')
    designation = models.CharField(max_length=100)
    email_address = models.EmailField()
    phone_number = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        # Always return a string here
        return f"{self.firstName} {self.lastName}"