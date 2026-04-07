import smtplib
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse
from django.db.models import Sum
from django.utils.timezone import now
from datetime import date, datetime
import pandas as pd

from .models import userlogin, milktest, payment, registration, Farmer, MilkRateSetting, AdvanceLoan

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
                request.session['utype'] = user.utype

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
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        s6 = request.POST.get("t6")
        s7 = request.POST.get("t7")
        Farmer.objects.create(
            farmer_id=s1, 
            name=s2, 
            village=s3,
            gender=s4,
            mobile=s5,
            aadhar_number=s6,
            bank_account=s7
        )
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
        fid = d['farmerid']
        gross_amt = d['total_amount']
        from .models import AdvanceLoan
        advances = AdvanceLoan.objects.filter(farmer_id=fid, is_deducted=False)
        total_advance = sum(a.amount for a in advances)
        net_amt = gross_amt - total_advance
        for a in advances:
            a.is_deducted = True
            from datetime import date
            a.deducted_date = date.today()
            a.save()
            
        rows.append({
            "Farmer ID": fid,
            "Name": d['name'],
            "Total Milk": d['total_milk'],
            "Gross Payment": gross_amt,
            "Advances Deducted": total_advance,
            "Net Payment": net_amt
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
    userdict = milktest.objects.all().order_by('-date', '-id')
    return render(request,'viewmilktest.html', {"userdict":userdict})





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
                milk_type=request.POST.get('t10', 'Cow'),
                milkqty=float(request.POST.get('t5') or 0),
                fat=float(request.POST.get('t6') or 0),
                snf=float(request.POST.get('t7')) if request.POST.get('t7') else None,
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


# ✅ SHOW ALL MILK TEST RECORDS
def showmilktest(request):
    userdict = milktest.objects.all().order_by('-date', '-id')
    return render(request, 'viewmilktest.html', {'userdict': userdict})
print("VIEW IS RUNNING ✅")


# edit  the milk entry

def editmilktest(request, pk):
    record = milktest.objects.get(id=pk)
    return render(request, 'milktest.html', {'is_edit': 'true', 'record': record})

def update_milk(request):
    if request.method == "POST":
        try:
            record_id = request.POST.get('record_id')
            if not record_id:
                raise Exception("Record ID is missing")
                
            date_str = request.POST.get('t3')
            try:
                date_val = datetime.strptime(date_str, "%Y-%m-%d").date()
            except:
                date_val = datetime.strptime(date_str, "%d-%m-%Y").date()

            record = milktest.objects.get(id=record_id)
            record.date = date_val
            record.farmerid = request.POST.get('t1')
            record.name = request.POST.get('t2')
            record.session = request.POST.get('t4')
            record.milk_type = request.POST.get('t10', 'Cow')
            record.milkqty = float(request.POST.get('t5') or 0)
            record.fat = float(request.POST.get('t6') or 0)
            record.snf = float(request.POST.get('t7')) if request.POST.get('t7') else None
            record.rate = float(request.POST.get('t8') or 0)
            record.total = float(request.POST.get('t9') or 0)
            record.save()

            return JsonResponse({"status": "success"})
        except Exception as e:
            return JsonResponse({
                "status": "error",
                "message": str(e)
            })
    return JsonResponse({"status": "error", "message": "Invalid request"})

from .models import MilkRateSetting

def rate_settings_view(request):
    cow_rate, _ = MilkRateSetting.objects.get_or_create(milk_type='Cow')
    buffalo_rate, _ = MilkRateSetting.objects.get_or_create(milk_type='Buffalo')
    msg = request.GET.get('msg', '')
    return render(request, 'rate_chart.html', {'cow_rate': cow_rate, 'buffalo_rate': buffalo_rate, 'msg': msg})

def update_rate_chart(request):
    if request.method == "POST":
        milk_type = request.POST.get('milk_type')
        if milk_type in ['Cow', 'Buffalo']:
            rate, created = MilkRateSetting.objects.get_or_create(milk_type=milk_type)
            
            def parse_float(val, default):
                try:
                    return float(val) if val else default
                except (ValueError, TypeError):
                    return default

            rate.min_fat = parse_float(request.POST.get('min_fat'), rate.min_fat)
            rate.max_fat = parse_float(request.POST.get('max_fat'), rate.max_fat)
            rate.min_rate = parse_float(request.POST.get('min_rate'), rate.min_rate)
            rate.max_rate = parse_float(request.POST.get('max_rate'), rate.max_rate)
            rate.fat_multiplier = parse_float(request.POST.get('fat_rate'), rate.fat_multiplier)
            rate.snf_multiplier = parse_float(request.POST.get('snf_rate'), rate.snf_multiplier or 3.0)
            
            rate.save()
        return redirect('/rate_settings/?msg=Rates%20Updated%20Successfully')
    return redirect('rate_settings')

def get_current_rates(request):
    milk_type = request.GET.get('milk_type', 'Cow')
    try:
        rate = MilkRateSetting.objects.get(milk_type=milk_type)
        return JsonResponse({
            'fat_rate': rate.fat_multiplier, 
            'snf_rate': rate.snf_multiplier,
            'min_fat': rate.min_fat,
            'max_fat': rate.max_fat,
            'min_rate': rate.min_rate,
            'max_rate': rate.max_rate
        })
    except MilkRateSetting.DoesNotExist:
        return JsonResponse({
            'fat_rate': 7.0, 'snf_rate': 3.0, 
            'min_fat': 3.0, 'max_fat': 5.5, 
            'min_rate': 20.0, 'max_rate': 50.0
        })

def advance_loan_view(request):
    from .models import AdvanceLoan
    advances = AdvanceLoan.objects.all().order_by('-date')
    msg = request.GET.get('msg', '')
    return render(request, 'advance_loan.html', {'advances': advances, 'msg': msg})

def insert_advance(request):
    if request.method == "POST":
        from .models import AdvanceLoan
        fid = request.POST.get("farmer_id")
        amt = float(request.POST.get("amount", 0))
        reason = request.POST.get("reason", "")
        AdvanceLoan.objects.create(farmer_id=fid, amount=amt, reason=reason)
        return redirect('/advance_loan/?msg=Advance%20Issued%20Successfully')
    return redirect('advance_loan')

def edit_advance(request, pk):
    from .models import AdvanceLoan
    obj = AdvanceLoan.objects.get(id=pk)
    if request.method == "POST":
        obj.farmer_id = request.POST.get("farmer_id")
        obj.amount = float(request.POST.get("amount", 0))
        obj.reason = request.POST.get("reason", "")
        obj.save()
        return redirect('/advance_loan/?msg=Advance Updated Successfully')
    return render(request, 'edit_advance.html', {'obj': obj})

def delete_advance(request, pk):
    from .models import AdvanceLoan
    AdvanceLoan.objects.get(id=pk).delete()
    return redirect('/advance_loan/?msg=Advance Deleted Successfully')

def manager_dashboard(request):
    return render(request, 'manager_home.html')

from django.db.models import Sum, Avg, Count


# ... rest of existing imports ...

def get_report_data(request):
    report_type = request.GET.get('type')
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date', start_date)
    farmer_id = request.GET.get('farmer_id')

    # Convert strings to date objects if they aren't empty
    if start_date:
        start_date = datetime.strptime(start_date, "%Y-%m-%d").date()
    if end_date:
        end_date = datetime.strptime(end_date, "%Y-%m-%d").date()

    query = milktest.objects.filter(date__range=[start_date, end_date])

    if farmer_id:
        query = query.filter(farmerid=farmer_id)

    records = []
    total_liters = 0
    total_amount = 0
    avg_fat = 0

    if report_type == 'daily':
        # Group by session
        data = query.values('session').annotate(
            count=Count('id'),
            liters=Sum('milkqty'),
            fat=Avg('fat'),
            total=Sum('total')
        )
        for d in data:
            records.append({
                'session': d['session'],
                'count': d['count'],
                'liters': float(d['liters'] or 0),
                'fat': round(float(d['fat'] or 0), 2),
                'total': float(d['total'] or 0)
            })

    elif report_type == 'farmer' or report_type == 'type' or report_type == 'trends':
        # Detail view or Type-specific filter
        if report_type == 'type':
            # Optionally filter by type if needed, but summary usually shows both
            pass
        
        for r in query.order_by('-date'):
            records.append({
                'date': r.date.strftime("%d-%m-%Y"),
                'name': r.name,
                'type': r.milk_type,
                'liters': float(r.milkqty or 0),
                'fat': float(r.fat or 0),
                'rate': float(r.rate or 0),
                'total': float(r.total or 0)
            })

    # Summary Stats
    summary = query.aggregate(
        total_l=Sum('milkqty'),
        total_a=Sum('total'),
        avg_f=Avg('fat')
    )
    total_liters = float(summary['total_l'] or 0)
    total_amount = float(summary['total_a'] or 0)
    avg_fat = round(float(summary['avg_f'] or 0), 2)

    return JsonResponse({
        'records': records,
        'total_liters': total_liters,
        'total_amount': total_amount,
        'avg_fat': avg_fat
    })
