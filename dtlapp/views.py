from django.shortcuts import render

# Create your views here.
def home_fun(request):
    x = 10
    y = 20
    name = ['ramesh','suresh','jayanth','ganesh']
    student_data = [{'name':'veena','age':20},{'name':'priya','age':20}]
    score = {'django':50,'python':45,'sql':40}
    #final_result={'x':x,'y':y,'names':name,'student_data':student_data,'score':score}
    return render(request, 'home.html',{'x':x,'y':y,'names':name,'student_data':student_data,'score':score})