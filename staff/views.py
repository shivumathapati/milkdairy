import smtplib

from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.urls import reverse

from staff.models import userlogin






from staff.models import milktest

from staff.models import payment

from staff.models import registration


from django.shortcuts import render
from django.db.models import Sum
from datetime import date
from .models import milktest
from django.utils.timezone import now


import pandas as pd
from django.http import HttpResponse
from .models import milktest


today = now().date()



# Create your views here.
def logcheck(request):

    if request.method == "POST":

        username = request.POST.get('t1')
        password = request.POST.get('t2')

        user = userlogin.objects.filter(username=username).first()

        if user:

            if user.password == password:

                request.session['username'] = username

                if user.utype == 'operator':
                    return render(request,'operator_home.html')

                elif user.utype == 'manager':
                    return render(request,'manager_home.html')

                elif user.utype == 'farmer':
                    return render(request,'farmer_home.html')

            else:
                return render(request,'login.html',{'msg':'Invalid Password'})

        else:
            return render(request,'login.html',{'msg':'Invalid Username'})

    return render(request,'login.html')


def changepassword(request):
    uname=request.session['username']
    if request.method == 'POST':
        currentpass = request.POST.get('t1', '')
        newpass = request.POST.get('t2', '')
        confirmpass = request.POST.get('t3', '')

        ucheck = userlogin.objects.filter(username=uname).values()
        for a in ucheck:
            u = a['username']
            p = a['password']
            if u == uname and currentpass == p:
                if newpass == confirmpass:
                    userlogin.objects.filter(username=uname).update(password=newpass)
                    base_url=reverse('logcheck')
                    msg='password has been changed successfully'
                    return redirect(base_url,msg=msg)
                else:
                    return render(request, 'changepassword.html',{'msg': 'both the usename and password are incorrect'})
            else:
                return render(request, 'changepassword.html',{'msg': 'invalid username'})
    return render(request, 'changepassword.html')

def forgetpassword(request):
    if request.method=="POST":
        uname = request.POST.get('t1', '')
        user = userlogin.objects.filter(username=uname).count()
        if user >= 1:
            userlog = userlogin.objects.filter(username=uname).values()
            for u in userlog:
                upass= u['password']
                content = upass
                mail = smtplib.SMTP('smtp.gmail.com', 587)
                mail.ehlo()
                mail.starttls()
                mail.login('hiremathraj31@gmail.com', 'bssi bmsw uyre ahwv')
                mail.sendmail('hiremathraj31@gmail.com.com', uname , content)
                mail.close()
                return render(request,'login.html', {'msg': 'Your password has been sent to your E-mail'})
        else:
            return render(request,'forget.html', {'msg': 'Enter a valid username'})
    return render(request,'forget.html')

def showlogin(request):
    userdict=userlogin.objects.all()
    return render(request,"viewlogin.html",{"userdict":userdict})



def deletelogin(request,pk):
    id=userlogin.objects.get(id=pk)
    id.delete()
    userdict=userlogin.objects.all()
    return render(request,'viewlogin.html',{"userdict":userdict})



















def showfarmerdetails(request):
    userdict=farmerdetails.objects.all()
    return render(request,"viewfarmerdetails.html",{"userdict":userdict})

def insertfarmerdetails(request):
    if request.method == 'POST':
        s1 = request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        s6 = request.POST.get("t6")
        s7 = request.POST.get("t7")
        s8 = request.POST.get("t8")
        farmerdetails.objects.create(farmerid=s1, name=s2, address=s3, village=s4, phone=s5, backaccount=s6, membershipid=s7, date=s8)
        return render(request, 'farmerdetails.html')
    return render(request, 'farmerdetails.html')





def showmilktest(request):
    userdict=milktest.objects.all()
    return render(request,"viewmilktest.html",{"userdict":userdict})


def insertmilktest(request):
    if request.method == 'POST':

        s1 = request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        s6 = request.POST.get("t6")
        s7 = request.POST.get("t7")
        s8 = request.POST.get("t8")
        s9 = request.POST.get("t9")
        milktest.objects.create( farmerid=s1,  name=s2, date=s3,   session=s4, milkqty=s5, fat=s6, snf=s7, rate=s8, total=s9)
        return render(request, 'milktest.html')
    return render(request, 'milktest.html')


def deletemilktest(request,pk):
    id=milktest.objects.get(id=pk)
    id.delete()
    userdict=milktest.objects.all()
    return render(request,'viewmilktest.html',{"userdict":userdict})




def showpayment(request):
    userdict=payment.objects.all()
    return render(request,"viewmilktest.html",{"userdict":userdict})



def insertpayment(request):
    if request.method == 'POST':
        s1 = request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        s6 = request.POST.get("t6")
        s7 = request.POST.get("t7")
        s8 = request.POST.get("t8")
        payment.objects.create(paymentid=s1, farmerid=s2, centerid=s3, collectionid=s4, totalamount=s5, peridstart=s6,  peridend=s7, paymentdate=s8)
        return render(request, 'payment.html')
    return render(request, 'payment.html')




def deletepayment(request,pk):
    id=payment.objects.get(id=pk)
    id.delete()
    userdict=payment.objects.all()
    return render(request,'viewmilktest.html',{"userdict":userdict})





from django.shortcuts import render
from .models import userlogin
def insertregistration(request):

    if request.method == 'POST':

        username = request.POST.get("t1")
        utype = request.POST.get("t2")
        password = request.POST.get("t3")

        userlogin.objects.create(
            username=username,
            password=password,
            utype=utype
        )

        return render(request,'registration.html',{'msg':'Account Created Successfully'})

    return render(request,'registration.html')

def showindex(request):
    return render(request,'index.html')

