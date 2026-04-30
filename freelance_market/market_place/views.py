from django.shortcuts import render,redirect
from .forms import UserSignUpForm,MessageForm
from .models import Profile,Category,Message,Job,Bid,Contract,Document,Payment,FreelancerDetails,Review,Clientdetails
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.db.models import Q,Sum,Count,Avg
from django.contrib.auth.decorators import login_required
from .forms import ProfileForm,FreelancerProfileForm,ClientProfileForm,JobForm,BidForm,ReviewForm,CategoryForm
from django.http import HttpResponseForbidden
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
def home_fun(request):
    return render(request,'home.html')

def about_fun(request):
    return render(request,'about.html') 

@login_required
def password_change_view(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Success! Your password has been updated.')
            return redirect('password_change') 
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'change_password.html', {'form': form})

def search(request):
    query = request.GET.get('q')
    jobs = []
    freelancers = []
    if query:
        jobs = Job.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(category__name__icontains=query)
        )
        freelancers = FreelancerDetails.objects.filter(
            Q(title__icontains=query) |
            Q(skills__icontains=query) |
            Q(categories__name__icontains=query)
        ).distinct()

    return render(request, 'search_result.html', {
        'query': query,
        'jobs': jobs,
        'freelancers': freelancers
    })

def login_fun(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(username=username,password=password)
        if user:
            login(request,user)
            if Profile.objects.filter(user=user).exists():
                return redirect('home')
            else:
                return redirect('complete_profile')    
        else:

            return render(request,'login.html',{'error':'Invalid credentials'})        
    return render(request,'login.html')   

def signup_fun(request):
    if request.method=='POST':
        role=request.POST.get('role')
        request.session['user_role']=role
        return redirect('register_user')
    return render(request,'signup.html') 

def register_user_fun(request):
    if request.method=='POST':
        form=UserSignUpForm(request.POST)
        if form.is_valid():
            user=form.save()
            messages.success(request, "Account created successfully! Please log in.")
            return redirect('login')
        else:
            messages.error(request, "Please correct the errors below.")    
    else:
        form=UserSignUpForm()
    return render(request,'register_user.html',{'form':form})


def find_freelancer_fun(request):
    categories = Category.objects.all()
    profiles = Profile.objects.filter(role='freelancer')

    category_id = request.GET.get('category')
    search = request.GET.get('q')

    if search:
        profiles = profiles.filter(
            Q(user__username__icontains=search) |
            Q(freelancerdetails__title__icontains=search) |
            Q(freelancerdetails__skills__icontains=search) 
        ).distinct()

    if category_id:
        profiles = profiles.filter(freelancerdetails__categories__id=category_id)
    for profile in profiles:
        profile.avg_rating = Review.objects.filter(
            reviewee=profile.user
        ).aggregate(avg=Avg('rating'))['avg'] or 0

    return render(request, 'find_freelancer.html', {
        'categories': categories,
        'profiles': profiles,
        'search': search,
        'selected_category': category_id
    })

def find_work_fun(request):
    jobs = Job.objects.filter(status='open')
    categories = Category.objects.all()

    q = request.GET.get('q')
    category = request.GET.get('category')
    min_budget = request.GET.get('min_budget')

    if q:
        jobs = jobs.filter(
            Q(title__icontains=q) |
            Q(description__icontains=q)
        )

    if category:
        jobs = jobs.filter(category_id=category)

    if min_budget:
        jobs = jobs.filter(budget__gte=min_budget)

    return render(request, 'find_work.html', {
        'jobs': jobs,
        'categories': categories
    })


def complete_profile_fun(request):
    user_role=request.session.get('user_role')
    if not user_role:
        return redirect('signup')
    if request.method=='POST':
        p_form=ProfileForm(request.POST,request.FILES)
        if user_role == 'freelancer':
            d_form=FreelancerProfileForm(request.POST)
        else:
            d_form=ClientProfileForm(request.POST)
        if p_form.is_valid() and d_form.is_valid():
            profile=p_form.save(commit=False)
            profile.user=request.user
            profile.role=user_role
            profile.save()
            details=d_form.save(commit=False)
            details.profile=profile
            details.save()
            del request.session['user_role']
            return redirect('home')
    else:
        p_form=ProfileForm()    
        if user_role=='freelancer':
            d_form=FreelancerProfileForm()
        else:
            d_form=ClientProfileForm()
        return  render(request,'complete_profile.html',{'p_form':p_form,'d_form':d_form,'user_role':user_role})   

def logout_fun(request):
    logout(request)
    return redirect('home')

@login_required
def dashboard_fun(request):
    if request.user.is_superuser:
        return redirect('admin_dashboard')
    else:    
        user_role=request.user.profile.role
        return render(request,'dashboard.html',{'user_role':user_role})   

@login_required
def myjob_client(request):
   jobs = Job.objects.filter(client=request.user, status='open').order_by('-id')

   return render(request, 'myjob.html', {
    'jobs': jobs
    })

@login_required
def post_job_fun(request):
    if request.user.is_superuser or request.user.profile.role!='client':
        return redirect('dashboard')
    if request.method=='POST':
        form=JobForm(request.POST)
        if form.is_valid():
            job=form.save(commit=False)
            job.client=request.user
            job.save()
            return redirect('dashboard')
    else:
        form=JobForm()
    return render(request,'post_job.html',{'form':form}) 

def profile_detail_fun(request,id):
    profiles=Profile.objects.get(id=id)
    avg_rating = Review.objects.filter(reviewee=profiles.user).aggregate(avg=Avg('rating'))['avg'] or 0

    reviews = Review.objects.filter(reviewee=profiles.user)
    return render(request,'profile_detail.html',{'profile':profiles,'avg_rating': avg_rating,'reviews': reviews})

@login_required
def chat_with_user(request,id):
    receiver=User.objects.get(id=id)
    chat_msg=Message.objects.filter(
        Q(sender=request.user,receiver=receiver)|
        Q(sender=receiver,receiver=request.user)
    ).order_by('timestamp')
    form=MessageForm()
    if request.method=='POST':
       form=MessageForm(request.POST)
       if form.is_valid():
        msg=form.save(commit=False)
        msg.sender=request.user
        msg.receiver=receiver
        msg.save()
        return redirect('chat',id=receiver.id)
    return render(request,'chat.html',{'chat_msg':chat_msg,'receiver':receiver,'form':form,'user_role': request.user.profile.role})    
@login_required
def inbox_fun(request):
    user = request.user
    user_role = user.profile.role

    messages = Message.objects.filter(
        Q(sender=user) | Q(receiver=user)
    ).order_by('-timestamp')

    conversations = {}

    for msg in messages:
        other_user = msg.receiver if msg.sender == user else msg.sender

        if other_user.id not in conversations:
            conversations[other_user.id] = {
                'user': other_user,
                'last_message': msg
            }

    return render(request, 'inbox.html', {
        'conversations': conversations.values(),
        'user_role': user_role
    })

@login_required
def job_detail_fun(request,id):
    job=Job.objects.get(id=id)
    form=BidForm()
    if request.method=='POST':
        if request.user.profile.role != 'freelancer':
            return redirect('home')
        if Bid.objects.filter(job=job,freelancer=request.user).exists():
            return redirect('job_detail',id=id)
        form=BidForm(request.POST)
        if form.is_valid():
            bid=form.save(commit=False)
            bid.job=job
            bid.freelancer=request.user
            bid.save()
            return redirect('job_detail',id=id)
    return render(request,'job_detail.html',{'job':job,'form':form})




@login_required
def proposals_fun(request):
    user = request.user
    role = user.profile.role

    if role == 'freelancer':
        bids = Bid.objects.filter(freelancer=user)
    else:
        bids = Bid.objects.filter(job__client=user)

    return render(request, 'proposal.html', {
        'bids': bids,
        'user_role': role
    })
@login_required
def accept_bidfun(request,id):
    bid=Bid.objects.get(id=id)
    if request.user != bid.job.client:
        return redirect('home')
    bid.status='accepted'
    bid.save()  
    Bid.objects.filter(job=bid.job).exclude(id=bid.id).update(status='rejected')
    Contract.objects.create(
        job=bid.job,
        freelancer=bid.freelancer,
        agreed_amount=bid.amount
    )
    bid.job.status='in_progress'
    bid.job.save()
    return redirect('proposals')

@login_required
def reject_bid(request,id):
    bid=Bid.objects.get(id=id)
    if request.user != bid.job.client:
        return redirect('home')
    bid.status='rejected'
    bid.save()
    return redirect('proposals')  

@login_required
def contract_fun(request):
    user=request.user
    role=user.profile.role
    
    if role=='freelancer':
        contracts=Contract.objects.filter(freelancer=user)
    else:
        contracts=Contract.objects.filter(job__client=user)
    return render(request,'contract.html',{'contracts':contracts,'user_role':role})    

@login_required
def contract_detail_fun(request, id):
    contract = Contract.objects.get(id=id)
    if request.user not in [contract.job.client, contract.freelancer]:
        return redirect('dashboard')
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'upload':
            file = request.FILES.get('file')

            if file:
                Document.objects.create(
                    contract=contract,
                    file=file,
                    uploaded_by=request.user
                )
        elif action == 'complete':
            if request.user == contract.job.client:
                contract.is_completed = True
                contract.save()

                contract.job.status = 'completed'
                contract.job.save()
                Payment.objects.create(contract=contract,amount=contract.agreed_amount)

    return render(request, 'contract_detail.html', {
        'contract': contract,'user_role':request.user.profile.role
    })

@login_required
def release_payment(request, id):
    contract = Contract.objects.get(id=id)
    payment = Payment.objects.get(contract=contract)

    if request.user == contract.job.client:
        payment.status = 'released'
        payment.save()
        return redirect('contract_detail', id=contract.id)

    return redirect('contract_detail', id=id)

@login_required
def add_review(request, id):
    contract = Contract.objects.get(id=id)

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if Review.objects.filter( reviewer=request.user, reviewee=contract.freelancer).exists():
            return redirect('contract_detail', id=id)
        if form.is_valid():
            review = form.save(commit=False)

            review.reviewer = request.user
            review.reviewee = contract.freelancer  

            review.save()

            return redirect('contract_detail', id=id)
    else:
        form = ReviewForm()

    return render(request, 'review.html', {'form': form})

@login_required    
def earning_fun(request):
    user = request.user

    payments = Payment.objects.filter(contract__freelancer=user)

    total_earnings = payments.filter(status='released').aggregate(
        total=Sum('amount')
    )['total'] or 0

    pending_earnings = payments.filter(status='pending').aggregate(
        total=Sum('amount')
    )['total'] or 0

    total_contracts = payments.count()

    recent_payments = payments.order_by('-id')[:5]

    return render(request, 'earning.html', {
        'total_earnings': total_earnings,
        'pending_earnings': pending_earnings,
        'total_contracts': total_contracts,
        'recent_payments': recent_payments,
        'user_role':request.user.profile.role
    })

def admin_dashboard_fun(request):
    if not request.user.is_superuser:
        return HttpResponseForbidden("Not allowed")

    return render(request, 'admin_dashboard.html', {
        'total_users': User.objects.count(),
        'total_jobs': Job.objects.count(),
        'total_contracts': Contract.objects.count(),
        'total_earnings': Payment.objects.filter(status='released').aggregate(
            total=Sum('amount')
        )['total'] or 0
    })

@login_required
def admin_categories_fun(request):
    if not request.user.is_superuser:
        return redirect('dashboard')

    form = CategoryForm()

    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('admin_categories')

    categories = Category.objects.all()

    return render(request, 'admin_categories.html', {
        'form': form,
        'categories': categories
    })

@login_required
def delete_category(request, id):
    if not request.user.is_superuser:
        return redirect('dashboard')

    category = Category.objects.get(id=id)
    if category.jobs.exists():
         messages.error(request, "Cannot delete category with jobs")
    else:
       category.delete()
       messages.success(request, "Category deleted")

    return redirect('admin_categories')

def admin_users_fun(request):
    if not request.user.is_superuser:
        return HttpResponseForbidden("Not allowed")
    user=User.objects.all()
    return render(request,'admin_users.html',{'user':user}) 


def admin_jobs_fun(request):
    if not request.user.is_superuser:
        return HttpResponseForbidden("Not allowed")
    jobs=Job.objects.all()
    return render(request,'admin.jobs.html',{'jobs':jobs})    

def admin_payment(request):
    if not request.user.is_superuser:
        return HttpResponseForbidden("Not allowed")
    payment=Payment.objects.all()
    return render(request,'admin_payment.html',{'payment':payment})   

@login_required
def delete_user(request,id):
    user = User.objects.get(id=id)
    if not request.user.is_superuser:
        return HttpResponseForbidden("Not allowed")
    if request.user == user:
        return redirect('admin_users') 

    user.delete()
    return redirect('admin_users') 

@login_required
def delete_job(request,id):
    job = Job.objects.get(id=id)
    if request.user.is_superuser or job.client == request.user:
        job.delete()
        if request.user.is_superuser:
            return redirect('admin_jobs')    
        return redirect('myjob')  
    else:
        return HttpResponseForbidden("You do not have permission to delete this job.")


@login_required
def edit_profile(request):
    profile = request.user.profile
    profile_form = ProfileForm(instance=profile)
    if profile.role == 'freelancer':
        extra_obj, _ = FreelancerDetails.objects.get_or_create(profile=profile)
        extra_form = FreelancerProfileForm(instance=extra_obj)
    else:
        extra_obj, _ = Clientdetails.objects.get_or_create(profile=profile)
        extra_form = ClientProfileForm(instance=extra_obj)

    if request.method == 'POST':
        profile_form = ProfileForm(request.POST, request.FILES, instance=profile)

        if profile.role == 'freelancer':
            extra_form = FreelancerProfileForm(request.POST, instance=extra_obj)
        else:
            extra_form = ClientProfileForm(request.POST, instance=extra_obj)

        if profile_form.is_valid() and extra_form.is_valid():
            profile_form.save()
            extra_form.save()
            return redirect('dashboard')

    return render(request, 'edit_profile.html', {
        'profile_form': profile_form,
        'extra_form': extra_form,
        'user_role':request.user.profile.role
    })             
# Create your views here.
