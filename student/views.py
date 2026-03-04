import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# Load dataset
data = pd.read_csv("student/student_pass_fail.csv")

X = data[['study_hours','attendance','internal_marks']]
y = data['target']

model = LogisticRegression()
model.fit(X, y)


# REGISTER
def register(request):

    if request.method == "POST":

        first = request.POST['firstname']
        last = request.POST['lastname']
        username = request.POST['username']
        password = request.POST['password']

        User.objects.create_user(
            username=username,
            password=password,
            first_name=first,
            last_name=last
        )

        return redirect('/login/')

    return render(request,'register.html')


# LOGIN
def login_user(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:

            login(request, user)

            return redirect('/predict/')

    return render(request,'login.html')


# LOGOUT
def logout_user(request):

    logout(request)

    return redirect('/login/')


# PREDICT
@login_required
def predict(request):

    result = None

    if request.method == "POST":

        study_hours = float(request.POST['study_hours'])
        attendance = float(request.POST['attendance'])
        internal_marks = float(request.POST['internal_marks'])

        data = np.array([[study_hours,attendance,internal_marks]])

        prediction = model.predict(data)

        if prediction[0] == 1:
            result = "PASS"
        else:
            result = "FAIL"

    return render(request,'predict.html',{'result':result})