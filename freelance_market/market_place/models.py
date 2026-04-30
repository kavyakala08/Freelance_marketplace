from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
# Create your models here.

class Category(models.Model):
    name=models.CharField(max_length=50)
    def __str__(self):
        return self.name

class Profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    role=models.CharField(max_length=20)
    location=models.CharField(max_length=100)
    profile_pic=models.ImageField(upload_to='profiles/')
    def __str__(self):
        return self.user.username

class FreelancerDetails(models.Model):
    profile=models.OneToOneField(Profile,on_delete=models.CASCADE)
    title=models.CharField(max_length=100)
    hourly_rate=models.DecimalField(max_digits=10,decimal_places=2)
    skills=models.TextField()
    categories = models.ManyToManyField(Category)
    def __str__(self):
        return self.profile.user.username

class Clientdetails(models.Model):
    profile=models.OneToOneField(Profile,on_delete=models.CASCADE)
    company=models.CharField(max_length=200)
    website=models.URLField()        
    def __str__(self):
        return self.profile.user.username
class Job(models.Model):
    client=models.ForeignKey(User,on_delete=models.CASCADE,related_name='jobs',limit_choices_to={'profile__role': 'client'})
    category=models.ForeignKey(Category,on_delete=models.CASCADE,related_name='jobs')
    title=models.CharField(max_length=255)
    description=models.TextField()
    budget=models.DecimalField(max_digits=10,decimal_places=2)
    deadline=models.DateField()
    STATUS_CHOICES=(
                    ('open','Open'),
                    ('in_progress','In Progress'),
                    ('completed','Completed')
                    )
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='open')   
    def __str__(self):
        return self.title

class Bid(models.Model):
    job=models.ForeignKey(Job,on_delete=models.CASCADE,related_name='bids')
    freelancer=models.ForeignKey(User,on_delete=models.CASCADE,related_name='bids',limit_choices_to={'profile__role': 'freelancer'})
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    proposal=models.TextField()
    STATUS_CHOICES=(
                 ('pending','Pending'),
                 ('accepted','Accepted'),
                 ('rejected','Rejected')
    )
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='pending')
    def __str__(self):
        return self.job.title

class Contract(models.Model):
    job=models.OneToOneField(Job,on_delete=models.CASCADE,null=True, blank=True)
    freelancer=models.ForeignKey(User,on_delete=models.CASCADE,null=True, blank=True)
    agreed_amount=models.DecimalField(max_digits=10,decimal_places=2,null=True, blank=True)
    is_completed=models.BooleanField(default=False)


class Message(models.Model):
    sender=models.ForeignKey(User,on_delete=models.CASCADE,related_name='sent_mesages')
    receiver=models.ForeignKey(User,on_delete=models.CASCADE,related_name='received_messages')
    content=models.TextField()
    job = models.ForeignKey(Job, on_delete=models.CASCADE, null=True, blank=True)
    timestamp=models.DateTimeField(auto_now_add=True)


class Review(models.Model):
    reviewer=models.ForeignKey(User,on_delete=models.CASCADE,related_name='given_reviews')
    reviewee=models.ForeignKey(User,on_delete=models.CASCADE,related_name='received_reviews')
    rating=models.IntegerField( validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment=models.TextField()

class Payment(models.Model):
    contract=models.OneToOneField(Contract,on_delete=models.CASCADE)
    amount=models.DecimalField(max_digits=10,decimal_places=2) 
    STATUS_CHOICES=(
        ('pending','Pending'),
        ('released','Released')
    )  
    status=models.CharField(max_length=10,choices=STATUS_CHOICES,default='pending') 

class Document(models.Model):
    contract=models.ForeignKey(Contract,on_delete=models.CASCADE,related_name='documents')
    file=models.FileField(upload_to='contract_files/')
    uploaded_by=models.ForeignKey(User,on_delete=models.CASCADE)
    uploaded_at=models.DateTimeField(auto_now_add=True)