def showreport(request):
    return render(request,'report.html')





from django.http import JsonResponse
from .models import Farmer

def get_farmer(request):
    farmer_id = request.GET.get('farmer_id')

    try:
        farmer = Farmer.objects.get(farmer_id=farmer_id)
        data = {
            "name": farmer.name
        }
    except Farmer.DoesNotExist:
        data = {
            "name": ""
        }

    return JsonResponse(data)

def insertfarmer(request):
    if request.method == 'POST':
        s1 = request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        Farmer.objects.create(farmer_id=s1, name=s2, village=s3)
        return render(request,'farmer.html')
    return render(request, 'farmer.html')







def farmer_history(request):

    records = []
    farmer_id = None

    if request.method == "GET":
        farmer_id = request.GET.get("farmer_id")

        if farmer_id:
            records = milktest.objects.filter(farmerid=farmer_id)

    context = {
        "records": records,
        "farmer_id": farmer_id
    }

    return render(request, "farmerhistory.html", context)




from django.http import JsonResponse
from .models import Farmer

def get_farmer_name(request):

    fid = request.GET.get("fid")

    farmer = Farmer.objects.filter(farmer_id=fid).first()

    if farmer:
        data = {"name": farmer.name}
    else:
        data = {"name": ""}

    return JsonResponse(data)





import pandas as pd
from django.http import HttpResponse
from django.db.models import Sum
from .models import milktest

def generate_payment_excel(request):

    start = request.GET.get('start')
    end = request.GET.get('end')

    # STEP 1 — Filter + Group by Farmer
    data = milktest.objects.filter(date__range=[start, end]).values(
        'farmerid', 'name'
    ).annotate(
        total_milk=Sum('milkqty'),
        total_amount=Sum('total')
    )

    rows = []

    # STEP 2 — Prepare Excel rows
    for d in data:
        rows.append({
            "Farmer ID": d['farmerid'],
            "Name": d['name'],
            "Total Milk": d['total_milk'],
            "Total Payment": d['total_amount']
        })

    df = pd.DataFrame(rows)

    # STEP 3 — Create Excel response
    response = HttpResponse(content_type='application/ms-excel')
    response['Content-Disposition'] = 'attachment; filename="farmer_payment.xlsx"'

    df.to_excel(response, index=False)

    return response



from django.shortcuts import render
from .models import milktest
from datetime import date

def milktest_dashboard(request):
    today = date.today()
    milk_records = milktest.objects.filter(date=today)

    context = {
        "milk_records": milk_records,
        "today": today
    }

    return render(request, "milktest.html", context)



def payment_page(request):
    return render(request,'payment.html')



def showwmilk(request):
    return render(request,'viewmilktest.html')





from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.db.models import Sum
from django.utils.timezone import now
from .models import milktest


from django.shortcuts import render, redirect
from .models import milktest

from django.shortcuts import render
from .models import milktest
from datetime import datetime
from django.http import JsonResponse
from .models import milktest
from datetime import datetime

def insertmilktest(request):
    if request.method == "POST":
        try:
            print("👉 POST DATA:", request.POST)

            date_str = request.POST.get('t3')

            # ✅ Handle both date formats
            try:
                date = datetime.strptime(date_str, "%Y-%m-%d").date()
            except:
                date = datetime.strptime(date_str, "%d-%m-%Y").date()

            # ✅ Save data
            milktest.objects.create(
                date=date,
                farmerid=request.POST.get('t1'),
                name=request.POST.get('t2'),
                session=request.POST.get('t4'),
                milkqty=float(request.POST.get('t5') or 0),
                fat=float(request.POST.get('t6') or 0),
                snf=float(request.POST.get('t7') or 0),
                rate=float(request.POST.get('t8') or 0),
                total=float(request.POST.get('t9') or 0),
            )

            print("✅ SAVED SUCCESS")

            # ✅ IMPORTANT for fetch()
            return JsonResponse({"status": "success"})

        except Exception as e:
            print("❌ ERROR:", e)
            return JsonResponse({
                "status": "error",
                "message": str(e)
            })

    # ✅ for GET request
    return render(request, 'milktest.html')



from django.http import JsonResponse
from .models import Farmer

def get_farmer(request):
    farmer_id = request.GET.get('farmer_id')

    try:
        farmer = Farmer.objects.get(farmer_id=farmer_id)   # ✅ FIXED
        return JsonResponse({'name': farmer.name})
    except Farmer.DoesNotExist:
        return JsonResponse({'name': ''})

def operator_dashboard(request):

    today = now().date()

    # Morning milk
    morning_milk = milktest.objects.filter(
        date=today,
        session__iexact='Morning'
    ).aggregate(total=Sum('milkqty'))['total'] or 0

    # Evening milk
    evening_milk = milktest.objects.filter(
        date=today,
        session__iexact='Evening'
    ).aggregate(total=Sum('milkqty'))['total'] or 0

    # Total milk
    today_milk = milktest.objects.filter(
        date=today
    ).aggregate(total=Sum('milkqty'))['total'] or 0

    # Total farmers (unique)
    today_farmers = milktest.objects.filter(
        date=today
    ).values('farmerid').distinct().count()

    context = {
        'morning_milk': morning_milk,
        'evening_milk': evening_milk,
        'today_milk': today_milk,
        'today_farmers': today_farmers
    }

    return render(request, 'operator_home.html', context)


# ✅ SHOW ALL MILK TEST RECORDS (OPTIONAL PAGE)
def showmilktest(request):
    data = milktest.objects.all().order_by('-date')
    return render(request, 'viewmilktest.html', {'data': data})
print("VIEW IS RUNNING ✅")


# edit  the milk entry



