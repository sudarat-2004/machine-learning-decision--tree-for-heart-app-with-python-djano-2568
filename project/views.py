
from django.shortcuts import render
from django.shortcuts import render, HttpResponse
from joblib import load

model = load(r'C:\Users\LAB9210\Desktop\sudarat_nextjs\heart-app\heart_model.pkl')


def predictor(request):
    if request.method == 'POST':
        age = request.POST['age']
        currentSmoker = request.POST['currentSmoker']
        cigsPerDay = request.POST['cigsPerDay']
        BPMeds = request.POST['BPMeds']
        prevalentHyp = request.POST['prevalentHyp']
        diabetes = request.POST['diabetes']
        totChol = request.POST['totChol']
        sysBP = request.POST['sysBP']
        diaBP = request.POST['diaBP']
        BMI = request.POST['BMI']
        heartRate = request.POST['heartRate']
        glucose = request.POST['glucose']
        Gender_ = request.POST['Gender_']
        education_ = request.POST['education_']
        prevalentStroke_l = request.POST['prevalentStroke_l']
        y_pred = model.predict([[age,currentSmoker,cigsPerDay,BPMeds,prevalentHyp,diabetes,totChol,sysBP,diaBP,BMI,heartRate,glucose,Gender_,education_,prevalentStroke_l]]) 
        return render(request,'result.html', {'result':y_pred})
    return render(request, 'form.html')



# def index(request):
#     return render(request, 'index.html')