from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm,PasswordChangeForm
from django import forms
from .models import Profile,FreelancerDetails,Clientdetails,Job,Message,Bid,Review,Category
class UserSignUpForm(UserCreationForm):
    password1 = forms.CharField(label="Password", widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Create Password'
    }))
    password2 = forms.CharField(label="Confirm Password", widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Confirm Password'
    }))

    class Meta:
        model = User
        fields = ['username', 'email'] 
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
        }
        
class FreelancerProfileForm(forms.ModelForm):
    class Meta:
        model=FreelancerDetails
        fields=['title','hourly_rate','skills']
        widgets={
            'title':forms.TextInput(attrs={'class':'form-control rounded-pill border-2'}),
            'hourly_rate':forms.NumberInput(attrs={'class':'form-control rounded-pill border-2','placeholder': 'E.g. 25.00'}),
            'skills':forms.Textarea(attrs={'class':'form-control border-2'}) 
        }

class ClientProfileForm(forms.ModelForm):
    class Meta:
        model=Clientdetails
        fields=['company','website'] 
        widgets={
            'company':forms.TextInput(attrs={'class':'form-control rounded-pill border-2'}),
            'website':forms.TextInput(attrs={'class':'form-control rounded-pill border-2'})
        }
class ProfileForm(forms.ModelForm):
    class Meta:
        model=Profile
        fields=['location','profile_pic']
        widgets={
            'location':forms.TextInput(attrs={'class':'form-control rounded-pill border-2'}),
            'profile_pic':forms.FileInput(attrs={'class':'form-control rounded-pill border-2'})
        }

class JobForm(forms.ModelForm):        
    class Meta:
        model=Job
        fields=['category','title','description','budget','deadline']
        widgets={
            'title':forms.TextInput(attrs={'class':'form-control rounded-pill border-2'}),
            'category':forms.Select(attrs={'class':'form-select rounded-pill px-4'}),
            'budget':forms.NumberInput(attrs={'class':'form-control rounded-pill border-2','placeholder': 'E.g. 25.00'}),
            'description':forms.Textarea(attrs={'class':'form-control border-2'}), 
            'deadline':forms.DateInput(attrs={'class':'form-control rounded-pill border-2','type':'text','placeholder': 'Select Date','onfocus':"(this.type='date')",'onblur':"(this.type='text')"}) 
            }

class MessageForm(forms.ModelForm):
    class Meta:
        model=Message
        fields=['content']
        widgets = {
            'content': forms.TextInput(attrs={
                'class': 'form-control rounded-pill px-4',
                'placeholder': 'Type message...'
            })
        }

class BidForm(forms.ModelForm):
    class Meta:
        model=Bid
        fields=['amount','proposal']
        widgets={
            'amount':forms.NumberInput(attrs={
                'class':'form-control rounded-2 px-4 border-2',
                'placeholder':'Your bid amount'
            }),
            'proposal':forms.Textarea(attrs={
                'class':'form-control border-2 px-4 mt-2',
                'placeholder':'Write your proposal......',
                'rows':4
            })
        }
class ReviewForm(forms.ModelForm):
    class Meta:
        model=Review 
        fields=['rating','comment']       
        widgets={
            'rating': forms.Select(choices=[(i, i) for i in range(1, 6)], attrs={
    'class': 'form-select'
            }),
            'comment':forms.Textarea(attrs={
                'class':'form-control border-2 px-4 mt-2',
                'placeholder':'Write your Review......',
                'rows':4
            })
        }

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter category name'
            })
        }        